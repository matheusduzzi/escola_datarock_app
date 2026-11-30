# Minha corrida: o kit de bodies da Marta

Salve uma cópia e preencha. Cole o que apareceu no terminal, sem a chave, a senha ou o token.

## 1. O projeto e a conta

- Nome do projeto de teste no Supabase:
- E-mail da conta de teste (o seu, com o `+`):

## 2. O botão de hoje

- Rodei o `antes.sql` e acrescentei o produto 12 com estoque 3? (sim ou não)
- Saída de `python3 corrida.py antes --supabase --produto 12`:

```text

```

## 3. O pedido ao agente

- O pedido que mandei, com os números da parte 2:

```text

```

## 4. O SQL que o Lovable mostrou

- As linhas da função `comprar` e da regra check, copiadas:

```sql

```

- As cinco perguntas, com sim ou não e a linha que responde:

| Pergunta | Sim ou não | A linha |
|---|---|---|
| 1. Teste e desconto no mesmo `update` | | |
| 2. `esgotado` antes de gravar a venda | | |
| 3. `check (estoque >= 0)` | | |
| 4. `auth.uid()`, recusa sem login, `execute` só para `authenticated` | | |
| 5. Nada na tela muda o estoque ou grava venda | | |

- O que eu pedi para corrigir antes de aprovar, se pedi:

## 5. A corrida de depois

- Rodei o reinício do produto 12 antes do pedido? (sim ou não)
- Saída de `python3 corrida.py depois --supabase --produto 12`:

```text

```

- Saída de `python3 corrida.py depois --supabase --produto 12 --sem-tela`, sem reiniciar:

```text

```

## 6. O recado para a Marta

Em até três frases: quantas vendas saíram antes e depois, e o que muda para ela na campanha.
