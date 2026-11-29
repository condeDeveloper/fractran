# fractran

FRACTRAN, a linguagem de programação de Conway feita só de frações, em Python 3.10+,
sem dependência nenhuma. O interpretador pula os laços em vez de andar passo a passo, e
assim tira os 100 primeiros primos de dois programas famosos, conferidos contra a OEIS e
contra o passo a passo com inteiros de verdade.

## A linguagem

Um programa é uma lista de frações. Com um inteiro `n` na mão, procure a **primeira**
fração `f` da lista com `n · f` inteiro, troque `n` por `n · f` e recomece do início da
lista. Se nenhuma serve, o programa para.

O **PRIMEGAME** de Conway (1987) tem 14 frações e começa em 2:

```
17/91, 78/85, 19/51, 23/38, 29/33, 77/29, 95/23, 77/19, 1/17, 11/13, 13/11, 15/2, 1/7, 55/1
```

As potências de 2 que aparecem no caminho são `2^2, 2^3, 2^5, 2^7, 2^11...`: os
expoentes são os primos, em ordem. O programa de **Kilminster** faz o mesmo com 9 frações,
começando em 10, e os primos saem como expoentes de potências de 10:

```
3/11, 847/45, 143/6, 7/3, 10/91, 3/7, 36/325, 1/2, 36/5
```

## Os quatro achados

- **O 100º primo, 541, sai do PRIMEGAME depois de 213.945.763 passos, e do Kilminster
  depois de 52.521.288.** Os 100 números de passos de cada um batem com A007547 e
  A183133, e os 100 expoentes são os 100 primeiros primos.
- **O interpretador anda um a um só 2,1% dos passos.** No PRIMEGAME são 4.541.611 passos
  simples, e o resto vai em 686.414 saltos, cada um repetindo um laço muitas vezes de uma
  vez. No Kilminster são 1.589.398 passos simples (3,0%) e 362.216 saltos.
- **A vantagem do Kilminster cresce, mas não sempre.** A razão entre os passos dos dois
  vai de 2,16 no 10º primo a 4,07 no 100º, mas cai no caminho: 3,36 no 50º e 3,33 no
  60º, 3,77 no 80º e 3,67 no 90º.
- **Os passos crescem perto do cubo do primo.** Entre o 50º e o 100º primo, a inclinação
  de `log(passos)` contra `log(primo)` é 2,985 no PRIMEGAME e 2,760 no Kilminster.

## Como pula os laços

Por dentro, `n` vira um vetor de expoentes, um registrador por primo que aparece nas
frações. Multiplicar por `a/b` é somar os expoentes de `a` e tirar os de `b`, e a fração
serve quando cada registrador tem pelo menos o que `b` pede.

Qual fração serve depende só de cada registrador estar acima ou abaixo do que as frações
pedem. Então a **chave** de um estado é cada registrador cortado no maior pedido. Se a
mesma chave volta, o trecho entre as duas visitas é um laço: fez a mesma sequência de
frações e somou um vetor `D` aos registradores. O laço pode ser repetido `k` vezes de uma
vez enquanto nenhuma decisão muda:

- um registrador que desce tem de ficar no maior pedido, ou acima dele, em todo ponto do
  trecho, depois das `k` voltas;
- um registrador que sobe não pode estar abaixo do maior pedido em nenhum ponto;
- nenhum estado das voltas puladas pode ser uma potência da base, senão um primo se
  perderia.

## O juiz

- **O passo a passo com inteiros de verdade.** Multiplica `n` pela primeira fração que dá
  inteiro, sem registrador e sem laço. Bate com o interpretador nos 30 primeiros primos
  de cada programa.
- **Os primos por divisão**, sem crivo.
- **A OEIS em impressão digital** (número de termos, soma e hash polinomial):
  - A007542, os 8.103 primeiros estados do PRIMEGAME;
  - A007547, os passos do PRIMEGAME até cada um dos 100 primeiros primos;
  - A183132, os 10.547 primeiros estados do Kilminster;
  - A183133, os passos do Kilminster até cada um dos 100 primeiros primos.

## Passos até o k-ésimo primo

| k | primo | PRIMEGAME | Kilminster | razão |
|---|---|---|---|---|
| 10 | 29 | 36.981 | 17.118 | 2,160 |
| 20 | 71 | 508.284 | 201.000 | 2,529 |
| 30 | 113 | 2.021.938 | 792.186 | 2,552 |
| 40 | 173 | 7.125.263 | 2.257.944 | 3,156 |
| 50 | 229 | 16.438.193 | 4.898.170 | 3,356 |
| 60 | 281 | 30.243.252 | 9.072.064 | 3,334 |
| 70 | 349 | 57.722.603 | 15.540.208 | 3,714 |
| 80 | 409 | 92.855.430 | 24.635.332 | 3,769 |
| 90 | 463 | 134.576.748 | 36.662.452 | 3,671 |
| 100 | 541 | 213.945.763 | 52.521.288 | 4,074 |

Os 100 primos dos dois programas levam uns 3 minutos.

## O que as medidas me corrigiram

- **O interpretador com saltos travou no Kilminster.** Ele achava o 2 e o 3 e depois
  rodava sem fim. A causa: um salto que pousava exatamente numa potência de 10 não contava
  o evento, porque a conferência só acontecia depois de um passo simples. No Kilminster
  todo primo chega assim, no fim de um laço de `10/91`: o `10^5` aparece no passo 196 como
  o pouso de um salto de duas voltas. Eu tinha conferido os saltos só no PRIMEGAME, onde
  as potências de 2 chegam por passo simples, e lá estava tudo certo. Agora o pouso também
  é conferido, e há um teste só para o `10^5`.

## Rodar

```bash
pip install -e ".[dev]"
pytest                          # a bateria rápida, 30 primos
pytest -m pesado                # os 100 primos contra a OEIS
python -m fractran 60
python ferramentas/medidor.py --tudo
```

## Mapa

| arquivo | o que faz |
|---|---|
| `fractran/programa.py` | os dois programas, o passo com inteiros e a tradução para registradores |
| `fractran/maquina.py` | o interpretador que pula os laços |
| `fractran/juiz.py` | o passo a passo, os primos e as impressões da OEIS |
| `fractran/medidas.py` | a tabela dos dois programas, a economia e o crescimento |
| `ferramentas/medidor.py` | imprime as tabelas e sai com erro se algo não bate |
| `testes/test_medidas.py` | os números acima, presos |
| `testes/test_pesados.py` | os 100 primos |

25 testes. MIT.
