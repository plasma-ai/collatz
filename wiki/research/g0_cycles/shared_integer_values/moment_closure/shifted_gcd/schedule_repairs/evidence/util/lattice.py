from tools import Checker
CHECKER = Checker(quiet=True)
def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)
from fractions import Fraction
from functools import reduce
from itertools import product
from math import gcd
from pathlib import Path
import json
from defects import close, physical

def core(n):
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n
rows = []
for H, k in ((2, 3), (3, 5), (3, 4), (4, 6), (5, 8), (6, 10), (6, 9)):
    P = (H + 1,) + (1,) * (k - 1)
    rots = [P[i:] + P[:i] for i in range(k)]
    data = [close(w, H) for w in rots]
    a, b, cp, _ = data[0]
    require(b > a and b - a >= 2 ** H - 1, 'b > a and b - a >= 2 ** H - 1')
    cs = [z[2] for z in data]
    require(sorted(cs) == sorted((3 ** (k - 1 - r) * 2 ** r for r in range(k))), 'sorted(cs) == sorted((3 ** (k - 1 - r) * 2 ** r for r in range(k)))')
    require(reduce(gcd, (abs(x - min(cs)) for x in cs)) == 1, 'reduce(gcd, (abs(x - min(cs)) for x in cs)) == 1')
    Q = (1, H + 1) + (1,) * (k - 2)
    cq = close(Q, H)[2]
    require(cp - cq == 3 ** (k - 2) and core(cp - cq) == 1, 'cp - cq == 3 ** (k - 2) and core(cp - cq) == 1')
    require(a + b > 2 ** H - 1, 'a + b > 2 ** H - 1')
    tested = 0
    for length in range(2, 8):
        for bits in product((0, 1), repeat=length):
            if len(set(bits)) < 2:
                continue
            word = tuple((e for bit in bits for e in (P if bit else Q)))
            d, above = physical(word, H)
            require(d >= a + b, 'd >= a + b')
            tested += 1
    rows.append(dict(H=H, k=k, A=a, B=b, M=2 ** H - 1, constant_denominator=b - a, adjacent_C0=1, nonconstant_denominator_floor=a + b, all_rotation_C0=max(cs) - min(cs), finite_words=tested))
require(physical((3, 1, 1, 1, 3, 1), 2)[0] == 59 == 27 + 32, 'physical((3, 1, 1, 1, 3, 1), 2)[0] == 59 == 27 + 32')
p, q = (3, 5)
m = p * q
a, b = (27, 32)
A, B = (a * a, b * b)
coeff = [354 + 81 * (j % p == 0) + 96 * (j % q in (0, 1)) for j in range(m)]
N = sum((c * A ** (m - 1 - j) * B ** j for j, c in enumerate(coeff)))
from math import lcm
D = B ** m - A ** m
F = D // lcm(B ** p - A ** p, B ** q - A ** q)
require(N % F == 0, 'N % F == 0')
require(all((coeff != coeff[r:] + coeff[:r] for r in range(1, m))), 'all((coeff != coeff[r:] + coeff[:r] for r in range(1, m)))')
P = (3, 1, 1)
Q = (1, 3, 1)
word = tuple((e for j in range(m) for block in (P if j % p == 0 else Q, P if j % q in (0, 1) else Q) for e in block))
require(all((len(word) % r or word != word[:r] * (len(word) // r) for r in range(1, len(word)))), 'all((len(word) % r or word != word[:r] * (len(word) // r) for r in range(1, len(word))))')
den, above = physical(word, 2, N)
require(den >= 59 and above, 'den >= 59 and above')
control = dict(positions=[1, 6, 11], channel=1, full_structural_factor_survives=True, least_block_period=m, physical_period=len(word), d=str(den))
print(json.dumps(dict(blocks=rows, three_defect_control=control), indent=2))
(Path(__file__).resolve().parents[1] / 'output' / 'lattice.json').write_text(json.dumps(dict(blocks=rows, three_defect_control=control), indent=2) + '\n')
