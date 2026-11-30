# Modelo do pedido: banco, login e a regra de quem vê o quê

Troque o que está entre colchetes pelo que é do seu app. Mande no modo Plan, depois de ligar o Supabase ao projeto.

```text
Leia as instruções do projeto. Construa só esta história:

[a história, com o "Pronto quando". Ele precisa dizer que outra conta não vê o pedido.]

Use o Supabase ligado ao projeto, com login por e-mail e senha.
[o dado que hoje está no código] vai para [as tabelas], com a coluna [nome da coluna do dono] ligada ao usuário do login.
Ligue o RLS em todas as tabelas na mesma migração que cria as tabelas.
Regra: [quem vê o quê, em português. Diga também quem não vê nada.]
Não crie [o que fica fora nessa história].
Antes de construir, me mostre o plano e o SQL.
```

Antes de aprovar, leia o SQL com as quatro perguntas:

1. Cada tabela tem a linha `enable row level security`?
2. A regra de ver os pedidos compara `auth.uid()` com a coluna do dono?
3. Cada tabela com dado da cliente tem regra própria, ligada ao dono?
4. Tem algum `using ( true )` para `authenticated`, ou um `auth.uid() is null` no meio da regra?

Se uma resposta for ruim, responda no chat antes de aprovar.
