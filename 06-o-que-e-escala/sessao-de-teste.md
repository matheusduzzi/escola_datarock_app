# Roteiro da sessão de teste

Use o app da Marta publicado, no endereço `lovable.app`. O **Analytics** conta as visitas do app publicado.

## Antes

- Feche as abas antigas do app, para não somar visitas de outro teste.
- Anote a hora em que começou.

## Com as duas contas

| Passo | Quem | O que fazer |
|---|---|---|
| 1 | Sandra, janela normal | Abrir a página inicial e entrar com a conta |
| 2 | Paula, janela anônima ou outro navegador | Abrir a página inicial e entrar com a conta |
| 3 | você | Com as duas abertas, abrir o **Analytics** do projeto no Lovable e anotar o **Current visits**, com a hora |
| 4 | Sandra | Abrir "Meus pedidos" e depois o pedido 2101 |
| 5 | Sandra | Tocar em "Pedir de novo" uma vez |
| 6 | Paula | Abrir "Meus pedidos" |
| 7 | Paula | Recarregar a página três vezes |
| 8 | as duas | Trocar entre duas abas da tela que já vieram com a página, se o app tiver |

Anote a hora em que terminou.

## Depois

1. No Lovable, **More**, **Analytics**: escolha o período que cobre a sessão e anote **Visits**, **Page views**, **Visit duration**.
2. No Supabase, **Reports**, com **Last 60 minutes**: no API Gateway, **Total Requests** e **Response Errors**; no Database, **CPU usage** e **Database connections**.
3. Na página de uso da organização, escolha o projeto e anote o **Monthly Active Users** do mês.
4. No **SQL Editor**, rode `select count(*) from auth.users;` e anote o total de contas.
5. Conte as linhas da tabela de pedidos no **Table Editor**.

Se o **Analytics** ainda não mostrar a sessão, espere e abra de novo. Anote a hora da leitura.

O passo 7 faz a Paula contar mais de uma visita. É de propósito: uma visita é uma sessão de navegação, e não uma pessoa.
