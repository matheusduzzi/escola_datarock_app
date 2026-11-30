"""Teste de carga do app de treino: muita gente fazendo a compra inteira ao mesmo tempo.

Cada compra é a jornada completa: abrir o produto, pôr no carrinho, pagar e receber o aviso do gateway
(webhook). São 4 pedidos ao servidor por compra.

Uso:
  python3 carga.py --formato rampa              sobe 1 compra por segundo a cada 5 segundos, até 16
  python3 carga.py --formato pico               do app parado direto para 6 compras por segundo, por 10 segundos
Opções: --meta 6, --ate 16, --degrau 5, --compras-por-segundo 6, --duracao 10, --saida relatorio-rampa.md

O endereço do app vem da variável BASE_URL. Sem ela, o teste usa o app de treino na porta 8077 do seu
computador. Rode só contra o app de treino ou contra um ambiente de teste seu.
"""
import argparse
import json
import os
import statistics
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

BASE_URL = os.environ.get("BASE_URL", "http://127.0.0.1:" + os.environ.get("PORTA", "8077")).rstrip("/")
SEGREDO = os.environ.get("SEGREDO_WEBHOOK", "segredo-de-treino")
LENTO_S = 3.0   # compra lenta: 5 em cada 100 compras demoram mais que isso


def br(x, casas=1):
    return f"{x:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def pedir(metodo, caminho, corpo=None, segredo=None, timeout=15):
    dados = json.dumps(corpo).encode() if corpo is not None else None
    req = urllib.request.Request(BASE_URL + caminho, data=dados, method=metodo)
    req.add_header("Content-Type", "application/json")
    if segredo:
        req.add_header("X-Segredo", segredo)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read() or b"{}")
        except ValueError:
            return e.code, {}
    except (urllib.error.URLError, OSError) as e:
        return 0, {"erro": f"sem resposta ({type(e).__name__})"}


def compra(produto=1):
    """A jornada inteira. Retorna o tempo, quantos pedidos saíram e o primeiro erro, se teve."""
    inicio = time.monotonic()
    pedidos = 0

    def passo(metodo, caminho, corpo=None, segredo=None, esperado=(200, 201)):
        nonlocal pedidos
        pedidos += 1
        status, resp = pedir(metodo, caminho, corpo, segredo)
        if status not in esperado:
            raise RuntimeError(f"{status} {resp.get('erro', '')}".strip())
        return resp

    try:
        passo("GET", f"/produto/{produto}")
        carrinho = passo("POST", "/carrinho", {"produto": produto, "quantidade": 1})["carrinho"]
        pedido = passo("POST", "/pagamento", {"carrinho": carrinho})["pedido"]
        passo("POST", "/webhook", {"pedido": pedido, "status": "pago"}, segredo=SEGREDO)  # o gateway avisa
        erro = None
    except RuntimeError as e:
        erro = str(e)
    return {"tempo": time.monotonic() - inicio, "pedidos": pedidos, "erro": erro}


def agenda_rampa(ate, degrau):
    agenda = []
    for cps in range(1, ate + 1):
        for i in range(cps * degrau):
            agenda.append(((cps - 1) * degrau + i / cps, f"degrau {cps}", cps, degrau))
    return agenda


def agenda_pico(cps, duracao):
    return [(i / cps, f"segundo {int(i / cps) + 1}", cps, 1) for i in range(cps * duracao)]


def p95(valores):
    v = sorted(valores)
    return v[max(0, int(round(0.95 * len(v))) - 1)]


def rodar(agenda):
    resultados, amostras, fim = {}, [], threading.Event()

    def olhar():
        while not fim.is_set():
            st, e = pedir("GET", "/estado", timeout=5)
            if st == 200:
                amostras.append((time.monotonic(), e["conexoes_abertas"]))
            fim.wait(0.2)

    vigia = threading.Thread(target=olhar, daemon=True)
    inicio = time.monotonic()
    vigia.start()
    with ThreadPoolExecutor(max_workers=400) as pool:
        futuros = []
        for t, janela, cps, dur in agenda:
            espera = inicio + t - time.monotonic()
            if espera > 0:
                time.sleep(espera)
            futuros.append((janela, cps, dur, inicio + t, pool.submit(compra)))
        for janela, cps, dur, t0, f in futuros:
            r = f.result()
            resultados.setdefault(janela, {"cps": cps, "dur": dur, "t0": t0, "t1": t0, "compras": []})
            j = resultados[janela]
            j["t1"] = max(j["t1"], t0 + r["tempo"])
            j["compras"].append(r)
    fim.set()
    vigia.join()
    linhas = []
    for janela, j in resultados.items():
        ok = [c["tempo"] for c in j["compras"] if not c["erro"]]
        erros = [c["erro"] for c in j["compras"] if c["erro"]]
        conex = [n for t, n in amostras if j["t0"] <= t <= j["t1"]]
        linhas.append({
            "janela": janela, "compras_por_segundo": j["cps"], "compras": len(j["compras"]),
            "pedidos_por_segundo": sum(c["pedidos"] for c in j["compras"]) / j["dur"],
            "compras_com_erro": len(erros),
            "erro_mais_comum": max(set(erros), key=erros.count) if erros else None,
            "tempo_metade_s": statistics.median(ok) if ok else None,
            "tempo_95_s": p95(ok) if ok else None,
            "maior_numero_de_conexoes": max(conex) if conex else None,
        })
    return linhas


def primeiro_limite(linhas):
    for l in linhas:
        motivos = []
        if l["compras_com_erro"]:
            motivos.append(f"{l['compras_com_erro']} de {l['compras']} compras com erro ({l['erro_mais_comum']})")
        if l["tempo_95_s"] is not None and l["tempo_95_s"] > LENTO_S:
            motivos.append(f"compra lenta: 95 de 100 terminaram em até {br(l['tempo_95_s'])} s")
        if motivos:
            return l, "; ".join(motivos)
    return None, "nenhum limite apareceu nesse teste"


def relatorio(formato, linhas, estado, meta, args):
    l, motivo = primeiro_limite(linhas)
    seg = lambda v: "sem compra" if v is None else br(v) + " s"
    tab = ["| Janela | Compras por segundo | Pedidos por segundo | Compras com erro | Tempo da compra, metade "
           "| Tempo da compra, 95 de 100 | Conexões abertas, maior |", "|---|---|---|---|---|---|---|"]
    for x in linhas:
        tab.append(f"| {x['janela']} | {x['compras_por_segundo']} | {br(x['pedidos_por_segundo'])} | "
                   f"{x['compras_com_erro']} de {x['compras']} | {seg(x['tempo_metade_s'])} | {seg(x['tempo_95_s'])} | "
                   f"{x['maior_numero_de_conexoes'] if x['maior_numero_de_conexoes'] is not None else 'sem leitura'} |")
    if l:
        onde = (f"na janela «{l['janela']}», com {l['compras_por_segundo']} compras por segundo "
                f"({br(l['pedidos_por_segundo'])} pedidos por segundo): {motivo}")
    else:
        onde = motivo
    total = sum(x["compras"] for x in linhas)
    erros = sum(x["compras_com_erro"] for x in linhas)
    formato_txt = (f"rampa, de 1 a {args.ate} compras por segundo, {args.degrau} s em cada degrau" if formato == "rampa"
                   else f"pico, do app parado direto para {args.compras_por_segundo} compras por segundo, "
                        f"por {args.duracao} s")
    return "\n".join([
        "# Relatório do teste de carga", "",
        f"- Quando: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
        f"- Formato: {formato_txt}",
        f"- App: gateway {estado['gateway']}, estoque {estado['estoque']}, conexões {estado['conexoes']}",
        f"- Meta: {meta} compras por segundo ({meta * 4} pedidos por segundo)",
        f"- Compra lenta: quando 5 em cada 100 demoram mais de {br(LENTO_S)} s", "",
        *tab, "",
        f"**Primeiro limite:** {onde}.", "",
        f"No fim: {total} compras, {erros} com erro. Maior número de conexões abertas no banco: "
        f"{estado['maior_numero_de_conexoes']} (limite {estado['limite_de_conexoes']}). Conexões recusadas pelo banco: "
        f"{estado['recusas_do_banco']}. Desistências na fila do pooler: {estado['desistencias_no_pooler']}. "
        f"Cópias do servidor no fim: {estado['copias_do_servidor']}.", ""])


def main():
    p = argparse.ArgumentParser(description="Teste de carga do app de treino")
    p.add_argument("--formato", choices=["rampa", "pico"], required=True)
    p.add_argument("--meta", type=int, default=6)
    p.add_argument("--ate", type=int, default=16)
    p.add_argument("--degrau", type=int, default=5)
    p.add_argument("--compras-por-segundo", type=int, default=6)
    p.add_argument("--duracao", type=int, default=10)
    p.add_argument("--saida")
    p.add_argument("--json")
    a = p.parse_args()
    st, _ = pedir("POST", "/reiniciar", {}, timeout=10)
    if st != 200:
        print(f"Não achei o app em {BASE_URL}. Ele está rodando? Abra outro terminal e rode: python3 app_treino.py")
        sys.exit(2)
    time.sleep(0.5)
    agenda = agenda_rampa(a.ate, a.degrau) if a.formato == "rampa" else agenda_pico(a.compras_por_segundo, a.duracao)
    print(f"Rodando {len(agenda)} compras no formato {a.formato}...", flush=True)
    linhas = rodar(agenda)
    _, estado = pedir("GET", "/estado")
    texto = relatorio(a.formato, linhas, estado, a.meta, a)
    saida = a.saida or f"relatorio-{a.formato}.md"
    with open(saida, "w", encoding="utf-8") as f:
        f.write(texto)
    print(texto)
    print(f"Relatório salvo em {saida}")
    if a.json:
        lim, motivo = primeiro_limite(linhas)
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump({"formato": a.formato, "janelas": linhas, "estado": estado,
                       "primeiro_limite": {"janela": lim["janela"] if lim else None, "motivo": motivo,
                                           "compras_por_segundo": lim["compras_por_segundo"] if lim else None,
                                           "pedidos_por_segundo": lim["pedidos_por_segundo"] if lim else None}},
                      f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
