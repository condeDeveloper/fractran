"""FRACTRAN: um programa e uma lista de fracoes.

Com um inteiro n na mao, procure a PRIMEIRA fracao f da lista com n * f
inteiro, troque n por n * f e recomece do inicio da lista. Se nenhuma serve,
o programa para.

Os dois programas que imprimem os primos:

- PRIMEGAME, de Conway (1987): 14 fracoes, comeca em 2, e as potencias de 2
  que aparecem sao 2^2, 2^3, 2^5, 2^7, 2^11... os expoentes sao os primos.
- O de Kilminster: 9 fracoes, comeca em 10, e os primos saem como expoentes
  de potencias de 10.

Por dentro, n vira um vetor de expoentes: um registrador por primo que aparece
nas fracoes. Multiplicar por a/b e somar os expoentes de a e tirar os de b; a
fracao serve quando cada registrador tem pelo menos o expoente que b pede.
"""

PRIMEGAME = [(17, 91), (78, 85), (19, 51), (23, 38), (29, 33), (77, 29), (95, 23),
             (77, 19), (1, 17), (11, 13), (13, 11), (15, 2), (1, 7), (55, 1)]

KILMINSTER = [(3, 11), (847, 45), (143, 6), (7, 3), (10, 91), (3, 7), (36, 325), (1, 2), (36, 5)]


def fatora(n):
    """{primo: expoente} por divisao, para os numeros pequenos das fracoes."""
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


class Programa:
    def __init__(self, fracoes):
        self.fracoes = list(fracoes)
        primos = set()
        for a, b in self.fracoes:
            primos |= set(fatora(a)) | set(fatora(b))
        self.primos = sorted(primos)
        idx = {p: i for i, p in enumerate(self.primos)}
        self.regras = []
        for a, b in self.fracoes:
            pede = [0] * len(self.primos)
            soma = [0] * len(self.primos)
            for p, e in fatora(b).items():
                pede[idx[p]] = e
                soma[idx[p]] -= e
            for p, e in fatora(a).items():
                soma[idx[p]] += e
            self.regras.append((pede, soma))

    def passo(self, n):
        """Um passo com inteiros de verdade. None se o programa para."""
        for a, b in self.fracoes:
            if n * a % b == 0:
                return n * a // b
        return None

    def vetor(self, n):
        """Os expoentes de n nos primos do programa (n nao pode ter outro fator)."""
        v = [0] * len(self.primos)
        for p, e in fatora(n).items():
            if p not in self.primos:
                raise ValueError('%d tem o fator %d, que o programa nao usa' % (n, p))
            v[self.primos.index(p)] = e
        return v

    def numero(self, v):
        n = 1
        for p, e in zip(self.primos, v):
            n *= p ** e
        return n
