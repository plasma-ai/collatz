"""Exact tests of affine-constant repair and failure of small post-wrap carriers."""
from pathlib import Path
import sys, json, random
from math import gcd
from collections import Counter
import gmpy2 as g
from gmpy2 import mpz
HERE = Path(__file__).resolve().parent
import source as sgr
stats = Counter()
first = None
for d in range(1, 2001):
    Q = mpz(1) << d + 1
    R = 5 * Q - 13
    C = -Q - 1
    if not (R + 5 * C == -18 and R % 2 and C % 2):
        raise ArithmeticError('R + 5 * C == -18 and R % 2 and C % 2')
    if not min(sgr.val(R, 3), sgr.val(C, 3)) <= 2:
        raise ArithmeticError('min(sgr.val(R, 3), sgr.val(C, 3)) <= 2')
    if not R * 2 - abs(C) >= Q * 2:
        raise ArithmeticError('R * 2 - abs(C) >= Q * 2')
    stats['projected_pairs'] += 1
for seed in (10, 27, 2473):
    w, tau = sgr.mixed_word(seed)
    src = sgr.literal(w)
    K = src['K']
    h = src['h']
    rng = random.Random(seed)
    for _ in range(100):
        bottom = rng.randrange(0, 8)
        top = K - 1 - rng.randrange(0, 8)
        mid = rng.randrange(K // 4, 3 * K // 4)
        if not h[bottom] < h[mid] < h[top]:
            continue
        C = sgr.canonical(src, [top, mid, bottom])
        sgn = 1 if C[top] > 0 else -1
        C = {i: sgn * c for i, c in C.items()}
        for t in (bottom, mid):
            for s in src['byh'][h[t]]:
                if s == t:
                    continue
                for p in (-3, -2, -1, 1, 2, 3):
                    for q in (1, 2, 3):
                        if gcd(p, q) != 1:
                            continue
                        T = sgr.bounded(C, (s, t), p, q)
                        post = sorted((i for i in T if i < K // 4))
                        if not post:
                            continue
                        F = sgr.esum(src, post[0], post[-1])
                        L = sum((T[i] * mpz(3) ** (i - post[0]) * (mpz(1) << F - sgr.esum(src, post[0], i)) for i in post))
                        stats['wrap_forms'] += 1
                        if not L:
                            stats['zero_post'] += 1
                            if not (t == bottom and mid in T):
                                raise ArithmeticError('t == bottom and mid in T')
                            if not sgr.val(T[mid], 3) <= 3 + (h[top] - h[bottom]).bit_length():
                                raise ArithmeticError('sgr.val(T[mid], 3) <= 3 + (h[top] - h[bottom]).bit_length()')
                            stats['zero_post_has_middle_payer'] += 1
                        elif sgr.val(L, 2) > 20 + 4 * (post[-1] - post[0]):
                            stats['large_nonzero_post'] += 1
                            if first is None:
                                first = dict(seed=seed, triangle=[top, mid, bottom], pair=[s, t], p=p, q=q, heights=[h[i] for i in [top, mid, bottom]], post=post, post_span=post[-1] - post[0], post_v2=sgr.val(L, 2), middle_v2=sgr.val(T[mid], 2), middle_v3=sgr.val(T[mid], 3))
ans = dict(stats=dict(stats), large_nonzero_post_witness=first)
(HERE.parent / 'output/repairs.json').write_text(json.dumps(ans, indent=2))
print(json.dumps(ans))
