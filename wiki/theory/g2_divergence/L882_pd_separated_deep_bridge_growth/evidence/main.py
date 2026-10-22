"""Exact finite controls for L882; default and --quick agree.

The seed scan uses verified arrival at the 1,2 cycle to decide pd.
The separate L829 completion family uses a symbolic endpoint bound
on its entire unknown future, without assuming convergence. No files
are written and no divergent orbit is asserted.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def affine(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Return shortcut length, weight and carry."""
    carry = 0
    for i, bit in enumerate(word):
        carry = 3**bit * carry + bit * 2**i
    return len(word), sum(word), carry


def deposit(word: tuple[int, ...]) -> int:
    """Compute the numerator deposited by the even steps directly."""
    value = 0
    for i, bit in enumerate(word):
        value = 3**bit * value + (1 - bit) * 2**i
    return value


def depth(x: int) -> int:
    """Return v_2(x+1) for a positive integer."""
    return ((x + 1) & -(x + 1)).bit_length() - 1


def orbit_to_cycle(seed: int) -> tuple[list[int], list[int], list[int]]:
    """Verify arrival at 1 and compute the exact future depth envelope."""
    values = [seed]
    while values[-1] != 1:
        x = values[-1]
        values.append((3 * x + 1) // 2 if x % 2 else x // 2)
        if len(values) > 10000:
            raise RuntimeError('control orbit exceeded its explicit step budget')
    depths = list(map(depth, values))
    # At 1 the complete 1,2 tail has supremum max_s(3*d_s-2*s)=3.
    envelope = [3] * len(values)
    for i in range(len(values) - 2, -1, -1):
        envelope[i] = max(3 * depths[i], envelope[i + 1] - 2)
    return values, depths, envelope


def main() -> int:
    """Check the algebra, actual event coordinates and sharp boundaries."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    identity = concatenation = boundary = sharp = True
    boundary_count = 0
    for length in range(13):
        for word in product((0, 1), repeat=length):
            a, k, carry = affine(word)
            q = deposit(word)
            identity &= q == carry + 2**a - 3**k
            identity &= (q == 0) == (k == a)
            for cut in range(a + 1):
                concatenation &= q == (3 ** sum(word[cut:]) * deposit(word[:cut])
                                       + 2**cut * deposit(word[cut:]))
            if word and word[0] == 0:
                boundary &= q % 2 == 1 and q >= 2**a - 1
                boundary_count += 1
        sharp &= deposit((0,) * length) == 2**length - 1
    checks.check('deposit agrees with the affine carry and its zero characterization', identity)
    checks.check('every short-word cut obeys the deposit cocycle', concatenation)
    checks.check('all first-zero words have odd deposit above the sharp floor',
                 boundary_count == 4095 and boundary)
    checks.check('all-zero words attain the lower bound', sharp)

    runs = pd_bound = True
    pd_pairs = 0
    witness = None
    for seed in range(1, 1001):
        values, depths, envelope = orbit_to_cycle(seed)
        anchors = [i for i in range(len(values) - 1)
                   if values[i] % 2 and (i == 0 or values[i - 1] % 2 == 0)]
        for ia, a in enumerate(anchors):
            end = a + depths[a]
            for b in anchors[ia + 1:]:
                h = tuple(x % 2 for x in values[end:b])
                length, weight, _ = affine(h)
                q = deposit(h)
                m = (values[a] + 1) // 2**depths[a]
                mp = (values[b] + 1) // 2**depths[b]
                runs &= bool(h) and h[0] == h[-1] == 0
                runs &= m % 2 == mp % 2 == q % 2 == 1
                runs &= (2 ** (length + depths[b]) * mp
                         - 3 ** (weight + depths[a]) * m == q)
                eligible = [k for k in range(end, b)
                            if envelope[k] == 3 * depths[k]]
                if eligible:
                    v = min(depths[k] for k in eligible)
                    k = max(k for k in eligible if depths[k] == v)
                    pd_bound &= 2 * length >= 3 * (depths[b] - v)
                    pd_bound &= q >= 2**length - 1
                    if depths[b] > v:
                        ceiling = (3 * (depths[b] - v) + 1) // 2
                        pd_bound &= q >= 2**ceiling - 1
                    pd_pairs += 1
                    if seed == 447 and a == 0 and b == 23:
                        witness = (depths[a], end, k, v, depths[b], length,
                                   weight, m, mp, q, ''.join(map(str, h)))
    checks.check('literal run pairs have the exact odd-core bridge identity', runs)
    checks.check('full-future pd separators obey the length and deposit bounds',
                 pd_pairs == 55006 and pd_bound)
    checks.check('named seed 447 has the stated pd depth-rise bridge',
                 witness == (6, 6, 9, 1, 8, 17, 9, 7, 3, 220947,
                             '01110010111100100'))
    checks.check('mutation: bridge deposits need not be prime to three',
                 deposit((0, 0)) == 3)
    checks.check('mutation: omitting the first zero can destroy oddness',
                 deposit((1, 0)) == 2)

    completed = tail_bound = pd_sharp = True
    for next_depth in range(2, 101):
        length = (3 * next_depth + 1) // 2
        word = (1,) + (0,) * length + (1,) * next_depth + (0,)
        size, ones, carry = affine(word)
        padding = 3 * ones
        modulus = 2 ** (size + padding)
        seed = (-carry * pow(3**ones, -1, modulus)) % modulus
        completed &= 0 < seed < modulus
        values = [seed]
        for bit in word + (0,) * padding:
            x = values[-1]
            completed &= x % 2 == bit
            values.append((3 * x + 1) // 2 if x % 2 else x // 2)
        endpoint = values[-1]
        tail_bound &= 1 <= endpoint <= 3**ones
        # The universal bound has the further factor (27/32)^k <= 1.
        tail_bound &= (endpoint + 1)**3 < 2 ** (2 * padding)
        scores = [3 * depth(x) - 2 * i for i, x in enumerate(values[:size + 1])]
        pd_sharp &= scores[1] == -2 and all(score <= -2 for score in scores[1:])
        pd_sharp &= depth(seed) == 1 and depth(values[length + 1]) == next_depth
        h = tuple(x % 2 for x in values[1:length + 1])
        pd_sharp &= h == (0,) * length and deposit(h) == 2**length - 1
    checks.check('L829 completion family has every claimed actual parity guard', completed)
    checks.check('completion endpoints control the whole unknown infinite future', tail_bound)
    checks.check('actual depth-zero pd separators attain the exponential floor', pd_sharp)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
