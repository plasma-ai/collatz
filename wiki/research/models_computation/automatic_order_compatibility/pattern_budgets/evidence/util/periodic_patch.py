"""Source-paid periodic closure of an already terminating, forward-closed basin.

All rotations are kept and arbitrary incoming halvings are retained. A
negative-centre valuation computes the last valid periodic prefix exactly.
"""
import json
from functools import lru_cache
from pathlib import Path
import compressed_patch as cp
H = 'gggh'
J = 'ggggh'
K = H + J

@lru_cache(maxsize=None)
def affine(word):
    a, d, c = (1, 1, 0)
    for ch in word:
        if ch == 'g':
            a, c, d = (81 * a, 81 * c + 65 * d, 64 * d)
        else:
            d *= 2
    return (a, d, c)

def max_prefix(A, word):
    a, d, c = affine(word)
    D = a - d
    if not (D > 0 and c > 0):
        raise ValueError('D > 0 and c > 0')
    L = d.bit_length() - 1
    Z = D * A + c
    j = cp.v2(Z) // L
    numerator = a ** j * (Z // d ** j) - c
    if not numerator % D == 0:
        raise ValueError('numerator % D == 0')
    B = numerator // D
    if not B > 0:
        raise ValueError('B > 0')
    t = j * len(word)
    residual = ''
    for ch in word:
        if not (ch == 'g' and cp.enabled(B) or (ch == 'h' and (not B % 2))):
            break
        B = cp.next_top(B)
        t += 1
        residual += ch
    if not len(residual) < len(word):
        raise ValueError('len(residual) < len(word)')
    return (B, t, dict(repeats=j, residual=residual, rotation=word))

def extend_clock(A, word, base):
    t = base(A)
    if t is not None:
        return t
    leading = 0
    if not A % 2:
        leading = cp.v2(A)
        A >>= leading
    for i in range(len(word)):
        B, t, _ = max_prefix(A, word[i:] + word[:i])
        rest = base(B)
        if rest is not None:
            return leading + t + rest
    return None
base = lambda A: cp.closed_clock(A, 2)
extended = lambda A: extend_clock(A, K, base)

def rank(A):
    t = extended(A)
    return cp.old_rank(A) if t is None else (0, t)

def verify():
    repairs = []
    for j in (1, 2, 3, 8, 32):
        for tail in ('', H * 3 + J * 5, 'g' * 7 + 'h' * 2, H * 7 + 'g' * 5 + 'h' * 4):
            word = K * j + tail
            A, b = cp.terminal_source(word)
            tops, native = cp.replay(A, word)
            if not extended(A) == len(word):
                raise ValueError('extended(A) == len(word)')
            checks = 0
            for x, y in zip([64 * A, 32 * A, 16 * A, 8 * A, 4 * A, 2 * A] + tops, [32 * A, 16 * A, 8 * A, 4 * A, 2 * A] + tops):
                if not rank(x) > rank(y):
                    raise ValueError((x, y, rank(x), rank(y)))
                checks += 1
            repairs.append(dict(j=j, tail=tail, A=A, b=b, clock=len(word), native_clock=len(native) - 1, paid_edges=checks, initial_period=max_prefix(A, K)[2]))
    prefix_checks = 0
    for A in range(1, 10001):
        for i in range(len(K)):
            word = K[i:] + K[:i]
            B, t, _ = max_prefix(A, word)
            C = A
            for q in range(t):
                ch = word[q % len(word)]
                if not (cp.enabled(C) if ch == 'g' else C % 2 == 0):
                    raise ValueError("cp.enabled(C) if ch == 'g' else C % 2 == 0")
                C = cp.next_top(C)
            if not C == B:
                raise ValueError('C == B')
            ch = word[t % len(word)]
            if not not (cp.enabled(C) if ch == 'g' else C % 2 == 0):
                raise ValueError("not (cp.enabled(C) if ch == 'g' else C % 2 == 0)")
            prefix_checks += 1
    old_payments = 0
    for A in range(1, 100001):
        B = cp.next_top(A)
        if B is None:
            continue
        if A % 2 == 0 or cp.old_rank(A) > cp.old_rank(B) or extended(A) is not None:
            if not rank(A) > rank(B):
                raise ValueError((A, B, rank(A), rank(B)))
            old_payments += 1
    new_period = H + J + J
    remaining = []
    for j in (2, 3, 8):
        word = new_period * j
        A, b = cp.terminal_source(word)
        tops, native = cp.replay(A, word)
        gaps = [(x, y) for x, y in zip(tops, tops[1:]) if rank(x) <= rank(y)]
        remaining.append(dict(j=j, A=A, b=b, gaps=gaps, base_clock=base(A), extended_clock=extended(A)))
        twice = lambda A: extend_clock(A, new_period, extended)

        def rank2(A):
            t = twice(A)
            return cp.old_rank(A) if t is None else (0, t)
        if not twice(A) == len(word):
            raise ValueError('twice(A) == len(word)')
        if not all((rank2(x) > rank2(y) for x, y in zip(tops, tops[1:]))):
            raise ValueError('all((rank2(x) > rank2(y) for x, y in zip(tops, tops[1:])))')
        if not all((rank2(2 ** i * A) > rank2(2 ** (i - 1) * A) for i in range(1, 7))):
            raise ValueError('all((rank2(2 ** i * A) > rank2(2 ** (i - 1) * A) for i in range(1, 7)))')
        remaining[-1]['second_closure_clock'] = twice(A)
    report = dict(period=K, repairs=repairs, prefix_checks=prefix_checks, old_payments=old_payments, remaining=remaining)
    (Path(__file__).resolve().parent.parent / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(report, indent=2) + '\n')
    print('repair families', len(repairs), 'prefix checks', prefix_checks, 'preserved payments', old_payments)
    print('first closure gaps', [(x['j'], len(x['gaps']), x['extended_clock'], x['second_closure_clock']) for x in remaining])
if __name__ == '__main__':
    verify()
