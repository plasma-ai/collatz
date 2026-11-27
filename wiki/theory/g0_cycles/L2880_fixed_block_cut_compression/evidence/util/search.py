"""Bounded, exact construction searches with declared finite domains."""

from __future__ import annotations

import itertools
import json
import math
from collections import Counter

from checking import require
from sign_cut import allcuts, cf_data, cut, data, jacobi, standard


class WordCuts:
    def __init__(self, word):
        self.word = tuple(word)
        self.k = len(word)
        self.a = sum(word)
        self.d = (1 << self.a) - 3**self.k
        self.n = abs(self.d)
        self.p3 = [pow(3, i, self.n) for i in range(2 * self.k + 1)]
        self.heights, self.pref = [0], [0]
        for e in self.word * 2:
            self.pref.append(
                (3 * self.pref[-1] + pow(2, self.heights[-1], self.n)) % self.n
            )
            self.heights.append(self.heights[-1] + e)
        self.twos = [pow(2, a, self.n) for a in self.heights]
        self.itwos = [pow(2, -a, self.n) for a in self.heights]
        self.signs = [jacobi(-1, self.n), jacobi(2, self.n), jacobi(3, self.n)]
        self.moves = {-1: pow(2, -1, self.n), 0: 1, 1: 2 % self.n}

    def arc(self, i, length, defects=()):
        n = self.n
        j = i + length
        r = (self.pref[j] - self.p3[length] * self.pref[i]) * self.itwos[i] % n
        delta_i = 0
        for s, d in defects:
            t = (s - i) % self.k
            if t < length:
                r += (
                    (self.moves[d] - 1)
                    * self.p3[length - 1 - t]
                    * self.twos[i + t]
                    * self.itwos[i]
                )
            if t == 0:
                delta_i = d
        return r * self.moves[-delta_i] % n

    def chord(self, i, j, defects=()):
        ell = j - i
        ru = self.arc(i, ell, defects)
        rv = self.arc(j, self.k - ell, defects)
        gu, gv = math.gcd(ru, self.n), math.gcd(rv, self.n)
        if gu != 1 or gv != 1:
            return {'cut': [i, ell], 'gcd': [gu, gv], 'pass': gu == gv}
        au = self.heights[j] - self.heights[i]
        au += sum(d * ((s == j) - (s == i)) for s, d in defects)
        lhs = jacobi(ru * rv, self.n)
        rhs = (
            self.signs[0]
            * self.signs[1] ** (au % 2)
            * self.signs[2] ** ((self.k - ell) % 2)
        )
        return {
            'cut': [i, ell],
            'gcd': [gu, gv],
            'lhs': lhs,
            'rhs': rhs,
            'pass': lhs == rhs,
        }

    def first_failure(self, defects=()):
        priority = set()
        for s, d in defects:
            for t in ((s - 1) % self.k, (s + 1) % self.k):
                priority.add(tuple(sorted((s, t))))
        if len(defects) == 2:
            priority.add(tuple(sorted((defects[0][0], defects[1][0]))))
        for i, j in sorted(priority):
            row = self.chord(i, j, defects)
            if not row['pass']:
                return row
        for ell in range(1, self.k):
            for i in range(self.k - ell):
                j = i + ell
                if (i, j) not in priority:
                    row = self.chord(i, j, defects)
                    if not row['pass']:
                        return row
        return None


def perturb(word, defects):
    z = list(word)
    for s, d in defects:
        z[(s - 1) % len(z)] += d
        z[s] -= d
    return tuple(z)


def finite_two_defects():
    terms, pq = cf_data()
    rows = []
    for j in range(4, 9):
        w = standard(j, terms)
        engine = WordCuts(w)
        counts = Counter()
        witnesses = []
        for s in range(len(w)):
            for t in range(s + 1, len(w)):
                for ds, dt in itertools.product((-1, 1), repeat=2):
                    defects = ((s, ds), (t, dt))
                    changes = Counter()
                    for pos, d in defects:
                        changes[(pos - 1) % len(w)] += d
                        changes[pos] -= d
                    valid = all(w[pos] + d >= 1 for pos, d in changes.items())
                    category = 'valid' if valid else 'formal_invalid'
                    counts[category] += 1
                    fail = engine.first_failure(defects)
                    if fail:
                        counts[category + '_rejected'] += 1
                        counts[
                            category
                            + ('_by_gcd' if 'lhs' not in fail else '_by_symbol')
                        ] += 1
                    else:
                        counts[category + '_passes'] += 1
                        if len(witnesses) < 12:
                            z = perturb(w, defects)
                            witnesses.append(
                                {
                                    'defects': defects,
                                    'valid': valid,
                                    'word': z,
                                    'rho_mod_abs_delta': engine.arc(0, len(w), defects),
                                }
                            )
                    if j == 4 and valid:
                        z = perturb(w, defects)
                        direct = allcuts(z)
                        require(
                            all(row['pass'] for row in direct) == (fail is None),
                            "all((row['pass'] for row in direct)) == (fail is None)",
                        )
                        for record in direct:
                            i, ell = record['cut']
                            require(
                                record == engine.chord(i, i + ell, defects),
                                'record == engine.chord(i, i + ell, defects)',
                            )
        require(
            sum(counts[x] for x in ('valid', 'formal_invalid'))
            == 2 * len(w) * (len(w) - 1),
            "sum((counts[x] for x in ('valid', 'formal_invalid'))) == 2 * len(w) * (len(w) - 1)",
        )
        row = {
            'j': j,
            'K': len(w),
            'A': sum(w),
            'delta': engine.d,
            'counts': dict(counts),
            'passing_witnesses': witnesses,
        }
        print(
            json.dumps({k: v for k, v in row.items() if k != 'passing_witnesses'}),
            flush=True,
        )
        rows.append(row)
    return {
        'scope': 'Every unordered pair of distinct cyclic seams of s_j, each pair of signs; fixed representatives; all unordered vertex pairs until first failure, full check on passes. Formal invalid letters evaluated in Z[1/2] modulo odd Delta.',
        'levels': rows,
    }


def finite_one_defect():
    counts = Counter()
    by_k = {}
    witnesses = []
    for ktotal in range(2, 17):
        local = Counter()
        for m in range(2, ktotal + 1):
            for k in range(1, (ktotal - 1) // (m - 1) + 1):
                kp = ktotal - (m - 1) * k
                for h, hp in itertools.product(range(1, 17), repeat=2):
                    if (k, h) == (kp, hp):
                        continue
                    w = (
                        (1,) * (kp - 1)
                        + (hp + 1,)
                        + ((1,) * (k - 1) + (h + 1,)) * (m - 1)
                    )
                    e = WordCuts(w)
                    category = 'plus' if e.d > 0 else 'minus'
                    local[category] += 1
                    fail = e.first_failure()
                    if fail:
                        local[category + '_rejected'] += 1
                    else:
                        local[category + '_passes'] += 1
                        if len(witnesses) < 1000:
                            witnesses.append(
                                {
                                    'category': category,
                                    'm_k_h_kp_hp': [m, k, h, kp, hp],
                                    'word': w,
                                    'delta': e.d,
                                    'rho': data(w)[2],
                                }
                            )
        by_k[ktotal] = dict(local)
        counts.update(local)
        print(json.dumps({'K': ktotal, **local}), flush=True)
    return {
        'scope': "2<=K<=16; 1<=h,h'<=16; all m>=2 and k,k'>=1 with (m-1)k+k'=K, distinct circuits; C' first, all chord endpoints. Counts are parameter representations, not distinct necklaces.",
        'counts': dict(counts),
        'by_K': by_k,
        'passing_examples': witnesses,
    }


def construction():
    # Formula candidate: w=(3,2^n), n odd. The special cut evaluates
    # J(rho(2^n), Delta)=J(4^n-3^n, Delta)=(-1)^((n-1)/2).
    rows = []
    for n in range(1, 66, 2):
        w = (3,) + (2,) * n
        row = cut(w, 0, 1)
        require(
            row['lhs'] == (-1) ** ((n - 1) // 2), "row['lhs'] == (-1) ** ((n - 1) // 2)"
        )
        require(row['rhs'] == -1, "row['rhs'] == -1")
        first = WordCuts(w).first_failure()
        rows.append({'n': n, 'K': n + 1, 'cut_after_3': row, 'first_failure': first})
    return rows
