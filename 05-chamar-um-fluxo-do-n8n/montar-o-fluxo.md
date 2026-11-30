# Roteiro do fluxo

Este é o fluxo da Bia, nó por nó. No exercício, troque o que está marcado para o caso da Marta.

## 1. Webhook

- **HTTP Method**: `POST`.
- **Path**: `troca-loja`. No exercício, `pedido-novo`.
- **Authentication**: `Header Auth`. Crie a credencial com **Name** `x-segredo-app` e, em **Value**, o segredo que você gerou no gerenciador de senhas.
- **Respond**: `Using 'Respond to Webhook' Node`.

Com **Listen for test event** ligado, mande um pedido de teste e veja o corpo chegar em `body`.

## 2. Respond to Webhook

- **Respond With**: `JSON`.
- **Response Body**, no fluxo da Bia:

```json
{
  "protocolo": "{{ $json.body.troca_id }}",
  "mensagem": "Troca recebida. A Bia separa o tamanho {{ $json.body.tamanho_novo }} amanhã de manhã."
}
```

No exercício, o protocolo é o código do evento e a mensagem é a da Marta.

## 3. Remove Duplicates

- **Operation**: `Remove Items Processed in Previous Executions`.
- **Keep Items Where**: `Value Is New`.
- **Value to Dedupe On**: `{{ $json.body.troca_id }}`. No exercício, o código do evento.

## 4. Edit Fields

Um campo `aviso`, do tipo texto, no fluxo da Bia:

```text
Troca nova: pedido {{ $json.body.pedido }}, {{ $json.body.peca }}, tamanho {{ $json.body.tamanho_atual }} pelo {{ $json.body.tamanho_novo }}.
```

No exercício, o aviso é o da Marta, com o nome da cliente e o pedido que se repete.

Os campos com `{{ }}` precisam estar no modo **Expression**. Se a saída do nó mostrar as chaves escritas, troque o campo de **Fixed** para **Expression**.

## 5. Publicar

Clique em **Publish** e copie a **Production URL**, a que tem `/webhook/`. É ela que vai para o segredo do app.

Se você testar várias vezes com o mesmo código, o Remove Duplicates segura o aviso também no teste. Use um código novo a cada teste, ou limpe a lista com a operação **Clear Deduplication History**.
