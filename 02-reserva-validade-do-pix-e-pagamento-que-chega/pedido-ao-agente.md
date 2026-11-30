# Pedido ao agente: a regra da reserva com o Pix

Mande depois que a ficha de decisão estiver aprovada, no modo Plan. Troque o que está entre colchetes pelos números da sua ficha. Se a sua ficha decidiu outra coisa para o Pix que chega tarde, troque essas duas linhas pela sua regra.

```text
Leia as instruções do projeto. Construa só esta mudança.

Hoje o botão "Pagar com Pix" reserva a peça por [minutos de hoje] minutos e pede um QR que vale [validade de hoje].
Numa campanha, [o que deu errado, com as horas].
A regra está decidida na ficha abaixo. Não mude a regra: se algo não couber, me pergunte.

Reserva:
- a reserva vale [minutos da ficha] minutos e grava a hora em que vence;
- reservar tira a peça do estoque só onde ainda tem, como na função comprar;
- um pedido tem no máximo uma reserva ativa: índice único no banco, não só na tela;
- se o pedido já tem reserva ativa, o botão mostra o QR dela, sem pedir outro.

Cobrança Pix:
- a validade do QR é a mesma hora em que a reserva vence, mandada como data e hora;
- o gateway exige pelo menos [mínimo do gateway] entre a criação da cobrança e o vencimento: se não sobrar, me pergunte;
- a chave de idempotência da cobrança é o id da reserva.

Reserva vencida:
- antes de devolver a peça ao estoque, cancele a cobrança no gateway;
- se o gateway disser que a cobrança já está paga, a venda segue e a peça não volta.

Pix confirmado com a reserva vencida:
- se ainda tem peça, tira do estoque só onde ainda tem e confirma a venda;
- se acabou, pede a devolução do Pix inteiro e manda a mensagem "[mensagem da ficha]".

Não mexa no tratamento do aviso repetido do gateway: ele é outra mudança.
Antes de construir, me mostre o plano, o SQL e onde cada regra acima ficou.
```

## Como ler o plano

Uma regra da ficha por vez. Para cada uma, ache no plano onde ela ficou:

1. A validade do QR vai como data e hora, igual à da reserva, e sobra o mínimo do gateway desde a criação da cobrança?
2. A reserva vencida cancela a cobrança antes de devolver a peça?
3. A cobrança já paga segura a peça com quem pagou?
4. O Pix que chega tarde segue a regra da ficha, e não uma que o agente escolheu?
5. A reserva ativa por pedido está no banco, com índice único, e não só no botão?
6. A cobrança leva a chave de idempotência?

Se uma regra está só na tela, ou não aparece, responda no chat antes de aprovar.
