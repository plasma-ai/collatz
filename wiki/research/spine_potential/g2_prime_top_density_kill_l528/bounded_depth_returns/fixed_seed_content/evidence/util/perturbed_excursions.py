"""First test of an all-odd certificate on nonrepeating balanced deep excursions.

Each stage permutes four DISTINCT depths D,D+1,D+2,D+3, then has D+1
depth-two blocks and enough even bits to balance its base-three multiplier.
The proof of the uniform rotation bound and all-stage result is in the owning proof page.
"""
from .checks import require
from fractions import Fraction
from itertools import permutations
from math import gcd
from pathlib import Path
import json

def vp3(x):
    require(x, 'perturbed_excursions.py:16: x')
    count = 0
    while x % 3 == 0:
        x //= 3
        count += 1
    return count

def append_block(time, odds, deposit, depth, base):
    return (time + depth + 1, odds + depth, base ** depth * deposit + 2 ** (time + depth))

def family(stages, base=3):
    time = odds = deposit = 0
    perms = list(permutations(range(4)))
    rows = []
    for j in range(stages):
        d = j + 8
        order = perms[(j * j + 7 * j + 11) % len(perms)]
        ds = [d + x for x in order]
        stage_odd = 6 * d + 8
        stage_pre = 7 * d + 13
        extra_even = (3 ** (stage_odd + 1)).bit_length() - 1 - stage_pre - 2
        require(extra_even >= 1, 'perturbed_excursions.py:39: extra_even >= 1')
        lam3 = Fraction(3 ** stage_odd, 2 ** (stage_pre + extra_even))
        require(Fraction(4, 3) <= lam3 < Fraction(8, 3), 'perturbed_excursions.py:41: Fraction(4, 3) <= lam3 < Fraction(8, 3)')
        a_raw = base ** odds
        b_raw = deposit
        content = gcd(a_raw, b_raw)
        aa, bb = (a_raw // content, b_raw // content)
        h = aa + bb
        require(gcd(aa, bb) == 1 and content % 2 == 1, 'perturbed_excursions.py:47: gcd(aa, bb) == 1 and content % 2 == 1')
        precision = time + ds[0]
        if base == 3:
            require(b_raw < 6 * a_raw, 'perturbed_excursions.py:50: b_raw < 6 * a_raw')
            expected = 1 if deposit == 0 else 3 ** min(odds, vp3(deposit))
            require(content == expected, 'perturbed_excursions.py:52: content == expected')
        if j < 8:
            modulus = 2 ** (precision + 1)
            next_e = base ** ds[0] * deposit + 2 ** precision
            residue = -next_e * pow(base ** (odds + ds[0]), -1, modulus) % modulus
            value = aa * residue + bb
            require(value and (value & -value).bit_length() - 1 == precision, 'perturbed_excursions.py:58: value and (value & -value).bit_length() - 1 == precision')
        lower = precision - h.bit_length()
        rows.append(dict(stage=j, depths=ds, extra_even=extra_even, content_bits=content.bit_length(), surplus_interval=[lower, lower + 1]))
        lt = lo = le = 0
        for depth in ds:
            time, odds, deposit = append_block(time, odds, deposit, depth, base)
            lt, lo, le = append_block(lt, lo, le, depth, base)
        r = d + 1
        pp = base ** (2 * r)
        qq = 2 ** (3 * r)
        ep = 4 * (pp - qq) // (base ** 2 - 8)
        require(ep * (base ** 2 - 8) == 4 * (pp - qq), 'perturbed_excursions.py:71: ep * (base ** 2 - 8) == 4 * (pp - qq)')
        deposit = pp * deposit + 2 ** time * ep
        le = pp * le + 2 ** lt * ep
        time += 3 * r
        odds += 2 * r
        lt += 3 * r
        lo += 2 * r
        deposit += 2 ** time * (2 ** extra_even - 1)
        le += 2 ** lt * (2 ** extra_even - 1)
        time += extra_even
        lt += extra_even
        require((lo, lt) == (stage_odd, stage_pre + extra_even), 'perturbed_excursions.py:78: (lo, lt) == (stage_odd, stage_pre + extra_even)')
        if base == 3:
            require(0 < le < 2 * 2 ** lt, 'perturbed_excursions.py:80: 0 < le < 2 * 2 ** lt')
    return dict(base=base, rows=rows, final=rows[-1], prefix_time=time)

def rational_rotation_checks():
    require(3 ** 665 > 2 ** 1054, 'perturbed_excursions.py:85: 3 ** 665 > 2 ** 1054')
    require(3 ** 306 < 2 ** 485, 'perturbed_excursions.py:86: 3 ** 306 < 2 ** 485')
    alpha_low = Fraction(339, 665)
    alpha_high = Fraction(26, 51)
    require(alpha_high - alpha_low == Fraction(1, 33915), 'perturbed_excursions.py:89: alpha_high - alpha_low == Fraction(1, 33915)')
    require(50 * (alpha_high - alpha_low) < Fraction(1, 51), 'perturbed_excursions.py:90: 50 * (alpha_high - alpha_low) < Fraction(1, 51)')
    require(Fraction(27, 51) == Fraction(9, 17), 'perturbed_excursions.py:91: Fraction(27, 51) == Fraction(9, 17)')
    require(Fraction(1054, 665) > Fraction(26, 17), 'perturbed_excursions.py:92: Fraction(1054, 665) > Fraction(26, 17)')
    for phase in (Fraction(0), Fraction(1, 200), Fraction(50, 51), Fraction(999, 1000)):
        grid = [(phase + i * alpha_high) % 1 for i in range(51)]
        require(len(set(grid)) == 51, 'perturbed_excursions.py:96: len(set(grid)) == 51')
        require(sum(grid) < 26, 'perturbed_excursions.py:97: sum(grid) < 26')
