from tools import Checker
CHECKER = Checker(quiet=True)
def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)
from itertools import product
from math import gcd
from pathlib import Path
import json

def val(n, p):
    require(n > 0, 'n > 0')
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def inspect(H, k, letters):
    A, B = (3 ** k, 2 ** (k + H))
    D0 = B - A
    require(D0 > 0, 'D0 > 0')
    cs = [3 ** (k - 1 - r) * 2 ** r for r in range(k)]
    P = Q = 1
    N = 0
    for r in letters:
        N = A * N + Q * cs[r]
        P *= A
        Q *= B
    g = gcd(Q - P, N)
    d = (Q - P) // g
    U = N // g
    start = U
    cmax = max((cs[r] for r in letters))
    nonconstant = len(set(letters)) > 1
    hit = False
    for j, r in enumerate(letters):
        require(val(U, 2) == r, 'val(U, 2) == r')
        require((A * U + d * cs[r]) % B == 0, '(A * U + d * cs[r]) % B == 0')
        following = (A * U + d * cs[r]) // B
        require(val(following, 3) == k - 1 - r, 'val(following, 3) == k - 1 - r')
        require(D0 * U <= d * cmax, 'D0 * U <= d * cmax')
        if nonconstant:
            require(D0 * U < d * cmax, 'D0 * U < d * cmax')
        if cs[r] == cmax:
            require(following >= cmax, 'following >= cmax')
            hit = True
        U = following
    require(U == start and hit, 'U == start and hit')
    require(d > D0 if nonconstant else d == D0, 'd > D0 if nonconstant else d == D0')
    return d
rows = []
for H, k in ((2, 3), (3, 5), (3, 4), (4, 6), (5, 8), (6, 10), (6, 9)):
    constant = mixed = 0
    least = None
    for m in range(1, 5):
        for letters in product(range(k), repeat=m):
            d = inspect(H, k, letters)
            if len(set(letters)) == 1:
                constant += 1
            else:
                mixed += 1
                if least is None or d < least[0]:
                    least = (d, letters)
    rows.append(dict(H=H, k=k, D0=2 ** (k + H) - 3 ** k, constants=constant, mixed=mixed, least_mixed=least))
    print(json.dumps(rows[-1]), flush=True)
u = (169, 32, 48, 72, 108, 162, 243)
for x, y, e in zip(u, u[1:], (4, 1, 1, 1, 1, 1)):
    require(2 ** e * y == 3 * x + 5 * ((2 ** (e - 1) - 1) // 7), '2 ** e * y == 3 * x + 5 * ((2 ** (e - 1) - 1) // 7)')
(Path(__file__).resolve().parents[1] / 'output' / 'rotations.json').write_text(json.dumps(rows, indent=2) + '\n')
