"""Exact finite checks for the all-depth conductor split."""
import importlib.util
from fractions import Fraction as F
from math import comb
from pathlib import Path
OUT = Path(__file__).parent
spec = importlib.util.spec_from_file_location('c', OUT / 'collision_checks.py')
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)

def check():
    rows = []
    for p in (3, 5):
        for B in (10, 30, 4616):
            total = F(0)
            shallow = F(0)
            deep = F(0)
            error = F(0)
            main = F(0)
            K = 0
            while p ** (K + 1) <= B:
                K += 1
            for t in range(13):
                for n in range(1, (1 << t) + 1):
                    xs, odd = c.orbit(n, t, p)
                    P = odd[-1]
                    D = p ** P
                    x = xs[-1]
                    weight = F(D, 1 << t) ** 2
                    count = max(0, 1 + (B - x) // D)
                    total += weight * count
                    if P <= K:
                        shallow += weight * count
                        error += weight * (F(count) - F(B, D))
                    else:
                        need(count == int(x <= B), 'count == int(x <= B)')
                        deep += weight * int(x <= B)
                for P in range(min(t, K) + 1):
                    main += B * F(comb(t, P) * p ** P, 4 ** t)
            need(total == shallow + deep == main + error + deep, 'total == shallow + deep == main + error + deep')
            allowance = sum((F(comb(t, P) * p ** (2 * P), 4 ** t) for t in range(13) for P in range(1, min(t, K) + 1)), F(0))
            need(abs(error) <= allowance, 'abs(error) <= allowance')
            rows.append(dict(p=p, B=B, depth=12, conductor_depth=K, total=str(total), deep=str(deep), shallow_error=str(error)))
    xs, O = c.orbit(27, 59)
    need(xs[45] == 4616 and O[45] == 33 and (3 ** 33 > 4616), 'xs[45] == 4616 and O[45] == 33 and (3 ** 33 > 4616)')
    A = F(3 ** 33, 2 ** 45)
    need(2 ** 45 * 4616 - c.carry([x % 2 for x in xs[:45]])[1] == 3 ** 33 * 27, '2 ** 45 * 4616 - c.carry([x % 2 for x in xs[:45]])[1] == 3 ** 33 * 27')
    twin = []
    for j in range(1, 9):
        bits = [1, 1, 0] * j
        plus, minus = (8 ** j - 5, 5)
        c.check_word(plus, bits, 9 ** j - 5, 3, 1)
        c.check_word(minus, bits, 5, 3, -1)
        need(plus + minus == 8 ** j and 9 ** j - 5 + 5 == 9 ** j, 'plus + minus == 8 ** j and 9 ** j - 5 + 5 == 9 ** j')
        twin.append(dict(j=j, plus_source=plus, plus_endpoint=9 ** j - 5, minus_source=5, minus_endpoint=5))
    counts = {0: 1}
    fair = {}
    for t in range(1, 260):
        following = {}
        for P, number in counts.items():
            for q in (P, P + 1):
                if 3 ** q > 2 ** t:
                    following[q] = following.get(q, 0) + number
        counts = following
        if t in (231, 259):
            fair[t] = F(sum(counts.values()), 2 ** t)
    mu = 115 * fair[259] / fair[231]
    need(57 > mu and (57 - mu) ** 2 > 9 * mu, '57 > mu and (57 - mu) ** 2 > 9 * mu')
    result = dict(finite_split=rows, source27=dict(time=45, endpoint=4616, odd_count=33, clock=str(A), deep=True), twin_controls=twin, fair_model_mu=str(mu), fair_model_counterexample=True)
    return result


def need(ok, message):
    if not ok:
        raise AssertionError(message)
