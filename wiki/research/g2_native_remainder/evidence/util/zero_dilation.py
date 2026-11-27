"""First tests for zero-event dilation and its full-future depth interface.

The word construction is a parity-word control, not an ordinary source.
The binary recoding checks are exact literal finite integer trajectories.
"""

from bisect import bisect_left
from fractions import Fraction as Q
from math import ceil, floor
from random import Random

from .native import source, word_data
from .obligations import require
from .word_controls import depths, discounted


def zeros(word):
    return [t for t, e in enumerate(word) if e == '0']


def word_test():
    original, bad, starts = ('', '', [])
    for m in range(1, 41):
        L = (3 * m + 1) // 2
        starts.append(len(original))
        original += '0' * L + ('1' * m + '0') * 3 + '1' * m
        bad += '0' * (L + 3) + '1' * (4 * m)
    dilated = ''.join(('11' if e == '1' else '10' for e in original))
    U, V = (zeros(original), zeros(dilated))
    require(
        all((v == 2 * u + 1 for u, v in zip(U, V))),
        'all((v == 2 * u + 1 for u, v in zip(U, V)))',
    )
    Ds = discounted(depths(original))
    Dt = discounted(depths(dilated))
    require(all((Ds[p] == 0 for p in starts)), 'all((Ds[p] == 0 for p in starts))')
    require(
        all((Dt[2 * p + 1] <= 12 for p in starts[:20])),
        'all((Dt[2 * p + 1] <= 12 for p in starts[:20]))',
    )
    bad_V = zeros(bad)
    bad_lags = [v - u for u, v in zip(U, bad_V)]
    require(min(bad_lags) <= -3 * 40, 'min(bad_lags) <= -3 * 40')
    return dict(
        c=2,
        d=1,
        B=0,
        largest_absolute_phase=V[-1] - U[-1],
        checked_anchor_D3=[Dt[2 * p + 1] for p in starts[:20]],
        bad_zero_lag_range=[min(bad_lags), max(bad_lags)],
        scope='word-only; no infinite ordinary source is claimed',
    )


def binary_test(bits):
    zs, _ = source(bits)
    n = zs[0]
    alternate = (17 * n - 76) // 36
    require(36 * alternate == 17 * n - 76, '36 * alternate == 17 * n - 76')
    require(2 <= alternate < n, '2 <= alternate < n')
    rem = 2 * n - zs[1]
    L = 7 * len(bits)
    _, input_word, _, _ = word_data(n, L - 7)
    _, alternate_word, _, _ = word_data(alternate, L - 7)
    _, rem_word, _, _ = word_data(rem, L - 7)
    require(
        alternate_word == ''.join((('1100111', '0111110')[b] for b in bits[:-1])),
        "alternate_word == ''.join((('1100111', '0111110')[b] for b in bits[:-1]))",
    )
    U, V, W = (zeros(input_word), zeros(alternate_word), zeros(rem_word))
    phase = [v - u for u, v in zip(U, V)]
    require(max((abs(d) for d in phase)) <= 3, 'max((abs(d) for d in phase)) <= 3')
    common = min(len(U), len(W))
    rem_phase = [W[k] - U[k] for k in range(common)]
    errors = [Q(W[k]) - Q(6, 7) * U[k] for k in range(common)]
    return dict(
        bits=''.join(map(str, bits)),
        original_bits=n.bit_length(),
        recoding_zero_phase=[min(phase), max(phase)],
        remainder_comparable_zero_events=common,
        remainder_phase_at_c1=[min(rem_phase), max(rem_phase)],
        remainder_error_at_c6_7=[str(min(errors)), str(max(errors))],
    )


def rounding_tests():
    """Counterexample checks on DEP, including compressed clocks and rounding."""
    rng = Random(9133)
    checked_words, checked_times = (0, 0)
    for c in (Q(1, 2), Q(2, 3), Q(6, 7), Q(1), Q(3, 2), Q(2)):
        for d in (Q(-7, 3), Q(0), Q(5, 2)):
            B = Q(3, 2)
            for _ in range(12):
                U = [20]
                for _ in range(70):
                    U.append(U[-1] + rng.randint(1, 15))
                V = []
                for u in U:
                    lo = max(ceil(c * u + d - B), V[-1] + 1 if V else 0)
                    hi = floor(c * u + d + B)
                    if lo > hi:
                        break
                    V.append(rng.randint(lo, hi))
                if len(V) != len(U):
                    continue
                require(
                    all((abs(v - c * u - d) <= B for u, v in zip(U, V))),
                    'all((abs(v - c * u - d) <= B for u, v in zip(U, V)))',
                )
                for t in range(V[0] + 1, V[-1] + 1):
                    r = V[bisect_left(V, t)] - t
                    s = ceil((Q(t) - d + B) / c)
                    j = bisect_left(U, s)
                    source_depth = U[j] - s if j < len(U) else 0
                    require(
                        r <= c * source_depth + 2 * B + c,
                        'r <= c * source_depth + 2 * B + c',
                    )
                    checked_times += 1
                checked_words += 1
    require(checked_words >= 100, 'checked_words >= 100')
    return dict(
        words=checked_words,
        native_times=checked_times,
        slopes=['1/2', '2/3', '6/7', '1', '3/2', '2'],
        scope='finite local DEP counterexample checks; proof is analytic',
    )


def main():
    require(3**4 > 2**6, '3 ** 4 > 2 ** 6')
    return dict(
        word_dilation=word_test(),
        rounding_tests=rounding_tests(),
        integer_calibrations=[
            binary_test(bits) for bits in ([0, 1] * 20, [1, 0] * 20, [0, 0, 1, 1] * 10)
        ],
    )
