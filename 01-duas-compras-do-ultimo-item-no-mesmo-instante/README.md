# Kit da aula «Duas compras do último item no mesmo instante»

Arquivos para reproduzir a corrida do último item no seu banco e provar que a regra no banco segura a venda.

| Arquivo | Para que serve |
|---|---|
| `corrida.py` | Vinte pessoas compram a última peça no mesmo instante, no banco de treino ou no seu Supabase |
| `antes.sql` | O botão Comprar de hoje: as tabelas, a peça com estoque 1 e a função `baixar_estoque` |
| `reiniciar.sql` | Volta a peça para o estoque do começo e apaga as compras de teste dela |
| `funcoes-para-ler.md` | As quatro versões da função de compra da prática guiada |
| `pedido-ao-agente.md` | O modelo do pedido ao Lovable |
| `minha-corrida.md` | A folha do exercício, em branco |

## O que você precisa

O Python 3.9 ou mais novo. Você não vai programar: só rodar comandos prontos. Para ver se ele já está aí, abra o terminal e rode:

```text
python3 --version
```

Se aparecer `Python 3.9` ou um número maior, está pronto. Se não, baixe o instalador em python.org. No Windows, se `python3` não funcionar, troque por `py` em todos os comandos. Nada mais precisa ser instalado.

Abra o terminal nessa pasta antes dos comandos.

## No banco de treino

O banco de treino vem com o Python e some quando o comando termina. Não precisa de conta.

```text
python3 corrida.py antes
python3 corrida.py depois
```

O `antes` sai com o código 1, porque a loja vende o que não tinha. O `depois` sai com 0. Para outra quantidade de peças, acrescente `--estoque 3`. Para outra quantidade de pessoas, `--pedidos 10` (de 1 a 50).

## No seu projeto do Supabase

Use um projeto só de teste, com as contas de teste da aula «Banco e login no Supabase».

1. No painel do Supabase, abra o **SQL Editor**, cole o `antes.sql` e rode.
2. Crie as quatro variáveis de ambiente no terminal. Troque os valores entre aspas pelos seus. O endereço do projeto termina em `.supabase.co`. A chave é a pública, a que começa com `sb_publishable_`, em **Settings**, **API Keys**. O e-mail e a senha são os da conta de teste, nunca os seus de verdade.

   No Mac e no Linux:

   ```text
   export SUPABASE_URL="https://seu-projeto.supabase.co"
   export SUPABASE_CHAVE_PUBLICA="sb_publishable_..."
   export EMAIL_TESTE="o e-mail da conta de teste"
   export SENHA_TESTE="a senha da conta de teste"
   ```

   No Windows, no PowerShell:

   ```text
   $env:SUPABASE_URL="https://seu-projeto.supabase.co"
   $env:SUPABASE_CHAVE_PUBLICA="sb_publishable_..."
   $env:EMAIL_TESTE="o e-mail da conta de teste"
   $env:SENHA_TESTE="a senha da conta de teste"
   ```

   As variáveis valem só nesse terminal. Fechou, crie de novo.

3. Rode a corrida de antes:

   ```text
   python3 corrida.py antes --supabase
   ```

4. No **SQL Editor**, rode o `reiniciar.sql`. Faça isso antes do pedido ao agente: com o estoque negativo, a regra check não entra.
5. Mande o pedido de `pedido-ao-agente.md` ao Lovable, no modo Plan, e leia o SQL com as cinco perguntas antes de aprovar.
6. Rode a corrida de depois e, sem reiniciar, a de sem tela:

   ```text
   python3 corrida.py depois --supabase
   python3 corrida.py depois --supabase --sem-tela
   ```

Para outro produto, acrescente `--produto` e o id dele, como `--produto 12`.

O `corrida.py` entra com a conta de teste e manda as 20 compras dessa conta, cada uma numa chamada separada. Ele nunca mostra a chave nem a senha. Nunca use a chave secreta, a que começa com `sb_secret_`: ela passa por cima de toda regra, e o teste deixa de valer.

## O que o programa mostra

| Linha | O que quer dizer |
|---|---|
| `Estoque antes` | O estoque no banco quando a corrida começou |
| `pessoas viram peça na tela` | Quantas abriram a página e viram 1 ou mais, e por isso tocaram em Comprar |
| `Vendas`, `Recusas (esgotado)`, `Erros` | O que a função respondeu para cada pessoa |
| `Compras novas gravadas no banco` | As vendas que ficaram na tabela, contadas depois |
| `Estoque depois` | O estoque no banco no fim |

O programa sai com 0 quando a loja vendeu só o que tinha, sem erro. Sai com 1 quando vendeu a mais ou alguém recebeu erro. Com variável faltando, senha errada ou projeto fora do ar, ele sai com 2 e diz o que faltou.

## Licença e ajuda

Os arquivos do kit foram escritos para a Escola Datarock. A Loja Exemplo e os produtos são inventados para o curso. A licença de redistribuição do kit ainda vai ser definida. O Supabase e o Lovable têm termos de uso e planos próprios.

Para pedir ajuda, deixe um comentário na aula. Conte o seu objetivo, o comando que rodou, o que apareceu no terminal e o que já tentou. Não cole chave, senha, token nem dados pessoais.
