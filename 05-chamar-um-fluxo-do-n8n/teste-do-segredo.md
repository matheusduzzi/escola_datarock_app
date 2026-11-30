# Roteiro dos três testes

Rode na ordem e anote o que apareceu em cada um.

## 1. Na tela

Entre no app com a conta de teste da cliente e faça o pedido da história. A tela precisa mostrar a mensagem do fluxo e o protocolo.

## 2. No n8n

Abra o fluxo e a aba **Executions**, no alto. A execução nova precisa estar com sucesso. Clique nela e veja, no Webhook, o que chegou em `body`. No último nó, veja o aviso montado.

## 3. Sem o segredo

1. No Chrome, abra a aba do editor do n8n, já logado.
2. Aperte F12 e abra a aba **Console**.
3. Cole as duas linhas abaixo, com a sua Production URL entre as aspas, e aperte Enter.

```js
const URL_DO_FLUXO = "cole aqui a Production URL";
(await fetch(URL_DO_FLUXO, { method: "POST", body: "{}" })).status
```

O Console precisa mostrar `403`. Para o teste com um valor chutado, cole esta linha:

```js
(await fetch(URL_DO_FLUXO, { method: "POST", headers: { "x-segredo-app": "chute-qualquer" }, body: "{}" })).status
```

De novo, `403`. Volte na aba **Executions**: nenhuma execução nova pode aparecer.

Se aparecer um erro em vermelho no lugar do número, abra a aba **Network**. A linha do pedido mostra o status, e o 403 vale do mesmo jeito.

Nunca cole o segredo de verdade no Console. O teste com o segredo certo é o da tela.

## Depois dos três testes

- Toque duas vezes no botão da história e conte os avisos na aba Executions.
- Na aba **Code** do Lovable, procure o começo do endereço do n8n e os primeiros caracteres do segredo. Nada pode aparecer. Os nomes dos segredos podem aparecer.
