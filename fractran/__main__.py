"""Linha de comando.

    python -m fractran             os 30 primeiros primos pelos dois programas
    python -m fractran 60          os 60 primeiros
"""

import sys
import time

from .medidas import economia, tabela


def main():
    args = sys.argv[1:]
    k = int(args[0]) if args and args[0].isdigit() else 30
    t0 = time.time()
    print('%4s %6s %15s %15s %7s' % ('k', 'primo', 'PRIMEGAME', 'Kilminster', 'razao'))
    for n, p, a, b, r in tabela(k, de=max(1, k // 10)):
        print('%4d %6d %15s %15s %7.3f' % (n, p, format(a, ','), format(b, ','), r))
    for nome, (passos, um, saltos) in economia(k).items():
        print('%s: %s passos, %s andados um a um, %s saltos' % (nome, format(passos, ','), format(um, ','), format(saltos, ',')))
    print('(%.1f s)' % (time.time() - t0))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
