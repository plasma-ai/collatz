"""Direct modular cross-checks of sparse seam updates and exact witnesses."""

from __future__ import annotations

import itertools
import math

from checking import require
from construction import deflated_all
from search import WordCuts, perturb
from sign_cut import allcuts, cf_data, data, jacobi, standard


def direct_rho_mod(word, modulus):
    r, height = 0, 0
    for a in word:
        r = (3 * r + pow(2, height, modulus)) % modulus
        height += a
    return r


def direct_chord(word, i, ell):
    n = abs((1 << sum(word)) - 3 ** len(word))
    z = word[i:] + word[:i]
    u, v = z[:ell], z[ell:]
    ru, rv = direct_rho_mod(u, n), direct_rho_mod(v, n)
    gu, gv = math.gcd(ru, n), math.gcd(rv, n)
    if gu != 1 or gv != 1:
        return {'cut': [i, ell], 'gcd': [gu, gv], 'pass': gu == gv}
    lhs = jacobi(ru * rv, n)
    rhs = jacobi(-pow(3, len(v), n) * pow(2, sum(u), n), n)
    return {
        'cut': [i, ell],
        'gcd': [gu, gv],
        'lhs': lhs,
        'rhs': rhs,
        'pass': lhs == rhs,
    }


def validate_sparse():
    terms, _ = cf_data()
    count = 0
    for j in range(4, 9):
        word = standard(j, terms)
        engine = WordCuts(word)
        k = len(word)
        if j == 4:
            seams = list(range(k))
            chords = [(i, end) for i in range(k) for end in range(i + 1, k)]
        else:
            seams = sorted({0, 1, 2, k // 3, k // 2, k - 2, k - 1})
            chords = [(0, 1), (0, k // 2), (0, k - 1), (1, k // 2), (k - 2, k - 1)]
        for s, t in itertools.combinations(seams, 2):
            for ds, dt in itertools.product((-1, 1), repeat=2):
                defects = ((s, ds), (t, dt))
                changed = perturb(word, defects)
                for i, end in chords:
                    direct = direct_chord(changed, i, end - i)
                    require(
                        direct == engine.chord(i, end, defects), (j, defects, i, end)
                    )
                    count += 1
    return count


def prime_by_trial(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


def validate_witnesses():
    rows = []
    for word, expected in [
        ((1, 3, 1, 4, 3), (887, 3853)),
        ((1, 1, 1, 8, 10), (2243, 2096909)),
    ]:
        _, _, rho, delta = data(word)
        require((rho, delta) == expected)
        require(prime_by_trial(delta), ('prime conductor', delta))
        require(rho % delta != 0)
        original, repaired = allcuts(word), deflated_all(word)
        require(all(r['gcd'] == [1, 1] and r['pass'] for r in original))
        require(all(r['pass'] for r in repaired))
        rows.append({'word': word, 'rho': rho, 'delta': delta, 'chords': original})
    require(data((1, 2, 3, 2))[2:] == (133, 175))
    require(WordCuts((1, 2, 3, 2)).chord(1, 2)['gcd'] == [1, 5])
    # Separate conductor-product zero: the native 5x+1 unit-numerator cut.
    require(data((1,), 5)[2:] == (1, -3))
    require(data((1, 5), 5)[2:] == (7, 39))
    require(jacobi(-25 * 2, 3) == 1 and jacobi(-3 * 39, 3) == 0)
    return rows
