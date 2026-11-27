"""Exact source-row binomial law and counterexamples; bounded first tests.

Exact integer and rational arithmetic. Disposable output is not an
independent verification record.
"""

import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
from tools import Checker

CHECKER = Checker()
ROOT = HERE / "output"
ASSETS = HERE / "assets"
ROOT.mkdir(parents=True, exist_ok=True)


def require(value, message):
    if not CHECKER.check(message, bool(value)):
        raise SystemExit(1)


def compositions(A, K):
    for cuts in itertools.combinations(range(1, A), K - 1):
        edges = (0,) + cuts + (A,)
        yield tuple(edges[i + 1] - edges[i] for i in range(K))


def rho(e, m=3):
    s, r = 0, F(0)
    for i, a in enumerate(e):
        r += F(2) ** s * m ** (len(e) - 1 - i)
        s += a
    return r


def states(e, m, b):
    D = 2 ** sum(e) - m ** len(e)
    return tuple(F(b) * rho(e[i:] + e[:i], m) / D for i in range(len(e)))


def windows(e, sigma):
    return [sum(e[(i - sigma + j) % len(e)] for j in range(sigma))
            for i in range(len(e))]


def source_law(e, x, sigma, t):
    W = windows(e, sigma)
    values = sorted(set(W))
    require(len(values) == 2, "two windows required")
    w, hi = values
    g = hi - w
    h = 2 ** g - 1
    v = tuple(F(e[i]) - F(t, g) * (e[i] - e[(i - sigma) % len(e)])
              for i in range(len(e)))
    require(all(a.denominator == 1 for a in v), "letter integrality")
    y = []
    for i in range(len(e)):
        previous = x[(i - sigma) % len(e)]
        c = F(2) ** (g - t) - 1 if W[i] == w else 2 ** g - F(2) ** t
        y.append(previous + c * (x[i] - previous) / h)
    return tuple(int(a) for a in v), tuple(y)


def census(m, Kmax, span):
    ans = dict(m=m, sources=0, predictions=0, admitted=0, extra=0,
               full_prime_power_examples=[], noncoprime=0, failures=0)
    for K in range(2, Kmax + 1):
        lo, hi = span(K)
        for A in range(lo, hi + 1):
            D = 2 ** A - m ** K
            for e in compositions(A, K):
                if any(e >= e[j:] + e[:j] for j in range(1, K)):
                    continue
                G = math.gcd(abs(D), int(rho(e, m)))
                b = D // G
                x = states(e, m, b)
                require(all(z.denominator == 1 and z > 0 for z in x), "source")
                ans["sources"] += 1
                for sigma in range(1, K):
                    values = sorted(set(windows(e, sigma)))
                    if len(values) != 2:
                        continue
                    g = values[1] - values[0]
                    for t in range(1, g):
                        v, y = source_law(e, x, sigma, t)
                        h = (2 ** g - 1) // (2 ** math.gcd(g, t) - 1)
                        divides = all((x[i] - x[(i - sigma) % K]) % h == 0
                                      for i in range(K))
                        require(y == states(v, m, b), "literal state formula")
                        require(all(m * y[i] + b == 2 ** v[i] * y[(i+1) % K]
                                    for i in range(K)), "closing row")
                        integral = all(z.denominator == 1 for z in y)
                        require(divides == integral, "full-prime-power iff")
                        require(max(y) < max(x) and min(v) > 0, "strict descent")
                        unit = math.gcd(h, G) == 1
                        require(not unit or integral, "old unit certificate")
                        ans["predictions"] += 1
                        ans["admitted"] += integral
                        ans["noncoprime"] += math.gcd(K, A) > 1
                        if integral and not unit:
                            ans["extra"] += 1
                            if len(ans["full_prime_power_examples"]) < 6:
                                ans["full_prime_power_examples"].append(
                                    dict(e=e, x=x, b=b, G=G, sigma=sigma,
                                         g=g, t=t, h=h, v=v, y=y))
    return ans


def multiply(a, b, twist):
    K = len(a)
    out = [F(0)] * K
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[(i + j) % K] += x * y * (twist if i+j >= K else 1)
    return out


def cofactor_test(e, m, b):
    K, A = len(e), sum(e)
    x = states(e, m, b)
    p, H, s = [F(0)] * K, [F(0)] * K, 0
    for i in range(K):
        p[K - 1 - i] = F(2) ** s
        H[K - 1 - i] = x[i] * F(2) ** s
        s += e[i]
    theta = [F(-m), F(1)] + [F(0)] * (K - 2)
    require(multiply(theta, H, 2 ** A) == [b*z for z in p], "cofactor identity")
    return dict(e=e, m=m, b=b, x=x, H=H, gcd=math.gcd(K, A))


def three_point_test(bound=8):
    total = 0
    for r, s in itertools.combinations(range(1, bound + 1), 2):
        for u, v in itertools.combinations(range(1, bound + 1), 2):
            lhs = F(2 ** s - 1, 2 ** r - 1)
            inc = F(2 ** v - 1, 2 ** u - 1)
            dec = (1 - F(2) ** (-v)) / (1 - F(2) ** (-u))
            require((lhs == inc) == ((r, s) == (u, v)), "positive-slope lemma")
            require(lhs != dec, "negative-slope lemma")
            total += 1
    return total


def run():
    e, v, G = (1, 3), (2, 2), 5
    require(rho(e) % G == 0 and rho(v) % G != 0, "missing-hypothesis witness")
    out = {"missing_D_hypothesis": dict(e=e, v=v, G=G, D=7, rho_e=rho(e),
                                       rho_v=rho(v)),
           "three_point_tests": three_point_test()}
    out["censuses"] = [census(3, 7, lambda K: (K, 2*K+1)),
                         census(5, 5, lambda K: (2*K, 3*K))]
    controls = [((1, 2), 3, -1), ((1, 1, 1, 2, 1, 1, 4), 3, -1),
                ((1, 4), 5, 1), ((1, 3, 3), 5, 1), ((1, 1, 5), 5, 1),
                ((1, 2), 3, 1), ((1, 1, 1, 2, 1, 1, 4), 3, 1),
                ((1, 2) * 3, 3, -1), ((1, 1, 3), 3, 5)]
    out["cofactor_controls"] = [cofactor_test(*c) for c in controls]
    pp_e = (1,1,7)
    pp_x = states(pp_e,5,129)
    pp_v,pp_y = source_law(pp_e,pp_x,1,3)
    differences = [pp_x[i]-pp_x[(i-1)%3] for i in range(3)]
    require(all(z % 3 == 0 for z in differences)
            and any(z % 9 for z in differences), "prime-power control")
    require(any(z.denominator != 1 for z in pp_y),"first-order false positive")
    out["prime_power_rejection"] = dict(e=pp_e,x=pp_x,b=129,m=5,g=6,t=3,
                                        h=9,differences=differences,v=pp_v,y=pp_y)
    # RLT preserves A/K even after repetition: the genuine minus descent
    # cannot be placed in a common equal-density rotation cell.
    require(11 * 2 != 3 * 7, "cross-density exclusion")
    out["cross_density_control"] = dict(source=(7, 11), target=(2, 3),
                                         determinant=11*2-3*7)
    path = ROOT / "binomial.json"
    path.write_text(json.dumps(out, indent=2, default=str) + "\n")
    print(json.dumps({k:v for k,v in out.items() if k != "cofactor_controls"},
                     indent=2, default=str))


if __name__ == "__main__":
    run()
