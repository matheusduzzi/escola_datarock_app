# Cinco chamadas ao fluxo da Bia

O fluxo da Bia tem quatro nós, nessa ordem:

1. Webhook, com POST, o caminho `troca-loja` e Header Auth com o cabeçalho `x-segredo-app`.
2. Respond to Webhook, que responde a quem chamou.
3. Remove Duplicates, pelo código da troca.
4. Edit Fields, que monta o aviso para a Bia.

Antes da chamada A, nenhuma troca tinha passado. As chamadas vêm uma depois da outra.

| Chamada | Quem chama | O que vai junto |
|---|---|---|
| A | a tela, pela função | a troca `tr-7f3a91c2`, primeiro toque |
| B | a tela, pela função | a mesma troca `tr-7f3a91c2`, segundo toque |
| C | alguém, direto no endereço do fluxo | a mesma troca, sem o cabeçalho |
| D | alguém, direto no endereço do fluxo | a mesma troca, com `x-segredo-app` e um valor chutado |
| E | a tela, pela função | a troca `tr-c2d8e410`, mas o segredo foi trocado no n8n e a função ficou com o antigo |

Para cada chamada, anote:

| Chamada | Código que volta | O que quem chamou recebe | A Bia ganha um aviso? |
|---|---|---|---|
| A | | | |
| B | | | |
| C | | | |
| D | | | |
| E | | | |

A resposta está na aula, no bloco «Ver a resposta» da prática guiada.
