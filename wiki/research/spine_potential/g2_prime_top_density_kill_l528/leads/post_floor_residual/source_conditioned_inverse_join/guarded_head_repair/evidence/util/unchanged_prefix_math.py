"""Exact special-source first tests and unchanged-prefix HG transport.

The source scan uses completed first descents and induction on the positive
source. It admits every head length/count at the listed finite endpoints.
It does not claim an infinite tight trajectory or a universal selector.
"""

from __future__ import annotations

from fractions import Fraction as F

from .transfer_math import data, require, run


def trajectory(n, length):
    x = n
    p = c = 0
    word = ''
    result = [(x, p, c, word)]
    for t in range(length):
        bit = x % 2
        word += str(bit)
        if bit:
            p += 1
            c = 3 * c + 2**t
        x = (3 * x + 1) // 2 if bit else x // 2
        result.append((x, p, c, word))
    return result


def first_gain(n, units_only=False):
    require(not units_only or n % 3 != 0, 'unit original for the pruned normalization')
    target = [(n, 0, 0, '')]
    x, o, c, word = n, 0, 0, ''
    for t in range(1, 2001):
        bit = x % 2
        word += str(bit)
        if bit:
            o += 1
            c = 3 * c + 2 ** (t - 1)
        x = (3 * x + 1) // 2 if bit else x // 2
        target.append((x, o, c, word))
        if 3**o < 2**t:
            break
    else:
        raise RuntimeError('coefficient-stop guard exhausted; no conclusion')
    L = F(2**t * x, 3**o)
    upper = L.__ceil__() - 1
    wanted = {row[0] for row in target}
    best = {}
    steps = 0

    def visit(y, x, p, m, word):
        if x not in wanted:
            return
        clock = F(3**p, 2**m)
        previous = best.get(x)
        if (
            previous is None
            or clock > previous[0]
            or (clock == previous[0] and y < previous[1])
        ):
            best[x] = (clock, y, m, p, word)

    visit(1, 1, 0, 0, '')
    visit(1, 2, 1, 1, '1')
    for y in range(2, upper + 1):
        if units_only and y % 3 == 0:
            continue
        z, p, m, word = y, 0, 0, ''
        visit(y, z, p, m, word)
        while z >= y:
            bit = z % 2
            p += bit
            z = (3 * z + 1) // 2 if bit else z // 2
            m += 1
            word += str(bit)
            visit(y, z, p, m, word)
            steps += 1
            require(
                m <= 10000, 'first descent guard exhausted; no all-length conclusion'
            )
    for t, (x, o, c, word) in enumerate(target):
        require(x in best, 'original head supplies a target hit')
        k, y, m, p, v = best[x]
        gain = k / F(3**o, 2**t)
        if gain > 1 or (gain == 1 and y < n):
            require(run(y, v) == x, 'literal gain head')
            M, P, C = data(v)
            require(2**M * x - C == 3**P * y, 'full incoming guard')
            return {
                'n': n,
                'first_gain': t,
                'endpoint': x,
                'source': y,
                'M': m,
                'P': p,
                'O': o,
                'odd_excess': p - o,
                'gain': str(gain),
                'word': v,
                'deep_beyond_source': 3 ** max(0, p - o) > n,
                'source_cap': upper,
                'source_scan_steps': steps,
                'unit_sources_only': units_only,
                'scope': 'all incoming lengths/counts at earlier listed endpoints',
            }
    raise RuntimeError('final coefficient contraction must yield an empty-head gain')


def hg_opportunities(n, horizon):
    rows = trajectory(n, horizon)
    original_word = rows[-1][3]
    opportunities = []
    for s in range(horizon):
        if original_word[s] != '1' or (s and original_word[s - 1] == '1'):
            continue
        k = 0
        while s + k < horizon and original_word[s + k] == '1':
            k += 1
        if original_word[s + k : s + k + 2] != '00':
            continue
        endpoint_time = s + k + 2
        a = original_word[:s]
        v = a + '1' * (k - 1) + '01'
        h, Q, Ca = data(a)
        M, P, Cv = data(v)
        x, O, _, _ = rows[endpoint_time]
        A = F(3**O, 2**endpoint_time)
        chi = F(Ca + 2**h, 3**Q)
        q = F(2**M * x - Cv, 3**P)
        require(q == (n - chi) / 2, 'full-prefix HG source identity')
        require(F(3**P, 2**M) / A == 2, 'formal gain two')
        denominator, defect = chi.denominator, 0
        while denominator % 3 == 0:
            denominator //= 3
            defect += 1
        require(denominator == 1, 'only a ternary denominator')
        J = n + chi
        lattice_quotient = 3**defect * J / 2**h
        require(
            lattice_quotient.denominator == 1 and lattice_quotient >= 1,
            'bounded-height denominator price: 3^e J is a positive multiple of 2^h',
        )
        suffixes = []
        for cut in range(M + 1):
            tail = v[cut:]
            m, p, c = data(tail)
            source = F(2**m * x - c, 3**p)
            if source.denominator == 1:
                require(
                    source > 0 and run(int(source), tail) == x,
                    'every legal suffix guard',
                )
                suffixes.append((F(3**p, 2**m) / A, int(source), cut, tail))
        best = max(suffixes, key=lambda r: (r[0], -r[1]))
        opportunities.append(
            {
                's': s,
                'k': k,
                'end': endpoint_time,
                'chi': str(chi),
                'formal_source': str(q),
                'defect': defect,
                'lattice_quotient': int(lattice_quotient),
                'best_suffix_gain': str(best[0]),
                'best_source': best[1],
                'cut': best[2],
                'suffix': best[3],
            }
        )
    return opportunities


def family_screen():
    counts = {
        'direct_odd_incoming': 0,
        'two_step_contraction': 0,
        'even_k_hg': 0,
        'remaining': 0,
    }
    for j in range(6):
        for k in range(2, 21):
            for sign in (-1, 1):
                n = 3**j * 2**k + sign
                if sign == 1:
                    require(
                        run(n, '10') == (3 * n + 1) // 4 < n,
                        'actual plus-family contraction',
                    )
                    counts['two_step_contraction'] += 1
                elif j:
                    y = (2 * n - 1) // 3
                    require(
                        3 * y == 2 * n - 1 and 0 < y < n and run(y, '1') == n,
                        'minus-family initial gain with full guard',
                    )
                    counts['direct_odd_incoming'] += 1
                elif k % 2 == 0:
                    w, v = '1' * k + '00', '1' * (k - 1) + '01'
                    x = run(n, w)
                    require(run((n - 1) // 2, v) == x, 'Mersenne even-k cancellation')
                    counts['even_k_hg'] += 1
                else:
                    counts['remaining'] += 1
    require(sum(counts.values()) == 228, 'complete stated screen')
    return counts
