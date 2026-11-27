'A fixed-level large-valuation tail and its nonuniform reference family.'

from tools import Checker
if 'CHECKER' not in globals():
    CHECKER = Checker(quiet=True)

def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ValueError(message)

from pathlib import Path
import json

def v2(n):
    return (abs(n) & -abs(n)).bit_length() - 1
out = {'fixed_levels': [], 'prefix_controls': []}
ordinary_replays = 0
for level in (1, 2, 4, 6, 8, 16):
    x = 2 * 3 ** (3 * level - 1) - 1
    word = []
    for _ in range(10000):
        e = v2(3 * x + 1)
        word.append(e)
        if e % 3 != 1:
            break
        x = (3 * x + 1) // 2 ** e
    else:
        raise ValueError('unresolved reference orbit; no tail certificate')
    s = sum(word)
    out['fixed_levels'].append({'level': level, 'reference_word': word, 'reference_exponent_sum': s, 'all_k_at_least_excluded': (s + 2) // 3})
    first_k = (s + 2) // 3
    for k in range(first_k, first_k + 5):
        odd = -5 * pow(2 ** (3 * k), -1, 21) % 21
        if odd % 2 == 0:
            odd += 21
        u = (5 + 2 ** (3 * k) * odd) // 21
        require(u > 0 and u % 2 and (v2(21 * u - 5) == 3 * k), 'ordinary exact low input')
        high = 14 * 8 ** level * u - 5
        for e in [1] * (3 * level) + word:
            require(v2(3 * high + 5) == e, 'actual high path follows reference to rejection')
            high = (3 * high + 5) // 2 ** e
        ordinary_replays += 1
for laps in (1, 2, 8, 32):
    E = 8 * laps
    j = 0
    for r in range(3, E):
        mod = 2 ** (r + 1)
        target = 1701 * pow(13, -1, mod) % mod
        if pow(729, j, mod) != target:
            j += 2 ** (r - 3)
        require(pow(729, j, mod) == target, 'unique binary discrete-log lift')
    if j == 0:
        j = 2 ** (E - 3)
    level = 2 * j
    mod = 2 ** (E + 1)
    residue = (2 * pow(3, 3 * level - 1, mod) - 1) % mod
    require(residue == 1121 * pow(13, -1, mod) % mod, 'reference agrees with exact q13 anchor')
    x = residue
    word = [4, 1, 1, 1, 1] * laps
    for e in word:
        require(v2(3 * x + 1) == e, 'all reference prefix valuations exact')
        x = (3 * x + 1) // 2 ** e
    out['prefix_controls'].append({'laps': laps, 'rows': len(word), 'exponent_sum': E, 'level': level, 'level_bits': level.bit_length()})
out['ordinary_tail_replays'] = ordinary_replays
controls = 0
for numerators, den, word, mult, unit in [((1121, 211, 323, 491, 743), 13, (4, 1, 1, 1, 1), 3, 1), ((19, 31, 49), 5, (1, 1, 3), 3, 1), ((5, 7), 1, (1, 2), 3, -1), ((13, 33, 83), 1, (1, 1, 5), 5, 1), ((23, 37, 29), 1, (1, 2, 2), 3, 5), ((217, 355, 281, 451, 353, 559), 1, (1, 2, 1, 2, 1, 3), 3, 59)]:
    for i, e in enumerate(word):
        require(mult * numerators[i] + unit * den == 2 ** e * numerators[(i + 1) % len(word)], 'closed control preserves every adjacent row and closure')
    controls += 1
out['closed_controls'] = controls
