"""Test the repair that asks for nonvanishing only at positive integers.

The fixed source 7/17 realizes each entire constructed finite TO word as
a rational. Ordinary integer realizers of that same finite word are its
original source residue class. No infinite rational or integer history is
asserted. The signed form 17*M-7 vanishes at the rational source, while
being strictly positive at every positive integer. The 7/1 comparison
retains its forbidden integer root.
"""
from checks import OUT, ASSETS, require
from pathlib import Path
import json
import math
import sys
from fractions import Fraction
HERE = Path(__file__).resolve().parent
from induction import discrete_log9
from positive_certificate_ceiling import price_class
from normalized_hankel import uniform_valuation

def finite_tail(tail, p, s):
    require(min(tail) >= 3 and p > 0 and (s > 0) and (math.gcd(p, s) == 1), 'integer_only_escape: min(tail) >= 3 and p > 0 and (s > 0) and (math.gcd(p, s) == 1)')
    require(p * pow(s, -1, 8) % 8 == 7, 'integer_only_escape: p * pow(s, -1, 8) % 8 == 7')
    require(all((3 * v < 5 * u + 2 for u, v in zip(tail, tail[1:]))), 'integer_only_escape: all((3 * v < 5 * u + 2 for u, v in zip(tail, tail[1:])))')
    N = sj = T = 0
    stages = []
    for j, dp in enumerate(tail):
        if j == 0:
            T = 1
        else:
            T = 3 ** tail[j - 1] * T + (1 << N)
            sj += tail[j - 1]
        N += dp + 1
        stages.append((N, sj, T))
    K = N + 1
    q = 1 << K
    u = ((1 << N) - T) * s * pow(p * pow(3, sj, q), -1, q) % q
    r0 = 2 * discrete_log9(u, K)
    if r0 < max(5, tail[0]):
        r0 += 1 << K - 2
    require(3 * tail[0] < 5 * r0 + 2, 'integer_only_escape: 3 * tail[0] < 5 * r0 + 2')
    rows = []
    for Nj, sj, Tj in stages:
        Kj, qj = (Nj + 1, 1 << Nj + 1)
        A = pow(3, r0 + sj, qj)
        require((A * p + s * Tj) % qj == 1 << Nj, 'integer_only_escape: (A * p + s * Tj) % qj == 1 << Nj')
        rho = ((1 << Nj) - Tj) * pow(A, -1, qj) % qj
        require(rho == p * pow(s, -1, qj) % qj, 'integer_only_escape: rho == p * pow(s, -1, qj) % qj')
        row = price_class(Kj, rho)
        require(qj <= int(row['h']) * max(p, s), "integer_only_escape: qj <= int(row['h']) * max(p, s)")
        nu, _ = uniform_valuation((-p, s), rho, Kj)
        require(nu == Kj, 'integer_only_escape: nu == Kj')
        row.update(signed_primitive=[-p, s], signed_nu=nu, signed_H=p + s, signed_margin=nu - math.log2(p + s), positive_integer_root=p % s == 0)
        if s == 17:
            require(pow(3, r0 + sj, 17) * p % 17 != 0, 'integer_only_escape: pow(3, r0 + sj, 17) * p % 17 != 0')
            require(s - p > 0, 'integer_only_escape: s - p > 0')
        rows.append(row)
    return dict(tail=tail, numerator=p, denominator=s, r0=str(r0), r0_bits=r0.bit_length(), K=K, all_prefixes=rows)

def main():
    out = []
    tails = ((4, 4), (8, 8, 8, 8), (4, 6, 8, 9, 11, 12, 13, 15), tuple((4 + j + j.bit_count() % 2 for j in range(16))))
    for s in (1, 17):
        for tail in tails:
            row = finite_tail(tail, 7, s)
            out.append(row)
            last = row['all_prefixes'][-1]
            print('SOURCE', 7, s, 'runs', len(tail), 'K', row['K'], 'r0_bits', row['r0_bits'], 'positive_margin', last['affine_margin'], 'signed_margin', last['signed_margin'], 'integer_root', last['positive_integer_root'], flush=True)
    require(4 * 7 == 27 * 1 + 1, 'integer_only_escape: 4 * 7 == 27 * 1 + 1')
    require(8 * 1 == 9 * 1 - 1, 'integer_only_escape: 8 * 1 == 9 * 1 - 1')
    require(32 * 1 == 25 * 1 + 7, 'integer_only_escape: 32 * 1 == 25 * 1 + 7')
    for K in (3, 4, 6, 64):
        row = price_class(K, 1)
        require(int(row['h']) == 1 << K and row['affine_margin'] == 0, "integer_only_escape: int(row['h']) == 1 << K and row['affine_margin'] == 0")
    (OUT / 'integer_only_escape.json').write_text(json.dumps(out, indent=1) + '\n')
    sums = []
    for J in (4, 8, 16, 32):
        value = sum((Fraction(3, 2) * (Fraction(1, 1 + (1 << n)) - Fraction(1, 1 + (1 << n + 1))) for n in range(1, J + 1)))
        closed = Fraction(1, 2) - Fraction(3, 2 * (1 + (1 << J + 1)))
        require(value == closed and 0 < value < Fraction(1, 2), 'integer_only_escape: value == closed and 0 < value < Fraction(1, 2)')
        require(value + 1 == Fraction(3 * (1 << J), 1 + (1 << J + 1)), 'integer_only_escape: value + 1 == Fraction(3 * (1 << J), 1 + (1 << J + 1))')
        sums.append(dict(J=J, partial_sum=str(value), real_error=str(Fraction(1, 2) - value), binary_error_valuation=J))
    (OUT / 'two_place_sign_control.json').write_text(json.dumps(sums, indent=1) + '\n')
    print('TWO-PLACE CONTROL: real sum 1/2, binary-adic sum -1; outside TO.', flush=True)
if __name__ == '__main__':
    main()
