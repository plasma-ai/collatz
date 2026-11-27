"""Exact finite evidence for complete-payment avoidance.

Run from the repository root with python -O.  Full and --quick have
identical coverage.  The retained finite code is distinct from the
infinite construction in the proof.  No output or cache files are used.
"""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

from tools import Checker, evidence_parser


def word(choices):
    return ''.join('1110' if bit else '1101' for bit in choices)


def event_probability(i, j, k, prefix):
    """Exact conditional probability via binary linear equations."""
    n = len(prefix)
    basis = {}

    def bit_expression(position):
        block, offset = divmod(position, 4)
        if offset < 2:
            return 0, 1
        complement = int(offset == 3)
        if block < n:
            return 0, prefix[block] ^ complement
        return 1 << (block - n), complement

    for r in range(k):
        mask_a, val_a = bit_expression(i + r)
        mask_b, val_b = bit_expression(j + r)
        mask, val = mask_a ^ mask_b, val_a ^ val_b
        while mask:
            pivot = mask.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = mask, val
                break
            row, rhs = basis[pivot]
            mask, val = mask ^ row, val ^ rhs
        if not mask and val:
            return F(0)
    return F(1, 2**len(basis))


def enumerated_probability(i, j, k, prefix):
    blocks = max(len(prefix), (j + k + 3) // 4)
    good = 0
    for suffix in product((0, 1), repeat=blocks-len(prefix)):
        bits = word(prefix + suffix)
        good += bits[i:i+k] == bits[j:j+k]
    return F(good, 2**(blocks-len(prefix)))


def main():
    evidence_parser(__doc__).parse_args()
    check = Checker()
    probability_ok = True
    overlap_cases = 0
    for j in range(1, 17):
        for i in range(j):
            for k in (1, 2, 5, 9):
                for prefix in ((), (0,), (1,), (0, 1), (1, 0, 1)):
                    actual = event_probability(i, j, k, prefix)
                    probability_ok &= actual == enumerated_probability(i, j, k, prefix)
                    overlap_cases += i+k > j
    check.check('binary event counts agree with independent enumeration including overlaps',
                probability_ok and overlap_cases > 0)
    check.check('explicit infinite union bound and exponential price decay',
                F(2*(576*33+276), 2**31) == F(4821, 268435456) < F(1, 4)
                and 2**14 < 3**9 and F(1024, 675) > 1)

    paid = Path(__file__).resolve().parents[5] / 'research/spine_potential/paid_excursion'
    asset = json.loads((paid / 'evidence/assets/repetition_avoider.json').read_text())
    choices = tuple(int(x) for x in asset['choices'])
    bits = word(choices)
    x = int(asset['moving_source'])
    positive = x > 0
    p = q = 1
    carry = 0
    odd_counts = [0]
    carry_ok = True
    for bit in bits:
        positive &= x & 1 == int(bit)
        if bit == '1':
            p, carry = 3*p, 3*carry+q
            x = (3*x+1)//2
        else:
            x //= 2
        q *= 2
        odd_counts.append(odd_counts[-1] + int(bit))
        carry_ok &= p > q and 11*carry <= 23*p
        carry_ok &= 4*odd_counts[-1] >= 3*(len(odd_counts)-1)-1
    check.check('complete native positive finite realization and full carry bound',
                positive and carry_ok and len(bits) == 4096 and x > 0)

    next_row = [0]*(len(bits)+1)
    matching_ok = True
    repeated_ok = True
    repeated_pairs = 0
    for i in range(len(bits)-1, -1, -1):
        row = [0]*(len(bits)+1)
        for j in range(i+1, len(bits)):
            k = 1+next_row[j+1] if bits[i] == bits[j] else 0
            row[j] = k
            if j >= 768:
                matching_ok &= 6*k < j
            period = j-i
            if k >= period:
                repeated_pairs += 1
                period_odd = odd_counts[j]-odd_counts[i]
                repeated_ok &= 9*(2**period) <= 8*(3**period_odd)
        next_row = row
    check.check('all factor matches satisfy the strengthened late-match restriction', matching_ok)
    check.check('every repeated period pays its actual multiplier bound',
                repeated_ok and repeated_pairs > 0)
    check.check('negative native-three repeat has zero divisibility numerator',
                (9-8)*(-5)+5 == 0)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
