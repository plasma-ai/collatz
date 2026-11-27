"""Uniform source clock for the full Thue--Morse factor language.

Author construction, not independent verification. The mathematical proof is
in L7743_thue_morse_hull_parser/_proof.md. No bound on shift indices is used in the construction.
"""
from fractions import Fraction as F
from functools import lru_cache
import json
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
UTIL = HERE.parents[2] / 'pattern_budgets/evidence/util'
sys.path.insert(0, str(UTIL))
from core import H, J, affine, enabled, native_replay, old_rank, replay, step, terminal_source, v2
import ap_grammar as ap
P, Q = (H + J, J + H)
a, d, cP = affine(P)
aq, dq, cQ = affine(Q)
if not ((a, d) == (aq, dq) and len(P) == len(Q) == 9):
    raise AssertionError('(a, d) == (aq, dq) and len(P) == len(Q) == 9')
q = F(d, a)
beta = v2(d)
delta = F(cQ - cP, d)
k0 = F(cP, d)
if not v2((q * delta).numerator) - v2((q * delta).denominator) == 18:
    raise AssertionError('v2((q * delta).numerator) - v2((q * delta).denominator) == 18')
if not 3 ** 140 < 2 ** 264 < 5 ** 140:
    raise AssertionError('3 ** 140 < 2 ** 264 < 5 ** 140')

def bit(i):
    return i.bit_count() % 2

def target(A):
    return -(F(A) + q * k0 / (1 - q)) / (q * delta)

def bound(A):
    f = target(A)
    n = 1
    if not a ** 5 < 2 ** (6 * beta):
        raise AssertionError('a ** 5 < 2 ** (6 * beta)')
    right_constant = (a - d) * abs(f.numerator) + f.denominator * a
    while 2 ** (6 * beta * n) * (a - d) <= a ** (5 * n) * right_constant:
        n *= 2
    return dict(n=n, impossible_blocks=6 * n + 1)

@lru_cache(maxsize=None)
def prefix_blocks(n):
    return ''.join((Q if bit(i) else P for i in range(8 * n)))

def accepts(word):
    if not word:
        return True
    length = (len(word) + 16) // 9
    n = 1 << (length - 1).bit_length()
    return word in prefix_blocks(n)

def universal_macro_bound(A):
    lo, hi = (F(1), F(256 * (A + 2)))
    t0, t1 = (target(lo), target(hi))
    intercept = target(0)
    slope = target(1) - intercept
    den = intercept.denominator * slope.denominator
    num = max(abs(t0.numerator) * (den // t0.denominator), abs(t1.numerator) * (den // t1.denominator))
    right_constant = (a - d) * num + den * a
    n = 1
    while 2 ** (6 * beta * n) * (a - d) <= a ** (5 * n) * right_constant:
        n *= 2
    return 8 + 9 * (6 * n + 1)

def prefix(A):
    cap = universal_macro_bound(A)
    word, rows = ('', [A])
    while True:
        letter = 'h' if A % 2 == 0 else 'g' if enabled(A) else None
        if letter is None or not accepts(word + letter):
            if not len(word) < cap:
                raise AssertionError((A, len(word), cap))
            return (A, len(word), word, rows)
        A = step(A, letter)
        rows.append(A)
        word += letter
        if not len(word) < cap:
            raise AssertionError((A, len(word), cap))

@lru_cache(maxsize=10000)
def clock(A):
    lead = 0
    if A % 2 == 0:
        lead = v2(A)
        A >>= lead
    B, t, _, _ = prefix(A)
    rest = ap.clock(B)
    return None if rest is None else lead + t + rest

def rank(A):
    t = clock(A)
    return old_rank(A) if t is None else (0, t)

def square(start, n):
    if not (n > 0 and n & n - 1 == 0):
        raise AssertionError('n > 0 and n & n - 1 == 0')
    skip = n - start % n
    j = (start + skip) // n
    same = next((i for i in range(4) if bit(j + i) == bit(j + i + 1)))
    p = skip + same * n
    if not p <= 4 * n:
        raise AssertionError('p <= 4 * n')
    word = [bit(start + i) for i in range(p + 2 * n + 1)]
    if not word[p:p + n] == word[p + n:p + 2 * n]:
        raise AssertionError('word[p:p + n] == word[p + n:p + 2 * n]')
    if not word[p + 2 * n] != word[p]:
        raise AssertionError('word[p + 2 * n] != word[p]')
    return (p, word)

def combinatorics():
    count = 0
    for start in list(range(2048)) + [2 ** 50 - 17, 2 ** 50 + 23, 10 ** 24 + 37]:
        for k in range(8):
            square(start, 2 ** k)
            count += 1
    data = ''.join((str(bit(i)) for i in range(4096)))
    overlap_checks = 0
    for period in range(1, 65):
        for start in range(len(data) - 2 * period):
            if not data[start:start + period + 1] != data[start + period:start + 2 * period + 1]:
                raise AssertionError('data[start:start + period + 1] != data[start + period:start + 2 * period + 1]')
            overlap_checks += 1
    return dict(square_windows=count, overlap_checks=overlap_checks)

def approximants():
    rows = []
    for start in (0, 1, 7, 127, 2 ** 50 - 17):
        for n in (1, 2, 4, 8, 16):
            p, w = square(start, n)
            pre = sum((F(w[i]) * q ** i for i in range(p)), F(0))
            block = sum((F(w[p + i]) * q ** i for i in range(n)), F(0))
            QQ = 1 - q ** n
            PP = QQ * pre + q ** p * block
            x = sum((F(w[i]) * q ** i for i in range(len(w))), F(0))
            error = QQ * x - PP
            value = v2(error.numerator) - v2(error.denominator)
            if not value == beta * (p + 2 * n):
                raise AssertionError('value == beta * (p + 2 * n)')
            if not (a ** (p + n) * PP).denominator == 1:
                raise AssertionError('(a ** (p + n) * PP).denominator == 1')
            if not (a ** (p + n) * QQ).denominator == 1:
                raise AssertionError('(a ** (p + n) * QQ).denominator == 1')
            if not (abs(PP) <= 1 / (1 - q) and 0 < QQ <= 1):
                raise AssertionError('abs(PP) <= 1 / (1 - q) and 0 < QQ <= 1')
            rows.append(dict(start=start, n=n, p=p, error_valuation=value, degree_bound=p + n))
    return rows

def language_test():
    table = prefix_blocks(128)
    checks = 0
    for length in range(1, 14):
        for value in range(1 << length):
            word = ''.join(('g' if value >> i & 1 else 'h' for i in range(length)))
            if not accepts(word) == (word in table):
                raise AssertionError('accepts(word) == (word in table)')
            checks += 1
    return checks

def families():
    out = []
    for start, count in ((0, 16), (0, 32), (7, 32), (12345, 16), (2 ** 50 - 17, 32), (1, 128)):
        code = [bit(start + i) for i in range(count)]
        word = ''.join((Q if b else P for b in code))
        A, b = terminal_source(word)
        tops = replay(A, word)
        if not native_replay(A, word)[0] == b:
            raise AssertionError('native_replay(A, word)[0] == b')
        if not clock(A) == len(word):
            raise AssertionError('clock(A) == len(word)')
        if not count < bound(A)['impossible_blocks']:
            raise AssertionError("count < bound(A)['impossible_blocks']")
        literal_errors = []
        n = 1
        while 6 * n + 1 <= count:
            p, digits = square(start, n)
            pre = sum((F(digits[i]) * q ** i for i in range(p)), F(0))
            block = sum((F(digits[p + i]) * q ** i for i in range(n)), F(0))
            QQ = 1 - q ** n
            PP = QQ * pre + q ** p * block
            ft = target(A)
            if not ft.denominator % 2 == 1:
                raise AssertionError('ft.denominator % 2 == 1')
            integer = a ** (p + n) * (ft.numerator * QQ - ft.denominator * PP)
            if not integer.denominator == 1:
                raise AssertionError('integer.denominator == 1')
            if not v2(integer.numerator) == beta * (p + 2 * n):
                raise AssertionError('v2(integer.numerator) == beta * (p + 2 * n)')
            literal_errors.append(dict(n=n, p=p, valuation=v2(integer.numerator)))
            n *= 2
        chosen = sorted(set([0, 1, 2, 3, 4, 7, 8, 9, len(word) // 2, len(word) - 1]))
        checked = []
        for i in chosen:
            x, y = tops[i:i + 2]
            if not clock(x) == len(word) - i:
                raise AssertionError('clock(x) == len(word) - i')
            if not clock(y) == clock(x) - 1:
                raise AssertionError('clock(y) == clock(x) - 1')
            if not rank(x) > rank(y):
                raise AssertionError('rank(x) > rank(y)')
            for s in (1, 3, 8):
                if not clock(2 ** s * x) == s + clock(x):
                    raise AssertionError('clock(2 ** s * x) == s + clock(x)')
                if not rank(2 ** s * x) > rank(x):
                    raise AssertionError('rank(2 ** s * x) > rank(x)')
            checked.append(i)
        out.append(dict(start=start, count=count, A=str(A), b=str(b), word=word, old_ap_clock=ap.clock(A), new_clock=clock(A), uniform_bound=bound(A), checked_indices=checked, literal_errors=literal_errors))
    return out

def coverage():
    preserved = 0
    for A in range(2, 5000):
        b = 'h' if A % 2 == 0 else 'g' if enabled(A) else None
        if b is None:
            continue
        B = step(A, b)
        if ap.rank(A) > ap.rank(B):
            if not rank(A) > rank(B):
                raise AssertionError('rank(A) > rank(B)')
            preserved += 1
    word = ''.join((J * m + H for m in [1, 2, 4] * 5))
    A, b = terminal_source(word)
    if not native_replay(A, word)[0] == b:
        raise AssertionError('native_replay(A, word)[0] == b')
    end, t, prefix_word, _ = prefix(A)
    return dict(old_payments_checked=preserved, irregular=dict(A=str(A), b=str(b), word=word, prefix_clock=t, prefix=prefix_word, old_ap_clock=ap.clock(A), new_clock=clock(A), first_rank=rank(A), next_rank=rank(step(A, 'g'))))

def main():
    out = {}
    for name, fn in (('combinatorics', combinatorics), ('approximants', approximants), ('language_membership', language_test), ('families', families), ('coverage', coverage)):
        out[name] = fn()
        (HERE.parent / 'output/thue_morse_hull.json').write_text(json.dumps(out, indent=2) + '\n')
        print(name + ': complete', flush=True)
    print(json.dumps(dict(families=[{k: r[k] for k in ('start', 'count', 'old_ap_clock', 'new_clock', 'uniform_bound')} for r in out['families']], coverage=out['coverage']['old_payments_checked'], irregular_clock=out['coverage']['irregular']['new_clock']), indent=2))
if __name__ == '__main__':
    main()
