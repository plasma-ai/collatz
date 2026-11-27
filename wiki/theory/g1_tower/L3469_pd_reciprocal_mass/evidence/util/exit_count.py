import sys
from pathlib import Path

AREA = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(AREA / 'L3468_parity_cylinder_reciprocal_bound/evidence/util'))

from tools import Checker

CHECKER = Checker(quiet=True)


def ck(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


"""Exact checks for reverse cylinders at pd exits; no orbit existence claim."""
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from depth_count import accepted, counts, word

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)


def affine(bits, a=3, b=1):
    """T_word(n) = (a**S * n + C) / 2**len(word)."""
    mult = 1
    const = 0
    for t, bit in enumerate(bits):
        if bit:
            mult *= a
            const = a * const + b * 2**t
    return (mult, const)


def main():
    lam, q, V = (F(65, 64), F(63, 64), 600)
    ck((lam - 1) ** 2 * lam ** (V - 1) >= 1, '(lam - 1) ** 2 * lam ** (V - 1) >= 1')
    ck(F(27, 32) * lam**5 < q**5 < 1, 'F(27, 32) * lam ** 5 < q ** 5 < 1')
    for ell, count in enumerate(counts(V, 1500), 1):
        ck(count <= lam ** (ell - 1), 'count <= lam ** (ell - 1)')
    masks = []
    for depth in [2, 3, 4]:
        for ell in range(1, 16):
            z = F(0)
            used = 0
            for mask in product((0, 1), repeat=ell):
                if not accepted(mask, depth):
                    continue
                forced = sum(mask)
                if 5 * forced < 2 * ell:
                    continue
                term = F(1, 2) ** forced * F(3, 2) ** (ell - forced)
                z += term
                used += 1
                ck(term**5 <= F(27, 32) ** ell, 'term ** 5 <= F(27, 32) ** ell')
            ck(
                z**5 <= counts(depth, ell)[-1] ** 5 * F(27, 32) ** ell,
                'z ** 5 <= counts(depth, ell)[-1] ** 5 * F(27, 32) ** ell',
            )
            masks.append(
                dict(
                    depth=depth,
                    length=ell,
                    marked_masks=used,
                    partition=[z.numerator, z.denominator],
                )
            )
    cylinders = []
    for a, b in [(3, 1), (3, -1), (5, 1)]:
        for ell in range(1, 11):
            for bits in product((0, 1), repeat=ell):
                mult, const = affine(bits, a, b)
                n = -const * pow(mult, -1, 2**ell) % 2**ell
                n += 2**ell
                ck(word(n, ell, a, b) == bits, 'word(n, ell, a, b) == bits')
                numer = mult * n + const
                ck(numer % 2**ell == 0, 'numer % 2 ** ell == 0')
                y = numer // 2**ell
                residue = const * pow(2**ell, -1, mult) % mult if mult > 1 else 0
                ck(y % mult == residue, 'y % mult == residue')
            cylinders.append(dict(multiplier=a, offset=b, length=ell))
    result = dict(
        depth=V,
        lambda_fraction=[65, 64],
        q_fraction=[63, 64],
        word_growth_fraction=[63, 32],
        masks=masks,
        cylinders=cylinders,
    )
    (HERE / 'exit_count.json').write_text(json.dumps(result, indent=2) + '\n')
    print(
        'Reverse-cylinder identities checked for all words through length 10 on three controls; exact depth-600 growth bound passed.'
    )
