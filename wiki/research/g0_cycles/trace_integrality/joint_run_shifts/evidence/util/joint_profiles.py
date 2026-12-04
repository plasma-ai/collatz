"""Complete jointly legal sparse profiles and whole-pair full-D certificates."""
from checks import require
import itertools
import json
from math import gcd, lcm
from common import F, Y, HERE, states, prefixes, polynomial, period
import sympy as sp

def run():
    original = sum(([1, 1] + [2] * t for t in (2, 3, 4, 5, 6)), [])
    e = original[3:] + original[:3]
    K, A = (len(e), sum(e))
    D = 2 ** A - 3 ** K
    b = D // 25
    xs = states(e, b)
    S = prefixes(e)
    z = {i for i in range(K) if e[i - 1] == e[i] == 1}
    vh = [int(i in z) for i in range(K)]
    f = [e[i] + vh[(i + 1) % K] - vh[i] for i in range(K)]
    G = sp.Poly(Y ** K - 2 ** A, Y, domain=sp.QQ)
    inv = sp.invert(polynomial(f), G)
    counts = {}
    new_hits = []
    for k in (2, 3):
        c = dict(all_legal=0, separately_legal=0, full_safe=0, separately_full_safe=0, strict=0, new_strict=0, nonbinary_strict=0)
        for support in itertools.combinations(range(1, K), k):
            for signs in itertools.product((-1, 1), repeat=k):
                h = [0] * K
                for j, d in zip(support, signs):
                    h[j] = d
                v = [e[i] + h[(i + 1) % K] - h[i] for i in range(K)]
                if min(v) < 1:
                    continue
                c['all_legal'] += 1
                old = all((d == 1 and e[j] > 1 or (d == -1 and e[j - 1] > 1) for j, d in zip(support, signs)))
                c['separately_legal'] += old
                charge = [0, 0]
                for j, d in zip(support, signs):
                    delta = 2 ** S[j] if d == 1 else -2 ** (S[j] - 1)
                    n = K - 1 - j
                    charge[0] = (charge[0] + delta * pow(8, n, 25)) % 25
                    charge[1] = (charge[1] + (delta * n * pow(3, n - 1, 5) if n else 0)) % 5
                if any(charge):
                    continue
                c['full_safe'] += 1
                c['separately_full_safe'] += old
                ys = states(v, b)
                require(all((y.denominator == 1 and y > 0 and int(y) % 2 for y in ys)), 'all((y.denominator == 1 and y > 0 and int(y) % 2 for y in ys))')
                require(all((3 * ys[i] + b == 2 ** v[i] * ys[(i + 1) % K] for i in range(K))), 'all((3 * ys[i] + b == 2 ** v[i] * ys[(i + 1) % K] for i in range(K)))')
                strict = period(v) > 1 and (period(v), max(ys)) < (K, max(xs))
                c['strict'] += strict
                c['new_strict'] += strict and (not old)
                c['nonbinary_strict'] += strict and max(v) > 2
                if strict and (not old):
                    new_hits.append(dict(support=support, heights=signs, target=v, maximum=str(max(ys)), period=period(v)))
        counts[k] = c
    sparse_new = len(new_hits)
    pair_starts = [i for i in range(1, K - 2) if e[i - 1] == 2 and e[i:i + 2] == [1, 1]]
    require(len(pair_starts) == 5, 'len(pair_starts) == 5')
    chain_counts = dict(legal=0, full_safe=0, strict=0, only_left_safe=0, only_left_strict=0)
    chain_hits = []
    for choices in itertools.product((-1, 0, 1), repeat=len(pair_starts)):
        h = [0] * K
        for p, d in zip(pair_starts, choices):
            if d == -1:
                h[p] = h[p + 1] = -1
            elif d == 1:
                h[p + 1] = h[p + 2] = 1
        v = [e[i] + h[(i + 1) % K] - h[i] for i in range(K)]
        require(min(v) > 0 and max(v) < 3, 'min(v) > 0 and max(v) < 3')
        chain_counts['legal'] += 1
        delta = polynomial(v) - polynomial(e)
        quotient, remainder = sp.div(delta, sp.Poly(Y + 2, Y, domain=sp.QQ))
        require(remainder.is_zero, 'remainder.is_zero')
        safe = int(polynomial(v).eval(8)) % 25 == 0 and int(polynomial(v).diff().eval(3)) % 5 == 0
        require(safe == (int(quotient.eval(3)) % 5 == 0), 'safe == (int(quotient.eval(3)) % 5 == 0)')
        if not safe:
            continue
        chain_counts['full_safe'] += 1
        chain_counts['only_left_safe'] += all((d <= 0 for d in choices))
        ys = states(v, b)
        require(all((y.denominator == 1 and y > 0 and int(y) % 2 for y in ys)), 'all((y.denominator == 1 and y > 0 and int(y) % 2 for y in ys))')
        require(all((3 * ys[i] + b == 2 ** v[i] * ys[(i + 1) % K] for i in range(K))), 'all((3 * ys[i] + b == 2 ** v[i] * ys[(i + 1) % K] for i in range(K)))')
        fq = sp.rem(polynomial(v) * inv, G)
        fc = [F(fq.nth(i)) for i in range(K)]
        fv = sum((c * (-2) ** i for i, c in enumerate(fc))) / 5
        fd = lcm(*(c.denominator for c in fc), fv.denominator)
        require(gcd(fd, D) == 1, 'gcd(fd, D) == 1')
        strict = period(v) > 1 and (period(v), max(ys)) < (K, max(xs))
        if not strict:
            continue
        chain_counts['strict'] += 1
        chain_counts['only_left_strict'] += all((d <= 0 for d in choices))
        support = tuple((i for i in range(K) if h[i]))
        chain_hits.append(dict(choices=choices, support=support, heights=tuple((h[i] for i in support)), target=v, maximum=str(max(ys)), period=period(v)))
    require(chain_hits, 'chain_hits')
    new_hits = chain_hits
    hit = new_hits[0]
    v = hit['target']
    ys = states(v, b)
    q = sp.rem(polynomial(v) * inv, G)
    cs = [F(q.nth(i)) for i in range(K)]
    atminus = sum((c * (-2) ** i for i, c in enumerate(cs))) / 5
    den = lcm(*(c.denominator for c in cs), atminus.denominator)
    require(gcd(den, D) == 1, 'gcd(den, D) == 1')
    U = [F(2 ** (s + t)) for s, t in zip(S, vh)]
    J = [u * ((3 * x - b) / 5 if i in z else (6 * x - b) / 5) for i, (u, x) in enumerate(zip(U, xs))]
    V = [F(0)] * K
    H = [F(0)] * K
    for c in cs:
        V = [a + c * u for a, u in zip(V, U)]
        H = [a + c * j for a, j in zip(H, J)]
        U = U[1:] + [2 ** A * U[0]]
        J = J[1:] + [2 ** A * J[0]]
    require(V == [2 ** s for s in prefixes(v)], 'V == [2 ** s for s in prefixes(v)]')
    require(H == [u * y for u, y in zip(V, ys)], 'H == [u * y for u, y in zip(V, ys)]')
    ones = {i for i, a in enumerate(v) if a == 1}
    contained = [j for j in range(K) if {(i - j) % K for i in z} <= ones]
    covered = set().union(*({(i - j) % K for i in z} for j in contained)) if contained else set()
    hit.update(coefficients=list(map(str, cs)), states=list(map(str, ys)), denominator=str(den), denominator_gcd_D=gcd(den, D), at_minus_two_over_five=str(atminus), negative_coefficients=sum((c < 0 for c in cs)), difference=str(sp.factor((polynomial(v) - polynomial(e)).as_expr())), contained_zero_shifts=contained, outside_every_zero_union=covered != ones)
    out = dict(source=e, b=b, D=D, source_maximum=str(max(xs)), counts=counts, sparse_new_strict=sparse_new, pair_starts=pair_starts, chain_counts=chain_counts, new_strict_count=len(new_hits), witness=hit, new_strict_profiles=[{k: v for k, v in r.items() if k in ('support', 'heights', 'maximum', 'period')} for r in new_hits])
    (HERE / 'joint_profiles.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v for k, v in out.items() if k not in ('witness', 'new_strict_profiles')}))
    print(json.dumps({k: v for k, v in hit.items() if k not in ('coefficients', 'states')}))
if __name__ == '__main__':
    run()
