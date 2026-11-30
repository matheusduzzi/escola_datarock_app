# Modelo do pedido ao Lovable

Mande no modo Plan. Troque o que está entre colchetes pelo que apareceu no seu terminal e pelo id do seu produto. Não acrescente pagamento, reserva nem Pix: essa regra é da aula seguinte.

```text
Leia as instruções do projeto. Construa só esta mudança.

Hoje o botão Comprar olha o estoque na tela e chama a função baixar_estoque, que tira 1 sem olhar se ainda tem.
Com [quantas] compras juntas do produto [id], que tinha [quantas] peças, saíram [quantas] vendas e o estoque ficou em [quanto].
As tabelas já existem: produtos (id, nome, estoque) e vendas (id, produto_id, cliente_id, criada_em).

Crie a função comprar(p_produto bigint), que retorna 'vendido' ou 'esgotado':
- tira 1 do estoque no mesmo update que testa se ainda tem: where id = p_produto and estoque > 0;
- se o update não mudou nenhuma linha, retorna 'esgotado' e não grava venda;
- grava a venda na mesma função, com cliente_id = auth.uid(), nunca um id que vem da tela;
- recusa quem não está logado;
- security definer, com set search_path = '' e o schema em cada tabela;
- execute só para authenticated, revogado de public e de anon.
Acrescente na tabela produtos a regra check (estoque >= 0).
O botão Comprar passa a chamar só a função comprar e mostra "Esgotado" quando ela retornar 'esgotado'.
A tela não muda o estoque nem grava venda por conta própria.
Depois, apague a função baixar_estoque.
Não mexa em pagamento, reserva nem Pix.
Antes de construir, me mostre o plano e o SQL.
```

## As cinco perguntas antes de aprovar

1. O teste "ainda tem" e o desconto estão no mesmo `update`?
2. Se o `update` não mudou linha, a função retorna `esgotado` antes de gravar a venda?
3. A tabela `produtos` ganhou a `check (estoque >= 0)`?
4. A venda usa `auth.uid()`, a função recusa quem não tem login, e o `execute` ficou só com `authenticated`?
5. Sobrou na tela algum `update` de `produtos` ou `insert` em `vendas`, fora da função?

Se uma resposta for ruim, responda no chat antes de aprovar. Diga o que está errado e a linha que você esperava.
