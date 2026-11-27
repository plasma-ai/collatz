"""Source-only full-determinant search with controlled cyclic-window widening.

rho=0 is exactly the complete translated min-max height class.
rho=1 is the tested escape; no uniform radius or ordinary nonemptiness claim.
"""

import json
from math import gcd

from check_arithmetic import canonical, carry, cycle, need
from lattice_envelope import actual_word, heights, primitive_root

from output_paths import OUTPUT_DIR as OUT


def window_extrema(w):
    k = len(w)
    ext = w * 2
    lo, hi = [0], [0]
    for t in range(1, k + 1):
        vals = [sum(ext[j : j + t]) for j in range(k)]
        lo.append(min(vals))
        hi.append(max(vals))
    return lo, hi


def discrepancy(source, target):
    target = target * (len(source) // len(target))
    lo, hi = window_extrema(source)
    lt, ht = window_extrema(target)
    return max(max(a - b, c - d) for a, b, c, d in zip(lo, lt, ht, hi))


def search(w, m, b, q, rho):
    k, a = len(w), sum(w)
    lo, hi = window_extrema(w)
    lo = [max(t, lo[t] - rho) for t in range(k + 1)]
    hi = [min(a - k + t, hi[t] + rho) for t in range(k + 1)]
    lo[0] = hi[0] = 0
    lo[k] = hi[k] = a
    d = 2**a - m**k
    modulus = abs(d) // gcd(abs(d), abs(b * q))
    original = (k, max(cycle(w, m, b)))
    prefix = [0]
    word = []
    complete = admitted = rotations = 0
    hits = {}
    adm_words = []

    def rec(c):
        nonlocal complete, admitted, rotations
        j = len(word)
        if j == k:
            # Every nonwrapping block has been tested incrementally.
            # Wrapped blocks are complements of nonwrapping blocks.
            for start in range(k):
                for stop in range(start + 1, k + 1):
                    t = k - (stop - start)
                    mass = a - (prefix[stop] - prefix[start])
                    if not (lo[t] <= mass <= hi[t]):
                        return
            complete += 1
            if c % modulus:
                return
            admitted += 1
            v = tuple(word)
            vv = primitive_root(v)
            ys = cycle(vv, m, b)
            need(all(q % y.denominator == 0 for y in ys), 'ordinary conductor')
            need(min(ys) > 0, 'positive cycle')
            adm_words.append(v)
            if canonical(vv) == canonical(w):
                rotations += 1
                return
            if len(vv) == 1 or (len(vv), max(ys)) >= original:
                return
            key = canonical(vv)
            if key not in hits:
                h = heights(w, v)
                s = 0
                ch = 0
                for i, e in enumerate(w):
                    ch += m ** (k - 1 - i) * 2 ** (s + h[i])
                    s += e
                need(b * q * ch % abs(d) == 0, 'full D height consumer')
                need(2 ** h[0] * ys[0] * d == b * ch, 'exact literal clock root')
                hits[key] = {
                    'word': vv,
                    'height': h,
                    'C_h': ch,
                    'values': list(map(str, ys)),
                    'rank': [len(vv), str(max(ys))],
                    'window_discrepancy': discrepancy(w, v),
                }
            return
        rem = k - j - 1
        for e in range(
            max(1, a - prefix[-1] - hi[rem]), min(hi[1], a - prefix[-1] - lo[rem]) + 1
        ):
            end = prefix[-1] + e
            if any(
                not (lo[j + 1 - start] <= end - prefix[start] <= hi[j + 1 - start])
                for start in range(j + 1)
            ):
                continue
            nc = m * c + 2 ** prefix[-1]
            word.append(e)
            prefix.append(end)
            rec(nc)
            prefix.pop()
            word.pop()

    rec(0)
    return {
        'rho': rho,
        'full_modulus': modulus,
        'positive_words': complete,
        'admitted': admitted,
        'rotations': rotations,
        'hits': list(hits.values()),
    }


def main():
    hard = actual_word(347, 3, 5)
    lower = actual_word(187, 3, 5)
    print('hard lower exact window discrepancy', discrepancy(hard, lower), flush=True)
    retained = (1,) * 12 + (2, 3, 7)
    cases = [
        ('minus5', (1, 2), 3, -1, 1),
        ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1, 1),
        ('five13', (1, 1, 5), 5, 1, 1),
        ('five17', (1, 3, 3), 5, 1, 1),
        ('offset59', (1, 2, 1, 2, 1, 3), 3, 59, 1),
        ('native347', hard, 3, 5, 1),
        ('retainedQ13', retained, 3, 1, 13),
        ('retainedQ1', retained, 3, 1, 1),
    ]
    out = []
    for name, w, m, b, q in cases:
        tests = []
        for rho in (0, 1):
            ans = search(w, m, b, q, rho)
            tests.append(ans)
            print(
                name,
                'rho',
                rho,
                'words',
                ans['positive_words'],
                'admitted',
                ans['admitted'],
                'lower classes',
                len(ans['hits']),
                flush=True,
            )
        out.append({'name': name, 'source': w, 'm': m, 'b': b, 'q': q, 'tests': tests})
        (OUT / 'window_repair.json').write_text(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    main()
