"""Complete small proper-height banks and changed-prefix common futures."""
from .common import J, T, need

def bank(n):
    ceiling = J(n)
    sources = []
    u = 1
    while u ** 9 < ceiling:
        a = 0
        while (1 << a) * u ** 9 < ceiling:
            m = (1 << a) * u - 1
            if m > 0:
                sources.append(m)
            a += 1
        u += 2
    return sorted(sources)

def orbit(n):
    states = []
    seen = set()
    while n not in seen:
        seen.add(n)
        states.append(n)
        n = T(n)
        if len(states) > 100000:
            raise RuntimeError('finite fixture did not close')
    need(n in (1, 2), 'fixture reaches native cycle')
    return states

def main():
    rows = []
    for d in [5, 7, 15, 31]:
        n = (1 << d) - 1
        B = bank(n)
        known = {}
        for m in B:
            for s, y in enumerate(orbit(m)):
                known.setdefault(y, (m, s))
        hits = []
        for t, y in enumerate(orbit(n)):
            if y in known:
                hits.append(dict(t=t, y=y, m=known[y][0], s=known[y][1]))
                break
        need(bool(hits), 'actual changed-prefix donor in fixture')
        need(len(set((m % (1 << d) for m in B))) == len(B), 'complete source isolation at J modulus')
        rows.append(dict(d=d, n=n, J=J(n), bank=B, first_join=hits[0]))
    need(rows[0]['bank'] == [1, 3, 7, 15] and rows[0]['first_join'] == dict(t=56, y=23, m=15, s=1), 'n31 complete comparison')
    data = dict(rows=rows, scope='complete convergent finite-source controls; no divergent-input source supplier')
    return data
