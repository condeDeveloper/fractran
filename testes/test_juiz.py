"""O juiz contra a OEIS."""

from fractran import juiz
from fractran.programa import KILMINSTER, PRIMEGAME


def test_primos():
    assert juiz.primos(10) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def test_potencia_de():
    assert juiz.potencia_de(2 ** 7, 2) == 7
    assert juiz.potencia_de(10 ** 3, 10) == 3
    assert juiz.potencia_de(1, 2) is None
    assert juiz.potencia_de(12, 2) is None


def test_estados_do_primegame_contra_a007542():
    assert juiz.impressao(juiz.estados(PRIMEGAME, 2, 8102)) == juiz.A007542


def test_estados_do_kilminster_contra_a183132():
    assert juiz.impressao(juiz.estados(KILMINSTER, 10, 10546)) == juiz.A183132


def test_primeiros_primos_passo_a_passo():
    assert juiz.ingenuo(PRIMEGAME, 2, 2, 4) == [(19, 2), (69, 3), (281, 5), (710, 7)]
    assert juiz.ingenuo(KILMINSTER, 10, 10, 4) == [(10, 2), (46, 3), (196, 5), (500, 7)]
