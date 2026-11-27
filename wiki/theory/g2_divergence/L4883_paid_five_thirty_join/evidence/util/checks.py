"""Exact original guards, paid joins and sign controls."""

from fractions import Fraction as F

U = '11101'
V = '111110111001010110110110111100'
LARGE = 21421738709505362514990782097729642291711249972730515777991758919031110311
OTHER = 16698002964032160315871844885121137023689895006056046545276969439995740831
END = 54223776108435448866070417184878157050894101493474118063041639763797497977


def need(condition, label):
    if not condition:
        raise ValueError(label)


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def constant(word):
    c = 0
    for i, f in enumerate(word):
        if f == '1':
            c = 3 * c + 2**i
    return c


def replay(n, word):
    x = n
    for f in word:
        need(x % 2 == int(f), 'actual full parity guard')
        x = T(x)
    return x


def paid_join():
    need((len(U), U.count('1'), constant(U)) == (5, 4, 73), 'input word coefficients')
    need((len(V), V.count('1'), constant(V)) == (30, 20, 8490712817), 'output word coefficients')
    need(8490712817 - 2**25 * 73 == 81 * 74583201, 'whole-prefix endpoint equation')
    n0, m0, dn, dm = 26379591, 20562591, 1377495072, 1073741824
    need(dn == 32 * 3**16 and dm == 2**30, 'coprime guard moduli')
    need(3**16 * m0 == 2**25 * n0 - 74583201, 'base original equation')
    need(3**16 * dm == 2**25 * dn, 'all-k original equation coefficient')
    need(dn - dm == 303753248 and n0 - m0 == 5817000, 'all-k strict price coefficients')
    need(n0 % 3 == dn % 3 == 0 and 0 < n0 < dn, 'primitive positive progression')
    for k in (0, 1, 2, 3, 10, 100, 1000000, 2**100):
        n, m = n0 + dn * k, m0 + dm * k
        need(replay(n, U) == replay(m, V) == 66773342 + 3486784401 * k, 'actual common future')
        need(0 < m < n, 'whole original payment')
    need((LARGE - n0) % dn == 0, 'large source guard')
    k = (LARGE - n0) // dn
    need(OTHER == m0 + dm * k, 'large paid source')
    need(replay(LARGE, U) == replay(OTHER, V) == END, 'large exact common future')
    x, low = LARGE, LARGE
    for _ in range(241):
        x = T(x)
        low = min(low, x)
    need(low == LARGE and 0 < OTHER < LARGE, 'whole 241-clock original floor')
    return 'all-k coefficient certificate; nine direct joins; full 241-clock displayed floor'


def controls():
    plus = minus = F(5)
    for _ in range(5):
        plus, minus = (2 * plus - 1) / 3, (2 * minus + 1) / 3
    need(plus == F(-17, 81) and minus == F(371, 243), 'sign-sensitive inverse chains')
    x, cycle = 5, [5]
    for _ in range(3):
        x = x // 2 if x % 2 == 0 else (3 * x - 1) // 2
        cycle.append(x)
    need(cycle == [5, 7, 10, 5], 'positive signed cycle')
    for n in range(1, 100):
        x = n
        for _ in range(20):
            x = x // 2 if x % 2 == 0 else (5 * x + 1) // 2
            need(isinstance(x, int) and x > 0, 'quinary projection')
    return 'inverse-chain signs, positive signed cycle, quinary projections'
