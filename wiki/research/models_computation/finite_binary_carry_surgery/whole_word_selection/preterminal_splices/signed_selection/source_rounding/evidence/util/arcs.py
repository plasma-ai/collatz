"""Exact first tests for proper source-arc inheritance; no unit-source census."""
from .common import require
from fractions import Fraction as F
from math import gcd
from collections import Counter
from .common import data, phases, native_cycles, word_of, cycle, blocks

def partials(w, labels):
    """Nonzero proper source arcs below the entry's parity-floor length."""
    p = len(w)
    D = 2 ** p - 3 ** w.count('1')
    for r, x in enumerate(labels):
        A, S, Q = (1, 0, 1)
        for h in range(1, p):
            b = w[(r + h - 1) % p]
            if b == '1':
                A, S = (3 * A, 3 * S + Q)
            Q *= 2
            if Q >= x:
                break
            if S:
                yield (r, h, S, D, S % D == 0)

def main():
    w = '11100'
    xs = phases(w)
    V = '11'
    require(data(V)[1] == 5 == 2 ** len(w) - 3 ** w.count('1'), "data(V)[1] == 5 == 2 ** len(w) - 3 ** w.count('1')")
    require(xs[1] == F(31, 5) > 2 ** len(V), 'xs[1] == F(31, 5) > 2 ** len(V)')
    print('proper arc witness', dict(w=w, phase=1, x=str(xs[1]), V=V, S_V=5, D=5, native_d5=cycle(19, 5)))
    W = '1101101100'
    A, S, Q = data(W)
    require('111' not in W + W and (Q - A) % 5 == S % 5 == 0, "'111' not in W + W and (Q - A) % 5 == S % 5 == 0")
    print('proper arc target', dict(W=W, A=A, S=S, Q=Q, D_W=Q - A, S_over_D=S // 5, z=str(F(S, Q - A))))
    W = '110110101101010'
    A, S, Q = data(W)
    require((A, S, Q, Q - A) == (19683, 51695, 32768, 13085), '(A, S, Q, Q - A) == (19683, 51695, 32768, 13085)')
    require(S % 5 == 0 and (Q - A) % 5 == 0, 'S % 5 == 0 and (Q - A) % 5 == 0')
    require(all((B not in W + W for _, B in blocks('11100'))), "all((B not in W + W for _, B in blocks('11100')))")
    old = cycle(49723, 13085)
    new = phases(W, 13085)
    require(old == [49723, 81127, 128233, 198892, 99446], 'old == [49723, 81127, 128233, 198892, 99446]')
    require(all((x.denominator == 1 for x in new)) and max(new) == 165610 < max(old), 'all((x.denominator == 1 for x in new)) and max(new) == 165610 < max(old)')
    print('no-full-block calibration', dict(d=13085, W=W, D_source=5, D_target=13085, H3=2617, N=10339, N_mod_H3=10339 % 2617, source=old, target=[int(x) for x in new], max_pair=(max(old), int(max(new)))))
    count = hits = 0
    by_D = Counter()
    witnesses = []
    native_sources = 0
    for d in range(1, 152, 2):
        if d % 3 == 0:
            continue
        for c in native_cycles(d, 2000):
            if sorted(c) == [d, 2 * d] or len(c) > 60:
                continue
            native_sources += 1
            w = word_of(c)
            for r, h, S, D, ok in partials(w, c):
                count += 1
                if ok:
                    hits += 1
                    by_D[D] += 1
                    if len(witnesses) < 18:
                        witnesses.append(dict(d=d, X=min(c), p=len(c), r=r, h=h, x=c[r], V=(w + w)[r:r + h], S=S, D=D, conductor=D // gcd(D, data(w)[1])))
    print('native proper arc test', dict(sources=native_sources, tested=count, hits=hits, by_D=dict(by_D), first=witnesses))
    count = hits = 0
    examples = []
    for p in range(2, 14):
        for bits in range(1, 2 ** p, 2):
            w = format(bits, f'0{p}b')
            k = w.count('1')
            if 2 ** p <= 3 ** k:
                continue
            xs = phases(w)
            for r, h, S, D, ok in partials(w, xs):
                count += 1
                if ok:
                    hits += 1
                    if len(examples) < 15:
                        examples.append(dict(w=w, r=r, h=h, x=str(xs[r]), S=S, D=D))
    print('unit rational arc test', dict(tested=count, hits=hits, first=examples))
    fails = []
    for k in range(1, 4097):
        A = 3 ** k
        Q = 1 << A.bit_length()
        D = Q - A
        if 4 ** k * D * D <= Q * 9 ** k:
            fails.append(k)
    print('size criterion 4^k D^2 > Q 9^k fails at k=', fails)
    require(4 ** 4096 > 3 ** 4096 * (540 * 4096 ** 14) * (540 * 4096 ** 14 + 1), '4 ** 4096 > 3 ** 4096 * (540 * 4096 ** 14) * (540 * 4096 ** 14 + 1)')
    require(4 * 128 ** 28 > 3 * 129 ** 28, '4 * 128 ** 28 > 3 * 129 ** 28')
    print('analytic tail exact thresholds passed at k=4096 and monotonicity k>=128')
