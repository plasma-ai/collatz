"Targeted first test: bounded-letter replacement for the giant jump.\n\nThe tested statistic includes all pairs in a fixed valley neighborhood, plus\nevery phase's actual depth-one CRT floor. It is not a full all-pair certificate.\n"

from tools import Checker
if 'CHECKER' not in globals():
    CHECKER = Checker(quiet=True)

def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ValueError(message)

from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from random import Random
from math import gcd
from pathlib import Path
import json
getcontext().prec = 60
beta = (39 * D(2).ln() - 23 * D(3).ln()) / (29 * D(3).ln() - 45 * D(2).ln())
pm2, qm2, pm1, qm1 = (0, 1, 1, 0)
x = beta
pairs = []
for depth in range(20):
    a = int(x)
    p, q = (a * pm1 + pm2, a * qm1 + qm2)
    if q > 2000:
        break
    if q > 1 and D(p) < beta * q:
        pairs.append((q, p))
    pm2, qm2, pm1, qm1 = (pm1, qm1, p, q)
    x = 1 / (x - a)

def v2(n):
    return (n & -n).bit_length() - 1

def v3(n):
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k

def floor(t):
    mod = 3 ** 11
    a = pow(2, -t - 8, mod)
    b = -pow(3, -t, 8) % 8
    return a + mod * ((b - a) * pow(mod, -1, 8) % 8)
results = []
for nd, nu in pairs:
    down_rng, up_rng = (Random(611), Random(612))
    down = [(11, 12) if down_rng.getrandbits(1) else (12, 11) for _ in range(nd)]
    up = [(14, 15) if up_rng.getrandbits(1) else (15, 14) for _ in range(nu)]
    word = [t for block in reversed(down) for t in block]
    word.extend((t for block in up for t in block))
    T = sum(word)
    B = T + 8 * len(word)
    den = 2 ** B - 3 ** T
    require(den > 0, '_two_arm.py: exact obligation 54')
    n = 0
    b = 0
    for t in word:
        n = 3 ** t * n + 2 ** (t + 5 + b)
        b += t + 8
    initial = n
    phases = []
    for t in word:
        require(v2(n) == t + 5, '_two_arm.py: exact obligation 61')
        phases.append(n)
        raw = 3 ** t * n + den * 2 ** (t + 5)
        require(raw % 2 ** (t + 8) == 0, '_two_arm.py: exact obligation 64')
        n = raw // 2 ** (t + 8)
    require(n == initial, '_two_arm.py: exact obligation 66')
    valley = 2 * nd
    require(phases[valley] == min(phases), '_two_arm.py: exact obligation 68')
    local = max((F(den * 2 ** (t + 5) * floor(t), n) for t, n in zip(word, phases)))
    selected = sorted(set(((valley + i) % len(word) for i in range(-48, 49))))
    worst = F(0)
    where = None
    for ii, i in enumerate(selected):
        for j in selected[ii + 1:]:
            diff = abs(phases[i] - phases[j])
            require(diff, '_two_arm.py: exact obligation 76')
            ratio = F(den * 2 ** v2(diff) * 3 ** v3(diff), diff)
            if ratio > worst:
                worst = ratio
                where = [i - valley, j - valley, v2(diff), v3(diff)]
    require(local > 1 and worst > 1, 'both proposed relaxations fail exactly')
    results.append({'down_blocks': nd, 'up_blocks': nu, 'm': len(word), 'minimum': float(F(phases[valley], den)), 'full_local_floor_scale_required': float(local), 'valley_pair_scale_required': float(worst), 'worst_pair': where, 'raw_denominator_bits': den.bit_length(), 'raw_gcd_bits': gcd(initial, den).bit_length()})
