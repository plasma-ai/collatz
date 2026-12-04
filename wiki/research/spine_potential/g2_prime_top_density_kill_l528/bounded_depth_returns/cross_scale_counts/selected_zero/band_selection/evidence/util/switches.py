"""Exact native word switches with all literal affine and endpoint guards."""

from collections import Counter
from itertools import combinations
from math import comb

from .cylinders import (
    backward_state,
    direct_future,
    direct_past,
    forward_state,
    require,
    targets,
    valuation,
)


def adjacent(rows):
    checked = valid = 0
    first = None
    for row in rows[:2]:
        b, a, p = row['b'], row['a'], row['p']
        future, past = targets(b)
        lo, hi = 2**b, 2 ** (b + 1)
        for side in ('future', 'past'):
            old = row[side]['word']
            for i in range(len(old) - 1):
                if old[i] == old[i + 1]:
                    continue
                checked += 1
                new = old[:]
                new[i], new[i + 1] = new[i + 1], new[i]
                if side == 'future':
                    length, odds, deposit = forward_state(new)
                    prefix, _, _ = forward_state(old[:i])
                    _, suffix, _ = forward_state(old[i + 2 :])
                    sign = 1 if old[i : i + 2] == [3, 2] else -1
                    delta = deposit - row['future']['E']
                    require(
                        delta == sign * 36 * 2**prefix * 3**suffix,
                        'forward switch deposit',
                    )
                    end = row['future']['terminal_depth']
                    modulus = 2 ** (length + end + 1)
                    candidate = (
                        (2 ** (length + end) - deposit)
                        * pow(3**odds, -1, modulus)
                        % modulus
                    )
                    guarded = (
                        lo <= candidate < hi
                        and sum(d + 1 for d in new[:-1]) < future <= length
                    )
                    selected = (candidate - p) % (16 * 3**6) == 0
                    if guarded:
                        require(
                            direct_future(candidate, future), 'switched full future'
                        )
                    if first is None:
                        first = (candidate, delta)
                else:
                    bits, cost, carry = backward_state(new)
                    _, prefix, _ = backward_state(old[:i])
                    suffix, _, _ = backward_state(old[i + 2 :])
                    sign = 1 if old[i : i + 2] == [2, 3] else -1
                    require(
                        carry - row['past']['C'] == sign * 36 * 3**prefix * 2**suffix,
                        'backward switch deposit',
                    )
                    modulus = 3**cost
                    candidate = carry * pow(2**bits, -1, modulus) % modulus
                    guarded = (
                        lo <= candidate < hi
                        and 2**bits * candidate - carry >= 4 * modulus
                        and valuation(candidate) in (2, 3)
                        and sum(new[:-1]) < past <= cost
                    )
                    selected = (a - candidate) % (16 * 3**6) == 0
                    if guarded:
                        require(direct_past(candidate, past), 'switched full past')
                valid += guarded and selected
    require((checked, valid) == (33, 0), 'one-coordinate switch closure fails')
    require(
        first == (129935757587202652, 48630661836227715204), 'native interval failure'
    )
    return dict(switches=checked, valid=valid)


def selected_counts(future, past):
    out = []
    for h in (0, 1, 2, 3):
        modulus = 16 * 3 ** (6 + h)
        f, p = Counter(z % modulus for z in future), Counter(z % modulus for z in past)
        out.append(sum(n * p.get(r, 0) for r, n in f.items()))
    return out


def fibres(rows):
    profiles = []
    for row in rows[:2]:
        b, a = row['b'], row['a']
        lo, hi = 2**b, 2 ** (b + 1)
        target, past_target = targets(b)
        word = row['future']['word']
        length, odds, _ = forward_state(word)
        require(length - 3 < target <= length, 'every permuted word first crosses')
        moduli = {e: 2 ** (length + e + 1) for e in (2, 3)}
        inverses = {e: pow(3**odds, -1, moduli[e]) for e in (2, 3)}
        future = {2: set(), 3: set()}
        stack = [(word.count(2), word.count(3), 0, 0)]
        leaves = 0
        while stack:
            two, three, time, deposit = stack.pop()
            if two + three == 0:
                leaves += 1
                for end in (2, 3):
                    z = (2 ** (length + end) - deposit) * inverses[end] % moduli[end]
                    if lo <= z < hi:
                        require(
                            z not in future[end] and direct_future(z, target),
                            'distinct guarded future cylinder',
                        )
                        future[end].add(z)
                continue
            if two:
                stack.append((two - 1, three, time + 3, 9 * deposit + 2 ** (time + 2)))
            if three:
                stack.append((two, three - 1, time + 4, 27 * deposit + 2 ** (time + 3)))
        require(
            leaves == comb(len(word), word.count(3)), 'all future multiset orderings'
        )
        require(
            future[2].isdisjoint(future[3])
            and a in future[row['future']['terminal_depth']],
            'terminal disjointness and native inclusion',
        )
        old = row['past']['word']
        cut = cost = 0
        while cost < 6:
            cost += old[cut]
            cut += 1
        prefix, tail = old[:cut], old[cut:]
        past = set()
        past_words = 0
        for positions in combinations(range(len(tail)), tail.count(3)):
            past_words += 1
            new = [2] * len(tail)
            for i in positions:
                new[i] = 3
            pw = prefix + new
            if sum(pw[:-1]) >= past_target:
                continue
            bits, cost, carry = backward_state(pw)
            modulus = 3**cost
            z = carry * pow(2**bits, -1, modulus) % modulus
            if (
                lo <= z < hi
                and 2**bits * z - carry >= 4 * modulus
                and valuation(z) in (2, 3)
            ):
                require(
                    direct_past(z, past_target) and (a - z) % 3**6 == 0,
                    'guarded past prefix',
                )
                past.add(z)
        require(
            past_words == comb(len(tail), tail.count(3)), 'all past multiset orderings'
        )
        locked = {p for p in past if (a - p) % 16 == 0}
        require(row['p'] in locked, 'native past retained')
        modes = {}
        for flabel, ff in (
            ('fixed_terminal', future[2]),
            ('both_terminals', future[2] | future[3]),
        ):
            for plabel, pp in (('fixed_current', locked), ('all_current', past)):
                modes[flabel + '_' + plabel] = selected_counts(ff, pp)
        modes['frozen_future'] = selected_counts({a}, locked)
        profiles.append(
            dict(
                b=b,
                future_words=leaves,
                past_words=past_words,
                future_sizes=[len(future[2]), len(future[3])],
                past_sizes=[len(locked), len(past)],
                modes=modes,
            )
        )
    require(
        profiles[0]['future_sizes'] == [345, 188]
        and profiles[0]['past_sizes'] == [16, 45],
        'band-60 fibre sizes',
    )
    require(
        profiles[1]['future_sizes'] == [67621, 33711]
        and profiles[1]['past_sizes'] == [3865, 11572],
        'band-91 fibre sizes',
    )
    expected = {
        'frozen_future': ([16, 16, 16, 6], [3865] * 4),
        'fixed_terminal_fixed_current': ([16, 16, 16, 6], [69570, 42515, 11595, 7730]),
        'fixed_terminal_all_current': ([16, 16, 16, 6], [313758, 120035, 27099, 7730]),
        'both_terminals_fixed_current': (
            [16, 16, 16, 6],
            [108220, 50245, 19325, 11595],
        ),
        'both_terminals_all_current': ([16, 16, 16, 6], [441556, 158773, 38705, 15471]),
    }
    defects = {}
    for mode, counts in expected.items():
        require(
            tuple(p['modes'][mode] for p in profiles) == counts,
            'exact native mode counts',
        )
        before = 2 * counts[0][0] * counts[1][0]
        defects[mode] = [
            3**h * 2 * counts[0][h] * counts[1][h] - before for h in (1, 2, 3)
        ]
    require(
        defects['both_terminals_all_current'] == [1112416, -2982752, -9117188],
        'full endpoint repair',
    )
    require(
        defects['both_terminals_fixed_current'] == [1360480, 2102560, 293740],
        'terminal variation alone fails',
    )
    return dict(profiles=profiles, scaled_defects=defects)
