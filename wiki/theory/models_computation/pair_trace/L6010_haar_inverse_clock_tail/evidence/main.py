"""Exact finite guards for the Haar inverse-clock theorem and model comparison.

Run from the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/evidence/main.py

Both modes perform the full check: inverse depth 12 at four rational
thresholds, shared ternary digits, model moment identities, multiplier-five
finiteness inequalities, and the self-inclusion control. Integer/rational
arithmetic, Python standard library and tools; normally below ten seconds.
No output files. The infinite tail theorem requires the written proof.
"""
from fractions import Fraction as F
import sys

from tools import Checker, evidence_parser

def require(p, label):
    if not p:
        raise AssertionError(label)


def affine(w):
    o, c = 0, 0
    for t, bit in enumerate(w):
        if bit:
            o += 1
            c = 3*c + 2**t
    return len(w), o, c


def crossing_words(t, depth):
    """Inverse traversal; (bits, clock, modulus, endpoint residue)."""
    live = [((), F(1), 1, 0)]
    stopped = []
    for _ in range(depth):
        nxt = []
        for bits, c, _, _ in live:
            for bit in (0, 1):
                v = bits + (bit,)
                w = tuple(reversed(v))
                m, p, carry = affine(w)
                mod = 3**p
                residue = (carry * pow(2**m, -1, mod)) % mod
                c2 = c * F(3 if bit else 1, 2)
                row = (v, c2, mod, residue)
                (stopped if c2 >= t else nxt).append(row)
        live = nxt
    return stopped


def verify():
    out = {}
    # First-passage weights form a prefix-free Bernoulli cylinder sum.
    model = []
    for threshold in (F(3, 2), F(2), F(3), F(4)):
        leaves = crossing_words(threshold, 12)
        measure_sum = sum((F(1, row[2]) for row in leaves), F(0))
        tilted_sum = sum((row[1]**2 / row[2] for row in leaves), F(0))
        require(tilted_sum <= 1, 'prefix-free tilted measure')
        require(measure_sum <= 1/threshold**2, 'first-crossing Haar union bound')
        # Compute the UNION of the full-conductor cylinders exactly.
        mod = max(row[2] for row in leaves)
        covered = bytearray(mod)
        for _, _, divisor, residue in leaves:
            for z in range(residue, mod, divisor):
                covered[z] = 1
        mu = F(sum(covered), mod)
        require(mu <= measure_sum, 'overlapping cylinder union')
        model.append({'threshold': str(threshold), 'inverse_depth': 12,
                      'crossings': len(leaves), 'union': str(mu),
                      'sum_measures': str(measure_sum), 'tilted_mass': str(tilted_sum)})
    out['first_crossing'] = model

    # The two inverse siblings at the same root do not receive independent digits.
    pairs = []
    for a in range(3):
        z = 2+3*a
        v0, v2 = (2*z-1)//3, (8*z-1)//3
        require((v2-v0) % 3 == 1, 'shared-conductor correlation')
        pairs.append([v0 % 3, v2 % 3])
    require(len(set(map(tuple, pairs))) == 3, 'three pairs, not nine')
    out['correlated_skeleton_children'] = pairs

    # Regenerative independent model: offspring weights 1/4 and R,
    # with R = 0, 3/4, 3/2 equiprobable.
    m2 = F(1,4)**2 + (F(3,4)**2+F(3,2)**2)/3
    m4 = F(1,4)**4 + (F(3,4)**4+F(3,2)**4)/3
    require(m2 == 1 and m4 == F(115,64), 'exact skeleton moments')
    require(F(5,34)*(m4-1) == F(15,128), 'second moment supersolution')
    require(F(4,9) > F(5,34), 'nonnegative boundary on [2/3,1]')
    require(3**15 > 2**20, 'positive tilted logarithmic drift')
    out['independent_model_moments'] = [str(m2), str(m4)]

    # q=5: m(2/3) < 1. Let c=5^(1/3)>41/24; then
    # (1+1/c)^3 < (65/41)^3 < 4.
    require(41**3 < 5*24**3, 'lower bound for cube root of five')
    require(65**3 < 4*41**3, 'q=5 subcritical two-thirds moment')
    out['five_multiplier_finiteness_certificates'] = [41**3, 5*24**3, 65**3, 4*41**3]

    # Self-inclusion can force an apparent matching ratio of one.
    population = range(12)
    marks = {1, 4, 7, 10}
    ratios = []
    for mod in (1, 3, 9, 27):
        expected = F(0)
        for z in marks:
            cell = [u for u in population if u % mod == z % mod]
            expected += F(sum(u in marks for u in cell), len(cell))
        ratios.append(F(4)/expected)
    require(ratios[0] == 3 and ratios[-1] == 1, 'self-inclusion control')
    out['self_inclusion'] = ratios
    expected_unions = [F(280,729), F(329,2187), F(386,6561), F(523,19683)]
    expected_sums = [F(2602,6561), F(116,729), F(415,6561), F(583,19683)]
    require([F(row['union']) for row in model] == expected_unions, 'exact union witnesses')
    require([F(row['sum_measures']) for row in model] == expected_sums, 'exact overlap witnesses')
    return out


def main():
    evidence_parser('Full exact model screens in both modes.').parse_args()
    checker = Checker()
    for name in verify():
        checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
