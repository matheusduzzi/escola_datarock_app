# Quatro versões da função de compra

A jaqueta jeans M tem 1 peça. Vinte pessoas tocam em Comprar no mesmo instante, e cada toque chama a função uma vez. As quatro versões abaixo mostram só o corpo da função. Todas começam com `security definer` e `set search_path = ''`, e todas retornam `'vendido'` ou `'esgotado'`.

Para cada versão, anote quantas vendas saem e como fica o estoque no fim. A resposta está na aula, na prática guiada.

## Versão 1

```sql
update public.produtos set estoque = estoque - 1 where id = p_produto;
insert into public.vendas (produto_id, cliente_id) values (p_produto, auth.uid());
return 'vendido';
```

## Versão 2

```sql
select estoque into v from public.produtos where id = p_produto;
if v < 1 then return 'esgotado'; end if;
update public.produtos set estoque = estoque - 1 where id = p_produto;
insert into public.vendas (produto_id, cliente_id) values (p_produto, auth.uid());
return 'vendido';
```

## Versão 3

```sql
select estoque into v from public.produtos where id = p_produto;
if v < 1 then return 'esgotado'; end if;
update public.produtos set estoque = v - 1 where id = p_produto;
insert into public.vendas (produto_id, cliente_id) values (p_produto, auth.uid());
return 'vendido';
```

## Versão 4

```sql
update public.produtos set estoque = estoque - 1 where id = p_produto and estoque > 0;
if not found then return 'esgotado'; end if;
insert into public.vendas (produto_id, cliente_id) values (p_produto, auth.uid());
return 'vendido';
```

| Versão | Vendas | Estoque depois | Por quê |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
