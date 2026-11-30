# Relatório do teste de carga

- Quando: 26/11/2026 08:28
- Formato: rampa, de 1 a 16 compras por segundo, 5 s em cada degrau
- App: gateway real, estoque sem-trava, conexões pooler
- Meta: 6 compras por segundo (24 pedidos por segundo)
- Compra lenta: quando 5 em cada 100 demoram mais de 3,0 s

| Janela | Compras por segundo | Pedidos por segundo | Compras com erro | Tempo da compra, metade | Tempo da compra, 95 de 100 | Conexões abertas, maior |
|---|---|---|---|---|---|---|
| degrau 1 | 1 | 4,0 | 0 de 5 | 0,8 s | 1,9 s | 2 |
| degrau 2 | 2 | 8,0 | 0 de 10 | 0,7 s | 1,4 s | 3 |
| degrau 3 | 3 | 12,0 | 0 de 15 | 0,9 s | 1,4 s | 5 |
| degrau 4 | 4 | 16,0 | 0 de 20 | 0,7 s | 1,0 s | 5 |
| degrau 5 | 5 | 20,0 | 0 de 25 | 0,8 s | 1,4 s | 7 |
| degrau 6 | 6 | 24,0 | 0 de 30 | 0,7 s | 0,9 s | 7 |
| degrau 7 | 7 | 28,0 | 0 de 35 | 0,7 s | 0,9 s | 7 |
| degrau 8 | 8 | 32,0 | 0 de 40 | 0,7 s | 0,9 s | 8 |
| degrau 9 | 9 | 36,0 | 0 de 45 | 0,8 s | 0,9 s | 8 |
| degrau 10 | 10 | 40,0 | 0 de 50 | 0,8 s | 1,4 s | 8 |
| degrau 11 | 11 | 44,0 | 0 de 55 | 1,2 s | 1,7 s | 8 |
| degrau 12 | 12 | 48,0 | 0 de 60 | 1,3 s | 1,7 s | 8 |
| degrau 13 | 13 | 52,0 | 0 de 65 | 1,9 s | 3,9 s | 8 |
| degrau 14 | 14 | 56,0 | 3 de 70 | 4,4 s | 7,5 s | 8 |
| degrau 15 | 15 | 54,8 | 14 de 75 | 6,4 s | 8,1 s | 8 |
| degrau 16 | 16 | 57,6 | 14 de 80 | 7,0 s | 8,5 s | 8 |

**Primeiro limite:** na janela «degrau 13», com 13 compras por segundo (52,0 pedidos por segundo): compra lenta: 95 de 100 terminaram em até 3,9 s.

No fim: 680 compras, 31 com erro. Maior número de conexões abertas no banco: 8 (limite 8). Conexões recusadas pelo banco: 0. Desistências na fila do pooler: 31. Cópias do servidor no fim: 99.
