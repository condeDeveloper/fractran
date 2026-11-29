"""Os 100 primeiros primos pelos dois programas, rodados uma vez no job das tabelas.

    pytest -m pesado
"""

import pytest

from fractran import juiz
from fractran.medidas import kilminster, primegame
from fractran.programa import KILMINSTER, PRIMEGAME

pytestmark = pytest.mark.pesado


def test_cem_primos_do_primegame_contra_a007547():
    ev = primegame(100).eventos
    assert juiz.impressao([s for s, _ in ev]) == juiz.A007547_100
    assert [e for _, e in ev] == juiz.primos(100)
    assert ev[-1] == (213945763, 541)


def test_cem_primos_do_kilminster_contra_a183133():
    ev = kilminster(100).eventos
    assert juiz.impressao([s for s, _ in ev]) == juiz.A183133
    assert ev[-1] == (52521288, 541)


def test_trinta_primos_passo_a_passo():
    assert juiz.ingenuo(PRIMEGAME, 2, 2, 30) == primegame(30).eventos
    assert juiz.ingenuo(KILMINSTER, 10, 10, 30) == kilminster(30).eventos
