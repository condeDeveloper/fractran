"""O interpretador com inteiros e a traducao para registradores."""

import pytest

from fractran.programa import KILMINSTER, PRIMEGAME, Programa, fatora


def test_fatora():
    assert fatora(91) == {7: 1, 13: 1}
    assert fatora(325) == {5: 2, 13: 1}
    assert fatora(1) == {}


def test_primeiros_passos_do_primegame():
    p = Programa(PRIMEGAME)
    n = 2
    vistos = [n]
    for _ in range(5):
        n = p.passo(n)
        vistos.append(n)
    assert vistos == [2, 15, 825, 725, 1925, 2275]


def test_primeiros_passos_do_kilminster():
    p = Programa(KILMINSTER)
    n = 10
    vistos = [n]
    for _ in range(4):
        n = p.passo(n)
        vistos.append(n)
    assert vistos == [10, 5, 36, 858, 234]


def test_programa_que_para():
    # 3/2: soma o expoente do 2 no do 3 e para
    p = Programa([(3, 2)])
    n = 2 ** 4 * 3 ** 5
    while True:
        m = p.passo(n)
        if m is None:
            break
        n = m
    assert n == 3 ** 9


def test_vetor_e_numero_vao_e_voltam():
    p = Programa(PRIMEGAME)
    assert p.primos == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    for n in (2, 825, 2 ** 10 * 7 * 29, 1):
        assert p.numero(p.vetor(n)) == n


def test_vetor_recusa_fator_de_fora():
    with pytest.raises(ValueError):
        Programa(PRIMEGAME).vetor(31)


def test_regras_do_kilminster():
    p = Programa(KILMINSTER)
    assert p.primos == [2, 3, 5, 7, 11, 13]
    pede, soma = p.regras[6]       # 36/325 = 2^2 3^2 / (5^2 13)
    assert pede == [0, 0, 2, 0, 0, 1]
    assert soma == [2, 2, -2, 0, 0, -1]
