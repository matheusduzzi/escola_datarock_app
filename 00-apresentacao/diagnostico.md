# Por onde começar

Leia o [caso](caso.md) e escreva suas respostas numa cópia de [minhas-respostas.md](minhas-respostas.md). Pode responder em tópicos. Não tem nota: as respostas mostram o que você precisa praticar primeiro.

Faça as tarefas sem perguntar a uma IA e sem abrir nenhuma ferramenta. O objetivo é ver como você pensa um app antes de aprender o jeito do curso. As tarefas 4 e 7 usam a planilha. As outras se resolvem lendo o caso.

## Tarefa 1: a ferramenta certa

Para cada item da parte 1 (A a E), diga onde você faria. As opções são app builder, Claude Code, n8n ou planilha, sem app. Escreva o motivo em uma frase.

## Tarefa 2: o pedido e as histórias

- Quais histórias do Léo não dizem como saber que ficaram prontas? Por quê?
- Reescreva uma delas com um "Pronto quando" que outra pessoa consiga testar.
- O que a Carla pediu que fica fora da primeira versão do app?

## Tarefa 3: o que você tem para começar

Essa tarefa é sobre você, não sobre o caso. Responda:

- Qual computador e qual navegador você vai usar no curso?
- Você tem um e-mail só para testes, que não seja o seu principal?
- Você pode criar conta em serviços na internet com esse e-mail? Se o computador é da empresa, ela deixa?
- Você já montou algum fluxo no n8n?

E uma do caso: a automação do app vai precisar de uma chave secreta de um serviço de e-mail. Onde o Léo deve colocar essa chave?

- (a) no código da tela;
- (b) na conversa com a IA do app builder, para ela usar quando precisar;
- (c) no lugar de segredos do servidor da ferramenta, que a tela não enxerga;
- (d) numa planilha compartilhada com o time.

## Tarefa 4: quem vê o quê

Abra o `pedidos.csv` na sua planilha. Se ele abrir tudo numa coluna só, siga a [preparação](preparacao.md).

- Com a regra 1, quantos pedidos a conta da Padaria Sol consegue ler no banco? Quantos ela vê na tela "Meus pedidos"?
- Com a regra 2, quantos pedidos a Padaria Sol lê no banco?
- Quantos pedidos alguém que não está logado lê, com cada regra?
- Com a regra 2, quem consegue ler o OR-109 pelo app?
- O Léo entrou com a conta da Padaria Sol, viu só os pedidos dela na tela e disse que estava protegido. O que você faria para ter certeza?

## Tarefa 5: as chamadas para o n8n

Use as regras e as chamadas da parte 4 e as quantidades do `pedidos.csv`.

- Quais chamadas o fluxo recusa?
- Quais chamadas mandam e-mail para a Carla?
- Qual chamada o fluxo aceita, mas não manda e-mail de novo? Por quê?
- Quantos e-mails e quantos avisos no celular a Carla recebe?
- O segredo do webhook diz qual comprador fez o pedido?
- A C4 era um pedido de verdade da Têxtil Norte. O que a Carla perde, e o que o app deveria mostrar para o comprador?

## Tarefa 6: os números do app

- Qual número da parte 5 diz se o app vai ficar lento: as empresas cadastradas ou as pessoas ao mesmo tempo? Por quê?
- Para cada ação de 1 a 5, diga se ela pesa mais na parte que o navegador recebe pronta (o front) ou no banco.
- A lista "Todos os pedidos" mostra 1.000 de 1.340. Isso é o app lento? O que você diria para a Carla?

## Tarefa 7: o teste de carga

Abra o `carga.csv` na planilha.

- Em quantas pessoas ao mesmo tempo aparece o primeiro limite, pela regra da Carla?
- Além do tempo médio, que outro sinal dá para ver nessa etapa?
- O primeiro erro só aparece com 200 pessoas. Dá para dizer que o app aguenta 199? Por quê?
- A campanha espera 1.000 pessoas ao mesmo tempo. O que esse teste diz para a Carla?
- O estoque da Touca ficou em -1. Isso é lentidão? O que precisa mudar?

## Tarefa 8: antes de abrir

Leia a lista do Léo na parte 7.

- Qual item da lista não prova o que parece provar? Por quê?
- Que testes faltam antes de abrir? Diga pelo menos dois.
- Escreva três linhas da lista do que muda para a campanha de dezembro, usando o que você achou nas tarefas 6 e 7.

## Como usar suas respostas

Ao terminar, compare com a tabela "Antes de começar" da apresentação do curso. Cada tarefa leva a uma aula:

- tarefa 1: aula 01, App builder, harness e IDE;
- tarefa 2: aula 02, Do pedido ao PRD e às histórias;
- tarefa 3: aula 03, Primeira tela no Lovable, e a [preparação](preparacao.md);
- tarefa 4: aula 04, Banco e login no Supabase;
- tarefa 5: aula 05, Chamar um fluxo do n8n;
- tarefa 6: aula 06, O que é escala;
- tarefa 7: aula 07, Teste de carga antes de abrir;
- tarefa 8: aula 08, Apresentar o app.

Se você travou numa tarefa, vá mais devagar na aula dela e faça antes a preparação que a tabela pede. Se resolveu tudo com segurança, a ordem é a mesma. Todo mundo segue da aula 01 à 08, porque cada aula deixa uma parte do app que a seguinte usa.
