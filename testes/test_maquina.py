"""Os saltos contra o passo a passo."""

from fractran import juiz
from fractran.maquina import _expoente_da_base, rodar
from fractran.programa import KILMINSTER, PRIMEGAME, Programa


def test_expoente_da_base():
    assert _expoente_da_base([5, 0, 5, 0], [1, 0, 1, 0]) == 5
    assert _expoente_da_base([5, 0, 4, 0], [1, 0, 1, 0]) is None
    assert _expoente_da_base([0, 0, 0, 0], [1, 0, 1, 0]) is None
    assert _expoente_da_base([3, 0, 0], [1, 0, 0]) == 3
    assert _expoente_da_base([3, 1, 0], [1, 0, 0]) is None


def test_primegame_com_saltos_igual_ao_passo_a_passo():
    r = rodar(Programa(PRIMEGAME), 2, 2, 15)
    assert r.eventos == juiz.ingenuo(PRIMEGAME, 2, 2, 15)
    assert r.saltos > 0


def test_kilminster_com_saltos_igual_ao_passo_a_passo():
    r = rodar(Programa(KILMINSTER), 10, 10, 15)
    assert r.eventos == juiz.ingenuo(KILMINSTER, 10, 10, 15)


def test_kilminster_pousa_no_primo_depois_de_um_salto():
    # o 10^5 chega no fim de um laco de 10/91: o salto tem de contar o pouso
    r = rodar(Programa(KILMINSTER), 10, 10, 3)
    assert r.eventos == [(10, 2), (46, 3), (196, 5)]


def test_passos_sao_a_soma_dos_dois_jeitos():
    r = rodar(Programa(PRIMEGAME), 2, 2, 10)
    assert r.passos == r.eventos[-1][0]
    assert r.um_a_um < r.passos


def test_programa_que_para_nao_trava():
    r = rodar(Programa([(3, 2)]), 2 ** 5, 3, 10)
    assert r.eventos == [(5, 5)]
