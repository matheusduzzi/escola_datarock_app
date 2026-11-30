# A apresentação do app da loja, versão do Rafa

O Rafa montou essa apresentação para a live de 12/12, antes da minha. Ela está como ele mandou.

## 1. O app

Endereço: o da prévia do editor, que eu uso todo dia.
Contas: `+fernanda` e `+carla`.

## 2. As histórias

| História | Teste | Situação |
|---|---|---|
| H1. A Fernanda vê os pedidos dela | Testei: entrando como a Carla, o pedido da Fernanda não aparece na tela | pronta |
| H2. Só os tamanhos com estoque | | feito |
| H3. A lista de trocas da Bia | | feito |
| H4. Pedir a troca pelo app | A tela mostrou a mensagem e o protocolo `tr-7f3a91c2`. Tocando duas vezes, a Bia recebeu um aviso só. Sem o segredo, o fluxo respondeu 403, e a aba Executions não ganhou linha nova | pronta |
| H5. Pagar no app | Pagamento funcionando | pronta |

## 3. Segurança

- `/admin`: escondi o botão "Painel" para quem não é da equipe. Entrei como a Fernanda e o botão não aparece.
- Rodei o **Run checks**: 2 achados em **Access permissions**. Mandei **Fix all**. Segurança resolvida.

## 4. Teste de carga

Passou de 60 pedidos por segundo sem nenhum erro.

## 5. Para mil pessoas

- Pagar o plano Pro do Supabase para aguentar mil pessoas.
