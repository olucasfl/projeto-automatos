# Divisibilidade em binário (Tema 8 · AFD)

Trabalho prático de Linguagens Formais e Autômatos (Prof. Dr. Leonardo Angelo · 2026.2).

Um AFD lê um número binário bit a bit (do mais significativo para o menos) e aceita
se o número for **múltiplo de 3**. A cada bit o programa mostra o estado e o resto da divisão por 3.

## Integrantes
- Lucas Farias Leandro
- Jean Carlos da Fonseca Santos Filho
- Lucas Lopes Moreira de Caldas

## Requisitos
- Python 3.8 ou mais novo (sem nenhuma biblioteca extra)

## Como rodar

Todos os comandos são executados dentro desta pasta.

**Programa interativo** (digita um número por linha, `sair` para terminar, linha vazia = palavra vazia):
```
python src/main.py
```

**Testar palavras direto na linha de comando:**
```
python src/main.py 110 0011 111
```

**Rodar todos os testes** (obrigatórios + os nossos):
```
python testes/rodar_testes.py
```

> No Windows, se `python` não funcionar, use `py` no lugar.

## Estrutura
```
README.md              este arquivo
src/automato.py        o AFD: estados, alfabeto, tabela de transição, inicial, finais e poço
src/main.py            programa que mostra o passo a passo (bit, estado, resto)
testes/palavras.txt    palavras de teste com o resultado esperado
testes/rodar_testes.py script que roda todas as palavras e confere
docs/relatorio.pdf     relatório
docs/diagrama.png      diagrama do autômato
```
