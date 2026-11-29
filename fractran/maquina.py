"""O interpretador que pula os lacos.

O PRIMEGAME testa divisores subtraindo um de cada vez: o 100o primo, 541, sai
depois de 213.945.763 passos. Andar passo a passo funciona, mas quase todo
passo e um laco curto repetido muitas vezes.

A ideia: qual fracao serve depende so de cada registrador estar acima ou
abaixo do que as fracoes pedem. Entao a "chave" de um estado e cada
registrador cortado no maior pedido (min(v, M)). Se a mesma chave volta, o
trecho entre as duas visitas e um laco: fez a mesma sequencia de fracoes e
somou um vetor D aos registradores.

O laco pode ser repetido k vezes de uma vez enquanto nenhuma decisao muda:
para cada registrador que desce (D < 0), todo valor do trecho tem de ficar
no maior pedido ou acima dele depois das k voltas; um registrador que sobe
(D > 0) nao pode estar abaixo do maior pedido em nenhum ponto do trecho. E
nenhum estado das voltas puladas pode ser um dos estados que se quer contar
(uma potencia da base), senao a contagem perderia um evento.
"""


class Resultado:
    def __init__(self):
        self.eventos = []       # (passo, expoente da base)
        self.passos = 0
        self.saltos = 0         # quantas vezes um laco foi pulado
        self.um_a_um = 0        # passos andados um a um


def _expoente_da_base(v, base):
    """e se v = e * base (e >= 1), senao None. base e o vetor de expoentes da base."""
    e = None
    for x, b in zip(v, base):
        if b == 0:
            if x != 0:
                return None
        else:
            if x % b:
                return None
            q = x // b
            if e is None:
                e = q
            elif q != e:
                return None
    return e if e else None


def _nunca_evento(trecho, d, k, base):
    """Todo estado das k voltas extras de cada estado do trecho fica fora da base."""
    j_base = [j for j, b in enumerate(base) if b]
    for s in trecho:
        ok = False
        for j, b in enumerate(base):
            if b == 0 and s[j] > 0:
                # registrador fora da base: fica >= 1 se nao desce, ou se desce pouco
                if d[j] >= 0 or s[j] + k * d[j] >= 1:
                    ok = True
                    break
        if ok:
            continue
        # dentro da base: dois registradores com razao diferente da base em
        # todas as voltas (a diferenca cruzada e linear em k: basta as pontas)
        for a in range(len(j_base)):
            for c in range(a + 1, len(j_base)):
                ja, jc = j_base[a], j_base[c]

                def cruz(t, ja=ja, jc=jc):
                    return (s[ja] + t * d[ja]) * base[jc] - (s[jc] + t * d[jc]) * base[ja]

                c0, c1 = cruz(0), cruz(k)
                if c0 != 0 and c1 != 0 and (c0 > 0) == (c1 > 0):
                    ok = True
                    break
            if ok:
                break
        if not ok:
            return False
    return True


def rodar(programa, inicio, base, quantos, limite_trecho=200000):
    """Anda ate ver `quantos` potencias da base. base: inteiro (2, 10...)."""
    regras = programa.regras
    nreg = len(programa.primos)
    teto = [max(p[j] for p, _ in regras) for j in range(nreg)]
    vb = programa.vetor(base)
    v = programa.vetor(inicio)
    r = Resultado()
    visto = {}
    trecho = []
    while len(r.eventos) < quantos:
        chave = tuple(min(x, t) for x, t in zip(v, teto))
        if chave in visto:
            s1, i1, v1 = visto[chave]
            d = [a - b for a, b in zip(v, v1)]
            laco = r.passos - s1
            seg = trecho[i1:]
            k = None
            pode = True
            for j in range(nreg):
                if d[j] < 0:
                    for s in seg:
                        if s[j] < teto[j]:
                            pode = False
                            break
                        q = (s[j] - teto[j]) // (-d[j])
                        k = q if k is None or q < k else k
                elif d[j] > 0:
                    if any(s[j] < teto[j] for s in seg):
                        pode = False
                if not pode:
                    break
            if pode and k and _nunca_evento(seg, d, k, vb):
                r.passos += k * laco
                v = [a + k * b for a, b in zip(v, d)]
                r.saltos += 1
                visto = {}
                trecho = []
                # o estado onde o salto pousa tambem pode ser uma potencia da
                # base: no Kilminster, todo primo chega assim
                e = _expoente_da_base(v, vb)
                if e is not None:
                    r.eventos.append((r.passos, e))
                continue
        visto[chave] = (r.passos, len(trecho), v)
        trecho.append(v)
        if len(trecho) > limite_trecho:
            visto = {}
            trecho = []
        for pede, soma in regras:
            if all(x >= p for x, p in zip(v, pede)):
                v = [x + s for x, s in zip(v, soma)]
                break
        else:
            break   # o programa parou
        r.passos += 1
        r.um_a_um += 1
        e = _expoente_da_base(v, vb)
        if e is not None:
            r.eventos.append((r.passos, e))
            visto = {}
            trecho = []
    return r
