-- O botão Comprar de hoje, para reproduzir a corrida num projeto de teste.
-- A tela lê o estoque e, se aparece 1 ou mais, chama baixar_estoque.
-- A função tira 1 do estoque e grava a venda, sem olhar se ainda tem.

create table public.produtos (
  id bigint primary key,
  nome text not null,
  estoque integer not null
);

create table public.vendas (
  id bigint generated always as identity primary key,
  produto_id bigint not null references public.produtos (id),
  cliente_id uuid not null references auth.users (id),
  criada_em timestamptz not null default now()
);

alter table public.produtos enable row level security;
alter table public.vendas enable row level security;

create policy "Todos veem os produtos" on public.produtos
for select to anon, authenticated
using ( true );

create policy "Cliente vê as próprias compras" on public.vendas
for select to authenticated
using ( (select auth.uid()) = cliente_id );

insert into public.produtos (id, nome, estoque) values (7, 'Jaqueta jeans M', 1);

create function public.baixar_estoque(p_produto bigint)
returns text
language plpgsql
security definer
set search_path = ''
as $$
begin
  update public.produtos set estoque = estoque - 1 where id = p_produto;
  insert into public.vendas (produto_id, cliente_id) values (p_produto, auth.uid());
  return 'vendido';
end;
$$;

revoke execute on function public.baixar_estoque(bigint) from public, anon;
grant execute on function public.baixar_estoque(bigint) to authenticated;
