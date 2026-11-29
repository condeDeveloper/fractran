"""As tabelas do README."""

import math

from .maquina import rodar
from .programa import KILMINSTER, PRIMEGAME, Programa

_CACHE = {}


def primegame(quantos):
    chave = ('pg', quantos)
    if chave not in _CACHE:
        _CACHE[chave] = rodar(Programa(PRIMEGAME), 2, 2, quantos)
    return _CACHE[chave]


def kilminster(quantos):
    chave = ('k', quantos)
    if chave not in _CACHE:
        _CACHE[chave] = rodar(Programa(KILMINSTER), 10, 10, quantos)
    return _CACHE[chave]


def tabela(quantos, de=10):
    """[(k, k-esimo primo, passos no PRIMEGAME, passos no Kilminster, razao)]."""
    pg = primegame(quantos).eventos
    ki = kilminster(quantos).eventos
    out = []
    for k in range(de, quantos + 1, de):
        p, e = pg[k - 1]
        q, _ = ki[k - 1]
        out.append((k, e, p, q, p / q))
    return out


def expoente_de_crescimento(quantos):
    """Inclinacao de log(passos) contra log(primo), entre o primo da metade e o ultimo."""
    out = {}
    for nome, r in (('PRIMEGAME', primegame(quantos)), ('Kilminster', kilminster(quantos))):
        (s1, p1), (s2, p2) = r.eventos[quantos // 2 - 1], r.eventos[quantos - 1]
        out[nome] = math.log(s2 / s1) / math.log(p2 / p1)
    return out


def economia(quantos):
    """{programa: (passos, andados um a um, saltos)}."""
    return {nome: (r.passos, r.um_a_um, r.saltos)
            for nome, r in (('PRIMEGAME', primegame(quantos)), ('Kilminster', kilminster(quantos)))}
