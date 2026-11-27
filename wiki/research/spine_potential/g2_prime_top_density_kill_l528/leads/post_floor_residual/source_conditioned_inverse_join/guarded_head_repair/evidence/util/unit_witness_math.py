"""Complete finite source proof and exact guarded code-graft controls.

No library file is an executable input. All enumerated sources are ordinary
positive integers. Expected runtime is under a minute; no depth-capped inverse
search supplies an all-length conclusion.
"""

from __future__ import annotations

from fractions import Fraction


def need(condition, why):
    if not condition:
        raise RuntimeError(why)


def trajectory(n):
    x = n
    seen = set()
    bits = []
    p = 0
    while x not in seen:
        need(len(bits) < 100000, 'finite verification did not finish')
        seen.add(x)
        yield x, len(bits), p, ''.join(bits)
        b = x % 2
        x = (3 * x + 1) // 2 if b else x // 2
        p += b
        bits.append(str(b))
    need(x in (1, 2), 'unexpected periodic endpoint')


def first_hit(n, y):
    hits = [(s, p, w) for x, s, p, w in trajectory(n) if x == y]
    need(len(hits) == 1, 'expected one ordinary hit')
    return hits[0]


def run_word(n, word, a=3, c=1):
    x = n
    for b in word:
        need(x % 2 == int(b), 'wrong literal parity')
        x = (a * x + c) // 2 if b == '1' else x // 2
        need(x > 0, 'nonpositive state')
    return x


def inverse_budget(y, word):
    z = y
    k = Fraction(1)
    pay = Fraction(0)
    for b in word[::-1]:
        if b == '1':
            need(z % 3 == 2, 'unpaid ternary guard')
            z = (2 * z - 1) // 3
            k *= Fraction(3, 2)
        else:
            z *= 2
            k /= 2
            pay += k
        need(z > 0 and z % 3 != 0, 'nonunit state')
        need(k * (z + 1) == y + 1 - pay, 'unpaid even cost')
    return z, k, pay


def witness_checks():
    expected = [
        (703, 30, 20),
        (937, 32, 21),
        (1055, 29, 19),
        (1249, 34, 22),
        (1406, 31, 20),
        (1583, 28, 18),
        (1874, 33, 21),
        (2110, 30, 19),
        (2111, 30, 19),
    ]
    heads = []
    for n in range(1, 2287):
        if n % 3 == 0:
            continue
        for y, s, p, w in trajectory(n):
            if y == 2287 and 3**p > 2**s:
                need(w[::-1].startswith('00010'), 'missing common inverse prefix')
                heads.append((n, s, p))
    need(heads == expected, 'complete head census differs')
    maximum = max(Fraction(3**p, 2**s) for n, s, p in heads)
    need(maximum == Fraction(3**20, 2**30), 'unit inverse maximum')
    # Every high-clock head has length >=28 and begins 00010 backwards.
    # Thus none begins any of the proposed code's first whole blocks.
    for prefix in ('01', '00011', '010001'):
        need(
            not '00010'.startswith(prefix) and not prefix.startswith('00010'),
            'branch rejection',
        )

    n, m, t, y = 1567, 703, 7, 8930
    s, p, v = first_hit(m, y)
    tt, O, w = first_hit(n, y)
    need((s, p, tt, O) == (74, 49, 7, 6), 'graft indices')
    need(run_word(n, w) == y and run_word(m, v) == y, 'literal joins')
    for word in (w, v):
        for j in range(len(word) + 1):
            need(3 ** word[:j].count('1') >= 2**j, 'contracting prefix')
    need(
        v[::-1].startswith('001') and not v[::-1].startswith('1'),
        'old incomparable sibling',
    )
    A = Fraction(3**O, 2**t)
    k = Fraction(3**p, 2**s)
    need(k / A == Fraction(3**43, 2**67) > 1, 'relative clock')
    for u in (0, 1, 2, 3, 10, 10**6):
        nn = n + 2**7 * 3**44 * u
        mm = m + 3 * 2**74 * u
        yy = y + 3**50 * u
        need(0 < mm < nn and nn % 3 and mm % 3, 'ordinary family rank')
        need(run_word(nn, w) == run_word(mm, v) == yy, 'family closure')
        need(inverse_budget(yy, w)[:2] == (nn, A), 'original complete budget')
        need(inverse_budget(yy, v)[:2] == (mm, k), 'donor complete budget')
    # Exact ternary refinement: one depth-two leaf to depth fifty.
    r = 2
    mod = 9
    siblings = []
    for d in range(2, 50):
        digit = (y // mod) % 3
        siblings.extend((r + b * mod, 3 * mod) for b in range(3) if b != digit)
        r += digit * mod
        mod *= 3
    leaves = siblings + [(r, mod)]
    need(
        len(siblings) == 96
        and sum(Fraction(1, M) for R, M in leaves) == Fraction(1, 9),
        'graft cover',
    )
    for j, (R, M) in enumerate(leaves):
        need(R % 9 == 2, 'wrong original cell')
        for S, N in leaves[:j]:
            need((R - S) % min(M, N) != 0, 'overlap')
    need((r, mod) == (8930, 3**50), 'target cell')
    # Controls: cycle repetition gives gain for minus; a real finite plus-five
    # collision does not imply anything about all plus-five trajectories.
    need(run_word(5, '110', 3, -1) == 5 and Fraction(9, 8) > 1, 'minus cycle control')
    need(run_word(5, '1', 5, 1) == 13, 'plus-five finite graft control')
    return {
        'unit_sources_completed': sum(n % 3 != 0 for n in range(1, 2287)),
        'high_clock_heads': heads,
        'unit_maximum_at_2287': str(maximum),
        'code_maximum_at_2287': '1',
        'graft_original_word': w,
        'graft_donor_word': v,
        'relative_gain': str(k / A),
        'added_ternary_leaves': 96,
        'family_controls': 6,
        'scope': 'finite exact selector failure and guarded family; no universal gain supplier',
    }
