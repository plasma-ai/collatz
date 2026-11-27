"""Actual changed-count continuation of the already proposed GE remainder.

Every row keeps its single originally paid positive source. Different finite
rows are different originals; no infinite positive GE source is asserted.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
import json

OUT = Path(sys.argv[1])
A, B = '1110110', '1101110'
C = {A: 136, B: 172}


def need(c, m):
    if not c:
        raise ValueError(m)


def T(n):
    return (3*n+1)//2 if n % 2 else n//2


def d(n):
    return ((n+1) & -(n+1)).bit_length()-1


def J(n):
    return (1 << d(n))*((n+1) >> d(n))**9


def fullD(n):
    ans = 0
    for t in range(15*(n+1).bit_length()+1):
        ans = max(ans, 3*d(n)-2*t)
        n = T(n)
    return ans


def branch(w):
    p, c, q = 1, 0, 1
    for bit in w:
        if bit == '1':
            p, c = 3*p, 3*c+q
        q *= 2
    return p, c, q


def trace(n, length):
    xs, os = [n], [0]
    for _ in range(length):
        os.append(os[-1]+xs[-1] % 2)
        xs.append(T(xs[-1]))
    return xs, os


need(13**9 < 2**39, 'uniform original J9 price bound')
tests = [
    ('AA_switch_then_A', [A, A, B]+[A]*94),
    ('BB_switch_then_B', [B, B, A]+[B]*94),
    ('AB_then_B', [A]+[B]*96),
    ('BA_then_A', [B]+[A]*96),
    ('alternating_AB', [A, B]*49),
    ('alternating_BA', [B, A]*49),
    ('delayed_AB', [A]*32+[B]*65),
    ('delayed_BA', [B]*32+[A]*65),
]
rows = []
for name, labels in tests:
    word = ''.join(labels)
    p, c, q = branch(word)
    n = (-c*pow(p, -1, q)) % q+4*q
    xs, ox = trace(n, len(word))
    N = n+1
    M = 2*N-(xs[7]+1)
    m = M-1
    need(m > 0 and M == F(13*N-C[labels[0]], 128), 'one original integral remainder')
    need(J(m) < J(n), 'unchanged original remainder paid')
    ys, oy = trace(m, len(word)-7)
    a, b = F(13, 128), F(-(115+C[labels[0]]), 128)
    first_switch = next(i for i in range(len(labels)-1) if labels[i] != labels[i+1])
    aligned_after_switch = []
    block_rows = []
    max_defect = -10**9
    min_defect = 10**9
    for j in range(len(labels)):
        t = 7*j
        if t >= len(ys):
            break
        X, Y = xs[t]+1, ys[t]+1
        need(ys[t] == a*xs[t]+b, 'actual pair retains both affine coordinates')
        P, Q = F(3**ox[t], 2**t), F(3**oy[t], 2**t)
        need(a*P/Q == F(13, 128), 'entire original gains through every count change')
        R = 2*X-(xs[t+7]+1)
        alpha = a/F(13, 128)
        beta = b+1-a+alpha*F(C[labels[j]], 128)
        need(F(Y) == alpha*R+beta, 'actual source versus canonical temporal remainder')
        deficit = oy[t]-ox[t]
        min_defect, max_defect = min(min_defect, deficit), max(max_defect, deficit)
        if j > first_switch and alpha == 1 and beta == 0:
            aligned_after_switch.append(j)
        if j in [0, first_switch, first_switch+1, first_switch+2, 16, 32, 64, len(labels)-2]:
            block_rows.append(dict(block=j, source_count_defect=deficit,
                                   original_P_over_Q=str(P/Q), alpha=str(alpha), beta=str(beta),
                                   formal_R=str(R), actual_Y=str(Y)))
        if j == len(labels)-1:
            break
        for u in range(7):
            i, k = xs[t+u] % 2, ys[t+u] % 2
            aa = a*F(3**k, 3**i)
            a, b = aa, (3**k*b+k-aa*i)/2
    rows.append(dict(name=name, n=str(n), m=str(m), D_n=fullD(n), D_m=fullD(m),
                     original_J_ratio=str(F(J(m), J(n))),
                     first_switch=first_switch, native_blocks_checked=len(labels)-1,
                     min_count_defect=min_defect, max_count_defect=max_defect,
                     exact_temporal_returns_after_switch=aligned_after_switch, block_rows=block_rows))

# Replay the two retained small exact controls without replacing their sources.
small = []
for R, first, second, expected_word, beta in [
    (47120, B, A, '1111000', F(1, 3)),
    (58100, A, B, '1100101', F(4, 3)),
]:
    N = F(128*R+C[first], 13)
    need(N.denominator == 1, 'retained switch input integral')
    n, m = int(N)-1, R-1
    xs, ox = trace(n, 14)
    ys, oy = trace(m, 7)
    need(''.join(str(x % 2) for x in xs[:-1]) == first+second, 'complete two-block input guard')
    word = ''.join(str(y % 2) for y in ys[:-1])
    need(word == expected_word and oy[-1] == 4, 'actual changed-count word')
    formal = 2*(xs[7]+1)-(xs[14]+1)
    need(ys[7]+1 == F(formal, 3)+beta, 'exact post-switch affine correction')
    need(J(m) < J(n), 'small source originally paid')
    small.append(dict(input=n, original_source=m, shifted_R=R,
                      actual_word=word, actual_shifted_end=ys[7]+1, formal_R_end=formal,
                      alpha='1/3', beta=str(beta), original_P_over_Q='3',
                      D_input=fullD(n), D_source=fullD(m), original_price=str(F(J(m), J(n)))))

ans = dict(original_price_bound='13^9 / 2^39 < 1', small_controls=small, rows=rows,
           variable_clock_limit='Return to the same original affine leading coefficient requires 3^(Oy-Ox)*2^(t-s)=1, hence Oy=Ox and t=s.',
           scope='Eight fixed finite ordinary continuations. No finite passing test or missing return implies an infinite exclusion.')
(OUT/'remainder.json').write_text(json.dumps(ans, indent=2)+'\n')
print(json.dumps(dict(small_controls=small, continuations=[{k:r[k] for k in ['name','D_n','D_m','first_switch','native_blocks_checked','min_count_defect','max_count_defect','exact_temporal_returns_after_switch']} for r in rows]), indent=2))
