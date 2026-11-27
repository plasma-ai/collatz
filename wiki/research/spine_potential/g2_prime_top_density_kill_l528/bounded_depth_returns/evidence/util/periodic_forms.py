"""Periodic-continuation forms, exact mismatch valuations and controls."""
import random
from math import gcd
from fractions import Fraction
from .return_minors import Tape
from .recurrence_defects import sparse_word
from .return_borders import critical, sources, Border, one_case
from .arithmetic import seed, carry, step, valuation
from .checks import require

def certificate(v, u, a=3, b=1):
    L = len(v)
    p = len(u)
    o = sum(u)
    O = sum(v)
    Delta = (1 << p) - a ** o
    C = carry(u, a)
    C0 = carry(v, a)
    A = a ** O * Delta
    B = b * (Delta * C0 - (1 << L) * C)
    g = gcd(A, B)
    require(g % 2 == 1, 'g % 2 == 1')
    A //= g
    B //= g
    if A < 0:
        A, B = (-A, -B)
    return dict(A=A, B=B, g=g, Delta=Delta, C=C, cut=L, period=p, height_bits=(abs(A) + abs(B)).bit_length())

def finite_checks():
    rng = random.Random(10190120)
    count = 0
    for a, b in ((3, 1), (3, -1), (5, 1)):
        for _ in range(160):
            v = [rng.randrange(2) for _ in range(rng.randrange(13))]
            u = [rng.randrange(2) for _ in range(rng.randrange(1, 9))]
            k = rng.randrange(1, 9)
            w = v + u * k
            f = certificate(v, u, a, b)
            n = seed(w, a, b) + (1 << len(w))
            value = f['A'] * n + f['B']
            require(value % (1 << len(w)) == 0, 'value % (1 << len(w)) == 0')
            x = n
            for bit in v:
                require(x % 2 == bit, 'x % 2 == bit')
                x = step(x, a, b)
            raw = a ** sum(v) * f['Delta'] * n + b * (f['Delta'] * carry(v, a) - (1 << len(v)) * f['C'])
            require(raw == (1 << len(v)) * (f['Delta'] * x - b * f['C']), "raw == (1 << len(v)) * (f['Delta'] * x - b * f['C'])")
            if f['Delta'] < 0 and b == 1:
                require(f['A'] > 0 and f['B'] > 0 and value, "f['A'] > 0 and f['B'] > 0 and value")
            if value:
                require(1 << len(w) <= n * (abs(f['A']) + abs(f['B'])), "1 << len(w) <= n * (abs(f['A']) + abs(f['B']))")
            count += 1
    return count

def sparse_exact():
    w, _ = sparse_word(9500)
    tape = Tape(w)
    out = []
    for a, K in [(0, 16), (52, 3136)]:
        f = certificate(w[:a], [1, 1, 0])
        first = a + 3 * K + 2
        q = first + 1
        R = tape.residue(q)
        ell = valuation(f['A'] * R + f['B'])
        require(ell == first, 'ell == first')
        f.update(repetitions=K, first_mismatch=first, precision=ell, surplus=ell - f['height_bits'], Q=q)
        out.append(f)
    target = out[-1]
    require(target['A'] == 5559060566555523 and target['B'] == 26669402925934991, "target['A'] == 5559060566555523 and target['B'] == 26669402925934991")
    return out

def critical_identification():
    w = critical(250)
    target = (39, -829)
    hits = []
    for cut in range(21):
        for period in range(1, 31):
            f = certificate(w[:cut], w[cut:cut + period])
            if (f['A'], f['B']) == target:
                expected = w[:cut] + w[cut:cut + period] * 300
                first = next((i for i in range(cut + period, 250) if w[i] != expected[i]))
                val = valuation(f['A'] * Tape(w).residue(first + 1) + f['B'])
                require(val == first, 'val == first')
                hits.append(dict(cut=cut, period=period, first_mismatch=first))
    require(hits, 'hits')
    return hits

def constants():
    require(Fraction(8, 7) ** 4 < 2, 'Fraction(8, 7) ** 4 < 2')
    require(Fraction(16, 15) ** 4 < Fraction(3, 2), 'Fraction(16, 15) ** 4 < Fraction(3, 2)')
    require(Fraction(8192, 2 ** 15) == Fraction(1, 4), 'Fraction(8192, 2 ** 15) == Fraction(1, 4)')
    from collections import defaultdict
    cases = 0
    for prefix in ((), (0,), (1, 0), (1, 1, 0), (1, 1, 1, 0)):
        dist = {prefix: Fraction(1)}
        for L in range(1, 25):
            cur = {prefix: Fraction(1)}
            while any((len(s) < L for s in cur)):
                nxt = defaultdict(Fraction)
                for s, p in cur.items():
                    if len(s) >= L:
                        nxt[s] += p
                    else:
                        nxt[s + (1, 1, 0)] += p / 2
                        nxt[s + (1, 1, 1, 0)] += p / 2
                cur = nxt
            probs = defaultdict(Fraction)
            for s, p in cur.items():
                probs[s[:L]] += p
            bound = Fraction(1, 2 ** max(0, L // 4 - 1))
            require(max(probs.values()) <= bound, 'max(probs.values()) <= bound')
            cases += 1
    return dict(union_constant_upper=8192, threshold=60, probability_upper='1/4', cylinder_cases=cases)

def content_example():
    tape = sources()['fixed_p5']
    require(tape.w[:12] == [1, 1, 1, 0] * 3, 'tape.w[:12] == [1, 1, 1, 0] * 3')
    row = one_case(Border(tape), 1, 2, 5, 3, 6)
    forms = row['forms']
    pairs = [(f['A'], f['B']) for f in forms]
    require(pairs == [(1, 1), (1, 1), (1, 1), (1, 1), (11, 19), (553, 769)], 'pairs == [(1, 1), (1, 1), (1, 1), (1, 1), (11, 19), (553, 769)]')
    require(pairs[5] == tuple((27 * a + 256 * b for a, b in zip(pairs[4], pairs[0]))), 'pairs[5] == tuple((27 * a + 256 * b for a, b in zip(pairs[4], pairs[0])))')
    require(not row['content_separable'], "not row['content_separable']")
    return dict(base_order=1, borders=row['borders'], pairs=pairs, delta=row['delta'])
