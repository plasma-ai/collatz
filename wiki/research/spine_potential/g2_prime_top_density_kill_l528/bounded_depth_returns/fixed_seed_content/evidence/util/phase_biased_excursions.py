"""Test a precise limit of the perturbed-excursion repair.

This selects four distinct depths with a bounded varying last offset so that
the balancing phase is high and the trailing zero run is even. It checks the
uniform finite rotation cover and the all-odd/shallow scores. No bound on all
periodic certificates is claimed.
"""
from .checks import require
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json

def cover():
    low = Q(389, 665)
    high = Q(179, 306)
    require(3 ** 665 > 2 ** 1054 and 3 ** 306 < 2 ** 485, 'phase_biased_excursions.py:17: 3 ** 665 > 2 ** 1054 and 3 ** 306 < 2 ** 485')
    intervals = []
    for c in range(3, 67):
        l, h = (c * low, c * high)
        k = l // 2
        require(h // 2 == k, 'phase_biased_excursions.py:22: h // 2 == k')
        intervals.append((l - 2 * k, h - 2 * k, c))
    intervals.sort()
    require(all((a[1] < b[0] for a, b in zip(intervals, intervals[1:]))), 'phase_biased_excursions.py:25: all((a[1] < b[0] for a, b in zip(intervals, intervals[1:])))')
    gaps = [b[1] - a[0] for a, b in zip(intervals, intervals[1:])]
    gaps.append(intervals[0][1] + 2 - intervals[-1][0])
    require(max(gaps) < Q(1, 4), 'phase_biased_excursions.py:28: max(gaps) < Q(1, 4)')
    double_gaps = []
    for i in range(len(intervals)):
        nxt = i + 2
        double_gaps.append(intervals[nxt % len(intervals)][1] + (2 if nxt >= len(intervals) else 0) - intervals[i][0])
    require(max(double_gaps) < Q(1, 4), 'phase_biased_excursions.py:33: max(double_gaps) < Q(1, 4)')
    return dict(offset_range=[3, 66], maximum_certified_gap=[max(gaps).numerator, max(gaps).denominator], maximum_certified_two_gap=[max(double_gaps).numerator, max(double_gaps).denominator])

def choose(j, previous_even=None):
    d = j + 8
    for c in range(3, 67):
        odds = 6 * d + c + 5
        pre = 7 * d + c + 10
        floor = (3 ** (odds + 1)).bit_length() - 1
        e = floor - pre - 2
        if e != previous_even and e % 2 == 0 and (3 ** (4 * (odds + 1)) >= 2 ** (4 * floor + 3)):
            require(e >= 2, 'phase_biased_excursions.py:46: e >= 2')
            return (d, c, odds, pre, e)
    raise AssertionError('finite rotation cover failed')

def run(stages, avoid_duplicate=False):
    t = o = ev = 0
    rows = []
    boundaries = [(t, o, ev)]
    previous_even = None
    for j in range(stages):
        d, c, so, pre, e = choose(j, previous_even if avoid_duplicate else None)
        previous_even = e
        p = 3 ** o
        require(gcd(p, ev) == 1, 'phase_biased_excursions.py:60: gcd(p, ev) == 1')
        odd_m = t + d
        odd_h = p + ev
        require(3 ** (4 * (so + 1)) >= 2 ** (4 * (pre + e) + 11), 'phase_biased_excursions.py:65: 3 ** (4 * (so + 1)) >= 2 ** (4 * (pre + e) + 11)')
        if j < 8:
            modulus = 2 ** (odd_m + 1)
            next_e = 3 ** d * ev + 2 ** odd_m
            seed = -next_e * pow(3 ** (o + d), -1, modulus) % modulus
            value = p * seed + ev
            require(value and (value & -value).bit_length() - 1 == odd_m, 'phase_biased_excursions.py:71: value and (value & -value).bit_length() - 1 == odd_m')
        old_t, old_o, old_ev = (t, o, ev)
        deep_scores = []
        for index, depth in enumerate((d, d + 1, d + 2, d + c)):
            ev = 3 ** depth * ev + 2 ** (t + depth)
            t += depth + 1
            o += depth
            A0 = 3 ** o - 2 ** (t - old_t) * 3 ** old_o
            B0 = ev - 2 ** (t - old_t) * old_ev
            g0 = gcd(A0, B0)
            hh = (abs(A0) + abs(B0)) // g0
            mm = t + (d if index < 3 else 2)
            deep_scores.append([mm - hh.bit_length(), mm - hh.bit_length() + 1])
        r = d + 1
        shallow_a = 3 ** o
        shallow_b = ev + 4 * 2 ** t
        gg = gcd(shallow_a, shallow_b)
        require(gg == 9, 'phase_biased_excursions.py:87: gg == 9')
        sh_h = (shallow_a + shallow_b) // 9
        sh_m = t + 3 * r
        require(odd_m - odd_h.bit_length() < 8, 'phase_biased_excursions.py:90: odd_m - odd_h.bit_length() < 8')
        require(sh_m - sh_h.bit_length() < 12, 'phase_biased_excursions.py:91: sh_m - sh_h.bit_length() < 12')
        row = dict(stage=j, depths=[d, d + 1, d + 2, d + c], even_run=e, odd_surplus_interval=[odd_m - odd_h.bit_length(), odd_m - odd_h.bit_length() + 1], shallow_surplus_interval=[sh_m - sh_h.bit_length(), sh_m - sh_h.bit_length() + 1], mixed_deep_period_surplus_intervals=deep_scores)
        if j < 8:
            modulus = 2 ** (sh_m + 1)
            next_e = 9 ** r * ev + 2 ** t * 4 * (9 ** r - 8 ** r) + 2 ** sh_m
            seed = -next_e * pow(3 ** (o + 2 * r), -1, modulus) % modulus
            value = (shallow_a * seed + shallow_b) // 9
            require(value and (value & -value).bit_length() - 1 == sh_m, 'phase_biased_excursions.py:101: value and (value & -value).bit_length() - 1 == sh_m')
        ev = 9 ** r * ev + 2 ** t * 4 * (9 ** r - 8 ** r)
        t += 3 * r
        o += 2 * r
        zero_a = 3 ** o
        zero_b = ev - 2 ** t
        require(gcd(zero_a, zero_b) == 1, 'phase_biased_excursions.py:105: gcd(zero_a, zero_b) == 1')
        zero_m = t + e
        zero_h = zero_a + abs(zero_b)
        require(zero_h > 2 ** zero_m, 'phase_biased_excursions.py:107: zero_h > 2 ** zero_m')
        row['zero_surplus_interval'] = [zero_m - zero_h.bit_length(), zero_m - zero_h.bit_length() + 1]
        rows.append(row)
        ev += 2 ** t * (2 ** e - 1)
        t += e
        require(t - old_t == pre + e, 'phase_biased_excursions.py:111: t - old_t == pre + e')
        require(ev % 3 != 0, 'phase_biased_excursions.py:112: ev % 3 != 0')
        boundaries.append((t, o, ev))
    bank = []
    for count in (1, 2, 3, 8):
        span_rows = []
        for j in range(stages - count + 1):
            start, oo, ee = boundaries[j]
            end, os, es = boundaries[j + count]
            aa = 3 ** os - 2 ** (end - start) * 3 ** oo
            bb = es - 2 ** (end - start) * ee
            gg = gcd(aa, bb)
            h = (abs(aa) + abs(bb)) // gg
            m = end + j + 8
            gcopy = gg
            vthree = 0
            while gcopy % 3 == 0:
                gcopy //= 3
                vthree += 1
            if (count, j) in ((1, 123), (3, 91)):
                modulus = 2 ** (m + 1)
                seed = -es * pow(3 ** os, -1, modulus) % modulus
                value = aa // gg * seed + bb // gg
                require(value and (value & -value).bit_length() - 1 == m, 'phase_biased_excursions.py:134: value and (value & -value).bit_length() - 1 == m')
            lower = m - h.bit_length()
            span_rows.append(dict(stage=j, surplus_interval=[lower, lower + 1], content_bits=gg.bit_length(), v3_content=vthree, coprime_to_three_content=gcopy))
        bank.append(dict(stage_count=count, last=span_rows[-1], max_upper=max((r['surplus_interval'][1] for r in span_rows)), rows=span_rows))
    return (rows, bank)
