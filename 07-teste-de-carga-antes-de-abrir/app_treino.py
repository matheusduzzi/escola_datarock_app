"""App de treino da loja: produto, carrinho, pagamento e o aviso do pagamento (webhook).

Roda só no seu computador, com Python 3.9 ou mais novo, sem instalar nada.
Uso: python3 app_treino.py [--gateway real|sandbox] [--estoque sem-trava|com-trava] [--conexoes direto|pooler]

Como o app de verdade, ele imita três coisas:
- o servidor sobe uma cópia nova quando chega pedido e todas estão ocupadas; subir leva 0,7 segundo;
- no modo direto, cada cópia abre a sua conexão com o banco, e o banco aceita no máximo 8;
- o pagamento chama o gateway e espera a resposta (sandbox: 30 a 50 ms; real: 500 a 900 ms).
"""
import argparse
import itertools
import json
import os
import random
import sqlite3
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORTA = int(os.environ.get("PORTA", "8077"))
SEGREDO = os.environ.get("SEGREDO_WEBHOOK", "segredo-de-treino")
MAX_CONEXOES = 8          # conexões que o banco aceita ao mesmo tempo
PARTIDA_S = 0.7           # tempo para subir uma cópia nova do servidor
ESPERA_POOLER_S = 3.0     # quanto um pedido espera por conexão no pooler antes de desistir
GATEWAY_MS = {"sandbox": (30, 50), "real": (500, 900)}
SEMENTE = 7


class SemConexao(Exception):
    pass


class Banco:
    """Arquivo SQLite numa pasta temporária. Conta as conexões abertas e recusa a nona."""

    def __init__(self, estoque):
        self.pasta = tempfile.mkdtemp(prefix="loja-treino-")
        self.arquivo = os.path.join(self.pasta, "loja.db")
        self.trava = threading.Lock()
        self.abertas = 0
        self.maior = 0
        self.recusas = 0
        self.estoque = estoque
        con = sqlite3.connect(self.arquivo)
        con.execute("pragma journal_mode=wal")
        restricao = " check (estoque >= 0)" if estoque == "com-trava" else ""
        con.executescript(f"""
            create table produto (id integer primary key, nome text, preco real, estoque integer{restricao});
            create table carrinho (id integer primary key, produto integer, quantidade integer);
            create table pedido (id integer primary key, carrinho integer, status text);
        """)
        con.executemany("insert into produto values (?,?,?,?)",
                        [(1, "Conjunto de moletom infantil", 129.9, 100000),
                         (2, "Moletom tamanho 6, última peça", 89.9, 1)])
        con.commit()
        con.close()

    def abrir(self):
        with self.trava:
            if self.abertas >= MAX_CONEXOES:
                self.recusas += 1
                raise SemConexao(f"o banco recusou a conexão: já tem {MAX_CONEXOES} abertas")
            self.abertas += 1
            self.maior = max(self.maior, self.abertas)
        con = sqlite3.connect(self.arquivo, timeout=10, isolation_level=None, check_same_thread=False)
        con.execute("pragma busy_timeout=10000")
        return con

    def fechar(self, con):
        con.close()
        with self.trava:
            self.abertas -= 1


class Pooler:
    """Divide poucas conexões entre todas as cópias: quem chega espera na fila até 3 segundos."""

    def __init__(self, banco):
        self.banco = banco
        self.livres = []
        self.cond = threading.Condition()
        self.esperas = 0

    def pegar(self):
        limite = time.monotonic() + ESPERA_POOLER_S
        with self.cond:
            while True:
                if self.livres:
                    return self.livres.pop()
                if self.banco.abertas < MAX_CONEXOES:
                    return self.banco.abrir()
                resta = limite - time.monotonic()
                if resta <= 0:
                    self.esperas += 1
                    raise SemConexao("nenhuma conexão livre no pooler depois de 3 segundos")
                self.cond.wait(resta)

    def devolver(self, con):
        with self.cond:
            self.livres.append(con)
            self.cond.notify()


class Copia:
    def __init__(self, con):
        self.con = con


class Servidor:
    def __init__(self, gateway, estoque, conexoes):
        self.gateway, self.estoque, self.modo = gateway, estoque, conexoes
        self.sorteio = random.Random(SEMENTE)
        self.trava_sorteio = threading.Lock()
        self.reiniciar()

    def reiniciar(self, prontas=1):
        velho = getattr(self, "banco", None)
        self.banco = Banco(self.estoque)
        self.pooler = Pooler(self.banco)
        self.trava = threading.Lock()
        self.livres = []
        self.ids = itertools.count(1)
        self.copias = 0
        self.partidas = 0
        # O app parado tem uma cópia pronta. O teste do último item pede duas: as duas pessoas já estão
        # com o app aberto, e cada uma já tem uma cópia do servidor atendendo.
        for _ in range(max(1, min(int(prontas), 2))):
            self.livres.append(self._nova_copia())
        self.copias = len(self.livres)
        if velho:
            for p in os.listdir(velho.pasta):
                os.remove(os.path.join(velho.pasta, p))
            os.rmdir(velho.pasta)

    def _nova_copia(self):
        return Copia(self.banco.abrir() if self.modo == "direto" else None)

    def pegar_copia(self):
        with self.trava:
            if self.livres:
                return self.livres.pop()
            self.partidas += 1
        time.sleep(PARTIDA_S)               # a cópia nova está subindo
        copia = self._nova_copia()          # no modo direto, pode ser recusada pelo banco
        with self.trava:
            self.copias += 1
        return copia

    def devolver_copia(self, copia):
        with self.trava:
            self.livres.append(copia)

    def rodar(self, copia, sql, args=()):
        """Retorna (linhas, linhas_alteradas) nos dois modos."""
        if copia.con is not None:
            antes = copia.con.total_changes
            linhas = list(copia.con.execute(sql, args))
            return linhas, copia.con.total_changes - antes, copia.con
        con = self.pooler.pegar()
        try:
            antes = con.total_changes
            linhas = list(con.execute(sql, args))
            return linhas, con.total_changes - antes, con
        finally:
            self.pooler.devolver(con)

    def chamar_gateway(self):
        with self.trava_sorteio:
            ms = self.sorteio.uniform(*GATEWAY_MS[self.gateway])
        time.sleep(ms / 1000)
        return "aprovado"

    # Rotas do app
    def produto(self, copia, pid):
        linhas = self.rodar(copia, "select id, nome, preco, estoque from produto where id = ?", (pid,))[0]
        if not linhas:
            return 404, {"erro": "produto não existe"}
        i, n, p, e = linhas[0]
        return 200, {"id": i, "nome": n, "preco": p, "estoque": e}

    def carrinho(self, copia, corpo):
        with self.trava:
            cid = next(self.ids)
        self.rodar(copia, "insert into carrinho (id, produto, quantidade) values (?, ?, ?)",
                   (cid, int(corpo["produto"]), int(corpo.get("quantidade", 1))))
        return 201, {"carrinho": cid}

    def pagamento(self, copia, corpo):
        if copia.con is None:
            # No pooler, o pagamento pega uma conexão e fica com ela até o fim, enquanto espera o gateway.
            con = self.pooler.pegar()
            try:
                return self._pagamento(Copia(con), corpo)
            finally:
                self.pooler.devolver(con)
        return self._pagamento(copia, corpo)

    def _pagamento(self, copia, corpo):
        cid = int(corpo["carrinho"])
        achou = self.rodar(copia, "select produto, quantidade from carrinho where id = ?", (cid,))[0]
        if not achou:
            return 404, {"erro": "carrinho não existe"}
        pid, qtd = achou[0]
        if self.estoque == "sem-trava":
            # Como a IA costuma escrever: olha o estoque, cobra, e só depois tira do estoque.
            estoque = self.rodar(copia, "select estoque from produto where id = ?", (pid,))[0][0][0]
            if estoque < qtd:
                return 409, {"erro": "esgotado"}
            self.chamar_gateway()
            self.rodar(copia, "update produto set estoque = estoque - ? where id = ?", (qtd, pid))
        else:
            # Corrigido no banco: tira do estoque só se ainda tiver, numa operação só, antes de cobrar.
            try:
                _, mudou, _ = self.rodar(copia, "update produto set estoque = estoque - ? "
                                                "where id = ? and estoque >= ?", (qtd, pid, qtd))
            except sqlite3.IntegrityError:
                mudou = 0
            if mudou == 0:
                return 409, {"erro": "esgotado"}
            self.chamar_gateway()
        pedido = cid  # um pedido por carrinho, com o mesmo número
        self.rodar(copia, "insert into pedido (id, carrinho, status) values (?, ?, 'aguardando confirmação')",
                   (pedido, cid))
        return 201, {"pedido": pedido, "status": "aguardando confirmação"}

    def webhook(self, copia, corpo, segredo):
        if segredo != SEGREDO:
            return 401, {"erro": "segredo errado ou faltando"}
        self.rodar(copia, "update pedido set status = 'pago' where id = ?", (int(corpo["pedido"]),))
        return 200, {"pedido": int(corpo["pedido"]), "status": "pago"}

    def estado(self):
        con = sqlite3.connect(self.banco.arquivo)
        try:
            estoque = con.execute("select estoque from produto where id = 2").fetchone()[0]
            pagos = con.execute("select count(*) from pedido where status = 'pago'").fetchone()[0]
            pedidos = con.execute("select count(*) from pedido").fetchone()[0]
        finally:
            con.close()
        return {"conexoes_abertas": self.banco.abertas, "maior_numero_de_conexoes": self.banco.maior,
                "limite_de_conexoes": MAX_CONEXOES, "recusas_do_banco": self.banco.recusas,
                "desistencias_no_pooler": self.pooler.esperas, "copias_do_servidor": self.copias,
                "copias_subindo_ou_subidas": self.partidas, "estoque_da_ultima_peca": estoque,
                "pedidos": pedidos, "pedidos_pagos": pagos,
                "gateway": self.gateway, "estoque": self.estoque, "conexoes": self.modo}


SERVIDOR = None


class Rotas(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"

    def log_message(self, *a):
        pass

    def responder(self, status, corpo):
        dados = json.dumps(corpo, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def atender(self, rota):
        try:
            copia = SERVIDOR.pegar_copia()
        except SemConexao as e:
            return self.responder(503, {"erro": str(e)})
        try:
            return self.responder(*rota(copia))
        except SemConexao as e:
            return self.responder(503, {"erro": str(e)})
        finally:
            SERVIDOR.devolver_copia(copia)

    def do_GET(self):
        if self.path == "/estado":
            return self.responder(200, SERVIDOR.estado())
        if self.path.startswith("/produto/"):
            return self.atender(lambda c: SERVIDOR.produto(c, int(self.path.rsplit("/", 1)[1])))
        self.responder(404, {"erro": "rota não existe"})

    def do_POST(self):
        tam = int(self.headers.get("Content-Length") or 0)
        corpo = json.loads(self.rfile.read(tam) or b"{}")
        if self.path == "/reiniciar":
            SERVIDOR.reiniciar(corpo.get("copias_prontas", 1))
            return self.responder(200, SERVIDOR.estado())
        rotas = {"/carrinho": lambda c: SERVIDOR.carrinho(c, corpo),
                 "/pagamento": lambda c: SERVIDOR.pagamento(c, corpo),
                 "/webhook": lambda c: SERVIDOR.webhook(c, corpo, self.headers.get("X-Segredo"))}
        if self.path in rotas:
            return self.atender(rotas[self.path])
        self.responder(404, {"erro": "rota não existe"})


class ServidorHTTP(ThreadingHTTPServer):
    daemon_threads = True
    request_queue_size = 512


def main():
    global SERVIDOR
    p = argparse.ArgumentParser(description="App de treino da loja")
    p.add_argument("--gateway", choices=["real", "sandbox"], default="real")
    p.add_argument("--estoque", choices=["sem-trava", "com-trava"], default="sem-trava")
    p.add_argument("--conexoes", choices=["direto", "pooler"], default="direto")
    a = p.parse_args()
    SERVIDOR = Servidor(a.gateway, a.estoque, a.conexoes)
    http = ServidorHTTP(("127.0.0.1", PORTA), Rotas)
    print(f"App de treino na porta {PORTA}: gateway {a.gateway}, estoque {a.estoque}, conexões {a.conexoes}. "
          "Ctrl+C para parar.", flush=True)
    try:
        http.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        http.server_close()


if __name__ == "__main__":
    main()
