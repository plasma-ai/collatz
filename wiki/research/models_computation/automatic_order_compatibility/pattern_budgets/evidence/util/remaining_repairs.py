"""Test the repairs for concrete residual AP-parser failures."""
from functools import lru_cache
from pathlib import Path
import json
import ap_grammar as ap
from core import H, J, affine, v2, enabled, step, old_rank, terminal_source, replay
from height_budget import rank as height_rank

def periodic_prefix(A, word):
    a, d, c = affine(word)
    D = a - d
    if not (D > 0 and c > 0):
        raise ValueError('D > 0 and c > 0')
    Z = D * A + c
    j = v2(Z) // (d.bit_length() - 1)
    B, rem = divmod(a ** j * (Z // d ** j) - c, D)
    if not (not rem and B > 0):
        raise ValueError('not rem and B > 0')
    t = j * len(word)
    for letter in word:
        if not (enabled(B) if letter == 'g' else B % 2 == 0):
            return (B, t)
        B = step(B, letter)
        t += 1
    raise AssertionError('repetition budget should be maximal')

def extension(word, base):

    @lru_cache(maxsize=100000)
    def clock(A):
        known = base(A)
        if known is not None:
            return known
        lead = 0
        if A % 2 == 0:
            lead = v2(A)
            A >>= lead
        for i in range(len(word)):
            B, t = periodic_prefix(A, word[i:] + word[:i])
            rest = base(B)
            if rest is not None:
                return lead + t + rest
        return None
    return clock

def check():
    period = J + H + J * 2 + H + J * 4 + H
    extended = extension(period, ap.clock)
    rows = []
    for count in (3, 5, 12):
        word = period * count
        A, b = terminal_source(word)
        tops = replay(A, word)
        if not extended(A) == len(word):
            raise ValueError('extended(A) == len(word)')
        for x, y in zip(tops, tops[1:]):
            if not extended(y) == extended(x) - 1:
                raise ValueError('extended(y) == extended(x) - 1')
        if not extended(64 * A) == extended(A) + 6:
            raise ValueError('extended(64 * A) == extended(A) + 6')
        rows.append(dict(count=count, A=A, b=b, AP_clock=ap.clock(A), repaired_clock=extended(A)))
    fib = [1, 2, 3, 5, 8, 13, 21, 34]
    word = ''.join((J * m + H for m in fib))
    A, b = terminal_source(word)
    tops = replay(A, word)
    values = []
    i = 0
    for m in fib:
        values.append(height_rank(tops[i], m))
        i += len(J) * m + len(H)
    if not all((x > y for x, y in zip(values, values[1:]))):
        raise ValueError('all((x > y for x, y in zip(values, values[1:])))')
    nested = extension(J, extension(H, ap.clock))
    old = []
    for code in ('HHHJHJHJ', 'JHHJHJHJ'):
        word = ''.join((H if c == 'H' else J for c in code))
        X, Y = terminal_source(word)
        xs = replay(X, word)
        if not nested(X) == len(word):
            raise ValueError('nested(X) == len(word)')
        if not all((nested(y) == nested(x) - 1 for x, y in zip(xs, xs[1:]))):
            raise ValueError('all((nested(y) == nested(x) - 1 for x, y in zip(xs, xs[1:])))')
        old.append(dict(code=code, A=X, b=Y, AP_clock=ap.clock(X), repaired_clock=nested(X)))
    tm = []
    for count in (16, 32):
        word = ''.join((J + H if i.bit_count() % 2 else H + J for i in range(count)))
        X, Y = terminal_source(word)
        tm.append(dict(blocks=count, A=X, b=Y, AP_clock=ap.clock(X), periodic_extension_clock=extended(X), nested_clock=nested(X)))
    (Path(__file__).resolve().parent.parent / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(dict(periodic_repairs=rows, Fibonacci=dict(exponents=fib, A=A, b=b, ranks=values), nested_repairs=old, Thue_Morse=tm), indent=2) + '\n')
    print('period repairs', len(rows), 'Fibonacci ranks', values, 'old witness repairs', len(old), 'TM clocks', [(r['blocks'], r['AP_clock'], r['periodic_extension_clock'], r['nested_clock']) for r in tm])
if __name__ == '__main__':
    check()
