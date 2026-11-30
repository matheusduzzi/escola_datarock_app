# Kit da aula «Reserva, validade do Pix e pagamento que chega tarde»

Nessa aula você decide a regra antes do código. Não tem nada para instalar nem rodar.

| Arquivo | Para que serve |
|---|---|
| `ficha-de-decisao.md` | A ficha em branco: o gateway, os três casos, a regra escolhida em cada um e quem decidiu |
| `pedido-ao-agente.md` | O modelo do pedido ao agente, para mandar depois que a ficha estiver aprovada, e as seis perguntas para ler o plano |

## Como usar

1. Abra a página do seu gateway. Anote a validade do QR que ele aceita, a menor e a maior, e o padrão. Anote também de onde ele conta o prazo.
2. Preencha a ficha. Para o Pix que chega tarde, leve as saídas para quem decide na loja e anote a escolha.
3. Só depois preencha o pedido com os números da ficha e mande ao agente, no modo Plan.
4. Leia o plano com as seis perguntas do `pedido-ao-agente.md` antes de aprovar.

O aviso repetido do gateway não se resolve aqui. Ele está na aula «Webhook, limite de requisições e consulta parametrizada», do curso Segurança no trabalho com IA.

## Páginas usadas (lidas em 26/11/2026)

- Pix no Mercado Pago: https://www.mercadopago.com.br/developers/pt/docs/checkout-api-payments/integration-configuration/integrate-pix
- Aceitar Pix na Stripe: https://docs.stripe.com/payments/pix/accept-a-payment?payment-ui=direct-api
- Cancelar um pagamento no Mercado Pago: https://www.mercadopago.com.br/developers/pt/reference/online-payments/checkout-api-payments/create-cancellation/put
- Cancelar uma cobrança na Stripe: https://docs.stripe.com/api/payment_intents/cancel
- Pix na Stripe (reembolso): https://docs.stripe.com/payments/pix
- Idempotência na Stripe: https://docs.stripe.com/api/idempotent_requests
- API Pix do Banco Central, versão 2.10.0: https://github.com/bacen/pix-api

Dúvida? Deixe um comentário na aula com o seu objetivo, o gateway, a regra que você escolheu e o que já tentou. Não cole chave, senha nem token.
