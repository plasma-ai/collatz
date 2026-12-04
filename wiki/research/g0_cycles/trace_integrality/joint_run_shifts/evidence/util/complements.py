"""Exact complementary-rank counterexample and complete virtual-source certificates."""
from checks import require
import itertools
import json
from math import gcd, lcm
import sympy as sp
from common import F, Y, HERE, rho, states, prefixes, polynomial, period

def shifted(e, starts, bits):
    h = [0] * len(e)
    for p, s in zip(starts, bits):
        if s:
            h[p] = h[p + 1] = -1
    return [a + h[(i + 1) % len(e)] - h[i] for i, a in enumerate(e)]

def certificate(e, targets):
    K, A = (len(e), sum(e))
    D = 2 ** A - 3 ** K
    z = {i for i in range(K) if e[i - 1] == e[i] == 1}
    h = [int(i in z) for i in range(K)]
    f = [a + h[(i + 1) % K] - h[i] for i, a in enumerate(e)]
    G = sp.Poly(Y ** K - 2 ** A, Y, domain=sp.QQ)
    if sp.gcd(polynomial(f), G).degree():
        return None
    inv = sp.invert(polynomial(f), G)
    out = []
    for v in targets:
        q = sp.rem(polynomial(v) * inv, G)
        c = [F(q.nth(i)) for i in range(K)]
        atminus = sum((x * (-2) ** i for i, x in enumerate(c))) / 5
        den = lcm(*(x.denominator for x in c), atminus.denominator)
        out.append(dict(safe=gcd(den, D) == 1, denominator=str(den), denominator_gcd_D=gcd(den, D), at_minus_two_over_five=str(atminus), coefficients=list(map(str, c))))
    return out

def run():
    counts = dict(sources=0, scalar_complement_pairs=0, both_not_strict=0, both_increase=0, certificate_attempts=0)
    examples = []
    for B in (3, 4, 5):
        for tails in itertools.product(range(2, 7), repeat=B):
            if tails != min((tails[j:] + tails[:j] for j in range(B))):
                continue
            original = sum(([1, 1] + [2] * t for t in tails), [])
            e = original[-1:] + original[:-1]
            K, A = (len(e), sum(e))
            if period(e) != K:
                continue
            D = 2 ** A - 3 ** K
            if D <= 0:
                continue
            E = gcd(D, rho(e))
            b = D // E
            xs = states(e, b)
            M = max(xs)
            starts = [i for i in range(1, K - 1) if e[i - 1] == 2 and e[i:i + 2] == [1, 1]]
            require(len(starts) == B, 'len(starts) == B')
            counts['sources'] += 1
            for small in itertools.product((0, 1), repeat=B - 1):
                bits = (0,) + small
                if not any(bits):
                    continue
                comp = tuple((1 - x for x in bits))
                v = shifted(e, starts, bits)
                u = shifted(e, starts, comp)
                if rho(v) % E:
                    continue
                require(rho(u) % E == 0, 'rho(u) % E == 0')
                ys, zs = (states(v, b), states(u, b))
                require(all((x.denominator == 1 and x > 0 and int(x) % 2 for x in xs + ys + zs)), 'all((x.denominator == 1 and x > 0 and int(x) % 2 for x in xs + ys + zs))')
                counts['scalar_complement_pairs'] += 1
                ranks = [(period(w), max(s)) for w, s in ((v, ys), (u, zs))]
                if any((r < (K, M) for r in ranks)):
                    continue
                counts['both_not_strict'] += 1
                both_increase = all((r > (K, M) for r in ranks))
                counts['both_increase'] += both_increase
                if not both_increase:
                    continue
                counts['certificate_attempts'] += 1
                cert = certificate(e, [v, u])
                if cert is None or not all((c['safe'] for c in cert)):
                    continue
                record = dict(tails=tails, K=K, A=A, D=D, E=E, b=b, source=e, source_states=list(map(str, xs)), source_maximum=str(M), starts=starts, bits=bits, complement=comp, targets=[dict(word=w, states=list(map(str, s)), maximum=str(max(s)), period=period(w), certificate=c) for w, s, c in zip([v, u], [ys, zs], cert)])
                examples.append(record)
                out = dict(counts=counts, witnesses=examples)
                (HERE / 'complements.json').write_text(json.dumps(out, indent=2) + '\n')
                print(json.dumps(dict(counts=counts, witness={k: v for k, v in record.items() if k not in ('source_states', 'targets')}, target_maxima=[str(max(ys)), str(max(zs))])))
                return
    (HERE / 'complements.json').write_text(json.dumps(dict(counts=counts, witnesses=examples), indent=2) + '\n')
    print(json.dumps(counts))
if __name__ == '__main__':
    run()
