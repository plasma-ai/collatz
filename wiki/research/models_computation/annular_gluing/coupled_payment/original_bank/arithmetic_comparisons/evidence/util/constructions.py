"""Finite exact constructions; written proofs carry the general claims.

All obligations call require and remain active under Python optimization.
LLL supplies eligible rows, never shortest-vector or nonexistence claims.
The two imported modules are retained public comparison and bank arithmetic.
"""
import importlib.util
import itertools
import json
import math
import os
import random
from fractions import Fraction as F
from pathlib import Path

import flint

HERE = Path(__file__).resolve().parents[1]
ASSETS = HERE / 'assets'
ORIGINAL_BANK = HERE.parents[1]


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


ck = module('arithmetic_comparison_base', ORIGINAL_BANK / 'balanced_comparisons/evidence/util/checks.py')
os.environ['COMPARISON_OUTPUT'] = str(HERE / 'output')
bk = module('arithmetic_bank_base', ORIGINAL_BANK / 'evidence/util/bank_checks.py')
require = ck.require


def data(name):
    return json.loads((ASSETS / name).read_text())


def logq(x):
    return math.log2(x.numerator) - math.log2(x.denominator) if x else None

def least_source(w, P, Q):
    mod = Q ** len(w)
    inv = pow(P, -1, mod)
    y = 0
    for e in reversed(w):
        y = (Q * y - (P - Q) * e) * inv % mod
    return y

def complexity(w, h):
    return len({tuple(w[s:s + h]) for s in range(len(w) - h + 1)})

def clock(w, P, Q, y):
    L = len(w)
    h = (L - 1) // 2
    if h < 1 or complexity(w, h) > h + 1:
        return False
    seen = {}
    repeat = None
    for s in range(h + 2):
        key = tuple(w[s:s + h])
        require(len(key) == h, 'len(key) == h')
        if key in seen:
            repeat = (seen[key], s)
            break
        seen[key] = s
    require(repeat is not None, 'repeat is not None')
    require(Q ** (2 * h + 1) < (y + 1) * P ** (h + 1), 'Q ** (2 * h + 1) < (y + 1) * P ** (h + 1)')
    if L >= 6:
        require((y + 1) ** 2 > 2 ** L, '(y + 1) ** 2 > 2 ** L')
    if P == 243 and L >= 4:
        require(y + 1 > 2 ** L, 'y + 1 > 2 ** L')
    if P == 2187 and L >= 3:
        require(y + 1 > 2 ** L, 'y + 1 > 2 ** L')
    return True

def fibonacci(L):
    a, b = ([0], [0, 1])
    while len(b) < L:
        a, b = (b, b + a)
    return b[:L]

def stopped(w):
    P, Q, R = (243, 128, 115)
    L = len(w)
    y = ck.source(w, P, Q)
    end = y
    for e in w:
        end = (P * end + R * e) // Q
    k = (2 - end) * pow(R * P ** L, -1, Q) % Q
    y += R * Q ** L * k
    m = 36 * (y + 9) // 115 - 5
    require(115 * (m + 5) == 36 * (y + 9) and m > 0 and (m % 2 == 1), '115 * (m + 5) == 36 * (y + 9) and m > 0 and (m % 2 == 1)')
    ck.replay(y, w, P, Q)
    end = y
    for e in w:
        end = (P * end + R * e) // Q
    require(end % Q == 2, 'end % Q == 2')
    for h in range(1, L + 1):
        require(complexity(w, h) <= h + 1, 'complexity(w, h) <= h + 1')
    require(clock(w, P, Q, y), 'clock(w, P, Q, y)')
    n, A, C, power, t = (m, 0, 0, 1, 0)
    rows = []
    vals = []

    def append():
        x = F(2 ** A, power)
        rows.append(dict(t=t, n=n, A=A, C=C, p=power, x=x, j=n.bit_length() - 1, mass=x * (n + 1), W=x * (n - 1)))
        require(2 ** A * n == power * m + C, '2 ** A * n == power * m + C')

    def edge():
        nonlocal n, A, C, power, t
        z = 3 * n + 1
        a = (z & -z).bit_length() - 1
        C = 3 * C + 2 ** A
        A += a
        power *= 3
        n = z >> a
        t += 1
        vals.append(a)
        append()
        return a
    append()
    for e in w:
        desired = (1, 2, 1, 1, 2) if e else (1, 1, 2, 1, 2)
        require(tuple((edge() for _ in range(5))) == desired, 'tuple((edge() for _ in range(5))) == desired')
    require(n == 36 * (end + 9) // 115 - 5, 'n == 36 * (end + 9) // 115 - 5')
    candidates = [(1, 2, 1, 1, 2), (1, 1, 2, 1, 2)]
    for j in range(5):
        a = edge()
        candidates = [b for b in candidates if b[j] == a]
        if not candidates:
            break
    require(not candidates, 'not candidates')
    exit_t = t
    while n > 1:
        z = 3 * n + 1
        a = (z & -z).bit_length() - 1
        edge()
        if a == 1:
            break
        require(t - exit_t < 4 * m.bit_length() + 20, 't - exit_t < 4 * m.bit_length() + 20')
    Ncap = max(5, 1 + (128 * (m + 3) + 1).bit_length())
    K = 3 * (m + 3) + 45 * (Ncap + 1) + 8 * (m.bit_length() - 1) + 12
    require(max((r['t'] + 8 * r['j'] + r['mass'] for r in rows)) <= K, "max((r['t'] + 8 * r['j'] + r['mass'] for r in rows)) <= K")
    exchanges = bk.coupled_lift(rows, K)
    return dict(L=L, word=''.join(map(str, w)), original=m, native_source=y, K=K, Ncap=Ncap, exit_t=exit_t, end_t=t, end_n=n, exchanges=exchanges)

def select(w, P, Q, theta):
    N = len(w)
    d = theta.numerator * N // theta.denominator
    n = d + 1
    r = N - d - 1
    rows = ck.kernel(w, d)
    b = min(rows, key=lambda b: (sum((x * x for x in b)), tuple(b)))
    Hbox = n if n >= 2 * r else (n + 1) ** (r // (n - r) + 2)
    require(sum((x * x for x in b)) <= n * Hbox ** 2, 'sum((x * x for x in b)) <= n * Hbox ** 2')
    a = ck.numerator(w, b, d)
    B, A = (flint.fmpz_poly(b), flint.fmpz_poly(a))
    factor = flint.fmpz_poly([-Q, P])
    removed = 0
    while True:
        dd = max(B.degree(), A.degree(), 0)
        bb, aa = (list(map(int, B.coeffs())), list(map(int, A.coeffs())))
        U, V, T = ck.evaluate(w, bb, dd, P, Q, a=aa)
        if U or V:
            break
        norm = sum((int(x) ** 2 for x in B.coeffs()))
        B1, br = divmod(B, factor)
        A1, ar = divmod(A, factor)
        require(not br and (not ar), 'not br and (not ar)')
        require(sum((int(x) ** 2 for x in B1.coeffs())) < norm, 'sum((int(x) ** 2 for x in B1.coeffs())) < norm')
        B, A = (B1, A1)
        removed += 1
    require(sum(map(abs, bb)) <= n * Hbox, 'sum(map(abs, bb)) <= n * Hbox')
    require(T <= n * Hbox * P ** (d + 1), 'T <= n * Hbox * P ** (d + 1)')
    raw = F(Q ** N, T)
    root = None if U == 0 else F(-(P - Q) * V, P * U)
    return (dict(N=N, d=dd, d_bound=d, b=bb, a=aa, U=U, V=V, T=T, H=sum(map(abs, bb)), Hbox=Hbox, raw_bits=logq(raw), root=root, removed=removed), raw)

def admissible(root, P, Q):
    if root is None or root.denominator != 1 or root < 1:
        return False
    residue = {243: 106, 2187: 0}.get(P)
    return residue is None or int(root) % (P - Q) == residue

def positive_control(N):
    y = 1
    w = []
    for _ in range(N):
        e = y % 2
        w.append(e)
        y = (3 * y + e) // 2
    return w

def run(w, P, Q, label, theta, source=None):
    if source is None:
        source = ck.source(w, P, Q)
    ck.replay(source, w, P, Q)
    out = []
    prev = None
    prices = []
    for N in range(12, len(w) + 1):
        row, raw = select(w[:N], P, Q, theta)
        U, V, T = (row['U'], row['V'], row['T'])
        root = row['root']
        D = P * source * U + (P - Q) * V
        require(D % Q ** N == 0 and abs(D) < (source + 1) * T, 'D % Q ** N == 0 and abs(D) < (source + 1) * T')
        row['source_aligned'] = D == 0
        guard = not admissible(root, P, Q)
        certificate = raw if guard else F(0)
        kind = 'root_guard' if guard else None
        if guard:
            require(D != 0, 'D != 0')
        if prev:
            U0, V0, T0 = ck.evaluate(w[:N], [0] + prev['b'], prev['d'] + 1, P, Q, source)
            require((U0, V0, T0) == (Q * prev['U'], Q * prev['V'], Q * prev['T']), "(U0, V0, T0) == (Q * prev['U'], Q * prev['V'], Q * prev['T'])")
            if U0 * V - U * V0:
                pair = min(raw, F(Q ** N, T0))
                require(D or P * source * U0 + (P - Q) * V0, 'D or P * source * U0 + (P - Q) * V0')
                if pair > certificate:
                    certificate, kind = (pair, 'adjacent_pair')
            if P != 3:
                require(max(row['d'], prev['d'] + 1) <= 3 * N // 4, "max(row['d'], prev['d'] + 1) <= 3 * N // 4")
        if certificate:
            require(source + 1 > certificate, 'source + 1 > certificate')
        row['certificate_bits'] = logq(certificate)
        row['certificate_kind'] = kind
        if root is not None and root.denominator == 1:
            rho = least_source(w[:N], P, Q)
            if U:
                modulus = Q ** N // math.gcd(abs(U), Q ** N)
                require((int(root) - rho) % modulus == 0, '(int(root) - rho) % modulus == 0')
                require(modulus >= F(P) * raw, 'modulus >= F(P) * raw')
                row['root_precision_bits'] = modulus.bit_length() - 1
        retain = N in (12, 24, 48, 80, 120, 160, 192, 256, 320, 384, 512) or N == len(w)
        if prev and root != prev['root']:
            retain = True
        saved = {k: v for k, v in row.items() if retain or k not in ('b', 'a', 'U', 'V', 'T')}
        out.append(saved)
        prices.append(certificate)
        prev = row
        if N % 64 == 0:
            print(label, P, N, 'raw', round(logq(raw), 3), 'root', str(root)[:60], 'cert', None if not certificate else round(logq(certificate), 3), flush=True)
    result = dict(label=label, P=P, Q=Q, theta=str(theta), source=source, word=''.join(map(str, w)), profile=out, max_certificate_bits=logq(max(prices, default=F(0))))
    if P == 3:
        require(source == 1 and all((c < 2 for c in prices)), 'source == 1 and all((c < 2 for c in prices))')
        tail = 0
        for row in reversed(out):
            if row['root'] != 1:
                break
            tail += 1
        result['final_constant_root_1_length'] = tail
        result['aligned_rows'] = sum((row['source_aligned'] for row in out))
    return result

def rational_control(a, denominator, N):
    word = []
    for _ in range(N):
        e = a % 2
        word.append(e)
        a = (3 * a + denominator * e) // 2
        require(a > 0 and math.gcd(a, denominator) == 1, 'a > 0 and math.gcd(a, denominator) == 1')
    return word

def real_guards(row, P, Q):
    b, d, U, V, H = (row[k] for k in ('b', 'd', 'U', 'V', 'H'))
    robust = abs(U) * P ** row['N'] > P ** d * H * Q ** row['N']
    signed = U * (P * U + (P - Q) * V) > 0 or (U == 0 and V != 0)
    lead = next((i for i, v in enumerate(b) if v))
    completion = all((b[j] * b[lead] <= 0 for j in range(lead + 1, len(b)))) and U * b[lead] > 0
    return robust or signed or completion

def word_test(word, label, rational_source=None):
    P, Q = (3, 2)
    integer_source = least_source(word, P, Q) or Q ** len(word)
    ck.replay(integer_source, word, P, Q)
    rows, old, best_real, best_integer = ([], None, F(0), F(0))
    adjacent_events = []
    for N in range(12, len(word) + 1):
        row, raw = select(word[:N], P, Q, F(9, 16))
        U, V, T = (row[k] for k in ('U', 'V', 'T'))
        D = P * integer_source * U + V
        require(D % Q ** N == 0 and abs(D) < (integer_source + 1) * T, 'D % Q ** N == 0 and abs(D) < (integer_source + 1) * T')
        real = raw if real_guards(row, P, Q) else F(0)
        guarded = not admissible(row['root'], P, Q)
        integer = raw if guarded else F(0)
        if guarded:
            require(D, 'D')
        if old:
            shifted = ck.evaluate(word[:N], [0] + old['b'], old['d'] + 1, P, Q, integer_source)
            require(shifted == (Q * old['U'], Q * old['V'], Q * old['T']), "shifted == (Q * old['U'], Q * old['V'], Q * old['T'])")
            if old['U'] * V - U * old['V']:
                pair = min(raw, F(Q ** (N - 1), old['T']))
                real, integer = (max(real, pair), max(integer, pair))
                if old['root'] == 1:
                    adjacent_events.append(dict(N=N, old_root=old['root'], new_root=row['root'], old=old, new=row, price=pair))
        require(not integer or integer_source + 1 > integer, 'not integer or integer_source + 1 > integer')
        if rational_source is not None:
            a, den = (rational_source.numerator, rational_source.denominator)
            num = P * a * U + den * V
            require(num % Q ** N == 0, 'num % Q ** N == 0')
            require(abs(num) < (a + den) * T, 'abs(num) < (a + den) * T')
            if raw >= a + den:
                require(num == 0 and row['root'] == rational_source, "num == 0 and row['root'] == rational_source")
                require(not real_guards(row, P, Q), 'not real_guards(row, P, Q)')
            require(real < a + den, 'real < a + den')
        row['real_certificate_bits'] = logq(real)
        row['integer_certificate_bits'] = logq(integer)
        if N not in (12, 24, 48, 80, 120, 160, 161, 162, 192, 256, 320) and N != len(word):
            saved = {k: v for k, v in row.items() if k not in ('b', 'a', 'U', 'V', 'T')}
        else:
            saved = row
        rows.append(saved)
        old = row
        best_real, best_integer = (max(best_real, real), max(best_integer, integer))
    tail = 0
    for row in reversed(rows):
        if row['root'] != rational_source:
            break
        tail += 1
    return dict(label=label, word=''.join(map(str, word)), integer_source=integer_source, rational_source=rational_source, profile=rows, final_rational_root_length=tail, best_real_bits=logq(best_real), best_integer_bits=logq(best_integer), adjacent_events=adjacent_events)

def structural_tests():
    count = 0
    for N in range(12, 513):
        for theta in (F(2, 3), F(9, 16)):
            d = N * theta.numerator // theta.denominator
            n, r = (d + 1, N - d - 1)
            H = n if n >= 2 * r else (n + 1) ** (r // (n - r) + 2)
            require((H + 1) ** n > (n * H + 1) ** r, '(H + 1) ** n > (n * H + 1) ** r')
            count += 1
    rng = random.Random(39503003)
    divisions = []
    for P, Q in ((9, 8), (243, 128), (2187, 2048), (3, 2)):
        factor = flint.fmpz_poly([-Q, P])
        for size in range(1, 18):
            c = [rng.randrange(-7, 8) for _ in range(size)]
            c[-1] = c[-1] or 1
            C = flint.fmpz_poly(c)
            b = list(map(int, (factor * C).coeffs()))
            norm = sum((x * x for x in b))
            energy = c[0] ** 2 + c[-1] ** 2 + sum(((c[j] - c[j - 1]) ** 2 for j in range(1, size)))
            require(norm == (P - Q) ** 2 * sum((x * x for x in c)) + P * Q * energy, 'norm == (P - Q) ** 2 * sum((x * x for x in c)) + P * Q * energy')
            require(norm > sum((x * x for x in c)), 'norm > sum((x * x for x in c))')
        word = ([0, 1, 1, 0, 1, 0, 0] * 8)[:48]
        row, _ = select(word, P, Q, F(2, 3))
        B, A = (flint.fmpz_poly(row['b']), flint.fmpz_poly(row['a']))
        B2, A2 = (factor * B, factor * A)
        d = max(B2.degree(), A2.degree())
        U, V, _ = ck.evaluate(word, list(map(int, B2.coeffs())), d, P, Q, a=list(map(int, A2.coeffs())))
        require((U, V) == (0, 0), '(U, V) == (0, 0)')
        require(divmod(B2, factor) == (B, flint.fmpz_poly([])), 'divmod(B2, factor) == (B, flint.fmpz_poly([]))')
        require(divmod(A2, factor) == (A, flint.fmpz_poly([])), 'divmod(A2, factor) == (A, flint.fmpz_poly([]))')
        divisions.append(dict(P=P, Q=Q, row=row, common_B=list(map(int, B2.coeffs())), common_A=list(map(int, A2.coeffs()))))
    return dict(box_checks=count, contraction_checks=68, divisions=divisions)
