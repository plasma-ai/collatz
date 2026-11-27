"""A source-computed exit patch with exact expanding-phase compression.

Retains every halving and every old paid g edge. Fixed compression depth
does not cover all sources: the guarded alternating H/J family proves that.
No clock is returned unless the same source really reaches a raw exit.
"""
from pathlib import Path
import json
OUT = Path(__file__).resolve().parent.parent / 'output'

def v2(x):
    if not x:
        raise ValueError('x')
    return (abs(x) & -abs(x)).bit_length() - 1

def enabled(A):
    return A % 64 == 15

def g(A):
    if not enabled(A):
        raise ValueError('enabled(A)')
    return (81 * A + 65) // 64

def phase(A):
    if not enabled(A):
        raise ValueError('enabled(A)')
    r = v2(17 * A + 65) // 6
    B = (81 ** r * ((17 * A + 65) // 64 ** r) - 65) // 17
    s = v2(B)
    C = B >> s
    return (r, s, C)

def old_rank(A):
    if not A % 2:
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

def expanding_chunk(A):
    r, s, C = phase(A)
    a, d = (81 ** r, 2 ** (6 * r + s))
    c = 65 * (81 ** r - 64 ** r) // 17
    D = a - d
    if s == 0 or D <= 0:
        return (C, r + s, dict(r=r, s=s, repeats=1, expanded=False))
    beta = v2(D * A + c)
    j = (beta - 1) // (6 * r + s)
    if not j >= 1:
        raise ValueError('j >= 1')
    cj = c * (a ** j - d ** j) // D
    numerator = a ** j * A + cj
    if not numerator % d ** j == 0:
        raise ValueError('numerator % d ** j == 0')
    B = numerator // d ** j
    if not (B > 0 and B % 2):
        raise ValueError('B > 0 and B % 2')
    if not v2(D * B + c) == beta - j * (6 * r + s):
        raise ValueError('v2(D * B + c) == beta - j * (6 * r + s)')
    return (B, j * (r + s), dict(r=r, s=s, repeats=j, expanded=True, budget=beta))

def clock(A, cap):
    """At most cap constant expanding-phase runs / other single phases."""
    t = 0
    if not A % 2:
        s = v2(A)
        A >>= s
        t += s
    for _ in range(cap):
        if not enabled(A):
            return t
        A, dt, _ = expanding_chunk(A)
        t += dt
    return t if not enabled(A) else None

def rank(A, cap):
    t = closed_clock(A, cap)
    return old_rank(A) if t is None else (0, t)

def closed_clock(A, cap):
    """Suffix closure: an incomplete first phase may belong to the next run."""
    found = clock(A, cap)
    if found is not None:
        return found
    lead = 0
    if not A % 2:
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
    D, t, _ = expanding_chunk(C)
    rest = clock(D, cap - 1)
    return None if rest is None else lead + r0 + s0 + t + rest

def next_top(A):
    if not A % 2:
        return A // 2
    return g(A) if enabled(A) else None

def terminal_source(word):
    a, d, c = (1, 1, 0)
    for letter in word:
        if letter == 'g':
            a, c, d = (81 * a, 81 * c + 65 * d, 64 * d)
        else:
            d *= 2
    b0 = c * pow(d, -1, a) % a
    b = b0 + a * ((1 - b0) * pow(a, -1, 64) % 64 + 64)
    A = (d * b - c) // a
    if not (A > 0 and b % 64 == 1 and (a * A + c == d * b)):
        raise ValueError('A > 0 and b % 64 == 1 and (a * A + c == d * b)')
    return (A, b)

def replay(A, word):
    tops = [A]
    native = [4 * A]
    for letter in word:
        bits = '001111' if letter == 'g' else '0'
        for bit in bits:
            x = native[-1]
            if not (x > 1 and x % 2 == int(bit)):
                raise ValueError('x > 1 and x % 2 == int(bit)')
            native.append(x // 2 if bit == '0' else (3 * x + 1) // 2)
        A = next_top(A)
        if not (A is not None and native[-1] == 4 * A):
            raise ValueError('A is not None and native[-1] == 4 * A')
        tops.append(A)
    return (tops, native)

def verify():
    repairs = []
    for j in (1, 2, 3, 8, 32, 64):
        for r, s in ((1, 1), (2, 3), (3, 1), (4, 1), (7, 2)):
            word = 'gggh' * j + 'g' * r + 'h' * s
            A, b = terminal_source(word)
            tops, native = replay(A, word)
            if not tops[-1] == b:
                raise ValueError('tops[-1] == b')
            needed = 1 if (r, s) == (3, 1) else 2
            if not clock(A, needed) == len(word):
                raise ValueError('clock(A, needed) == len(word)')
            fails = [(x, y) for x, y in zip(tops, tops[1:]) if rank(x, needed) <= rank(y, needed)]
            incoming = [2 ** i * A for i in range(6, -1, -1)]
            incoming_fails = [(x, y) for x, y in zip(incoming, incoming[1:]) if rank(x, needed) <= rank(y, needed)]
            repairs.append(dict(j=j, r=r, s=s, A=A, b=b, clock=len(word), cap=needed, failures=fails, incoming_failures=incoming_fails, native_clock=len(native) - 1))
    general = []
    for cap in (1, 2, 3):
        failures = []
        checks = 0
        for A in range(1, 100001):
            B = next_top(A)
            if B is None:
                continue
            if A % 2 == 0 or old_rank(A) > old_rank(B) or closed_clock(A, cap) is not None:
                checks += 1
                if rank(A, cap) <= rank(B, cap):
                    failures.append((A, B, rank(A, cap), rank(B, cap)))
        general.append(dict(cap=cap, checks=checks, failures=failures[:10], failure_count=len(failures)))
    alternating = []
    for j in (1, 2, 3, 8):
        word = ('gggh' + 'ggggh') * j
        A, b = terminal_source(word)
        tops, native = replay(A, word)
        chunks = []
        B = A
        while enabled(B):
            C, t, row = expanding_chunk(B)
            chunks.append(row)
            B = C
        if not (B == b and len(chunks) == 2 * j):
            raise ValueError('B == b and len(chunks) == 2 * j')
        if not all((row['repeats'] == 1 for row in chunks)):
            raise ValueError("all((row['repeats'] == 1 for row in chunks))")
        cap = max(1, 2 * j - 2)
        if j >= 2:
            if not (closed_clock(A, cap) is None and rank(A, cap) < rank(g(A), cap)):
                raise ValueError('closed_clock(A, cap) is None and rank(A, cap) < rank(g(A), cap)')
        alternating.append(dict(j=j, A=A, b=b, chunks=chunks, native_clock=len(native) - 1, lower_cap=cap, source_rank=rank(A, cap), first_rank=rank(g(A), cap)))
    result = dict(repairs=repairs, general=general, alternating=alternating)
    (OUT / 'compressed_patch_repaired.json').write_text(json.dumps(result, indent=2) + '\n')
    if not all((not row['failures'] and (not row['incoming_failures']) for row in repairs)):
        raise ValueError("all((not row['failures'] and (not row['incoming_failures']) for row in repairs))")
    if not all((row['failure_count'] == 0 for row in general)):
        raise ValueError("all((row['failure_count'] == 0 for row in general))")
    print('repair failures', [(x['j'], x['r'], x['s'], len(x['failures']), len(x['incoming_failures'])) for x in repairs if x['failures'] or x['incoming_failures']])
    print('general', general)
    print('alternating', [(x['j'], len(x['chunks']), x['source_rank'], x['first_rank']) for x in alternating])
if __name__ == '__main__':
    verify()
