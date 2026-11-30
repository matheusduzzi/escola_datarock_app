# O app de orçamentos de uniformes

Eu cuido das vendas para empresas na Loja Exemplo. Restaurantes, padarias e fábricas compram uniforme com a gente. Hoje o pedido de orçamento chega por WhatsApp e por e-mail, e eu passo tudo para uma planilha à mão.

A Carla, gerente comercial, me mandou este pedido:

> "Quero um app em que a empresa entra com a conta dela e manda o pedido de orçamento, com modelo, tamanho e quantidade. Cada empresa só pode ver os pedidos dela. Quando chegar pedido, quero um e-mail. Pedido de 100 peças ou mais eu quero saber na hora, no celular. Em dezembro a gente faz uma campanha e pode ter muita gente entrando junto. Um dia quero aceitar cartão, mas não agora."

O Léo, que trabalha comigo, já começou. Ele fez a primeira versão num app builder, ligou um banco com login e uma automação no n8n. As partes abaixo são o que ele me mostrou. A Loja Exemplo e as empresas são inventadas para o curso, e os e-mails terminam em `.invalid`, um final que não existe na internet.

## Parte 1: cinco coisas que a Carla quer

| Item | O que é |
|---|---|
| A | A tela em que o comprador escolhe modelo, tamanho e quantidade e manda o pedido |
| B | Cada pedido novo vira um e-mail para a Carla e uma linha na planilha do comercial |
| C | O cálculo do desconto por quantidade, com 14 faixas e exceções por cliente. Ele quebrou duas vezes quando a IA do app builder mexeu em outra tela, e a Carla quer um teste automático que avise quando a conta mudar |
| D | Um resumo, uma vez por mês, de quantos orçamentos viraram venda |
| E | Trocar o texto da tela de agradecimento e a cor do botão de enviar |

## Parte 2: as histórias do Léo

O Léo escreveu quatro histórias antes de gerar a primeira tela.

| História | Texto |
|---|---|
| H1 | Como comprador de uma empresa, quero mandar um pedido com modelo, tamanho e quantidade. Pronto quando: o pedido aparece na lista da Carla com os três campos e a data, e um pedido sem quantidade não sai da tela. |
| H2 | Como Carla, quero um app bonito e rápido. |
| H3 | Como comprador, quero ver só os pedidos da minha empresa. Pronto quando: entrando com a conta da Têxtil Norte, nenhum pedido da Padaria Sol aparece, nem na tela nem na resposta que o navegador recebe. |
| H4 | Como Carla, quero saber quando chega pedido grande. Pronto quando: funciona. |

## Parte 3: os pedidos no banco

O arquivo `pedidos.csv` tem os pedidos que estão no banco do app. A coluna `conta` diz qual login fez o pedido. O OR-109 chegou pelo WhatsApp e o Léo digitou direto no painel do banco, sem conta.

O app tem uma tela chamada "Meus pedidos". Ela pede ao banco os pedidos e mostra só os da conta que está logada.

O banco tem uma regra de leitura para a tabela de pedidos. O Léo testou duas:

- **Regra 1**, a que está ligada hoje: quem está logado pode ler todas as linhas.
- **Regra 2**: quem está logado lê só as linhas em que a coluna `conta` é o seu e-mail.

Nas duas regras, quem não está logado não lê nada.

## Parte 4: as chamadas para o n8n

Quando um pedido é salvo, o app chama um webhook do n8n. Webhook é um endereço que recebe a chamada e começa o fluxo. O app manda junto um segredo, um texto combinado que só o app e o fluxo conhecem.

O Léo escreveu estas regras no fluxo:

- só aceita chamada pelo método POST e com o segredo certo;
- cada chamada traz um evento; um evento que já foi processado não manda e-mail de novo;
- todo pedido processado manda um e-mail para a Carla;
- pedido de 100 peças ou mais manda também um aviso no celular dela.

Ontem chegaram estas cinco chamadas:

| Chamada | Método | Segredo | Evento | Pedido | Observação do Léo |
|---|---|---|---|---|---|
| C1 | POST | certo | ev-501 | OR-108 | |
| C2 | GET | sem segredo | ev-502 | OR-110 | os dados do pedido vieram no endereço |
| C3 | POST | certo | ev-501 | OR-108 | a internet caiu e o app mandou de novo |
| C4 | POST | errado | ev-503 | OR-104 | |
| C5 | POST | certo | ev-504 | OR-110 | |

## Parte 5: os números do app

- O app tem 2.300 empresas cadastradas.
- Num dia comum, no horário de pico, 35 pessoas usam o app ao mesmo tempo.
- Na campanha de dezembro, a Carla espera até 1.000 pessoas ao mesmo tempo.
- O painel da Carla tem a lista "Todos os pedidos". Ela mostra 1.000 pedidos. O banco tem 1.340.

O Léo listou cinco coisas que o app faz:

| Ação | O que acontece |
|---|---|
| 1 | Abrir a página inicial com as fotos dos modelos |
| 2 | Trocar entre as abas "Modelos" e "Ajuda", que já vieram com a página |
| 3 | Gravar um pedido novo |
| 4 | Montar a lista "Meus pedidos" |
| 5 | Contar os pedidos do mês no painel da Carla |

## Parte 6: o teste de carga

O Léo rodou um teste de carga. Uma ferramenta simulou pessoas usando o app ao mesmo tempo, em etapas, e anotou o resultado no arquivo `carga.csv`:

- `pessoas_ao_mesmo_tempo`: quantas pessoas a ferramenta simulou na etapa;
- `pedidos_por_segundo`: quantos pedidos o app atendeu por segundo;
- `tempo_medio_ms`: quanto tempo, em média, o app levou para responder, em milissegundos (1.000 ms é 1 segundo);
- `pedidos_com_erro`: quantos pedidos falharam na etapa.

A Carla combinou com a gente: o app está lento quando o tempo médio passa de 1.000 ms ou quando algum pedido dá erro.

No mesmo dia, o modelo Touca tinha 1 peça no estoque. Duas compras chegaram no mesmo segundo e o estoque ficou em -1.

## Parte 7: a lista do Léo antes de abrir

O Léo quer abrir o app na semana que vem. Esta é a lista dele, toda marcada como feita:

1. A tela de pedido funciona no celular e no computador.
2. Entrei com duas contas e cada uma viu só os pedidos dela na tela "Meus pedidos".
3. O webhook recusa chamada sem segredo.
4. Rodei o teste de carga até 300 pessoas.
5. Rodei o verificador de segurança da ferramenta e corrigi os 3 alertas que ele mostrou.

O app tem também uma página `/admin`, em que a Carla muda o preço dos modelos.
