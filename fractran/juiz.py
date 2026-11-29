"""O juiz: o programa rodado com inteiros de verdade, os primos e a OEIS.

1. `ingenuo`: multiplica n pela primeira fracao que da inteiro, um passo de
   cada vez, com inteiros do Python. Nao sabe de registrador nem de laco.
2. Os primos por divisao, sem crivo e sem tabela.
3. A OEIS em impressao digital (termos, soma, hash):
   - A007542, os 8.103 primeiros estados do PRIMEGAME (de 2 ate 2^17);
   - A007547, os passos do PRIMEGAME ate cada primo (os 100 primeiros);
   - A183132, os 10.547 primeiros estados do Kilminster;
   - A183133, os passos do Kilminster ate cada primo (100).
"""

MOD = (1 << 61) - 1

A007542 = (8103, 1013359726278350530, 730296682980000752)
A007547_100 = (100, 4509687953, 963048821435011266)
A183132 = (10547, 133661471558533421, 1879013633413857040)
A183133 = (100, 1214146838, 980637780151388954)


def impressao(valores):
    h = 0
    s = 0
    n = 0
    for x in valores:
        h = (h * 1000003 + x) % MOD
        s = (s + x) % MOD
        n += 1
    return n, s, h


def estados(fracoes, n, passos):
    """Os passos + 1 primeiros estados (o inicial incluido)."""
    out = [n]
    for _ in range(passos):
        for a, b in fracoes:
            if n * a % b == 0:
                n = n * a // b
                break
        else:
            break
        out.append(n)
    return out


def potencia_de(n, base):
    """e se n = base^e com e >= 1, senao None."""
    e = 0
    while n % base == 0:
        n //= base
        e += 1
    return e if n == 1 and e else None


def ingenuo(fracoes, n, base, quantos):
    """[(passo, expoente)] das primeiras potencias da base, passo a passo."""
    out = []
    passo = 0
    while len(out) < quantos:
        for a, b in fracoes:
            if n * a % b == 0:
                n = n * a // b
                break
        else:
            break
        passo += 1
        e = potencia_de(n, base)
        if e is not None:
            out.append((passo, e))
    return out


def primos(quantos):
    out = []
    k = 2
    while len(out) < quantos:
        if all(k % p for p in out if p * p <= k):
            out.append(k)
        k += 1
    return out
