-- Volta o produto 7 para 1 peça e apaga as compras de teste dele.
-- Para outro produto ou outro estoque, troque o 7 e o 1.
delete from public.vendas where produto_id = 7;
update public.produtos set estoque = 1 where id = 7;
