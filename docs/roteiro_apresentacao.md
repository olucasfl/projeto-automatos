# Roteiro da apresentação (até 10 min)

1. **O problema (1 min)** — ler um binário bit a bit e dizer se é múltiplo de 3. Σ = {0, 1}, palavra vazia rejeitada.
2. **A ideia (2 min)** — não guardamos o número, só o resto. Ler um bit = `valor × 2 + bit`, então
   `novo resto = (resto × 2 + bit) mod 3`. Só 3 restos possíveis → autômato finito.
3. **Os estados (2 min)** — q0 = nada lido; q1 = resto 0 (final); q2 = resto 1; q3 = resto 2; qerro = poço.
   Por que q0 existe: para rejeitar a palavra vazia.
4. **Diagrama e código (2 min)** — mostrar `docs/diagrama.png` e `src/automato.py`: cada parte da 5-tupla tem uma variável.
5. **Rodando (2 min)** — `python testes/rodar_testes.py` (28/28) e `python src/main.py` para o professor digitar.

## Perguntas prováveis na alteração ao vivo

- **"E se fosse divisível por 2?"** — só importa o último bit. Estados: q0 (nada lido), par (final), ímpar.
  Lendo 0 vai para "par", lendo 1 vai para "ímpar", de qualquer estado.
- **"E por 4, 5, k?"** — mesma regra: um estado para cada resto 0..k-1, mais q0 e o poço.
  δ(r, bit) = (2r + bit) mod k. Mudaria a lista ESTADOS e a tabela TRANSICOES; o resto do código fica igual.
- **"E se aceitasse a palavra vazia?"** — basta colocar q0 nos finais (ou começar direto em q1).
- **"E se não pudesse zero à esquerda?"** — q0 lendo 0 iria para um estado "só zero" (final, que aceita "0");
  dali, qualquer bit iria para o poço.
- **"E se lesse do bit menos significativo para o mais?"** — os restos das potências de 2 em mod 3
  alternam 1, 2, 1, 2...; o estado teria que guardar o resto e se a posição é par ou ímpar (6 estados + inicial).
- **"E se o símbolo for inválido?"** — vai para qerro e fica lá; a palavra é rejeitada.
