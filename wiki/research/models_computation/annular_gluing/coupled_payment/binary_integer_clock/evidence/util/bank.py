"""Finite construction tests of the stopped binary bank, conditional on GH."""

from fractions import Fraction as F

from height import need

WORDS = ((1, 2, 1, 1, 2), (1, 1, 2, 1, 2))


def v2(n):
    return (n & -n).bit_length() - 1


def bank(m):
    cap = 2 + ((m + 3).bit_length() - 1) // 6
    return 3 * (m + 3) + 45 * (cap + 1) + 8 * (m.bit_length() - 1) + 12, cap


def examine(m):
    need(m >= 3 and m % 2 == 1, 'positive odd original above one')
    K, cap = bank(m)
    n, t, x, E = m, 0, F(1), F(0)
    need(K - 8 * (m.bit_length() - 1) >= m + 1, 'initial solvency')
    complete = 0

    def take():
        nonlocal n, t, x, E
        a = v2(3 * n + 1)
        E += x / 3
        n = (3 * n + 1) >> a
        x *= F(1 << a, 3)
        t += 1
        need(x * n == m + E, 'same-original identity')
        slack = K - t - 8 * (n.bit_length() - 1) - x * (n + 1)
        need(slack >= 0, f'literal bank at original {m}, time {t}')
        return a

    candidates, position = list(WORDS), 0
    while n != 1:
        a = take()
        candidates = [word for word in candidates if word[position] == a]
        if not candidates:
            break
        position += 1
        if position == 5:
            complete += 1
            candidates, position = list(WORDS), 0
        need(t <= 1000, 'parser limit exhausted; no uncensored result')
    exit_time = t
    need(complete <= cap, 'finite block cap')
    need(m + E < m + 3, 'exit mass bound')
    while n != 1 and v2(3 * n + 1) >= 2:
        take()
    if n != 1:
        need(take() == 1, 'one paid rise')
    return K, complete, exit_time, t, n


def source(word):
    a, b, q = 1, 0, 1
    for digit in word:
        a, b, q = 243 * a, 243 * b + (287 if digit == 0 else 251) * q, 128 * q
    modulus = 4 * q
    return ((3 * q - b) * pow(a, -1, modulus)) % modulus


def check(fixtures):
    values = set(range(3, 4096, 2))
    retained = 14038596381612258492094717403681371
    values.update((27, 41, retained))
    values.update(((1 << (6 * k + 2)) - 13) // 9 for k in range(1, 25))
    values.update((-19 * pow(11, -1, 1 << d)) % (1 << d) for d in (8, 16, 32, 64))
    # These are explicit source inputs here; height.check independently
    # recomputes their minimality for L9314 rather than trusting this asset.
    values.update((36 * row['least_y'] - 251) // 115 for row in fixtures)
    values.update(source((d,) * h) for d in (0, 1) for h in (2, 4, 8, 16, 32, 64))
    need(len(values) == 2126, 'exact construction-test source coverage')
    kept = None
    for m in sorted(values):
        row = examine(m)
        if m == retained:
            kept = row
    need(kept == (42115789144836775476284152211045983, 18, 92, 93,
                  1215264873115376425242585137959458020261), 'retained long fixture')
    for a, b, m, length, expected_D, expected_laps in (
        (3, -1, 5, 2, 4, 86), (3, -1, 17, 7, 2224, 30),
        (5, 1, 13, 3, -36, 66), (5, 1, 17, 3, -48, 70),
    ):
        K, _ = bank(m)
        n, A, C = m, 0, 0
        for _ in range(length):
            val = v2(a * n + b)
            C = a * C + (1 << A)
            A += val
            n = (a * n + b) >> val
        need(n == m, 'native control lap')
        need((1 << A) - b * C - a ** length == expected_D, 'native final D')
        laps = (K - 8 * (m.bit_length() - 1)) // length + 1
        need(laps == expected_laps, 'explicit control failure lap')
        need(length * laps + 8 * (m.bit_length() - 1) > K,
             'unconditional cycle extension exceeds the bank')
    return '2126 same-original stopped paths and four repeated-cycle failures'
