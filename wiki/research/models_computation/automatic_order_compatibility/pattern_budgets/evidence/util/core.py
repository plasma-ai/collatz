"""Pure helpers for exact guarded subsystem experiments; no import-time jobs."""
from functools import lru_cache
import sys
sys.set_int_max_str_digits(0)
H = 'gggh'
J = 'ggggh'

def v2(x):
    if not x:
        raise ValueError('x')
    return (abs(x) & -abs(x)).bit_length() - 1

def enabled(A):
    return A % 64 == 15

def step(A, letter):
    if letter == 'g':
        if not enabled(A):
            raise ValueError('enabled(A)')
        return (81 * A + 65) // 64
    if not (letter == 'h' and A % 2 == 0):
        raise ValueError("letter == 'h' and A % 2 == 0")
    return A // 2

@lru_cache(maxsize=None)
def affine(word, multiplier=81, offset=65):
    a, d, c = (1, 1, 0)
    for letter in word:
        if letter == 'g':
            a, c, d = (multiplier * a, multiplier * c + offset * d, 64 * d)
        else:
            if not letter == 'h':
                raise ValueError("letter == 'h'")
            d *= 2
    return (a, d, c)

def terminal_source(word):
    a, d, c = affine(word)
    b0 = c * pow(d, -1, a) % a
    b = b0 + a * ((1 - b0) * pow(a, -1, 64) % 64 + 64)
    A, rem = divmod(d * b - c, a)
    if not (not rem and A > 0 and (b % 64 == 1)):
        raise ValueError('not rem and A > 0 and (b % 64 == 1)')
    return (A, b)

def replay(A, word):
    tops = [A]
    for letter in word:
        A = step(A, letter)
        tops.append(A)
    return tops

def native_replay(A, word):
    n = 4 * A
    count = 0
    for letter in word:
        for bit in '001111' if letter == 'g' else '0':
            if not (n > 1 and n % 2 == int(bit)):
                raise ValueError('n > 1 and n % 2 == int(bit)')
            n = n // 2 if bit == '0' else (3 * n + 1) // 2
            count += 1
        A = step(A, letter)
        if not n == 4 * A:
            raise ValueError('n == 4 * A')
    return (A, count)

def phase(A):
    if not enabled(A):
        raise ValueError('enabled(A)')
    r = v2(17 * A + 65) // 6
    B = (81 ** r * ((17 * A + 65) // 64 ** r) - 65) // 17
    s = v2(B)
    return (r, s, B >> s)

def chunk(A):
    r, s, C = phase(A)
    a, d = (81 ** r, 2 ** (6 * r + s))
    c = 65 * (81 ** r - 64 ** r) // 17
    D = a - d
    if s == 0 or D <= 0:
        return (C, r + s, dict(r=r, s=s, repeats=1))
    beta = v2(D * A + c)
    j = (beta - 1) // (6 * r + s)
    B, rem = divmod(a ** j * ((D * A + c) // d ** j) - c, D)
    if not (j >= 1 and (not rem) and (B > 0) and B % 2):
        raise ValueError('j >= 1 and (not rem) and (B > 0) and B % 2')
    return (B, j * (r + s), dict(r=r, s=s, repeats=j))

def candidates(A):
    if A % 2 == 0:
        A >>= v2(A)
    out = {1}
    rows = []
    for _ in range(6):
        if not enabled(A):
            break
        A, _, row = chunk(A)
        if (row['r'], row['s']) == (4, 1):
            out.add(row['repeats'])
            if len(rows) == 1 and rows[0]['r'] < 4 and (rows[0]['s'] == 1):
                out.add(row['repeats'] + 1)
        rows.append(row)
    out.add(2 + sum((row['repeats'] for row in rows)))
    return sorted(out)

def basic_clock(A, cap):
    t = 0
    if A % 2 == 0:
        s = v2(A)
        A >>= s
        t += s
    for _ in range(cap):
        if not enabled(A):
            return t
        A, dt, _ = chunk(A)
        t += dt
    return t if not enabled(A) else None

def closed_clock(A, cap=4):
    found = basic_clock(A, cap)
    if found is not None:
        return found
    lead = 0
    if A % 2 == 0:
        lead = v2(A)
        A >>= lead
    if not enabled(A):
        return lead
    r0, s0, C = phase(A)
    if not enabled(C):
        return lead + r0 + s0
    r1, s1, _ = phase(C)
    if not (s0 == s1 and r0 <= r1 and (81 ** r1 > 2 ** (6 * r1 + s1))):
        return None
    D, t, _ = chunk(C)
    rest = basic_clock(D, cap - 1)
    return None if rest is None else lead + r0 + s0 + t + rest

def old_rank(A):
    if A % 2 == 0:
        s = v2(A)
        C = A >> s
        return (C if enabled(C) else 0, s)
    if not enabled(A):
        return (0, 0)
    r, s, C = phase(A)
    if not enabled(C):
        return (0, r + s)
    if C < A:
        return (C, r + s)
    return (0, 0)
