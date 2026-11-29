"""Os numeros do README, presos. Todos sairam do medidor antes de entrar aqui."""

from fractran import juiz
from fractran.medidas import economia, expoente_de_crescimento, kilminster, primegame, tabela


def test_tabela_ate_trinta():
    t = [(k, p, a, b) for k, p, a, b, _ in tabela(30)]
    assert t == [(10, 29, 36981, 17118), (20, 71, 508284, 201000), (30, 113, 2021938, 792186)]


def test_expoentes_sao_os_primos():
    pr = juiz.primos(30)
    assert [e for _, e in primegame(30).eventos] == pr
    assert [e for _, e in kilminster(30).eventos] == pr


def test_economia_ate_trinta():
    e = economia(30)
    assert e['PRIMEGAME'] == (2021938, 182023, 26993)
    assert e['Kilminster'] == (792186, 74216, 15698)


def test_crescimento_ate_trinta():
    ex = expoente_de_crescimento(30)
    assert round(ex['PRIMEGAME'], 3) == 2.948
    assert round(ex['Kilminster'], 3) == 2.760
