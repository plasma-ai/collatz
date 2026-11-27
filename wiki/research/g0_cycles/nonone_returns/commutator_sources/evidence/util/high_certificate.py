"""Short exact verifier for the retained high-minimum source.

No Decimal data is used. The retained atom order, the all-phase prefix
bound, and the actual 21-row excursion are independently recomputed.
The optional complete phase replay is selected by --full-phases.
"""

from fractions import Fraction as F
from math import gcd
import json
import time

from . import high_source as source


def main():
    started = time.monotonic()
    record = json.loads(
        (source.HERE.parent / 'assets' / 'high_source.json').read_text()
    )
    source.need(
        record['template'] == source.TEMPLATE, 'retained complete atom template'
    )
    order, offsets, w, U, V, lower = source.certify_order(record['atom_order'])
    source.need(
        lower.numerator // lower.denominator == 138271178573,
        'stated exact height-bound floor',
    )
    K, A = len(w), sum(w)
    k, a = K // 2, A // 2
    source.need(
        (2 * K - A) % 6 == 0 and gcd(K, A) == 2,
        'seven residual and unique proper count subdivision',
    )
    cut, length = record['balanced_excursion_start'], record['excursion_length']
    aa, ra = source.interval_affine(cut, k, order, offsets, w)
    ab, rb = source.interval_affine(cut + k, k, order, offsets, w)
    source.need(aa == ab == a, 'actual balanced half cut')
    u, v = 1 << a, 3**k
    delta, sigma = u - v, u + v
    D = U - V
    X = v * ra + u * rb
    Y = v * rb + u * ra
    source.need(
        delta > 0 and delta * sigma == D and gcd(delta, sigma) == 1,
        'two conductor factors',
    )
    qdelta = delta // gcd(delta, ra + rb)
    qsigma = sigma // gcd(sigma, ra - rb)
    qsource = D // gcd(D, X)
    source.need(
        qsource == qdelta * qsigma and qdelta > 1 and qsigma > 1,
        'both unpaid factors are nontrivial',
    )
    source.need(
        (qsource.bit_length(), qdelta.bit_length(), qsigma.bit_length())
        == (603963, 301971, 301993),
        'stated conductor sizes',
    )
    source.need(Y - X > 0, 'positive starting gap')
    # All gap denominators in this excursion divide sigma, including seed and M.
    L0 = F(Y - X, D)
    d = 0
    seed = M = None
    debts = []
    for j in range(length):
        e, b = w[(cut + j) % K], w[(cut + k + j) % K]
        debts.append(d)
        L = Y - (X << d)
        nx, ny = 3 * X + D, 3 * Y + D
        source.need(nx % (1 << e) == ny % (1 << b) == 0, 'native unit-forcing row')
        nx >>= e
        ny >>= b
        source.need(nx % 2 == ny % 2 == 1, 'odd reduced-domain phase numerator')
        nd = d + e - b
        Ln = ny - (nx << nd)
        if j == record['seed_offset']:
            seed = F(L, D)
            source.need(
                d == 3 and D < L and 3 * L < 7 * D and Ln < 0 and nd > 0,
                'strict real seed above one at debt three',
            )
        if j + 1 == length:
            M = F(-L, D)
            source.need(
                d == 1 and nd == 0 and 6 * D < -L < 7 * D and Ln < 0,
                'actual debt-one M strictly between six and seven',
            )
        else:
            source.need(nd > 0, 'uninterrupted positive debt')
        X, Y, d = nx, ny, nd
    source.need(
        seed is not None and M is not None and d == 0, 'complete guarded excursion'
    )
    N = F(X - Y, D)
    xx = [w[(cut + j) % K] for j in range(length)]
    yy = [w[(cut + k + j) % K] for j in range(length)]
    G = source.rho(xx) - source.rho(yy)
    source.need(len(xx) == len(yy) and sum(xx) == sum(yy), 'equal excursion counts')
    source.need(
        3**length * L0 + (1 << sum(xx)) * N == G and 3 * M + 1 == 4 * N,
        'actual crossing lattice and final gap',
    )
    source.need(
        qsigma == L0.denominator == N.denominator == seed.denominator == M.denominator,
        'all displayed carries have only the plus denominator',
    )
    # Size summaries do not replace the integer comparisons above.
    out = dict(
        K=K,
        A=A,
        S=2 * K - A,
        k=k,
        a=a,
        min_lower_floor=lower.numerator // lower.denominator,
        no_extra_shift_threshold=K * (K - 1) // 2,
        cut=cut,
        length=length,
        x=''.join(map(str, xx)),
        y=''.join(map(str, yy)),
        debt_path=debts + [d],
        G=G,
        E=sum(xx),
        L0_approx=float(L0),
        seed_approx=float(seed),
        M_approx=float(M),
        N_approx=float(N),
        source_denominator_bits=qsource.bit_length(),
        minus_denominator_bits=qdelta.bit_length(),
        plus_denominator_bits=qsigma.bit_length(),
        seconds=time.monotonic() - started,
    )
    (source.HERE / 'high_certificate.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out), flush=True)


if __name__ == '__main__':
    main()
