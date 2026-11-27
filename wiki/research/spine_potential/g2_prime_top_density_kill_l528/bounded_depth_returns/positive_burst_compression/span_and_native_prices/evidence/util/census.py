"""Finite enumerations and cycle controls; none asserts a cofinal bound."""

import itertools
import math
import random
from fractions import Fraction

import flint

from .common import allowance, data, integral_rows, kernel_hnf, require
from .enumeration import cases, run
from .polynomial import native


def complete_local(quick):
    for n in range(2, 4 if quick else 6):
        count = 0
        for label, bits in cases(n, 0, full=True):
            d = run(bits, n, label)
            require(d['paid'] and int(d['complete_scalar_gcd']) in (1, 5),
                    'Exhaustive complete divided image failed')
            count += 1
        require(count == 3*2**(3*n-5), 'Incomplete strict local enumeration')
        print(f'complete local divided images: n={n}, words={count}', flush=True)


def support(quick):
    for n in range(2, 5 if quick else 11):
        rng = random.Random(11439+n)
        full = n <= 6
        words = (itertools.product((0, 1), repeat=3*n-3) if full else
                 ([rng.randrange(2) for _ in range(3*n-3)] for _ in range(2000)))
        C = math.prod(9**j-8**j for j in range(1, 2*n+1))
        count = 0
        for bits in words:
            U = data(bits, n)
            if U is None:
                continue
            H = flint.fmpz_mat(integral_rows(U)).transpose().hnf()
            delta = math.prod(abs(int(H[i, i])) for i in range(n))
            require(delta > 0, 'Native rational rank defect')
            for p in (2, 3):
                while delta % p == 0:
                    delta //= p
            while (g := math.gcd(delta, C)) > 1:
                delta //= g
            require(delta == 1, 'Prime support outside orders at most 2n')
            count += 1
        if full:
            require(count == 3*2**(3*n-5), 'Incomplete prime-support census')
        else:
            require(count == {7: 1518, 8: 1514, 9: 1499, 10: 1549}[n],
                    'Different seeded support sample')
        print(f'finite all-prime support: n={n}, words={count}', flush=True)


def spans(quick):
    configs = [('TM', n) for n in ((6,) if quick else (6, 12, 18, 24))]
    configs += [('1010010101', n) for n in ((9,) if quick else (9, 18, 24))]
    for name, n in configs:
        count = 0
        for c in range(2, n+1):
            eps = ([j.bit_count() % 2 for j in range(19*n+2)] if name == 'TM'
                   else [int(name[j % len(name)]) for j in range(19*n+2)])
            if eps[18*n+1-c] < eps[18*n-c]:
                continue
            _, _, _, U = native(name, n, 18*n, c)
            A = flint.fmpz_mat(integral_rows(U))
            K = kernel_hnf(A.tolist()).lll()
            require(K.rank() == K.nrows() == A.ncols()-A.rank(), 'Incomplete native span')
            require(K*A.transpose() == flint.fmpz_mat(K.nrows(), n), 'Native span equations fail')
            require(max(abs(int(x)) for row in K.tolist() for x in row) <= allowance(n),
                    'Finite all-cutoff span unpaid')
            count += 1
        print(f'finite native spans: word={name}, n={n}, cutoffs={count}', flush=True)


def controls():
    cycles = [(3, -1, [1]), (3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (3, 1, [-5, -7, -10]), (5, 1, [1, 3, 8, 4, 2]),
              (5, 1, [13, 33, 83, 208, 104, 52, 26])]
    for mult, sign, orbit in cycles:
        aa, bb, cc = 1, 1, 0
        for j, x in enumerate(orbit):
            if x % 2:
                y = (mult*x+sign)//2
                aa, bb, cc = mult*aa, 2*bb, mult*cc+sign*bb
            else:
                y = x//2
                aa, bb, cc = aa, 2*bb, cc
            require(y == orbit[(j+1) % len(orbit)], 'Cycle fails to close')
        require(bb*orbit[0] == aa*orbit[0]+cc, 'Wrong composite cycle identity')
        require(Fraction(orbit[0])+Fraction(cc, aa-bb) == 0, 'Cycle Gamma not zero')
    languages = [('1101110', 243, 128, 287), ('1110110', 243, 128, 251),
                 ('110', 9, 8, 5), ('101', 9, 8, 7),
                 ('11110111000', 2187, 2048, 2363),
                 ('11110110100', 2187, 2048, 2491)]
    for word, A, B, c in languages:
        aa, bb, cc = 1, 1, 0
        for bit in word:
            if bit == '1':
                aa, bb, cc = 3*aa, 2*bb, 3*cc+bb
            else:
                aa, bb, cc = aa, 2*bb, cc
        require((aa, bb, cc) == (A, B, c), 'Wrong literal shortcut language')
    for K in (16, 18, 20):
        require(2**(3*K*K+6*K) < 5**(2*K*K+8), 'Quinary leading margin nonnegative')


def mixed():
    rng = random.Random(3733)
    types = [rng.choice((1, 2)) for _ in range(100)]
    signatures = [tuple(types[59+i-j] for i in range(1, 41)) for j in range(61)]
    require(len(set(signatures)) == 61, 'Type-alignment counterexample fails')
    for a, k in ((24, 16), (60, 40)):
        word = [i.bit_count() % 2 for i in range(a+k+2)]
        types = [m for v in word for m in ((1, 2) if v == 0 else (2, 1))]
        aa, bb, cc = 1, 1, 0
        for m in types:
            A, B = 3**(2*m+3), 2**(3*m+4)
            aa, bb, cc = A*aa, B*bb, A*cc-B*bb
        mod = 2*bb
        x = (-cc*pow(aa, -1, mod)) % mod+mod
        xs = [x]
        for m in types:
            A, B = 3**(2*m+3), 2**(3*m+4)
            require(x > 0 and x & -x == B, 'Missing exact complete even tail')
            x = A*x//B-1
            xs.append(x)
        xx = xs[::2]
        A, B, offsets = 3**12, 2**17, (-411008, -379904)
        require(all(B*xx[j+1] == A*xx[j]+offsets[v] for j, v in enumerate(word)),
                'Paired fixed-multiplier identity fails')
        digits = [offsets[v]//128 for v in word]
        T = [[digits[a-1+i-j] for j in range(a+1)] for i in range(1, k+1)]
        K = kernel_hnf(T).lll()
        for row in K.tolist():
            Q = list(map(int, row))
            vals = [sum(Q[t]*xx[j-t] for t in range(a+1))
                    for j in range(a, a+k+1)]
            require(vals[0] % (B**k) == 0 and
                    all(B*y == A*x for x, y in zip(vals, vals[1:])),
                    'Paired exact divisibility or propagation fails')
