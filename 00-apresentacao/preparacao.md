# Preparação: planilha, e-mail de teste e contas

O curso não pede programação. Ele pede que você abra um arquivo numa planilha, filtre uma coluna e crie conta em alguns serviços na internet. Se a tarefa 3 ou a tarefa 4 travou, faça este passo a passo antes da aula 01.

## 1. Abrir o `pedidos.csv` na planilha

CSV é um arquivo de texto em que cada linha é uma linha da tabela e as colunas vêm separadas por vírgula. Toda planilha abre esse formato, mas algumas precisam que você diga qual é o separador.

- Abra a sua planilha (a do Google, o Excel ou o LibreOffice) e procure a opção de importar um arquivo de texto ou CSV.
- Escolha o `pedidos.csv` desta pasta.
- Quando a planilha perguntar o separador, escolha vírgula.

Se tudo aparecer numa coluna só, a planilha usou outro separador. Importe de novo e escolha vírgula. Com o separador certo, o arquivo aparece em 6 colunas, de `id_pedido` até `status`. O `carga.csv` abre do mesmo jeito, em 5 colunas.

## 2. Filtrar uma coluna

Ligue o filtro da planilha na linha do cabeçalho. Filtre a coluna `conta` por um e-mail e conte as linhas. Depois filtre pelas células vazias. É o mesmo raciocínio da regra de quem vê o quê, que o banco faz na aula 04.

## 3. Separar um e-mail de teste

Crie ou separe um endereço só para testes, que não seja o seu principal. Você vai usar esse e-mail para criar as contas do curso e para receber os avisos da automação. Nenhuma prática manda e-mail para cliente de verdade.

## 4. As contas do curso

O app do curso usa três serviços. O Lovable gera as telas, o Supabase guarda o banco e o login, e o n8n roda a automação. A aula 01 mostra também o Claude Code, para você saber quando ele entra.

Os planos, os limites e os preços desses serviços mudam com o tempo. Cada aula mostra a página oficial, a data em que ela foi lida e o que ela dizia nesse dia. Antes da aula 03, veja duas coisas:

- se o computador que você vai usar deixa criar conta e abrir esses sites (computador da empresa às vezes bloqueia);
- se você aceita as condições do plano que a página de cada serviço mostrar no dia.

Se você já tem o n8n do curso Automação com n8n, ele serve na aula 05 quando responde na internet, com endereço `https://`. Um n8n que roda só no seu computador não serve: quem chama o fluxo é um servidor do Supabase, e ele precisa achar o n8n na internet.

Se travar, deixe um comentário na aula com o que você tentou, o que apareceu na tela e o navegador que você usa.
