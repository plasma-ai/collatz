"""First test of exact geometric-gap pruning for one resonant exit family.

This tests a replacement for the crude universal 2^41 bound. It is not the
whole finite R2 completion. All allowed increasing defect-position sets,
including defects escaping to infinity, are covered by rational intervals.
"""
from tools import Checker
_CHECKER = Checker(quiet=True)

def require(condition, message):
    if not _CHECKER.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))
import json
from fractions import Fraction as Q
from pathlib import Path
BASE = Path(__file__).resolve().parents[1] / 'output'

def separation(target, k, limit=200000):
    t = Q(2, 3)
    coeff = [2 * 4 ** i for i in range(k)]
    count = 0
    minimum = None
    maxpos = 0

    def save(gap):
        nonlocal minimum
        require(gap > 0, 'gap > 0')
        minimum = gap if minimum is None else min(minimum, gap)

    def tail(i, p):
        return sum((coeff[j] * t ** (p + j - i) for j in range(i, k)))

    def visit(i, p, partial):
        nonlocal count, maxpos
        count += 1
        if count > limit:
            raise RuntimeError('node cap; not a certificate')
        if i == k:
            save(abs(target - partial))
            return
        if target < partial:
            save(partial - target)
            return
        require(target != partial, 'target != partial')
        while True:
            hi = partial + tail(i, p)
            if hi < target:
                save(target - hi)
                return
            lo = partial + coeff[i] * t ** p
            upper = lo + tail(i + 1, p + 1)
            maxpos = max(maxpos, p)
            if target < lo:
                save(lo - target)
            elif target > upper:
                save(target - upper)
            else:
                visit(i + 1, p + 1, lo)
            p += 1
    visit(0, 0, Q(1))
    return (minimum, count, maxpos)

def main():
    p = 2 ** 18
    D = p - 1
    M = (p * Q(3, 2) ** 31 - 1) / D
    U = Q(3, 2) ** (-18) / 4 ** 5
    V = Q(9, 32)
    H = Q(3, 4)
    target = V / (M * U)
    eps = H / (M * U)
    delta, nodes, maxpos = separation(target, 5)
    L = 0
    error = abs(eps)
    while error >= delta:
        L += 1
        error *= Q(2, 3)
    result = dict(family='AB=1^31, exit=3, q=12, k_A=5', nodes=nodes, max_position=maxpos, positive_gap=str(delta), excluded_loop_lengths_from=L, source_minimum_L=35, whole_family_excluded=L <= 35)
    require(result['whole_family_excluded'], "result['whole_family_excluded']")
    (BASE / 'r2_gap_prune.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result))
if __name__ == '__main__':
    main()
