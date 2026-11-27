"""Complete finite checks for maximal cuts, native peaks and spatial counts.

Every input is constructed here. No saved output, horizon-truncated escape
mask, floating comparison or discovery script is a premise.
"""

from __future__ import annotations

from fractions import Fraction

from . import credit_maximum, local_control, peak_transfer, spatial_resolvent
from .climbers import require


def check(checker, quick=False):
    """The new domains are small enough to remain unchanged by --quick."""
    for k in (5, 8, 10, 12, 15):
        row = credit_maximum.pooled(k)
        checker.check(
            f'complete ternary scalar bank and real zero maximum at R=2^{k}',
            row['real_peak_zero_certified'] and row['exits'] == 0,
        )
        if k == 5:
            checker.check(
                'positive variation with zero pooled deficit', row['variation'] > 0
            )
    minus = credit_maximum.pooled(10, 3, -1)
    five = credit_maximum.pooled(10, 5, 1)
    checker.check(
        'complete scalar-bank controls',
        minus['real_peak_zero_certified']
        and five['exits'] == 855
        and five['killed'] == 168
        and five['pooled'] > 0,
    )

    tagged = credit_maximum.tagged_packet()
    packet = tagged['snapshot_334']
    checker.check(
        'three actual tagged integers and their complete future',
        tagged['original_sources'] == [23558, 23563, 23595]
        and (packet['mass'], packet['residual'], packet['end']) == (76, 16, 319)
        and packet['tagged'] == tagged['original_sources']
        and packet['residual_delta'] < 0
        and tagged['exits'] == 0,
    )
    checker.check(
        'exact cell extraction order at the tagged merger',
        [(v['a'], v['M'], v['b'], v['weight']) for v in packet['cells']]
        == [
            (325, 3, 4, 1),
            (325, 3, 3, 1),
            (307, 9, 2, 7),
            (325, 9, 2, 5),
            (331, 3, 1, 9),
            (334, 3, 1, 37),
        ],
    )

    for q, c in ((3, 1), (3, -1), (5, 1)):
        for m in (2, 4, 8, 16):
            credit_maximum.collision_family(m, q, c)
        credit_maximum.high_fibres(10, q, c)
    checker.check(
        'twelve ordinary first-hit collision families and complete window tests', True
    )
    window = credit_maximum.positive_window()
    checker.check(
        'source window remains nontrivial when the modulus exceeds all endpoints',
        window['nonempty'] == 25
        and window['worst'][:2] == (3, 242)
        and sorted(window['worst'][2]) == [145, 146, 147]
        and window['empty'] == (0, 1, []),
    )
    credit_maximum.burst_checks()
    credit_maximum.kernel_witnesses()
    spatial_resolvent.boxed_kernel()
    checker.check(
        '64 burst lengths, twelve regenerations and ten inverse-weight paths', True
    )
    controls = local_control.finite_checks()
    checker.check(
        'finite-depth control: spine, parity coding and 1203 admissible cells',
        [row['cells'] for row in controls] == [401, 401, 401],
    )

    pairs = 0
    for k in range(3, 16):
        row = peak_transfer.cohort(k, all_dips=True)
        require(
            row['exits'] == 0,
            'all-ceiling extension requires fully bounded tested paths',
        )
        require(row['below_eleven_eighths'], 'finite real quarter moment ceiling')
        require(
            all(d['capped_quarter_nonpositive_certified'] for d in row['dips']),
            'all real ceilings by exact breakpoint enclosures',
        )
        pairs += len(row['dips'])
    checker.check(
        'thirteen complete moments and 104 dyadic pairs at every ceiling', pairs == 104
    )
    minus = peak_transfer.cohort(10, 3, -1, True)
    five = peak_transfer.cohort(10, 5, 1, True)
    checker.check(
        'ternary-minus all-ceiling comparison',
        minus['exits'] == 0
        and all(d['capped_quarter_nonpositive_certified'] for d in minus['dips']),
    )
    lo, R, scale = five['peak_moment'][0], five['R'], five['scale']
    checker.check(
        'quinary quarter-moment and native amplification counterexamples',
        five['exits'] == 855
        and lo**8 > R**11 * scale**8
        and lo**2 > R**3 * scale**2
        and {d['L'] for d in five['dips'] if d['peak_amplification_false']}
        == {128, 256},
    )
    R, L, height = 256, 64, 253
    peaks = peak_transfer.Peaks(R**3)
    low = [v for v in range(L // 2, L) if peaks.peak(v) >= height]
    late = []
    for n in range(L, R):
        x, high, seen = n, n, set()
        while L <= x < R**3 and x not in seen:
            seen.add(x)
            x = peaks.step(x)
            high = max(high, x)
        if x < L and high < height <= peaks.peak(x):
            late.append((n, x, high))
    dip = peak_transfer.first_dip(peaks, R, L)
    checker.check(
        'native pointwise, flat-weight and capped-linear failures',
        len(late) == 25
        and low == [41, 47, 54, 55, 62, 63]
        and dip['largest_entry'] == 61
        and dip['largest_weight'] == 37
        and dip['capped_linear_failure'] == [1322, 1840],
    )

    for H, c, cutoffs in (
        (4096, 1, [8, 16, 32, 64, 128]),
        (4096, -1, [8, 16, 32, 64, 128]),
        (32768, 1, [16, 32, 64, 128]),
    ):
        row = spatial_resolvent.resolvent(H, c, cutoffs)
        checker.check(
            f'complete spatial masks and certified resolvent H={H}, c={c}',
            row['harmonic_rows'] == H - 2,
        )
        if H == 4096 and c == 1:
            checker.check(
                'both signs of the actual ternary residue discrepancy',
                row['witnesses']
                == {'first_positive': [31, 47, 2], 'first_negative': [18, 27, -1]},
            )
            zero = next(v for v in row['panel'] if v['R'] == 16)
            checker.check(
                'strictly positive Green charge with zero complete exits',
                zero['N'] == 0 and Fraction(zero['positive'][0]) > 0,
            )
    g = spatial_resolvent.g
    checker.check(
        'literal ternary quadratic normalization fails for multiplier five',
        Fraction(5 * g(50) + g(250), 5 * g(100)) == Fraction(151, 101),
    )
