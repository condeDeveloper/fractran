"""Medidor: as tabelas do README, conferidas contra o juiz.

    python ferramentas/medidor.py          30 primos (uns 10 s)
    python ferramentas/medidor.py --tudo   100 primos (uns 3 min)

Sai com codigo 1 se alguma conferencia NAO BATE.
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fractran import juiz  # noqa: E402
from fractran.medidas import economia, expoente_de_crescimento, kilminster, primegame, tabela  # noqa: E402
from fractran.programa import KILMINSTER, PRIMEGAME  # noqa: E402

FALHAS = []


def confere(nome, ok):
    print('- %s: %s' % (nome, 'bate' if ok else 'NAO BATE'))
    if not ok:
        FALHAS.append(nome)


def main():
    tudo = '--tudo' in sys.argv
    k = 100 if tudo else 30
    t0 = time.time()

    print('## Conferencias')
    print()
    confere('8.103 estados do PRIMEGAME contra A007542',
            juiz.impressao(juiz.estados(PRIMEGAME, 2, 8102)) == juiz.A007542)
    confere('10.547 estados do Kilminster contra A183132',
            juiz.impressao(juiz.estados(KILMINSTER, 10, 10546)) == juiz.A183132)
    pg = primegame(k).eventos
    ki = kilminster(k).eventos
    pr = juiz.primos(k)
    confere('os expoentes sao os %d primeiros primos, nos dois programas' % k,
            [e for _, e in pg] == pr and [e for _, e in ki] == pr)
    if tudo:
        confere('passos do PRIMEGAME contra A007547 (100 primos)', juiz.impressao([s for s, _ in pg]) == juiz.A007547_100)
        confere('passos do Kilminster contra A183133 (100 primos)', juiz.impressao([s for s, _ in ki]) == juiz.A183133)
    nj = 30 if tudo else 15
    confere('saltos contra o passo a passo com inteiros, %d primos de cada' % nj,
            juiz.ingenuo(PRIMEGAME, 2, 2, nj) == pg[:nj] and juiz.ingenuo(KILMINSTER, 10, 10, nj) == ki[:nj])

    print()
    print('## Passos ate o k-esimo primo')
    print()
    print('| k | primo | PRIMEGAME | Kilminster | razao |')
    print('|---|---|---|---|---|')
    for n, p, a, b, r in tabela(k):
        print('| %d | %d | %s | %s | %.3f |' % (n, p, format(a, ','), format(b, ','), r))

    print()
    print('## O que o interpretador pulou')
    print()
    print('| programa | passos | andados um a um | fracao | saltos |')
    print('|---|---|---|---|---|')
    for nome, (passos, um, saltos) in economia(k).items():
        print('| %s | %s | %s | %.4f | %s |' % (nome, format(passos, ','), format(um, ','), um / passos, format(saltos, ',')))

    print()
    ex = expoente_de_crescimento(k)
    print('Inclinacao de log(passos) contra log(primo), da metade ao fim: %s'
          % ', '.join('%s %.3f' % kv for kv in ex.items()))

    print()
    print('(%.1f s)' % (time.time() - t0))
    if FALHAS:
        print('NAO BATE: %s' % ', '.join(FALHAS))
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
