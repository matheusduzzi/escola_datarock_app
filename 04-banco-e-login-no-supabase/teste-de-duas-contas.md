# Roteiro dos três testes

Faça os três, na ordem, depois de criar as duas contas e gravar os pedidos de teste. Anote em cada um o que você fez e o que voltou.

## 1. Na tela

1. Entre no app com a primeira conta. Anote os pedidos que aparecem.
2. Saia e entre com a segunda conta. Anote os pedidos que aparecem.
3. O pedido da primeira conta não pode aparecer para a segunda.

## 2. No painel do Supabase

1. Abra o editor de tabelas e a tabela de pedidos.
2. No seletor de papel, escolha `authenticated` e a segunda conta. Conte as linhas.
3. Escolha `anon`. Conte as linhas. Sem login, nenhuma linha.
4. O papel padrão, `postgres`, vê tudo. Não use esse papel para testar a regra.

## 3. Na aba Rede do Chrome

1. Abra o app no Chrome, logado com a segunda conta.
2. Aperte F12 e abra a aba **Network**. No Chrome em português, ela pode aparecer como Rede.
3. Clique no filtro **Fetch/XHR** e recarregue a página.
4. Procure a linha que começa com `pedidos`. Clique com o botão direito e escolha **Edit and resend as fetch**.
5. No Console, apague do endereço o pedaço `cliente_id=eq.` e o id que vem depois. Se não houver esse pedaço, deixe o endereço como está. Aperte Enter.
6. Clique no pedido novo da aba **Network** e abra **Response**. Conte os pedidos que voltaram.
7. Repita o passo 4. Agora acrescente `&id=eq.` e o número de um pedido da primeira conta no fim do endereço. Aperte Enter e olhe a resposta: ela precisa vir vazia, só com `[]`.

Se a aba Rede for difícil no seu computador, o painel com a segunda conta vale pelo teste sem filtro. O teste com `anon` no painel vale sempre.

Na aba **Network** aparecem também a chave pública e o token de login. Não copie esses valores para a folha nem para comentário.

## O que precisa aparecer

| Teste | Quem | O que precisa voltar |
|---|---|---|
| Tela | segunda conta | só os pedidos dela |
| Painel | `authenticated`, segunda conta | só as linhas dela |
| Painel | `anon` | nenhuma linha |
| Rede, sem filtro | segunda conta | só os pedidos dela |
| Rede, pedindo o pedido da primeira | segunda conta | uma lista vazia |

Se algum teste mostrou pedido da outra conta, a regra está errada. Corrija pelo chat e rode os três de novo.
