"""Fixed-count maximum minimizer and forcing-preserving mixing controls."""

from fractions import Fraction
from itertools import combinations
import json
import math
from prefix_mixing import HERE, prefixes, numerators, primitive, canon
from common import need
from span_repair import compositions


def mechanical(K, A, upper=False):
    f = (lambda t: (A * t + K - 1) // K) if upper else lambda t: A * t // K
    return tuple((f(t + 1) - f(t) for t in range(K)))


checks = 0
for K in range(2, 9):
    for A in range(K + 1, 2 * K):
        if 2**A <= 3**K:
            continue
        lower = mechanical(K, A)
        upper = mechanical(K, A, True)
        D, cm = numerators(upper)
        need(cm[0] == max(cm), 'cm[0] == max(cm)')
        need(canon(upper) == canon(lower), 'canon(upper) == canon(lower)')
        for w in compositions(A, K):
            _, cs = numerators(w)
            ps = prefixes(w, 0)
            j = min(range(K), key=lambda t: K * ps[t] - A * t)
            pj = prefixes(w, j)
            need(
                all((K * pj[t] >= A * t for t in range(K + 1))),
                'all((K * pj[t] >= A * t for t in range(K + 1)))',
            )
            need(
                cs[j] >= cm[0] and max(cs) >= cm[0],
                'cs[j] >= cm[0] and max(cs) >= cm[0]',
            )
            need(
                (max(cs) == cm[0]) == (canon(w) == canon(lower)),
                '(max(cs) == cm[0]) == (canon(w) == canon(lower))',
            )
            checks += 1
K, A = (15601, 24727)
w = mechanical(K, A)
D, cs = numerators(w)
need(
    math.gcd(K, A) == 1 and math.gcd(D, cs[0]) == 1,
    'math.gcd(K, A) == 1 and math.gcd(D, cs[0]) == 1',
)
need(min(cs) // D >= 330750, 'min(cs) // D >= 330750')
large = dict(
    K=K,
    A=A,
    g=1,
    floor_min=min(cs) // D,
    floor_max=max(cs) // D,
    original_period=K,
    ordinary_conductor_bits=D.bit_length(),
)
(HERE / 'minimax_word.json').write_text(json.dumps(dict(word=w)))
controls = []
for mult, force, xs in [
    (3, 1, [1]),
    (3, -1, [5, 7]),
    (3, -1, [17, 25, 37, 55, 41, 61, 91]),
    (5, 1, [13, 33, 83]),
    (5, 1, [17, 43, 27]),
]:
    w = []
    for i, x in enumerate(xs):
        z = mult * x + force
        a = (z & -z).bit_length() - 1
        need(z >> a == xs[(i + 1) % len(xs)], 'z >> a == xs[(i + 1) % len(xs)]')
        w.append(a)
    K = len(w)
    D, cs = numerators(w, mult)
    need(
        all((force * c == D * x for c, x in zip(cs, xs))),
        'all((force * c == D * x for c, x in zip(cs, xs)))',
    )
    ps = [prefixes(w, i) for i in range(K)]
    returns = []
    for i in range(K):
        for j in range(K):
            if i == j:
                continue
            diffs = [ps[j][t] - ps[i][t] for t in range(K + 1)]
            distinct = set(diffs)
            if len(distinct) != 2 or min(distinct) != 0:
                continue
            d = max(distinct)
            for h in range(1, d):
                den = 2**d - 1
                u = 2**d - 2**h
                v = 2**h - 1
                common = math.gcd(den, math.gcd(u, v))
                den //= common
                u //= common
                v //= common
                B = [ps[i][t] + h * diffs[t] // d for t in range(K + 1)]
                b = [B[t + 1] - B[t] for t in range(K)]
                if min(b) < 1:
                    continue
                Dt, ct = numerators(b, mult)
                need(
                    D == Dt and den * ct[0] == u * cs[i] + v * cs[j],
                    'D == Dt and den * ct[0] == u * cs[i] + v * cs[j]',
                )
                if math.gcd(den, abs(D)) != 1:
                    continue
                need(
                    all((force * c % D == 0 for c in ct)),
                    'all((force * c % D == 0 for c in ct))',
                )
                ys = [force * c // D for c in ct]
                need(
                    all((y > 0 and y % 2 for y in ys)),
                    'all((y > 0 and y % 2 for y in ys))',
                )
                need(max(ys) < max(xs), 'max(ys) < max(xs)')
                for t, a in enumerate(b):
                    need(
                        mult * ys[t] + force == 2**a * ys[(t + 1) % K],
                        'mult * ys[t] + force == 2 ** a * ys[(t + 1) % K]',
                    )
                returns.append(
                    dict(
                        phases=[i, j],
                        coefficients=[u, v],
                        denominator=den,
                        target=b,
                        states=ys,
                        primitive=len(primitive(b)),
                    )
                )
    controls.append(
        dict(multiplier=mult, forcing=force, source=xs, convex_returns=returns)
    )
result = dict(
    exhaustive_small_words=checks, large_fixed_count_minimax=large, controls=controls
)
(HERE / 'minimax.json').write_text(json.dumps(result, indent=2))
print(json.dumps(result), flush=True)
