"""Teste do último item: duas pessoas compram a última peça ao mesmo tempo.

Uso: python3 ultimo_item.py
O estoque da peça começa em 1. Duas compras saem juntas. No fim, o estoque não pode ficar negativo
e só uma compra pode ser paga. Sai com 0 se deu certo e com 1 se vendeu o que não tinha.
"""
import json
import sys
import threading

from carga import BASE_URL, SEGREDO, pedir

PECA = 2


def main():
    # As duas pessoas já estão com o app aberto: o servidor começa com uma cópia pronta para cada uma.
    st, _ = pedir("POST", "/reiniciar", {"copias_prontas": 2}, timeout=10)
    if st != 200:
        print(f"Não achei o app em {BASE_URL}. Ele está rodando? Abra outro terminal e rode: python3 app_treino.py")
        sys.exit(2)
    _, produto = pedir("GET", f"/produto/{PECA}")
    print(f"Peça: {produto['nome']}. Estoque antes: {produto['estoque']}")
    # As duas pessoas põem a peça no carrinho juntas, cada uma no seu celular.
    carrinhos = [None, None]

    def por_no_carrinho(i):
        carrinhos[i] = pedir("POST", "/carrinho", {"produto": PECA, "quantidade": 1})[1]["carrinho"]

    t = [threading.Thread(target=por_no_carrinho, args=(i,)) for i in range(2)]
    for x in t:
        x.start()
    for x in t:
        x.join()
    largada = threading.Barrier(2)
    respostas = [None, None]

    def comprar(i):
        largada.wait()  # as duas tocam em "Pagar" no mesmo instante
        st, r = pedir("POST", "/pagamento", {"carrinho": carrinhos[i]})
        if st == 201:
            pedir("POST", "/webhook", {"pedido": r["pedido"], "status": "pago"}, segredo=SEGREDO)
        respostas[i] = (st, r)

    t = [threading.Thread(target=comprar, args=(i,)) for i in range(2)]
    for x in t:
        x.start()
    for x in t:
        x.join()
    _, estado = pedir("GET", "/estado")
    for i, (st, r) in enumerate(respostas, 1):
        print(f"Pessoa {i}: {st} {json.dumps(r, ensure_ascii=False)}")
    pagas = estado["pedidos_pagos"]
    final = estado["estoque_da_ultima_peca"]
    print(f"Compras pagas: {pagas}. Estoque depois: {final}. App: estoque {estado['estoque']}.")
    certo = final >= 0 and pagas <= 1
    print("Resultado: deu certo, só uma pessoa levou a peça." if certo
          else "Resultado: vendeu o que não tinha. O estoque ficou negativo.")
    sys.exit(0 if certo else 1)


if __name__ == "__main__":
    main()
