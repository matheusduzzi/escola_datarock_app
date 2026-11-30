"""Vinte pessoas compram a última peça no mesmo instante.

Uso:
  python3 corrida.py antes                 banco de treino, o botão Comprar de hoje
  python3 corrida.py depois                banco de treino, com a regra no banco
  python3 corrida.py antes --supabase      o seu projeto de teste no Supabase, função baixar_estoque
  python3 corrida.py depois --supabase     o seu projeto de teste no Supabase, função comprar

Opções:
  --pedidos N   quantas pessoas compram juntas (padrão 20)
  --estoque N   só no banco de treino: quantas peças o produto tem no começo (padrão 1)
  --produto N   só no Supabase: o id do produto (padrão 7)
  --sem-tela    as compras vão direto à função, sem a tela olhar o estoque antes

Cada pessoa abre a página e vê o estoque. Quem viu peça toca em Comprar, e as compras saem juntas.
No fim, o programa conta as vendas, as recusas e os erros, e lê o estoque no banco.
Sai com 0 quando a loja vendeu só o que tinha, sem erro. Sai com 1 quando vendeu a mais ou deu erro.

No Supabase, o programa lê quatro variáveis de ambiente: SUPABASE_URL, SUPABASE_CHAVE_PUBLICA,
EMAIL_TESTE e SENHA_TESTE. Ele entra com a conta de teste e nunca mostra a chave nem a senha.
"""
import argparse
import json
import os
import sqlite3
import sys
import tempfile
import threading
import urllib.error
import urllib.request
from pathlib import Path

NOME_TREINO = "Jaqueta jeans M"


# ---------- banco de treino (SQLite, vem com o Python) ----------

class Treino:
    """Um banco no seu computador, com as mesmas duas tabelas do antes.sql."""

    def __init__(self, versao, estoque):
        self.versao = versao
        self.pasta = tempfile.TemporaryDirectory()
        self.arquivo = str(Path(self.pasta.name) / "loja.db")
        regra = " check (estoque >= 0)" if versao == "depois" else ""
        with sqlite3.connect(self.arquivo) as c:
            c.execute(f"create table produtos (id integer primary key, nome text not null, estoque integer not null{regra})")
            c.execute("create table vendas (id integer primary key autoincrement, produto_id integer not null, pessoa integer not null)")
            c.execute("insert into produtos values (7, ?, ?)", (NOME_TREINO, estoque))
        self.produto = 7

    def conexao(self):
        return sqlite3.connect(self.arquivo, timeout=30, isolation_level=None, check_same_thread=False)

    def ler_produto(self, pessoa):
        with self.conexao() as c:
            nome, estoque = c.execute("select nome, estoque from produtos where id = ?", (self.produto,)).fetchone()
        return nome, estoque

    def comprar(self, pessoa):
        c = self.conexao()
        try:
            c.execute("begin immediate")
            if self.versao == "antes":
                # baixar_estoque: tira 1 e grava a venda, sem olhar se ainda tem
                c.execute("update produtos set estoque = estoque - 1 where id = ?", (self.produto,))
            else:
                # comprar: tira 1 só onde ainda tem, no mesmo comando
                mudou = c.execute("update produtos set estoque = estoque - 1 where id = ? and estoque > 0",
                                  (self.produto,)).rowcount
                if mudou == 0:
                    c.execute("commit")
                    return "esgotado"
            c.execute("insert into vendas (produto_id, pessoa) values (?, ?)", (self.produto, pessoa))
            c.execute("commit")
            return "vendido"
        except sqlite3.Error as e:
            c.execute("rollback")
            raise RuntimeError(str(e))
        finally:
            c.close()

    def contar(self):
        with self.conexao() as c:
            estoque = c.execute("select estoque from produtos where id = ?", (self.produto,)).fetchone()[0]
            vendas = c.execute("select count(*) from vendas where produto_id = ?", (self.produto,)).fetchone()[0]
        return estoque, vendas

    def fechar(self):
        self.pasta.cleanup()


# ---------- o seu projeto no Supabase ----------

class Supabase:
    def __init__(self, versao, produto):
        faltando = [v for v in ("SUPABASE_URL", "SUPABASE_CHAVE_PUBLICA", "EMAIL_TESTE", "SENHA_TESTE")
                    if not os.environ.get(v)]
        if faltando:
            print("Faltam estas variáveis de ambiente: " + ", ".join(faltando) + ". Veja o README do kit.")
            sys.exit(2)
        self.url = os.environ["SUPABASE_URL"].rstrip("/")
        self.chave = os.environ["SUPABASE_CHAVE_PUBLICA"]
        self.funcao = "baixar_estoque" if versao == "antes" else "comprar"
        self.produto = produto
        try:
            status, corpo = self._pedir("POST", "/auth/v1/token?grant_type=password",
                                        {"email": os.environ["EMAIL_TESTE"], "password": os.environ["SENHA_TESTE"]},
                                        com_token=False)
        except RuntimeError as e:
            print(f"Não consegui entrar: {e}.")
            sys.exit(2)
        if status != 200 or "access_token" not in corpo:
            print(f"Não consegui entrar com a conta de teste (status {status}). Veja o e-mail e a senha.")
            sys.exit(2)
        self.token = corpo["access_token"]

    def _pedir(self, metodo, caminho, corpo=None, com_token=True):
        cab = {"apikey": self.chave, "Content-Type": "application/json"}
        if com_token:
            cab["Authorization"] = "Bearer " + self.token
        dados = json.dumps(corpo).encode() if corpo is not None else None
        req = urllib.request.Request(self.url + caminho, data=dados, headers=cab, method=metodo)
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                texto = r.read().decode()
                return r.status, (json.loads(texto) if texto else None)
        except urllib.error.HTTPError as e:
            texto = e.read().decode()
            try:
                return e.code, json.loads(texto)
            except ValueError:
                return e.code, {"message": texto[:200]}
        except (urllib.error.URLError, OSError) as e:
            raise RuntimeError(f"não alcancei o projeto em SUPABASE_URL: {getattr(e, 'reason', e)}")

    def ler_produto(self, pessoa):
        status, linhas = self._pedir("GET", f"/rest/v1/produtos?id=eq.{self.produto}&select=nome,estoque")
        if status != 200 or not linhas:
            raise RuntimeError(f"não achei o produto {self.produto} (status {status})")
        return linhas[0]["nome"], linhas[0]["estoque"]

    def comprar(self, pessoa):
        status, corpo = self._pedir("POST", f"/rest/v1/rpc/{self.funcao}", {"p_produto": self.produto})
        if status == 200 and corpo in ("vendido", "esgotado"):
            return corpo
        msg = corpo.get("message") if isinstance(corpo, dict) else corpo
        raise RuntimeError(f"status {status}: {msg}")

    def contar(self):
        _, estoque = self.ler_produto(None)
        status, vendas = self._pedir("GET", f"/rest/v1/vendas?produto_id=eq.{self.produto}&select=id")
        if status != 200:
            raise RuntimeError(f"não consegui ler as compras (status {status})")
        return estoque, len(vendas)

    def fechar(self):
        pass


# ---------- a corrida ----------

def correr(banco, pedidos, sem_tela):
    nome, estoque_antes = banco.ler_produto(0)
    _, vendas_antes = banco.contar()
    print(f"Produto: {nome}. Estoque antes: {estoque_antes}. Compras que já existiam: {vendas_antes}.")
    # Cada pessoa abre a página e vê o estoque. Todas abrem antes da primeira compra.
    viram = [banco.ler_produto(i)[1] for i in range(pedidos)]
    tocam = [i for i, v in enumerate(viram) if sem_tela or v >= 1]
    if sem_tela:
        print(f"{pedidos} pessoas chamam a função direto, sem a tela olhar o estoque.")
    else:
        print(f"{len(tocam)} de {pedidos} pessoas viram peça na tela e tocaram em Comprar.")
    largada = threading.Barrier(len(tocam)) if tocam else None
    respostas = {}

    def uma_compra(i):
        largada.wait()  # todas tocam em Comprar no mesmo instante
        try:
            respostas[i] = banco.comprar(i)
        except Exception as e:  # qualquer falha conta como erro, nunca some da conta
            respostas[i] = "erro: " + (str(e).splitlines() or [type(e).__name__])[0]

    linhas = [threading.Thread(target=uma_compra, args=(i,)) for i in tocam]
    for t in linhas:
        t.start()
    for t in linhas:
        t.join()
    vendas = sum(1 for r in respostas.values() if r == "vendido")
    recusas = sum(1 for r in respostas.values() if r == "esgotado")
    erros = sorted({r for r in respostas.values() if r.startswith("erro")})
    n_erros = sum(1 for r in respostas.values() if r.startswith("erro"))
    estoque_depois, vendas_no_banco = banco.contar()
    novas = vendas_no_banco - vendas_antes
    print(f"Vendas: {vendas}. Recusas (esgotado): {recusas}. Erros: {n_erros}.")
    for e in erros[:3]:
        print("  " + e)
    print(f"Compras novas gravadas no banco: {novas}. Estoque depois: {estoque_depois}.")
    tinha = max(estoque_antes, 0)
    sem_resposta = len(tocam) - len(respostas)
    if sem_resposta:
        print(f"Sem resposta: {sem_resposta}.")
    certo = (estoque_depois >= 0 and n_erros == 0 and sem_resposta == 0
             and novas == vendas == min(tinha, len(tocam)) and vendas + recusas == len(tocam))
    if certo:
        print(f"Resultado: certo. A loja vendeu {vendas} de {tinha} e recusou o resto.")
    elif n_erros and estoque_depois >= 0 and novas <= tinha:
        print("Resultado: o banco barrou, mas com erro. A pessoa vê uma falha, e não 'esgotado'.")
    else:
        print(f"Resultado: vendeu o que não tinha. Eram {tinha}, saíram {novas} vendas.")
    return 0 if certo else 1


def main():
    ap = argparse.ArgumentParser(description="Vinte pessoas compram a última peça no mesmo instante.")
    ap.add_argument("versao", choices=["antes", "depois"])
    ap.add_argument("--supabase", action="store_true")
    ap.add_argument("--pedidos", type=int, default=20)
    ap.add_argument("--estoque", type=int, default=1)
    ap.add_argument("--produto", type=int, default=7)
    ap.add_argument("--sem-tela", action="store_true")
    a = ap.parse_args()
    if a.pedidos < 1 or a.pedidos > 50:
        print("Use de 1 a 50 pedidos.")
        sys.exit(2)
    banco = Supabase(a.versao, a.produto) if a.supabase else Treino(a.versao, a.estoque)
    try:
        codigo = correr(banco, a.pedidos, a.sem_tela)
    finally:
        banco.fechar()
    sys.exit(codigo)


if __name__ == "__main__":
    main()
