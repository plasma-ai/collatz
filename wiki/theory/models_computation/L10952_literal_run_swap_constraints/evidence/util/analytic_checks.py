"""Exact scope tests for the swap and its proposed averaging repair."""
from family import member, S
from pathlib import Path
D = Path(__file__).resolve().parents[1] / 'output'
D.mkdir(exist_ok=True)

def val(n, p):
    if n == 0:
        return 0
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k
import json

def is_power_two(n):
    return int(n > 0 and n & n - 1 == 0)

def main():
    count = 0
    for j in range(1, 61):
        for R in range(1, 61):
            for t in range(3):
                n, theta, psi, y = member(j, R, t)
                x = n
                vs = []
                for i in range(j):
                    z = 3 * x + 1
                    v = val(z, 2)
                    vs.append(v)
                    x = z >> v
                    if not x % 3:
                        raise ValueError('Exact obligation failed: x % 3')
                if not (x == y and vs == [1] * (j - 1) + [2]):
                    raise ValueError('Exact obligation failed: x == y and vs == [1] * (j - 1) + [2]')
                count += 1
    balanced = []
    for j in range(1, 161):
        for R in (1, j, 2 * j):
            candidates = [member(j, R, t) for t in (1, 2, 3)]
            n, theta, psi, y = next((row for row in candidates if row[0] % 3))
            if not (n > 1 and 2 * 3 ** j < psi < 8 * 3 ** j):
                raise ValueError('Exact obligation failed: n > 1 and 2 * 3 ** j < psi < 8 * 3 ** j')
            if not 2 ** (R + 2) - 1 <= theta - 1 < 2 ** (R + 4):
                raise ValueError('Exact obligation failed: 2 ** (R + 2) - 1 <= theta - 1 < 2 ** (R + 4)')
            x = n
            for i in range(j):
                if not (x > 1 and x % 3 and x % 2):
                    raise ValueError('Exact obligation failed: x > 1 and x % 3 and x % 2')
                x = S(x)
            if not x == y:
                raise ValueError('Exact obligation failed: x == y')
            balanced.append(dict(j=j, R=R, source=n, target=y))
    ap = []
    for K in range(4, 16):
        lo, hi = (6 * 2 ** K, 6 * 2 ** (K + 1))
        a = sum((is_power_two(6 * t) for t in range(2 ** K, 2 ** (K + 1))))
        b = sum((is_power_two(n) for n in range(lo, hi)))
        if not (a == 0 and b == 1):
            raise ValueError('Exact obligation failed: a == 0 and b == 1')
        c = sum((1 + (6 * t % 3 == 0) for t in range(2 ** K, 2 ** (K + 1))))
        e = sum((1 + (n % 3 == 0) for n in range(lo, hi)))
        if not (c == 2 * 2 ** K and e == 8 * 2 ** K and (4 * c == e)):
            raise ValueError('Exact obligation failed: c == 2 * 2 ** K and e == 8 * 2 ** K and (4 * c == e)')
        ap.append(dict(K=K, power_two_AP=a, power_two_full=b, positive_AP=c, positive_full=e))
    resets = []
    for h in range(1, 61):
        n = 2 * 3 ** (4 * h) - 1
        y = S(n)
        z = S(y)
        if not y == (3 ** (4 * h + 1) - 1) // 2:
            raise ValueError('Exact obligation failed: y == (3 ** (4 * h + 1) - 1) // 2')
        if not z == (3 ** (4 * h + 2) - 1) // 8:
            raise ValueError('Exact obligation failed: z == (3 ** (4 * h + 2) - 1) // 8')
        before = (val(n + 1, 3), val(2 * n + 1, 3))
        after = (val(z + 1, 3), val(2 * z + 1, 3))
        if not (before == (4 * h, 0) and after == (0, 1)):
            raise ValueError('Exact obligation failed: before == (4 * h, 0) and after == (0, 1)')
        if not (2 * n < 4 * z < 3 * n and n % 3 and y % 3 and z % 3):
            raise ValueError('Exact obligation failed: 2 * n < 4 * z < 3 * n and n % 3 and y % 3 and z % 3')
        resets.append(dict(h=h, source=n, middle=y, target=z, before=before, after=after, length_drop=n.bit_length() - z.bit_length()))
        if h % 4 == 1:
            if not (val(n + 1, 2), val(n - 1, 2)) == (1, 5):
                raise ValueError('Exact obligation failed: (val(n + 1, 2), val(n - 1, 2)) == (1, 5)')
            if not (val(y + 1, 2), val(y - 1, 2)) == (1, 3):
                raise ValueError('Exact obligation failed: (val(y + 1, 2), val(y - 1, 2)) == (1, 3)')
            if not (val(z + 1, 2), val(z - 1, 2)) == (2, 1):
                raise ValueError('Exact obligation failed: (val(z + 1, 2), val(z - 1, 2)) == (2, 1)')
            if not (val(y + 1, 3) == 0 and val(2 * y + 1, 3) == 4 * h + 1):
                raise ValueError('Exact obligation failed: val(y + 1, 3) == 0 and val(2 * y + 1, 3) == 4 * h + 1')
    rare = []
    for L in range(1, 14):
        total = sum((1 + (2 ** L if z == 2 ** L - 1 else 0) for z in range(2 ** L)))
        if not total == 2 ** (L + 1):
            raise ValueError('Exact obligation failed: total == 2 ** (L + 1)')
        rare.append(dict(length=L, total=total, all_ones_value=1 + 2 ** L))
    cycles = [(3, -1, [5, 7, 10]), (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]), (5, 1, [13, 33, 83, 208, 104, 52, 26]), (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    controls = []
    for a, b, cycle in cycles:
        for n, y in zip(cycle, cycle[1:] + cycle[:1]):
            if not ((a * n + b) // 2 if n % 2 else n // 2) == y:
                raise ValueError('Exact obligation failed: ((a * n + b) // 2 if n % 2 else n // 2) == y')
        controls.append(dict(a=a, b=b, cycle=cycle, odd_margin=sum((n % 2 for n in cycle)), telescoping_balance=0))
    out = dict(swap_instances=count, guarded_families=len(balanced), AP_counterexamples=ap, valuation_resets=resets, rare_exponential=rare, controls=controls)
    (D / 'analytic_checks.json').write_text(json.dumps(out, indent=2) + '\n')
    print('PASS', count, 'literal swaps;', len(balanced), 'bounded-tail guarded swaps;', len(ap), 'AP counterexamples;', len(resets), 'signed-clock resets; complete native controls')
if __name__ == '__main__':
    main()
