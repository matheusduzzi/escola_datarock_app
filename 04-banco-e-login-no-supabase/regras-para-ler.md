# Quatro regras para ler

A tabela de pedidos da Bia tem 3 pedidos:

| Pedido | Dono |
|---|---|
| 1043 | Fernanda |
| 1047 | Carla |
| 1051 | Fernanda |

Cada regra abaixo foi a única regra de ver da tabela, com o RLS ligado. Para cada uma, diga quantos pedidos recebe quem pede sem filtro: a Fernanda, a Carla e alguém sem login.

```sql
Regra 1
for select to authenticated
using ( cliente_id is not null );

Regra 2
for select
using ( (select auth.uid()) = cliente_id );

Regra 3
for select to anon
using ( true );

Regra 4
for select
using ( (select auth.uid()) = cliente_id or (select auth.uid()) is null );
```

| Regra | Fernanda | Carla | Sem login | Qual é o problema, se houver |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |

A resposta está na página da aula, no bloco «Ver a resposta» da prática guiada.
