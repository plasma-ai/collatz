"""Finite interval certificate for an infinite selector with no repeated e_j.

For each 51-stage block, match its stages to distinct even zero lengths in a
63-slot window. Consecutive windows are disjoint. Every phase cell is checked
using exact rational arithmetic and exact bounds on log_2(3).
"""
from .checks import require
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json

def match(edges):
    owner = {}

    def augment(stage, seen):
        for slot in sorted(edges[stage]):
            if slot in seen:
                continue
            seen.add(slot)
            if slot not in owner or augment(owner[slot], seen):
                owner[slot] = stage
                return True
        return False
    for stage in range(len(edges)):
        require(augment(stage, set()), 'contact_avoiding_selector.py:28: augment(stage, set())')
    result = [None] * len(edges)
    for slot, stage in owner.items():
        result[stage] = (edges[stage][slot], slot)
    require(None not in result, 'contact_avoiding_selector.py:32: None not in result')
    return result

def all_phase_certificate():
    require(3 ** 31867 > 2 ** 50508, 'contact_avoiding_selector.py:37: 3 ** 31867 > 2 ** 50508')
    require(3 ** 79335 < 2 ** 125743, 'contact_avoiding_selector.py:38: 3 ** 79335 < 2 ** 125743')
    low = Q(50508, 31867) - 1
    high = Q(125743, 79335) - 1
    mid = (low + high) / 2
    events = set()
    for h in range(51):
        for c in range(3, 67):
            k = 6 * h + c
            for endpoint in (3, 4):
                base = Q(12 * h + endpoint, 4) - k * mid
                a4 = 12 * h + endpoint - 8 * (base // 2)
                events.add((a4, k))
    events = sorted(events, key=lambda event: Q(event[0], 4) - event[1] * mid)
    previous_upper = Q(0)
    for a4, k in events:
        lower = Q(a4, 4) - k * high
        upper = Q(a4, 4) - k * low
        require(previous_upper < lower <= upper < 2, 'contact_avoiding_selector.py:56: previous_upper < lower <= upper < 2')
        previous_upper = upper
    unit = 8 * mid.denominator
    boundaries = [0] + [2 * a4 * mid.denominator - 8 * k * mid.numerator for a4, k in events] + [2 * unit]
    require(all((a < b for a, b in zip(boundaries, boundaries[1:]))), 'contact_avoiding_selector.py:61: all((a < b for a, b in zip(boundaries, boundaries[1:])))')
    checked = []
    for left, right in zip(boundaries, boundaries[1:]):
        phase = left + right
        two_unit = 2 * unit
        edges = []
        for h in range(51):
            row = {}
            for c in range(3, 67):
                v = phase + 16 * ((6 * h + c) * mid.numerator - 3 * h * mid.denominator)
                quotient, residue = divmod(v, 2 * two_unit)
                slot = 2 * h + 2 * quotient
                if 3 * two_unit <= 4 * residue < 4 * two_unit and 20 <= slot <= 144:
                    require(slot % 2 == 0 and slot not in row, 'contact_avoiding_selector.py:75: slot % 2 == 0 and slot not in row')
                    row[slot] = c
            edges.append(row)
        selected = match(edges)
        require(len({slot for _, slot in selected}) == 51, 'contact_avoiding_selector.py:79: len({slot for _, slot in selected}) == 51')
        checked.append([c for c, _ in selected])
    return dict(beta_bounds=['50508/31867', '125743/79335'], events=events, matching_offsets=checked, phase_cell_count=len(checked), block_length=51, allowed_relative_even_slots=[20, 144])

def actual_block(first_stage):
    d = first_stage + 8
    floor_beta = (3 ** (6 * d + 6)).bit_length() - 1
    n = (floor_beta - d) // 2
    baseline = 2 * n - 6 * d - 12
    edges = []
    for h in range(51):
        dd = d + h
        row = {}
        for c in range(3, 67):
            p = 3 ** (6 * dd + c + 6)
            floor = p.bit_length() - 1
            e = floor - (7 * dd + c + 10) - 2
            if e % 2 == 0 and p ** 4 >= 2 ** (4 * floor + 3) and (baseline + 20 <= e <= baseline + 144):
                row[e] = c
        edges.append(row)
    return (match(edges), baseline)

def vthree(x):
    require(x, 'contact_avoiding_selector.py:106: x')
    result = 0
    while x % 3 == 0:
        x //= 3
        result += 1
    return result

def prefix_test(blocks=4):
    params = []
    windows = []
    for block in range(blocks):
        selected, baseline = actual_block(51 * block)
        windows.append([baseline + 20, baseline + 144])
        params.extend(selected)
    require(all((a[1] < b[0] for a, b in zip(windows, windows[1:]))), 'contact_avoiding_selector.py:121: all((a[1] < b[0] for a, b in zip(windows, windows[1:])))')
    require(len({e for _, e in params}) == len(params), 'contact_avoiding_selector.py:122: len({e for _, e in params}) == len(params)')
    t = o = ev = 0
    boundaries = [(t, o, ev)]
    for j, (c, e) in enumerate(params):
        d = j + 8
        for depth in (d, d + 1, d + 2, d + c):
            ev = 3 ** depth * ev + 2 ** (t + depth)
            t += depth + 1
            o += depth
        r = d + 1
        ev = 9 ** r * ev + 2 ** t * 4 * (9 ** r - 8 ** r)
        t += 3 * r
        o += 2 * r
        ev += 2 ** t * (2 ** e - 1)
        t += e
        require(ev % 3 != 0 and ev < 6 * 3 ** o, 'contact_avoiding_selector.py:137: ev % 3 != 0 and ev < 6 * 3 ** o')
        boundaries.append((t, o, ev))
    banks = []
    for count in (1, 2, 3, 8, 32):
        rows = []
        for j in range(1, len(params) - count + 1):
            start, odds, deposit = boundaries[j]
            end, end_odds, end_deposit = boundaries[j + count]
            a = 3 ** end_odds - 2 ** (end - start) * 3 ** odds
            b = end_deposit - 2 ** (end - start) * deposit
            g = gcd(a, b)
            exponent = vthree(g)
            difference = params[j + count - 1][1] - params[j - 1][1]
            require(difference and difference % 2 == 0, 'contact_avoiding_selector.py:150: difference and difference % 2 == 0')
            require(exponent == 1 + vthree(abs(difference)), 'contact_avoiding_selector.py:151: exponent == 1 + vthree(abs(difference))')
            rest = g // 3 ** exponent
            h_three = (a + b) // 3 ** exponent
            h_full = h_three // rest
            precision = end + j + 8
            upper_three = precision - h_three.bit_length() + 1
            upper_full = precision - h_full.bit_length() + 1
            rows.append(dict(stage=j, count=count, v3_content=exponent, coprime_three_content=rest, three_only_upper=upper_three, full_upper=upper_full))
        witness = max(rows, key=lambda row: row['coprime_three_content'])
        j = witness['stage']
        start, odds, deposit = boundaries[j]
        end, end_odds, end_deposit = boundaries[j + count]
        a = 3 ** end_odds - 2 ** (end - start) * 3 ** odds
        b = end_deposit - 2 ** (end - start) * deposit
        g = gcd(a, b)
        precision = end + j + 8
        modulus = 2 ** (precision + 1)
        seed = -end_deposit * pow(3 ** end_odds, -1, modulus) % modulus
        value = a // g * seed + b // g
        require(value and (value & -value).bit_length() - 1 == precision, 'contact_avoiding_selector.py:172: value and (value & -value).bit_length() - 1 == precision')
        banks.append(dict(count=count, maximum_three_only_upper=max((r['three_only_upper'] for r in rows)), maximum_full_upper=max((r['full_upper'] for r in rows)), largest_coprime_three_content=max((r['coprime_three_content'] for r in rows)), rows=rows))
    return dict(stages=len(params), windows=windows, parameters=params, banks=banks)

def verify_saved_certificate(certificate):
    """Author cross-check: validate saved matchings without running augmentation.

    Fractions here replace the generator's scaled-integer edge arithmetic.
    This is not an independent review.
    """
    low = Q(50508, 31867) - 1
    high = Q(125743, 79335) - 1
    mid = (low + high) / 2
    alpha = 6 * mid - 3
    phases = {Q(0), Q(2)}
    for h in range(51):
        for c in range(3, 67):
            for boundary in (Q(3, 4), Q(1)):
                phases.add((boundary - h * alpha - c * mid) % 2)
    phases = sorted(phases)
    if len(certificate['matching_offsets']) != len(phases) - 1:
        raise ValueError('phase coverage length')
    expected_events = [Q(a4, 4) - k * mid for a4, k in certificate['events']]
    if expected_events != phases[1:-1]:
        raise ValueError('phase event coverage')
    for i, (left, right) in enumerate(zip(phases, phases[1:])):
        offsets = certificate['matching_offsets'][i]
        if len(offsets) != 51:
            raise ValueError('stage coverage')
        phase = (left + right) / 2
        slots = []
        for h, c in enumerate(offsets):
            if type(c) is not int or not 3 <= c <= 66:
                raise ValueError('offset outside domain')
            v = phase + h * alpha + c * mid
            quotient = v // 2
            residue = v - 2 * quotient
            slot = 2 * h + 2 * quotient
            if not Q(3, 4) <= residue < 1:
                raise ValueError('ineligible offset')
            if not 20 <= slot <= 144 or slot % 2:
                raise ValueError('slot outside window')
            slots.append(slot)
        if len(set(slots)) != 51:
            raise ValueError('repeated zero length')

def check_arithmetic_bounds():
    require(98 < 3 ** 15, 'contact_avoiding_selector.py:227: 98 < 3 ** 15')
    for j in range(100):
        poly = 18 * j * j + 696 * j + 98
        next_poly = 18 * (j + 1) ** 2 + 696 * (j + 1) + 98
        require(9 * poly - next_poly == 144 * j * j + 5532 * j + 70 > 0, 'contact_avoiding_selector.py:231: 9 * poly - next_poly == 144 * j * j + 5532 * j + 70 > 0')
        require(poly < 3 ** (2 * j + 15), 'contact_avoiding_selector.py:232: poly < 3 ** (2 * j + 15)')
    require(123 < 128, 'contact_avoiding_selector.py:233: 123 < 128')
