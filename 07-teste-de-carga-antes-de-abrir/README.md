# Kit da aula «Teste de carga antes de abrir»

Arquivos para rodar um teste de carga no app de treino da loja e montar o relatório para a Marta.

| Arquivo | Para que serve |
|---|---|
| `app_treino.py` | O app de treino: produto, carrinho, pagamento e o aviso do gateway |
| `carga.py` | O teste de carga, nos formatos rampa e pico |
| `ultimo_item.py` | Duas pessoas comprando a última peça no mesmo instante |
| `relatorio-com-pooler.md` | O relatório da prática guiada |
| `meu-relatorio.md` | A folha do exercício, em branco |

## O que você precisa

O Python 3.9 ou mais novo. Você não vai programar: só rodar comandos prontos. Para ver se ele já está aí, abra o terminal e rode:

```text
python3 --version
```

Se aparecer `Python 3.9` ou um número maior, está pronto. Se não, baixe o instalador em python.org. No Windows, se `python3` não funcionar, troque por `py` em todos os comandos.

Nada mais precisa ser instalado. O app de treino usa um banco que vem com o Python e apaga tudo quando você para.

## Como rodar

Você usa dois terminais, os dois abertos nessa pasta.

No primeiro, suba o app:

```text
python3 app_treino.py
```

Ele mostra a linha `App de treino na porta 8077` e fica esperando. Deixe esse terminal aberto.

No segundo, rode o teste:

```text
python3 carga.py --formato rampa
```

A rampa leva menos de um minuto e meio. O pico leva uns 15 segundos:

```text
python3 carga.py --formato pico
```

Cada teste salva o relatório nessa pasta: `relatorio-rampa.md` ou `relatorio-pico.md`. Rodar de novo troca o arquivo.

Os números mudam um pouco a cada rodada e de um computador para outro. Com o computador ocupado por outros programas pesados, o app de treino cai antes. Feche o que puder antes de rodar.

Para parar o app, volte ao primeiro terminal e aperte Ctrl+C. Para subir o app de outro jeito, pare e suba de novo com a opção.

## As opções do app

| Opção | Valores | O que muda |
|---|---|---|
| `--gateway` | `real` (padrão) ou `sandbox` | Quanto o pagamento espera o gateway: de 500 a 900 ms no real, de 30 a 50 ms no sandbox |
| `--conexoes` | `direto` (padrão) ou `pooler` | No direto, cada cópia do servidor abre a sua conexão com o banco. No pooler, as cópias dividem as conexões e esperam na fila até 3 segundos |
| `--estoque` | `sem-trava` (padrão) ou `com-trava` | Sem trava, o app olha o estoque, cobra e só depois tira do estoque. Com trava, o banco tira do estoque numa operação só e não aceita número negativo |

Exemplo: `python3 app_treino.py --conexoes pooler`.

O banco do app de treino aceita 8 conexões ao mesmo tempo. Subir uma cópia nova do servidor leva 0,7 segundo.

## As opções do teste

| Opção | Padrão | O que muda |
|---|---|---|
| `--meta` | 6 | A meta em compras por segundo, que aparece no relatório |
| `--ate` | 16 | Na rampa, até quantas compras por segundo ela sobe |
| `--degrau` | 5 | Na rampa, quantos segundos fica em cada degrau |
| `--compras-por-segundo` | 6 | No pico, quantas compras por segundo chegam de uma vez |
| `--duracao` | 10 | No pico, quantos segundos ele dura |
| `--saida` | `relatorio-rampa.md` ou `relatorio-pico.md` | Onde salvar o relatório |

Cada compra é a jornada inteira: abrir o produto, pôr no carrinho, pagar e receber o aviso do gateway. São 4 pedidos ao servidor por compra.

Uma compra é lenta quando 5 em cada 100 demoram mais de 3 segundos. A coluna "Tempo da compra, 95 de 100" mostra esse número.

## O endereço do app

O teste procura o app na variável `BASE_URL`. Sem ela, usa o app de treino na porta 8077 do seu computador. Se a porta 8077 estiver ocupada, suba o app com outra, nos dois terminais: `PORTA=8078 python3 app_treino.py` e `PORTA=8078 python3 carga.py --formato rampa`. No PowerShell do Windows, rode antes `$env:PORTA=8078` em cada terminal.

O segredo do aviso do gateway fica na variável `SEGREDO_WEBHOOK`. O app de treino e o teste usam o mesmo valor de treino, e você não precisa mexer.

Rode o teste só no app de treino ou num ambiente de teste que é seu. Teste de carga no app de outra pessoa, ou no app publicado sem combinar com o serviço, parece ataque.

## Ajuda

Para pedir ajuda, deixe um comentário na aula. Conte o seu objetivo, o comando que você rodou, o que apareceu no terminal e o que já tentou. Não cole chave, senha nem segredo.
