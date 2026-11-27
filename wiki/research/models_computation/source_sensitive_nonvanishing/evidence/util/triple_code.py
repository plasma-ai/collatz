"""Finite factor-count test for the triple-sum code; early collisions give no global count bound."""
from checks import require as evidence_check

def main():
    import random, json, sys
    random.seed(4290)

    def ge2_word(N):
        w = [random.randint(0, 1), random.randint(0, 1)]
        while len(w) < N:
            b = random.randint(0, 1)
            if w[-1] == w[-2]:
                b = 1 - w[-1]
            w.append(b)
        return w

    def complexity(w, m):
        return len({tuple(w[i:i + m]) for i in range(len(w) - m + 1)})

    def earliest(w, m):
        seen = {}
        for j in range(len(w) - m + 1):
            f = tuple(w[j:j + m])
            if f in seen:
                return j
            seen[f] = j
        return None
    out = []
    for N in (20000,):
        e = ge2_word(N)
        evidence_check(all((not e[i] == e[i + 1] == e[i + 2] for i in range(N - 2))), 'all((not e[i] == e[i + 1] == e[i + 2] for i in range(N - 2)))')
        ep = [e[i] + e[i + 1] + e[i + 2] - 1 for i in range(N - 2)]
        evidence_check(set(ep) <= {0, 1}, 'set(ep) <= {0, 1}')
        for m in range(6, 25, 2):
            pe = complexity(e, m + 2)
            pp = complexity(ep, m)
            evidence_check(3 * pp >= pe, '3 * pp >= pe')
            out.append({'m': m, 'p_eps(m+2)': pe, 'p_epsprime(m)': pp, 'ratio': round(pe / pp, 3), 'j_eps': earliest(e, m), 'j_epsprime': earliest(ep, m), '7m/ell': round(7 * m / 0.9248125, 1)})
    for r in out:
        print(r)
    return out
