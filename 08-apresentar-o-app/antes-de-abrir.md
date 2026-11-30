# Antes de abrir: os três testes e o Run checks

Os três testes fazem a mesma pergunta: a regra está no banco, ou só na tela? Rode com o app publicado e as duas contas de teste. Anote o que voltou em cada um.

## 1. O que é pago abre sem pagar?

Num app de assinatura, é o plano grátis abrindo a área do plano pago. Numa loja, é o pedido virar "pago" sem o aviso do gateway, ou o frete grátis para quem não ganhou.

1. No Supabase, abra o **SQL Editor**.
2. No seletor de papel, escolha `authenticated` e a conta da cliente de teste.
3. Rode uma linha que tenta mudar o que só o servidor pode mudar, num pedido dela. No pedido 1060 da Fernanda, foi esta:

```sql
update public.pedidos set status = 'pago' where id = 1060;
```

4. Leia a resposta. Se uma linha mudou, a regra está errada: a cliente muda o que só o servidor podia mudar.
5. Volte o valor com o papel padrão do painel.

## 2. Uma conta comum abre o `/admin`?

1. Entre no app publicado com uma conta que não é da equipe.
2. Digite o endereço do app com `/admin` no fim. Anote o que a tela fez.
3. Abra a aba **Network** do Chrome, como na aula «Banco e login no Supabase», e procure o pedido da lista que o `/admin` mostra.
4. Mande de novo sem filtro e abra **Response**. Conte as linhas que voltaram.

A tela esconder o botão não basta. O que vale é a lista que voltou: só as linhas da própria conta, ou nenhuma.

## 3. A aba Rede mostra o dado de outra cliente?

É o teste "tire o filtro" da aula «Banco e login no Supabase». Rode em toda tabela que a IA criou depois dela.

1. Logado como a segunda conta, abra a aba **Network** e recarregue a página.
2. Para cada tabela nova, apague o filtro do endereço e mande de novo.
3. Conte as linhas que voltaram. Só as da própria conta pode.
4. Saia da conta e rode o mesmo no painel com o papel `anon`: nenhuma linha.

## O Run checks, antes e depois

1. No Lovable, abra **More**, **Security** e clique em **Run checks**.
2. Anote os achados de **Findings**, com a categoria. Olhe principalmente **Access permissions** e **Payments and paid features**.
3. Corrija pelo **Fix** ou pelo chat, no modo Plan. Leia o plano antes de aprovar.
4. Rode os três testes de novo.
5. Clique em **Run checks** de novo, na versão corrigida, e anote.

Lista de achados vazia não quer dizer app seguro. O verificador lê o código, e os três testes mostram o que o banco responde.
