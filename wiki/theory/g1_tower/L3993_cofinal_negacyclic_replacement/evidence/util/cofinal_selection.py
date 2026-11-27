"""Check the identities used in the cofinal ternary-unit selection proof.

The infinite assertion is proved by multiplicity descent in attack.md;
this script tests its polynomial identities and the actual finite inputs.
"""
from checks import require
from pathlib import Path
from fractions import Fraction as F
import json
from flint import fmpq, fmpq_poly, fmpq_mat, nmod_poly
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)

def substitute(f, k):
    out = [0] * (k * (len(f) - 1) + 1)
    for i, c in enumerate(f):
        out[k * i] = c
    return type(f)(out) if isinstance(f, fmpq_poly) else nmod_poly(out, 3)

def polynomial(x):
    return fmpq_poly([fmpq(F(z).numerator, F(z).denominator) for z in x])

def multiplicity(f):
    require(f, 'f')
    linear = nmod_poly([2, 1], 3)
    n = 0
    while True:
        q, r = divmod(f, linear)
        if r:
            return n
        f = q
        n += 1
qs = {0: [F(1)]}
identities = []
for m in range(1, 13):
    old = qs[m - 1]
    S = sum(old)
    a = F(0)
    new = []
    for c in old:
        a += c
        new.extend([a - S / 2] * 2)
    qs[m] = new
    B = 2 ** m
    q = polynomial(new)
    qold = polynomial(old)
    lhs = fmpq_poly([1, -1]) * q
    rhs = substitute(qold, 2) - polynomial([S / 2] + [0] * (B - 1) + [S / 2])
    require(lhs == rhs, 'lhs == rhs')
    require(new[0] == new[1], 'new[0] == new[1]')
    require(new[0] == (-1) ** (m + 1) * new[1], 'new[0] == (-1) ** (m + 1) * new[1]')
    require(all((new[j] == (-1) ** m * new[B + 1 - j] for j in range(2, B))), 'all((new[j] == (-1) ** m * new[B + 1 - j] for j in range(2, B)))')
    if m % 2 == 0:
        require(new[0] == 0, 'new[0] == 0')
    else:
        require(sum(new) == 2 * new[0], 'sum(new) == 2 * new[0]')
    identities.append(dict(m=m, constant=str(new[0]), sum=str(sum(new)), reciprocity=True))
for m in range(3, 11):
    q = qs[m]
    B = len(q)
    x, y, z, r, s = (qs[j][0] for j in (m, m - 1, m - 2, m + 1, m + 2))
    A = x + y
    delta = y + z
    h = -2 * (x + r)
    k = 2 * (r + s) - F(1, 5)
    R = [[q[2 + i + j] for j in range(3)] + [sum(q) - 2 * sum(q[:i + 2])] for i in range(3)]
    R.append([sum(q) - 2 * sum(q[:i + 2]) for i in range(3)] + [4 * q[0] - (B + 2) * sum(q) + 2 * sum((i * c for i, c in enumerate(q))) - F(1, 5)])
    expected = [[A, A, A + delta, h], [A, A + delta, A + delta, h - 2 * A], [A + delta, A + delta, A + 2 * delta, h - 4 * A], [h, h - 2 * A, h - 4 * A, k]]
    require(R == expected, 'R == expected')
    det = F(str(fmpq_mat([[str(c) for c in row] for row in R]).det()))
    require(det == -delta * (delta * delta * k - delta * (4 * A * A - 8 * A * h) + 16 * A ** 3), 'det == -delta * (delta * delta * k - delta * (4 * A * A - 8 * A * h) + 16 * A ** 3)')
    if m % 2 == 0:
        require(det == y ** 3 * (14 * r - 12 * y + F(1, 5)), 'det == y ** 3 * (14 * r - 12 * y + F(1, 5))')
X = fmpq_poly([0, 1])
D = (1 - X) * (1 - X ** 2)
for B in (2, 4, 8, 16):
    for s in (F(0), F(1), F(2), F(-1, 3)):
        H = lambda n: polynomial([s / 4]) * (1 + X) * (1 + X ** n)
        require(substitute(H(B), 4) - D * H(4 * B) == polynomial([s / 2]) * X ** 2 * (1 + X ** (4 * B)), 'substitute(H(B), 4) - D * H(4 * B) == polynomial([s / 2]) * X ** 2 * (1 + X ** (4 * B))')
actual = []
for m in range(2, 9, 2):
    residues = lambda j: [int(c.numerator) * pow(c.denominator, -1, 3) % 3 for c in qs[j]]
    q = nmod_poly(residues(m), 3)
    q4 = nmod_poly(residues(m + 2), 3)
    S = sum(residues(m)) % 3
    S2 = sum(residues(m + 1)) % 3
    if S2 != -S % 3:
        continue
    if sum(residues(m + 2)) % 3 != S:
        continue
    x = nmod_poly([0, 1], 3)
    d = (1 - x) * (1 - x * x)
    H = lambda B: S * (1 + x) * (1 + x ** B)
    E = q - H(2 ** m)
    E4 = q4 - H(2 ** (m + 2))
    require(substitute(E, 4) == d * E4, 'substitute(E, 4) == d * E4')
    before = multiplicity(E)
    after = multiplicity(E4)
    require(before == after + 2, 'before == after + 2')
    actual.append(dict(m=m, even_sum=S, multiplicity_before=before, multiplicity_after=after))
rows = json.loads((OUTPUT / 'border_jets.json').read_text())
units = [r['m'] for r in rows if r['m'] % 2 == 0 and r['loss'] == 0]
require(all((r['coupled_loss'] == 0 and r['sufficient_certificate'] for r in rows if r['m'] in units)), "all((r['coupled_loss'] == 0 and r['sufficient_certificate'] for r in rows if r['m'] in units))")
out = dict(identities=identities, stationary_stretches=actual, even_unit_examples=units, proof_status='algebra checked; infinite selection uses the written multiplicity proof')
(OUTPUT / 'press_cofinal.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))
