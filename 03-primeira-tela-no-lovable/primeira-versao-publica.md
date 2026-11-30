# A primeira versão de um app público

Um app de partituras feito no Lovable em 25/11/2026 e publicado no GitHub. Esta é a lista do que
a primeira versão mudou em relação ao modelo, do jeito que o histórico mostra: o arquivo, se é novo,
se mudou ou se saiu, e quantas linhas entraram e saíram.

| Arquivo | O que aconteceu | Linhas que entraram | Linhas que saíram |
|---|---|---|---|
| `bun.lock` | mudou | 3 | 0 |
| `package.json` | mudou | 1 | 0 |
| `public/favicon.ico` | saiu | 0 | 0 |
| `public/favicon.svg` | novo | 1 | 0 |
| `src/components/drini/ArrangeForm.tsx` | novo | 105 | 0 |
| `src/components/drini/DriniChat.tsx` | novo | 77 | 0 |
| `src/components/drini/Logo.tsx` | novo | 34 | 0 |
| `src/components/drini/RecentList.tsx` | novo | 26 | 0 |
| `src/components/drini/ScoreCard.tsx` | novo | 46 | 0 |
| `src/components/drini/ScoreSheet.tsx` | novo | 76 | 0 |
| `src/components/drini/TopBar.tsx` | novo | 46 | 0 |
| `src/components/drini/Waveform.tsx` | novo | 15 | 0 |
| `src/components/drini/data.ts` | novo | 26 | 0 |
| `src/routeTree.gen.ts` | mudou | 75 | 3 |
| `src/routes/__root.tsx` | mudou | 11 | 7 |
| `src/routes/index.tsx` | mudou | 37 | 15 |
| `src/routes/pricing.tsx` | novo | 49 | 0 |
| `src/routes/record.tsx` | novo | 70 | 0 |
| `src/routes/scores.tsx` | novo | 57 | 0 |
| `src/routes/templates.tsx` | novo | 48 | 0 |
| `src/styles.css` | mudou | 103 | 115 |

## Dois trechos para a prática

No `package.json`, a primeira versão acrescentou uma linha:

```text
"abcjs": "^6.7.3",
```

No `src/routes/index.tsx`, a primeira versão deixou este comentário:

```text
// Placeholder: swap for the real arranging call later.
```

O arquivo `src/components/drini/data.ts` tem uma lista `recentArrangements` com 4 itens e uma lista `cannedReplies` com 3 frases. Em inglês, `recentArrangements` quer dizer «arranjos recentes», e `cannedReplies`, «respostas prontas».
