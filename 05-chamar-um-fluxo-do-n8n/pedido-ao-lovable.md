# Modelo do pedido ao Lovable

Este é o pedido da troca da Bia. Troque a história, o nome da função, os nomes dos segredos, os campos e a frase de erro pelos do app da Marta. Mande no modo Plan.

```text
Leia as instruções do projeto. Construa só esta história:

Como Fernanda, quero pedir a troca do tamanho pelo app, para não esperar a resposta no WhatsApp.
Pronto quando: no pedido 1043, escolho o conjunto de moletom, troco o tamanho 4 pelo 6 e confirmo.
A tela mostra a mensagem do fluxo da loja e o número do protocolo.
Tocando duas vezes em Confirmar, a Bia recebe um aviso só.

Crie uma Edge Function chamada pedir-troca. A tela chama essa função, nunca o endereço do n8n.
A função manda um POST para o endereço guardado no segredo N8N_URL_TROCA,
com o cabeçalho x-segredo-app e o valor do segredo N8N_SEGREDO_TROCA.
Me peça os dois segredos pelo formulário seguro.
O corpo leva troca_id, pedido, peca, tamanho_atual e tamanho_novo.
Gere o troca_id uma vez, quando a tela de confirmação abre, e mande o mesmo troca_id se a cliente tocar de novo.
Se o fluxo não responder com sucesso, mostre: "Não deu para enviar a troca agora. Tente de novo em alguns minutos."
Não escreva o endereço do n8n nem o segredo no código.
Antes de construir, me mostre o plano e o código da função.
```

## As quatro perguntas antes de aprovar

1. O endereço do n8n e o segredo vêm de `Deno.env.get`, e não escritos no código?
2. O método é `POST`, e o segredo vai num cabeçalho, e não no endereço?
3. A tela chama a função, com `functions.invoke` ou o endereço `/functions/v1/`, e não o endereço do n8n?
4. Se o n8n recusa, a tela mostra a frase combinada, e não o erro cru?

Se o seu app foi criado no Lovable depois de 13/05/2026, ele pode propor uma server function no lugar da Edge Function. As quatro perguntas valem igual: o segredo fica no servidor, e a tela chama o servidor.
