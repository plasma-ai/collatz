"""Bounded adjacent-block search before any existing elementary payment.

Run with the campaign one-GiB wrapper, nice 10, uv run --no-sync.
This is evidence only, not a universal exhaustion.
"""
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import json
from collections import Counter
from pathlib import Path
ROOT = OUT

def val(n, p):
    if not n > 0:
        raise AssertionError
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def kap(n):
    k = val(n, 3)
    return 2 ** k * (n // 3 ** k)

def pay(n):
    odd = n // 2 ** val(n, 2)
    q = kap(odd + 1)
    qodd = kap(n + 1)
    if qodd % 2 == 0:
        q = min(q, qodd)
    return q

def step(n):
    return (n // 2, 'E') if n % 2 == 0 else ((3 * n + 1) // 2, 'O')

def replay(n, word):
    for ch in word:
        if not (n % 2 == 0) == (ch == 'E'):
            raise AssertionError
        n = n // 2 if ch == 'E' else (3 * n + 1) // 2
    return n
counts = Counter()
best = None
found = []
for i in range(2, 81):
    for w in range(1, 2001, 2):
        if w % 3 == 0:
            continue
        R, U = (2 ** i * w, 3 ** i * w)
        n, A, D, r = (U - 1, '', -1, 0)
        counts['originals'] += 1
        for ell in range(1000):
            if pay(n) < R:
                counts['stopped_earlier_payment'] += 1
                break
            n1, c1 = step(n)
            n2, c2 = step(n1)
            if ell == 1 and A == 'E' and (c1 == 'E'):
                counts['stopped_initial_half_source'] += 1
                break
            counts['unpaid_positions'] += 1
            if ell >= 1 and c1 == c2:
                den = 3 ** r
                num = 8 * D + 5 * 2 ** ell
                if num % den == 0:
                    c = num // den
                    Up = 9 * U + c if c1 == 'O' else (U - c) // 9 if U > c and (U - c) % 9 == 0 else 0
                    if Up > 0 and Up % 6 == 3:
                        counts['canonical_pairs'] += 1
                        Q = kap(Up)
                        if not replay(Up - 1, A + ('OO' if c1 == 'E' else 'EE')) == n2:
                            raise AssertionError
                        if best is None or Q * best['R'] < best['Q'] * R:
                            best = {'R': R, 'U': U, 'i': i, 'w': w, 'Q': Q, 'Up': Up, 'A': A, 'block': c1 * 2}
                        if Q < R:
                            row = {'R': R, 'U': U, 'i': i, 'w': w, 'Q': Q, 'Up': Up, 'A': A, 'block': c1 * 2, 'middle_payment': pay(n1), 'meeting_payment': pay(n2)}
                            found.append(row)
                            print('PAYING', json.dumps(row), flush=True)
            if c1 == 'O':
                D = 3 * D + 2 ** ell
                r += 1
            A += c1
            n = n1
        else:
            counts['clock_cap'] += 1
result = {'i_range': [2, 80], 'w_odd_unit_bound': 2000, 'clock_cap': 1000, 'counts': dict(counts), 'smallest_ratio': best, 'paying': found}
(ROOT / 'adjacent_height.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
