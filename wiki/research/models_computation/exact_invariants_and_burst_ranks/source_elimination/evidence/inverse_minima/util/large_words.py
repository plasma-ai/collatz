"""Exact author evidence: large words."""
from util.common import require, output_folder

"""Replay retained large words; do not expand their full inverse trees."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json
from util.minima import F, replay, v3
OUT = output_folder('large_words')
from util import adaptive as hc
CHECKS = 0

def check(condition, message):
    global CHECKS
    CHECKS += 1
    require(condition, message)

def main():
    out = {'long_odd_prefixes': 0, 'fixed_precision_words': []}
    for N in range(2, 18):
        n = 2 ** N - 1
        for d in range(1, 9):
            H = hc.H(d)
            if H > N:
                continue
            base = 3 ** H * 2 ** (N - H) - 1
            expected = F(d, base)[0]
            for t in range(H + 1, N + 1):
                z = 3 ** t * 2 ** (N - t) - 1
                check(F(d, z)[0] == expected, ('prefix strip', N, d, t))
                out['long_odd_prefixes'] += 1
        F.cache_clear()
    for M in range(1, 6):
        P = 2 * 3 ** M
        s = 2 * P + M + 2
        mod = 3 ** (s + 3)
        z = (3 ** (s + 2) - 1) * pow(2, -(P + 3), mod) % mod
        if z % 2 == 0:
            z += mod
        x = (4 * z - 1) // 3
        y = (2 ** (P + 2) * z - 1) // 3
        y1 = (4 * y - 1) // 3
        check(v3(y1 + 1) == s, ('terminal valuation', M))
        p = 2 ** s * ((y1 + 1) // 3 ** s) - 1
        word = 'E' * (P + 1) + 'O' + 'E' + 'O' * (s + 1)
        check(replay(z, word) == p and p < x, ('paying replay', M))
        check(v3(p + 1) == 0, ('canonical head', M))
        a = z + 1
        remaining = word.count('E')
        relevant = rough_replacements = exact_replacements = 0
        for letter in word:
            if letter == 'E':
                m = v3(a)
                if m:
                    relevant += 1
                    c = 2 ** m * (a // 3 ** m)
                    rough = 2 * 3 ** m > 2 ** m * 3 ** (remaining - 1)
                    if rough:
                        check(c < p + 1, ('rough pruning must replace by better head', M, remaining, m))
                        rough_replacements += 1
                    if remaining <= 16 and m > hc.H(remaining):
                        check(c < p + 1, ('exact pruning must replace by better head', M, remaining, m))
                        exact_replacements += 1
                a = 2 * a - 1
                remaining -= 1
            else:
                check(a % 3 == 0, ('literal O guard', M))
                a = 2 * a // 3
        check(a == p + 1 and remaining == 0, ('word endpoint', M))
        out['fixed_precision_words'].append({'M': M, 'P': P, 's': s, 'e': word.count('E'), 'k': word.count('O'), 'root_bits': z.bit_length(), 'head_bits': p.bit_length(), 'interrupted_reserves': relevant, 'rough_replacements': rough_replacements, 'exact_replacements_checked_at_allowance_at_most_16': exact_replacements})
    out['checks'] = CHECKS
    (OUT / 'large_words.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))
