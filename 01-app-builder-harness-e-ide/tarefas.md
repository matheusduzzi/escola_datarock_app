# As cinco tarefas do app da Marta

A Marta, gerente da Loja Exemplo, quer um app em que o cliente entra com a conta dele, faz o pedido e acompanha a entrega. Para cada tarefa, escolha uma ferramenta (Lovable, Claude Code ou n8n) e escreva o motivo em uma frase na sua cópia de `minha-tabela.md`.

## As tarefas

1. **Acompanhar o pedido.** Uma página em que o cliente vê as etapas do pedido dele (recebido, separado, enviado, entregue), com a etapa atual marcada.
2. **Pedidos parados.** Toda segunda de manhã, um e-mail para o estoque com a lista dos pedidos que estão há mais de 3 dias na etapa "separado".
3. **O pedido do Gui.** O Gui cuida do site da loja. Ele quer que o código do app fique no repositório da loja que já existe no GitHub. E quer revisar cada mudança antes de ela ir ao ar.
4. **O erro de digitação.** No formulário de cadastro, o campo está escrito "Endreço". A Marta quer "Endereço".
5. **O prazo que não para de quebrar.** O app calcula o prazo de entrega pela região do cliente. Você já pediu três vezes ao Lovable para corrigir o prazo do Norte. Cada vez ele conserta uma região e erra outra. Você quer ver o que mudou em cada arquivo e rodar os testes antes de aceitar a próxima correção. O projeto já está ligado ao GitHub.

**Pergunta 6.** Na tarefa 5, o que você combina com o Rafa, que continua mexendo nas telas pelo Lovable, enquanto você trabalha no Claude Code? Por quê?

## Para consultar: os três sinais da aula

Fique no app builder enquanto a tarefa acontece dentro do app e você vê se deu certo clicando na tela. Passe para o Claude Code quando aparecer um destes sinais:

1. O trabalho roda fora do app: um arquivo no seu computador, um programa que precisa rodar, um teste que você dispara da sua máquina.
2. O código precisa ir para onde o app builder não chega. Por exemplo, um repositório que já existe, com outra pessoa revisando antes de ir ao ar.
3. A mesma correção volta, e você quer ver o que mudou arquivo por arquivo e rodar os testes antes de aceitar.

O que acontece sozinho, sem ninguém clicar (um aviso quando chega pedido, um e-mail toda semana), é automação: vai para o n8n.
