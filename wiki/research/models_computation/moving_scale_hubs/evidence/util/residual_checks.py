"""Recompute finite witnesses for the complete residual and corrected consumers."""

import json
import math
from array import array
from collections import Counter
from fractions import Fraction
from pathlib import Path

from . import residual as r
from . import residual_partners as partners


def radical_norm(row):
    """V_(1/2)=a+b sqrt(2), with exact rational a,b."""
    a = b = Fraction(0)
    for y, shell in row['shells'].items():
        k = y.bit_length() - 1
        value = (1 << (k // 2)) * Fraction(*shell['positive'])
        if k % 2:
            b += value
        else:
            a += value
    return a, b


def positive_radical(a, b):
    """A rigorous lower bound, sufficient for the two retained witnesses."""
    denominator = 10**12
    lower = Fraction(math.isqrt(2 * denominator**2), denominator)
    upper = lower + Fraction(1, denominator)
    r.require(lower**2 <= 2 <= upper**2, 'invalid radical enclosure')
    return a + b * (lower if b >= 0 else upper) > 0


def fibre_census(height, q, c):
    """Compact complete graph for the optional larger multiplier comparison."""
    labels = array('q', [-1]) * height
    labels[0] = 0
    for start in range(1, height):
        if labels[start] >= 0:
            continue
        path, v = [], start
        while v < height and labels[v] == -1:
            labels[v] = -2
            path.append(v)
            v = r.step(v, q, c)
        end = v if v >= height else max(0, labels[v])
        for v in path:
            labels[v] = end
    counts = array('I', [0]) * ((q - 2) * height // 2 + 2)
    first, climbers = None, 0
    for n in range(1, height):
        z = labels[n]
        if z:
            counts[z - height] += 1
            climbers += 1
            if first is None:
                first = n
    return {'Phi': max(counts), 'least_climber': first, 'climbers': climbers}


def random_law(last=12, cutoff=40):
    """Exact subdistribution masses; floating Fourier magnitudes are diagnostic."""
    distribution, modulus, rows = [1], 1, []
    for n in range(1, last + 1):
        modulus *= 3
        result = [0] * modulus
        inverse, power = (modulus + 1) // 2, 1
        support = [(3 * y + 1, v) for y, v in enumerate(distribution) if v]
        for exponent in range(1, cutoff + 1):
            power = power * inverse % modulus
            for y, value in support:
                result[y * power % modulus] += value << (cutoff - exponent)
        distribution = result
        r.require(sum(result) == ((1 << cutoff) - 1) ** n, 'subdistribution mass')
        denominator = 1 << (cutoff * n)
        values = []
        for frequency in (1, 2):
            real = math.fsum(
                value / denominator * math.cos(2 * math.pi * frequency * y / modulus)
                for y, value in enumerate(result)
                if value
            )
            imaginary = math.fsum(
                value / denominator * math.sin(2 * math.pi * frequency * y / modulus)
                for y, value in enumerate(result)
                if value
            )
            values.append(math.hypot(real, imaginary))
        rows.append(
            {
                'n': n,
                'diagnostic_fourier': values,
                'omitted_bound': str(Fraction(n, 1 << cutoff)),
            }
        )
    return rows


def check(checker, quick=False, extended=False):
    """Fixed default domains; extended preserves larger exploratory panels."""
    witnesses = json.loads(
        (Path(__file__).parents[1] / 'assets/residual_witnesses.json').read_text()
    )
    checker.check('16365 exact clipped-reciprocal defects', r.barrier_checks() == 16365)

    for q, c in ((3, 1), (3, -1), (5, 1), (7, 1)):
        for height in (*range(4, 65), 256, 1024, 4096):
            dense = r.dense_exits(height, q, c)
            # Independent source-by-source walks, without a shared label cache.
            direct = [0]
            for n in range(1, height):
                v, seen = n, set()
                while v < height and v not in seen:
                    seen.add(v)
                    v = r.step(v, q, c)
                direct.append(v if v >= height else 0)
            r.require(dense == direct, 'finite first-exit partition mismatch')
            counts = Counter(z for z in dense[1:] if z)
            r.require(
                sum(counts.values()) == sum(bool(z) for z in direct), 'source partition'
            )
            if height == 4096:
                compact = fibre_census(height, q, c)
                r.require(
                    compact['Phi'] == max(counts.values()), 'compact fibre maximum'
                )
    checker.check(
        'complete first-exit partitions on four maps, with explicit cycles', True
    )

    panel_cache = {}
    for witness in witnesses['weighted']:
        height, scale, c = witness['H'], witness['R'], witness['c']
        row = r.panel(height, scale, c)
        r.require(row['weights']['positive'] == Fraction(witness['W']), 'weighted norm')
        r.require(
            row['weights']['actual'] == Fraction(witness['W_actual']), 'actual norm'
        )
        r.require(row['climbers'] == 0, 'finite zero climber panel')
        panel_cache[(height, c)] = row
    checker.check('ten complete weighted panels, R=8 through 128 and H=R^3', True)

    for witness in witnesses['prefix']:
        height, c, n = witness['H'], witness['c'], witness['n']
        key = (height, c)
        if key not in panel_cache:
            panel_cache[key] = r.panel(height, 2, c)
        first = panel_cache[key]['first_positive']
        r.require(first is None or first >= n * (n + 1), 'prefix zero certificate')
        maximum = r.source_maximum(n, c)
        r.require(maximum == witness['M'] and maximum < height, 'finite prefix maximum')
    checker.check(
        '66 finite-prefix maximum witnesses, n=2 through 34 on both signs', True
    )

    for x, c, expected in (
        (2, 1, 4),
        (6, 1, 10),
        (27, 1, 81),
        (1023, 1, 59049),
        (86, -1, 407),
        (171, -1, 2189),
        (172, -1, 821),
    ):
        b = (3 * x + 1) // 2
        maximum = max(r.source_maximum(n, c) for n in range(x // 2 + 1, x + 1))
        r.require(
            r.minimum_ceiling(x, max(b, maximum) + 1, c) == expected, 'minimum ceiling'
        )
        if x == 27:
            r.require(maximum == 4616, 'peak beyond cancellation')
        if x == 1023:
            r.require(maximum == 125252, 'large middle peak')
    checker.check(
        'support term, genuine cancellation, and the common minus-vector support', True
    )

    small = radical_norm(r.panel(128, 1))
    large = radical_norm(r.panel(512, 1))
    checker.check(
        'V_half(512)>V_half(128), certified without floating point',
        positive_radical(large[0] - small[0], large[1] - small[1]),
    )
    for height in (256, 512, 1024, 2048, 4096):
        r.require(r.positive(r.charges(31, height)) == 2, 'pointwise plateau')
    r.require(r.positive(r.charges(31, 8192)) == 0, 'end of plateau')
    checker.check('fixed fourfold strict contraction fails', True)
    overlaps = 0
    for q, c in ((3, 1), (3, -1), (5, 1)):
        for x in (3, 8, 27, 31, 86, 288, 511, 937):
            height = 1 << ((q * x + 1) // 2).bit_length()
            for j in range(3):
                r.overlap(x, height << (2 * j), height << (2 * j + 2), q, c)
                overlaps += 1
    checker.check(
        '72 exact credit identities on the actual q-dependent vectors', overlaps == 72
    )
    checker.check(
        'merger credit can pay before positive peaks resolve',
        r.overlap(86, 512, 1024) == (1, 0, 0, 1),
    )

    offsets = []
    for x in range(1, 1025):
        b = (3 * x + 1) // 2
        odd_count = lambda t: (t.numerator // t.denominator + 1) // 2
        mass = Fraction(r.positive(r.collapse(x)), 3)
        expected = Fraction(
            2 * odd_count(Fraction(x))
            - odd_count(Fraction(b, 2))
            - odd_count(Fraction(b, 4)),
            3,
        )
        r.require(mass == expected <= Fraction(7 * x + 19, 48), 'exact halving mass')
        if x <= 16:
            offsets.append(mass - Fraction(7 * x, 48))
    r.require(
        max(offsets) == Fraction(19, 48) and offsets[10] == Fraction(19, 48),
        'sharp halving offset',
    )
    r.require(r.collapse(288).get(73, 0) == 0, 'distinct 73,146,292 cancellation')
    checker.check('whole halving profile through x=1024 and sharp offset', True)
    profile_rows = []
    for q, c in ((3, 1), (3, -1), (5, 1)):
        for x in (27, 86, 127, 288, 511, 1023, 8191):
            profile = r.collapse(x, q)
            masses = [Fraction(r.positive(profile), q)]
            for i in range(8):
                old_positive = r.positive(profile)
                profile, peak = r.push(profile, q, c)
                r.require(
                    r.positive(profile) <= old_positive, 'positive variation increased'
                )
                masses.append(Fraction(r.positive(profile), q))
                if i == 0:
                    r.require(
                        peak <= (q * ((q * x + 1) // 2) + 1) // 2, 'first-image ceiling'
                    )
                if q == 3 and c == 1 and x == 288 and i == 0:
                    r.require(profile[431] == 2, 'upper positive coefficient')
            profile_rows.append(
                {'q': q, 'c': c, 'x': x, 'masses': list(map(str, masses))}
            )
            if q == 3 and c == 1 and x == 288:
                r.require(
                    masses
                    == list(
                        map(
                            Fraction,
                            [
                                '42',
                                '36',
                                '89/3',
                                '27',
                                '26',
                                '25',
                                '24',
                                '70/3',
                                '64/3',
                            ],
                        )
                    ),
                    'retained exact transform sequence',
                )
            if q == 3 and c == 1 and x == 27:
                r.require(masses[2] == masses[3] == Fraction(8, 3), 'odd-image plateau')
    for y in range(1, 289):
        r.require(r.collapse(y).get(431, 0) <= 0, 'smaller-profile cone obstruction')
    checker.check(
        'eight exact odd images on 21 panels, including the false cone closure', True
    )

    censuses = [partners.candidates(n) for n in (4096, 65536, 1048576)]
    direct = set()
    for n in range(3, 4097, 6):
        b = (3 * n + 1) // 2
        for odd_steps in range(1, (b + 1).bit_length()):
            for even_steps in range(1, odd_steps + 2):
                numerator = 2**odd_steps * (2**even_steps * b + 1)
                if (
                    numerator % 3**odd_steps == 0
                    and n < numerator // 3**odd_steps - 1 < b
                ):
                    direct.add(n)
    checker.check(
        'modular one-run census agrees with a separate direct enumeration',
        len(direct) == censuses[0]['partner_sources'] == 3,
    )
    checker.check(
        'one-run counts through 2^20',
        [row['partner_sources'] for row in censuses] == [3, 45, 720],
    )
    r.require(
        pow(2, 24, 729) == 10 and pow(2, 486, 729) == 1, 'infinite class arithmetic'
    )
    for n in [273 + 1458 * j for j in range(20)] + [
        (1 << (20 + 486 * j)) - 1 for j in range(3)
    ]:
        b, p = (3 * n + 1) // 2, (1024 * n - 345) // 729
        r.require(n < p < b, 'partner location')
        v, peak = p, p
        for _ in range(7):
            r.require(v % 2 == 1, 'odd run')
            v = r.step(v)
            peak = max(peak, v)
        for _ in range(4):
            r.require(v % 2 == 0, 'even run')
            v = r.step(v)
        r.require(v == b and peak == 16 * b, 'complete finite partner path')
    checker.check('explicit inverse-run family and its long odd-prefix members', True)

    successes = []
    for q, c in ((3, 1), (3, -1), (5, 1)):
        rows = [partners.search((1 << k) - c, q, c) for k in range(2, 81)]
        successes.append(sum(row['resolved'] for row in rows))
        r.require(
            all(len(row['partners']) < q - 1 for row in rows if not row['resolved']),
            'unresolved cases must retain their missing partners',
        )
    checker.check(
        'finite six-block searches keep all unresolved cases', successes == [40, 42, 36]
    )

    for k in range(2, 21, 2):
        members, pos, neg = r.spine(k)
        r.require(
            (pos, neg) == ((10, 16) if k == 20 else (1, 1)), 'complete spine fibre'
        )
        if k == 20:
            r.require(1472895 in members, 'additional negative spine branch')
    checker.check(
        'complete even spine scans through k=20 refute two-source uniqueness', True
    )
    if extended:
        for k in (22, 24, 26):
            _, pos, neg = r.spine(k)
            r.require((pos, neg) == (1, 1), 'larger finite spine panel')
        checker.check('complete extended spine scans k=22,24,26', True)
        larger = fibre_census(1 << 24, 7, 1)
        checker.check(
            'complete septenary finite graph at 2^24',
            larger == {'Phi': 9009, 'least_climber': 3, 'climbers': 16776632},
        )
        law = random_law()
        checker.check(
            'exact finite iid subdistribution masses through depth 12', len(law) == 12
        )
        print(json.dumps({'random_law_diagnostics_only': law}), flush=True)
    print(
        json.dumps(
            {'finite_profile_masses': profile_rows, 'one_run_censuses': censuses}
        ),
        flush=True,
    )
