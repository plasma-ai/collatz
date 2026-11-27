"""Eliminate a mixed schedule's input, retaining all caps and both moduli."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import gcd

from util.arithmetic import require
from util.global_seams import get_cycle, report
from util.lattice_regions import prefixes, region
from util.pair_graph import step


def classify(s, verbose=True):
    source = get_cycle(19 * s // 5, s)
    require(
        s % 5 == 0 and len(source) == 5, 'same exact source word at its integer offsets'
    )
    require([n % 2 for n in source] == [1, 1, 1, 0, 0], 'literal source parity')
    require(
        sum(2 * (source[(2 + i) % 5] % 2) - 1 for i in range(8)) == 0,
        'deleted source path is balanced',
    )
    caps = [max(source)] * 15
    caps[0], caps[1], caps[2], caps[-1] = source[0], source[1], source[2], source[0]
    counts = {
        'tested': 0,
        'real_region': 0,
        'local_integer_path': 0,
        'cyclic_integral': 0,
        'cyclic_full_height_and_seams': 0,
    }
    hits, missed = [], []
    for ones in combinations(range(12), 6):
        inserted = [int(j in ones) for j in range(12)]
        word = [1, 1] + inserted
        rr = region(word, caps, s=s)
        a, b, q = prefixes(word, s=s)[-1]
        d = q - a
        require(
            d == 9823 and gcd(d, 5) == 1, 'edited raw modulus coprime to source modulus'
        )
        fixed = Fraction(b, d)
        real = (
            Fraction(rr['raw_open_interval'][0])
            < fixed
            < Fraction(rr['raw_open_interval'][1])
        )
        integer = fixed.denominator == 1
        counts['tested'] += 1
        counts['real_region'] += real
        counts['local_integer_path'] += bool(rr['count'])
        counts['cyclic_integral'] += integer
        counts['cyclic_full_height_and_seams'] += integer and real
        require(rr['count'] <= 1, 'dyadic spacing larger than height window')
        if rr['count']:
            x = rr['first']
            end = x
            for bit in word:
                require(end % 2 == bit, 'local parity path')
                end = step(end, s)
            item = {
                'word': ''.join(map(str, word)),
                'input': x,
                'return': end,
                'fixed': str(fixed),
                'interval': rr['interval'],
                'index': rr['index'],
                'D': d,
                'conductor': d // gcd(d, prefixes(word)[-1][1]),
            }
            if x == end:
                require(integer and real, 'exact cyclic return in full-height region')
                hits.append(item)
            else:
                missed.append(item)
    require(counts['tested'] == 924, 'complete balanced length-twelve class')
    if verbose:
        report(
            'mixed_schedule_region',
            {
                's': s,
                'source': source,
                'counts': counts,
                'closed_hits': hits,
                'nonclosed_local_examples': missed[:3],
            },
        )
    return counts, hits, missed


def repaired_schedule():
    """Change insertion length and seam, without asking for a target input."""
    source = get_cycle(133, 35)
    found = []
    for phase in range(len(source)):
        if any(source[(phase + j) % 5] % 2 != 1 for j in range(2)):
            continue
        for length in (8, 10, 12):
            caps = [max(source)] * (length + 3)
            caps[0] = source[phase]
            caps[1] = source[(phase + 1) % 5]
            caps[2] = source[(phase + 2) % 5]
            caps[-1] = min(source[phase], source[(phase + 2) % 5])
            for ones in combinations(range(length), length // 2):
                word = [1, 1] + [int(j in ones) for j in range(length)]
                rr = region(word, caps, s=35)
                if not rr['count']:
                    continue
                x = rr['first']
                y = x
                vals = []
                for bit in word:
                    vals.append(y)
                    require(y % 2 == bit, 'literal repaired parity')
                    y = step(y, 35)
                if y == x:
                    found.append(
                        {
                            'phase': phase,
                            'insert_length': length,
                            'delete_length': 8,
                            'word': ''.join(map(str, word)),
                            'input': x,
                            'maximum': max(vals),
                            'labels': vals,
                            'region': rr,
                        }
                    )
            if found:
                break
        if found:
            break
    require(found, 'phase and length repair supplies a literal lower cycle')
    require(
        any(h['maximum'] == 406 for h in found),
        'retained offset cycle has lower maximum',
    )
    report('mixed_schedule_repair', {'s': 35, 'source': source, 'hits': found})


def run_checks():
    c5, h5, m5 = classify(5)
    c55, h55, m55 = classify(55)
    require(
        not h5 and h55,
        'same source closure at different offsets does not determine supplier',
    )
    require(m5 or m55, 'local integer region hit does not imply return')
    require(
        any(h['input'] == 65 for h in h55),
        'known exact coprime-modulus closure recovered',
    )
    sign_skip = None
    for s in (25, 35, 65, 85, 115, 125, 145, 155, 175, 185):
        counts, hits, missed = classify(s, False)
        signs = {
            (h['return'] > h['input']) - (h['return'] < h['input']) for h in missed
        }
        if not hits and signs == {-1, 1}:
            sign_skip = {
                's': s,
                'counts': counts,
                'negative': next(h for h in missed if h['return'] < h['input']),
                'positive': next(h for h in missed if h['return'] > h['input']),
            }
            break
    require(
        sign_skip is not None,
        'finite test finds skipped integer fixed point despite sign bracket',
    )
    report('integer_sign_bracket_failure', sign_skip)
    repaired_schedule()
