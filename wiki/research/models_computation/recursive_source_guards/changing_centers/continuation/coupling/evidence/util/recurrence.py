from collections import defaultdict
from fractions import Fraction as F
from .common import need, update
step = update

def v2(n):
    need('nonzero valuation input', n != 0)
    n = abs(n)
    return (n & -n).bit_length() - 1

def main():
    out = {}
    checks = 0
    for e in range(-6, 7):
        u, v = (3 ** max(-e, 0), 3 ** max(e, 0))
        for c in range(-20, 21):
            frontier = {c: 1}
            for n in range(1, 13):
                new = defaultdict(int)
                for cc, count in frontier.items():
                    if cc % 2 == 0:
                        for p in (0, 1):
                            ee, cn, _ = step(e, cc, p)
                            need('ee == e', ee == e)
                            new[cn] += count
                frontier = new
                s = min(n, v2(v - u)) if e else n
                expected = 1 << s if c % (1 << s) == 0 else 0
                need('sum(frontier.values()) == expected', sum(frontier.values()) == expected)
                checks += 1
    out['holding_time_counts'] = checks
    for e in range(-40, 41):
        u, v = (3 ** max(-e, 0), 3 ** max(e, 0))
        a0 = F(3 * (u + v), 2 * (u + 3 * v))
        a1 = F(3 * (u + v), 2 * (3 * u + v))
        s = F((u + v) ** 2, (u + 3 * v) * (3 * u + v))
        need('a0 + a1 == 6 * s and a0 * a1 == F(9, 4) * s and (s <= F(1, 3))', a0 + a1 == 6 * s and a0 * a1 == F(9, 4) * s and (s <= F(1, 3)))
    L = 256
    ratio = F(L + 1, L) ** 4
    delta = 1 - F(31, 32) * ratio
    need('delta > 0 and ratio < 2', delta > 0 and ratio < 2)
    threshold = (L ** 3 + 10) / delta
    out['lyapunov_constants'] = dict(L=L, ratio=str(ratio), delta=str(delta), finite_box_W_threshold=str(threshold))
    need('holding word count coverage', checks == 6396)
    need('exact delta', delta == F(2202371041, 137438953472))
    print('holding-word counts and Lyapunov constants checked')
