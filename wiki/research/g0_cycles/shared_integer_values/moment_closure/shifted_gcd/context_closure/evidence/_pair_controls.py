'Small exact falsification tests for the symbolic rational barrier proof.'

from tools import Checker
if 'CHECKER' not in globals():
    CHECKER = Checker(quiet=True)

def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ValueError(message)

from decimal import Decimal as F, getcontext
from random import Random
getcontext().prec = 60
alpha = 8 * F(2).ln() / (F(3).ln() - F(2).ln())

def v2(n):
    return (n & -n).bit_length() - 1

def v3(n):
    a = 0
    while n % 3 == 0:
        n //= 3
        a += 1
    return a
checked = 0
for m in (14, 31, 80):
    rnd = Random(m)
    ts = [11 + rnd.getrandbits(1) for _ in range(m - 1)]
    total = int(m * alpha)
    ts.append(total - sum(ts))
    require(ts[-1] > 12, '_pair_controls.py: exact obligation 23')
    B = total + 8 * m
    den = 2 ** B - 3 ** total
    require(den > 0 and den % 2 and den % 3, '_pair_controls.py: exact obligation 26')
    n = 0
    b = 0
    for t in ts:
        n = 3 ** t * n + 2 ** (t + 5 + b)
        b += t + 8
    first = n
    ns = []
    for t in ts:
        ns.append(n)
        require(v2(n) == t + 5 and n % 3, '_pair_controls.py: exact obligation 34')
        n = (3 ** t * n + den * 2 ** (t + 5)) // 2 ** (t + 8)
    require(n == first, '_pair_controls.py: exact obligation 36')
    for i in range(m):
        for j in range(i + 1, m):
            a = i
            c = j
            two = 0
            while ts[a] == ts[c]:
                two += ts[a] + 8
                a = (a + 1) % m
                c = (c + 1) % m
            two += min(ts[a], ts[c]) + 5
            a = (i - 1) % m
            c = (j - 1) % m
            three = 0
            while ts[a] == ts[c]:
                three += ts[a]
                a = (a - 1) % m
                c = (c - 1) % m
            three += min(ts[a], ts[c])
            diff = abs(ns[i] - ns[j])
            require(diff and (v2(diff), v3(diff)) == (two, three), '_pair_controls.py: exact obligation 48')
            checked += 1
overlaps = 0
for n in range(1, 9):
    for shift in range(1, 6):
        mask = 2 ** n - 1
        equal = sum((s & mask == s >> shift & mask for s in range(2 ** (n + shift))))
        require(equal == 2 ** shift, '_pair_controls.py: exact obligation 56')
        overlaps += 1
for us, es, mult, offset in [((5, 7), (1, 2), 3, -1), ((13, 33, 83), (1, 1, 5), 5, 1), ((23, 37, 29), (1, 2, 2), 3, 5), ((217, 355, 281, 451, 353, 559), (1, 2, 1, 2, 1, 3), 3, 59)]:
    for i, e in enumerate(es):
        require(mult * us[i] + offset == 2 ** e * us[(i + 1) % len(us)], '_pair_controls.py: exact obligation 65')
    for i in range(len(us)):
        for j in range(i + 1, len(us)):
            k = 0
            bits = 0
            while es[(i + k) % len(us)] == es[(j + k) % len(us)]:
                bits += es[(i + k) % len(us)]
                k += 1
                require(k < len(us), '_pair_controls.py: exact obligation 71')
            require((us[i] - us[j]) % 2 ** bits == 0, '_pair_controls.py: exact obligation 72')
            require(abs(us[i] - us[j]) >= 2 ** bits, '_pair_controls.py: exact obligation 73')
