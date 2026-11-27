"""Exact obstruction for 1,024 paid translates plus the earlier three sources."""

from support import require, OUTPUT, ASSETS
from fractions import Fraction as F
from pathlib import Path
import json
import sys
from core import T, d, D, depthword, seed, Jless
from families import inverse_word, orbit_cycle, lift, FILTERS
from periodic_tails import PREFIX, cycle_source
from translate_census import census


def main():
    prefix = depthword([(v, 1) for v in PREFIX])
    block = depthword([(v, 1) for v in (2, 2, 4)])
    guard = seed(prefix)
    require(guard == 108655 and len(prefix) == 20, 'bank_escape: check 18')
    a, b = (F(43, 64), F(-5, 4))
    ybase = int(a * (guard + 1) + b - 1)
    require(ybase == 73001, 'bank_escape: check 21')
    ks = [k for k in range(-8192, 8193) if k % 16 == 6]
    require(len(ks) == 1024, 'bank_escape: check 23')
    for k in ks:
        require(
            0 < ybase + k < guard and d(ybase + k) >= 4 and Jless(ybase + k, guard),
            'bank_escape: check 25',
        )
    classified = census((2, 2, 4), ks, 20000)
    require(
        not classified['negative'] and (not classified['unresolved']),
        'bank_escape: check 28',
    )
    require(len(classified['cycles']) == 1, 'bank_escape: check 29')
    cy = classified['cycles'][0]
    require(
        len(cy['bits']) == 190 and cy['bits'].count('1') == 104, 'bank_escape: check 31'
    )
    ns = inverse_word(cycle_source(block), prefix)
    require(ns == F(-16896923, 9869931), 'bank_escape: check 33')
    bank = [(f'translate_{k}', a, b + k, 0) for k in ks] + FILTERS
    positive_times = []
    old_cycles = []
    for name, aa, bb, shift in bank:
        y = aa * (ns + 1) + bb - 1
        for t in range(2001):
            if y > 0:
                break
            y = (3 * y + 1) / 2 if y.numerator % 2 else y / 2
        else:
            raise AssertionError(name)
        positive_times.append((name, t))
        if not name.startswith('translate_'):
            pre, pb, vals, bits = orbit_cycle(aa * (ns + 1) + bb - 1, 20000)
            require(min(vals) > 0, 'bank_escape: check 46')
            expected_cycles = {
                '43': (190, 104),
                '23': (168, 88),
                '17_acquired': (113, 48),
            }
            require(
                (len(bits), sum(bits)) == expected_cycles[name],
                'older-source cycle length and weight',
            )
            old_cycles.append(
                dict(
                    name=name,
                    pre=len(pre),
                    cycle=[str(v) for v in vals],
                    bits=''.join(map(str, bits)),
                )
            )
    require(max((t for name, t in positive_times)) == 218, 'bank_escape: check 49')
    fixtures = []
    for rr in (24, 48, 96):
        w = prefix + block * rr
        for mod3 in (0, 1):
            n = lift(w, mod3)
            require(D(n) == 12, 'bank_escape: check 55')
            xs = [n]
            for _ in range(len(w)):
                xs.append(T(xs[-1]))
            require(all((not Jless(x, n) for x in xs[:-1])), 'bank_escape: check 59')
            last = len(w) - 10
            delta_last = []
            for name, aa, bb, shift in bank:
                yq = aa * (n + 1) + bb - 1
                require(yq.denominator == 1 and yq > 0, 'bank_escape: check 64')
                y = int(yq)
                m = y
                for _ in range(shift):
                    m = T(m)
                require(Jless(m, n), 'bank_escape: check 68')
                delta = 0
                for t in range(last + 1):
                    if t >= 218:
                        at = aa * F(3) ** delta
                        require(
                            y * at.denominator > at.numerator * (xs[t] + 1),
                            'bank_escape: check 74',
                        )
                    ex, ey = (xs[t] % 2, y % 2)
                    y = T(y)
                    delta += ey - ex
                delta_last.append(delta)
            fixtures.append(
                dict(
                    r=rr,
                    mod3=mod3,
                    n=str(n),
                    Dn=12,
                    bank_size=len(bank),
                    positive_carry_from=218,
                    through_clock=last,
                    delta_range_at_next_clock=[min(delta_last), max(delta_last)],
                )
            )
            print(
                'fixture',
                rr,
                mod3,
                'bank',
                len(bank),
                'positive through',
                last,
                'next-clock defects',
                min(delta_last),
                max(delta_last),
                flush=True,
            )
    result = dict(
        classification=classified,
        original_cycles=old_cycles,
        positive_times=positive_times,
        fixtures=fixtures,
    )
    (OUTPUT / 'bank_escape.json').write_text(json.dumps(result, indent=2) + '\n')


if __name__ == '__main__':
    main()
