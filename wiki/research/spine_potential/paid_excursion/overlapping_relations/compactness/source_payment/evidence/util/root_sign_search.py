"""Search an exact fully live native counterexample to automatic negative roots."""

from fractions import Fraction as F
from math import gcd, lcm


def need(b, msg):
    if not b:
        raise RuntimeError(msg)


def evaluate(word, beyond_source=False):
    P = 1
    B = 0
    Q = 1
    Ps = [P]
    Bs = [B]
    Qs = [Q]
    for e in word:
        B = 3 * B + Q if e else B
        P *= 3 if e else 1
        Q *= 2
        Ps.append(P)
        Bs.append(B)
        Qs.append(Q)
    m = (-B * pow(P, -1, Q)) % Q
    if m == 0:
        m = Q
    # Width K=2, two carry rows: four full blocks, all native endpoints paid.
    gamma = [F(Ps[u] * m + Bs[u], Ps[u]) for u in (0, 4, 8, 12, 16)]
    hs = [gamma[i + 1] - gamma[i] for i in range(4)]
    v = [
        hs[1] * hs[3] - hs[2] ** 2,
        hs[1] * hs[2] - hs[0] * hs[3],
        hs[0] * hs[2] - hs[1] ** 2,
    ]
    if not sum(v):
        return None
    root = -sum(v[j] * (gamma[j] - m) for j in range(3)) / sum(v)
    if root <= (m if beyond_source else 0):
        return None
    lam = [F(Ps[4 * j], 16**j) for j in range(3)]
    raw = [v[j] / lam[j] for j in range(3)]
    D = lcm(*(x.denominator for x in raw))
    c = [int(D * x) for x in raw]
    g = gcd(*c)
    c = [x // g for x in c]
    x = m
    states = [x]
    for e in word:
        need(x % 2 == e, 'ordinary source admits the entire displayed word')
        x = (3 * x + 1) // 2 if e else x // 2
        states.append(x)
    S = sum(c[j] * states[4 * j] for j in range(3))
    need(S and S % 16**2 == 0, 'nonzero actual source and binary gain')
    need(all(Ps[u] >= Qs[u] for u in range(17)), 'every paid shortcut prefix survives')
    for i in range(2):
        need(
            sum(c[j] * lam[j] * hs[i + j] for j in range(3)) == 0,
            'complete forward rows',
        )
    return dict(
        m=m,
        h=2,
        K=2,
        word=''.join(map(str, word)),
        states=states,
        root=str(root),
        root_float=float(root),
        integer_vector=c,
        actual_source=S,
        normalized_carries=list(map(str, hs)),
        terminal_step=16,
    )


def search(beyond_source=False):
    tested = 0
    found = None

    def visit(word, P, Q):
        nonlocal tested, found
        if found is not None:
            return
        if len(word) == 16:
            tested += 1
            found = evaluate(word, beyond_source=beyond_source)
            return
        for e in (1, 0):
            pp = P * (3 if e else 1)
            qq = Q * 2
            if pp >= qq:
                visit(word + [e], pp, qq)

    visit([], 1, 1)
    return dict(fully_live_words_tested=tested, counterexample=found)


def main():
    out = dict(negative_root=search(), below_source=search(beyond_source=True))
    witness = out['negative_root']['counterexample']
    need(
        witness is not None and witness['m'] == 41727,
        'retained native sign counterexample found',
    )
    need(
        F(witness['root']) == F(663325, 289251), 'exact retained positive fitted source'
    )
    need(
        out['below_source']['counterexample'] is None
        and out['below_source']['fully_live_words_tested'] == 2114,
        'complete stated finite weaker-sign test',
    )
    return out
