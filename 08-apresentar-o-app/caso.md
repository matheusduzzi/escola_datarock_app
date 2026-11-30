# O caso: a feira de atacado da Marta

**O convite.** A Marta vai ter um estande na feira de atacado de moda infantil, no sábado, 16/01/2027. Às 10h, o organizador anuncia no palco: "Quem criar a conta no app de uma das lojas até as 10h30 ganha frete grátis no primeiro pedido".

**A pergunta da Marta.** "O organizador diz que mil lojistas passam no pavilhão de manhã. Se mil entrarem juntas no app, ele aguenta? Monta a apresentação do app para eu mostrar ao Gui, que vai cuidar dele."

**O que a Marta espera para o dia.**

| O quê | Quanto |
|---|---|
| Lojistas no pavilhão na hora do anúncio | 1.000 |
| Quando elas abrem o app | todas nos primeiros 5 minutos depois das 10h |
| Quantas criam a conta até as 10h30 | 600 |
| A visita média | 2 minutos, com 3 páginas, como na sua ficha |
| Primeiros pedidos | 200, entre as 10h30 e as 11h |

**A internet do pavilhão.** As lojistas usam o Wi-Fi da feira. Para quem está do lado de fora, todos os celulares do pavilhão saem pelo mesmo endereço IP.

**O e-mail.** A confirmação de e-mail está ligada, como a aula «Banco e login no Supabase» pediu antes de abrir. O app usa o servidor de e-mail que vem com o projeto do Supabase.

**O frete grátis.** A função do servidor calcula o frete e grava no pedido. Quem criou a conta até as 10h30 fica com o frete 0. A tela só mostra "Frete grátis". Esse é o seu teste do que é pago abrir sem pagar: a Paula, que não ganhou o frete grátis, consegue mudar o frete do pedido dela para 0?

**O `/admin`.** Se o seu app já tem a tela da Marta com todos os pedidos, faça o teste do `/admin` nela, como a Sandra. Se ainda não tem, anote "o app não tem `/admin`" e faça o teste sem filtro, como a Paula, na tabela mais nova do app.
