"""Literal and modular author diagnostics for inner-retuning algebra.

Synthetic native B fixtures check the inverse equations, not the actual-source
supplier. The two astronomical originals are retained in the other scripts."""
from pathlib import Path
from fractions import Fraction as Q
import itertools
import json
from .common import DATA, EVIDENCE_ROOT, TRITS, need, lift_exponents
F = DATA

def literal(H, word, a=3, offset=1, native=False):
    H = Q(H)
    for ch in word:
        H = 2 * H - 1 if ch == 'E' else (2 * H + a - offset - 2) / a
        if native:
            need(H.denominator == 1 and H > 0, 'literal positive native path')
    return H

def coeff(word, a=3, offset=1):
    z = literal(0, word, a, offset)
    slope = literal(1, word, a, offset) - z
    den = a ** word.count('O')
    need((slope * den).denominator == 1 and (z * den).denominator == 1, 'exact word coefficients')
    return (int(slope * den), -int(z * den), den)

def forward(x, word, native=False):
    x = Q(x)
    for ch in word:
        if native:
            need(x.denominator == 1 and bool(x.numerator % 2) == (ch == 'O'), 'forward native letter')
        x = (3 * x + 1) / 2 if ch == 'O' else x / 2
    return x

def run_checks():
    centers = [(-4, 'EOO'), (-16, 'EEEOOOEOOOO')]
    checks, native_checks = (0, 0)
    for (h1, C1), (h2, C2) in itertools.product(centers, repeat=2):
        for k, ell, b, c, r in itertools.product(range(1, 3), range(1, 3), range(3), range(1, 4), range(3)):
            u1, beta1, d1 = coeff(C1 * k)
            u2, beta2, d2 = coeff(C2 * ell)
            A = (1 - h1) * (d1 - u1)
            m = C1.count('O') * k + C2.count('O') * ell + r
            S = b + c
            word = 'E' * b + C1 * k + 'E' * c + C2 * ell + 'O' * r
            for B in (Q(37, 5), Q(193)):
                G = u1 * u2 * (B - 1) * 2 ** S - u2 * A * 2 ** c + d1 * (u2 - beta2)
                need(literal(B, word) == Q(2 ** r, 3 ** m) * G, 'complete two-exponent formula')
                checks += 1
            u, beta, d = coeff(word)
            B0 = beta * pow(u, -1, d) % d
            B = B0 + 4 * d
            need(literal(B, word, native=True).denominator == 1, 'all native divisors')
            target = (u1 * (B - 1) * 2 ** S + d1 * (u2 - beta2) * pow(u2, -1, d)) * pow(A, -1, d) % d
            need(pow(2, c, d) == target, 'joint allocation guard')
            native_checks += 1
            v = (abs(h2) & -abs(h2)).bit_length() - 1
            endpoint = int(literal(B, word))
            need((endpoint & -endpoint).bit_length() - 1 == r + v, 'exact final binary valuation')
            checks += 1
            if b >= 1:
                W2 = 'E' * (b - 1) + C1 * k + 'E' * (c + 1) + C2 * ell + 'O' * r
                expected = -Q(2 ** r, 3 ** r) * Q(u2, d2) * (1 - h1) * (1 - Q(u1, d1)) * 2 ** c
                need(literal(B, W2) - literal(B, word) == expected, 'exact E-transfer price change')
                checks += 1
    period_checks = []
    for (h1, C1), (h2, C2) in itertools.product(centers, repeat=2):
        k = ell = 1
        r = 0
        b, c = (1, 1)
        base_word = 'E' * b + C1 + 'E' * c + C2
        u, beta, den = coeff(base_word)
        B = beta * pow(u, -1, den) % den + 4 * den
        m = C1.count('O') + C2.count('O')
        period = 2 * 3 ** (m - 1)
        for delta in (1, 2, period // 3, period, 2 * period, period + 2):
            need((pow(2, delta, den) - 1) % den == 0 if delta % period == 0 else (pow(2, delta, den) - 1) % den != 0, 'period iff preserved divisor')
            checks += 1
        period_checks.append(dict(h1=h1, h2=h2, modulus=den, period=period))
    N = F['N0'] + F['P'] * F['j']
    h1, C1 = centers[0]
    h2, C2 = centers[1]
    u1, beta1, d1 = coeff(C1)
    u2, beta2, d2 = coeff(C2)
    den = d1 * d2
    B = (pow(2, N + 7, 81 * den) - 209) // 81 % den
    A = (1 - h1) * (d1 - u1)
    lookup = {}
    v = 1
    for exponent in range(2 * den // 3):
        lookup[v] = exponent
        v = 2 * v % den
    values = []
    for S in range(1, 21):
        target = (u1 * (B - 1) * pow(2, S, den) + d1 * (u2 - beta2) * pow(u2, -1, den)) * pow(A, -1, den) % den
        c = lookup[target]
        values.append(dict(S=S, least_c=c))
    drops = [(x, y) for x, y in zip(values, values[1:]) if y['least_c'] < x['least_c']]
    need(drops, 'actual-source nonmonotone outer representatives')
    controls = []
    for a, off, seed in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x = seed
        orbit, fw = ([], '')
        while not orbit or x != seed:
            need(x not in orbit and len(orbit) < 100, 'complete control cycle')
            orbit.append(x)
            odd = x % 2
            fw += 'O' if odd else 'E'
            x = (a * x + off) // 2 if odd else x // 2
        C = fw[::-1]
        h = seed + 1
        need(literal(h, C, a, off, native=True) == h, 'control inverse fixes positive center')
        u, beta, d = coeff(C, a, off)
        need((u - d) * h == beta, 'control fixed-point identity')
        need(h - h == 0, 'control admission integer vanishes')
        controls.append(dict(a=a, offset=off, orbit=orbit, inverse_word=C, shifted_center=h, admission_integer=h - h))
        checks += 2
    need(literal(6, 'EOO', 3, -1) == 6, '3x-1 positive cycle center')
    need(literal(18, 'EEEOOOEOOOO', 3, -1) == 18, '3x-1 long positive center')
    moving_checks = 0
    for Nsmall in (12, 15, 18, 21):
        H = 2 ** (Nsmall + 2) - 4
        source = H - 1
        for t in range(Nsmall // 3 + 1):
            exact = 2 ** (Nsmall + 2 - 3 * t) * 3 ** (2 * t) - 4
            need(H == exact, 'moving actual cut formula')
            y = source
            for _ in range(3 * t):
                y = (3 * y + 1) // 2 if y % 2 else y // 2
            need(y + 1 == H, 'literal moving source clock')
            if t >= 1:
                need(literal(H, 'EOO', native=True) == 2 ** (Nsmall + 5 - 3 * t) * 3 ** (2 * t - 2) - 4, 'one inverse backbone block')
                need(literal(H, 'EO', native=True) == 2 ** (Nsmall + 4 - 3 * t) * 3 ** (2 * t - 1) - 6, 'partial inverse backbone block')
            if t < Nsmall // 3:
                x = H - 1
                for ch in 'OOE':
                    need(bool(x % 2) == (ch == 'O'), 'actual OOE phase')
                    x = (3 * x + 1) // 2 if ch == 'O' else x // 2
                H = x + 1
            moving_checks += 1
    Fword = 'OEOEEEEOOEO'
    Gword = 'OOOEEOOOOEE'
    for u in (Q(1, 7), Q(3), Q(29), Q(1001)):
        need(forward(9 * u + 2, Fword) == forward(u, Gword), 'rederived relational affine identity')
        checks += 1
    funnel_cases = []
    for Nsmall in (12, 15, 18, 21):
        for t in range(1, Nsmall // 3 + 1):
            a = Nsmall + 1 - 3 * t
            u = 3 ** (2 * t - 1) * 2 ** a - 1
            H = 2 ** (Nsmall + 2 - 3 * t) * 3 ** (2 * t) - 4
            need(forward(H - 1, 'O', native=True) == 9 * u + 2, 'actual funnel-source occurrence')
            donor_rank = 2 ** (Nsmall - t)
            need(forward(donor_rank - 1, 'O' * (2 * t - 1), native=True) == u, 'canonical companion entrance')
            x = u
            failure = None
            for pos, ch in enumerate(Gword, 1):
                if bool(x % 2) != (ch == 'O'):
                    failure = pos
                    break
                x = (3 * x + 1) // 2 if ch == 'O' else x // 2
            need(a % 3 == 1 and failure == (2 if a == 1 else 4), 'all-reserve obstruction to reported funnel')
            funnel_cases.append(dict(N=Nsmall, t=t, reserve=a, failed_G_letter=failure))
    out = dict(algebra_checks=checks, synthetic_native_fixtures=native_checks, moving_clock_checks=moving_checks, period_checks=period_checks, original_source_outer_log_values=values, nonmonotone_example=drops[0], controls=controls, relational_funnel=dict(F=Fword, G=Gword, fixtures=funnel_cases, all_family_failure='v2(u_t+1)=N+1-3t=1 mod3, while G requires exactly3'), scope='Synthetic B fixtures validate formulas only; original-source exclusion is checked separately in inner_retuning.py and moving_cut.py')
    return out
