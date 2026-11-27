"""Exact realizer lifts and residue witnesses; floating source-pairing diagnostics."""

from fractions import Fraction as F
from functools import lru_cache
import cmath
import math
import numpy as np
from .checks import need


def terminal_checks():
    """Check the full affine companion, its terminal, and actual source parity."""
    cases = [(m, h, 3, 1) for m in (27, 31) for h in (22, 55, 120)]
    cases += [(63728127, h, 3, 1) for h in (100, 375, 800)]
    cases += [(2**h - 1, h, 3, 1) for h in (10, 22, 55)]
    cases += [(5, h, 3, -1) for h in (3, 30, 300)]
    cases += [(7, h, 5, 1) for h in (50, 100, 200, 400, 800)]
    for m, horizon, multiplier, increment in cases:
        xs, bits, lambdas, carries = [m], [], [F(1)], [F(0)]
        product = F(m)
        for t in range(horizon):
            x, lam = xs[-1], lambdas[-1]
            odd = x % 2
            bits.append(odd)
            if odd:
                xs.append((multiplier * x + increment) // 2)
                lambdas.append(lam * F(multiplier, 2))
                carries.append(carries[-1] + F(increment, multiplier) / lam)
                product *= 1 + F(increment, multiplier * x)
            else:
                xs.append(x // 2)
                lambdas.append(lam / 2)
                carries.append(carries[-1])
        theta = m + carries[-1]
        companion = [
            lam * (carries[-1] - carry) for lam, carry in zip(lambdas, carries)
        ]
        need(theta == product and theta > 0, ('realizer product', m, horizon))
        need(companion[-1] == 0, ('paid terminal', m, horizon))
        for t in range(horizon + 1):
            need(
                xs[t] == lambdas[t] * theta - companion[t],
                ('affine realizer', m, horizon, t),
            )
            need(
                (lambdas[t] >= 1) == (xs[t] + companion[t] >= theta),
                ('coefficient comparison', m, horizon, t),
            )
            if increment == 1:
                need(companion[t] >= 0, ('positive companion', m, horizon, t))
            if t < horizon:
                expected = (
                    (multiplier * companion[t] - increment) / 2
                    if bits[t]
                    else companion[t] / 2
                )
                need(companion[t + 1] == expected, ('companion branch', m, horizon, t))
    need(F(16, 9) > F(5, 3), 'unrestricted carry bound counterexample')


def run():
    terminal_checks()
    A = 1.5**0.25
    B = 2 ** (-0.25)
    C = 3**0.25
    L = F(1316074012952492, 10**15)
    U = F(1316074012952493, 10**15)
    need(L**4 < 3 < U**4, 'L ** 4 < 3 < U ** 4')

    def orbit(m, n, mult=3, add=1):
        x = m
        o = 0
        for _ in range(n):
            if x % 2:
                o += 1
                x = (mult * x + add) // 2
            else:
                x //= 2
        lam = F(mult**o, 2**n)
        return (x, o, lam, F(x) / lam)

    def quartic(rows, select=lambda m: True):
        z = [F(0)] * 4
        for m, o, lam, theta in rows:
            if m and select(m):
                z[o % 4] += F(3 ** (o // 4)) / theta
        return z

    def enclosure(p):
        lo = hi = F(0)
        for k, v in enumerate(p):
            lo += v * (L**k if v >= 0 else U**k)
            hi += v * (U**k if v >= 0 else L**k)
        return (lo, hi)

    cert = []
    for n in range(1, 13):
        rows = []
        for m in range(1, 2**n):
            x, o, lam, theta = orbit(m, n)
            rows.append((m, o, lam, theta))
        total = quartic(rows)
        selected = quartic(rows, lambda m: m % 3 == 2)
        defect = [y - x / 3 for x, y in zip(total, selected)]
        low, high = enclosure(defect)
        need(high < 0, 'high < 0')
        Q = 2 ** (n + 1)
        for m, o, lam, theta in [(0, 0, F(1, 2**n), F(0))] + rows if n < 12 else []:
            ell = next((k for k in range(3) if (2 * m - 1 + Q * k) % 3 == 0))
            source = (2 * m - 1 + Q * ell) // 3
            _, _, lam_child, theta_child = orbit(source, n + 1)
            need(lam_child == F(3, 2) * lam, 'lam_child == F(3, 2) * lam')
            need(
                theta_child == (2 * theta + Q * ell) / 3,
                'theta_child == (2 * theta + Q * ell) / 3',
            )
        cert.append({'n': n, 'Delta_interval': [float(low) * B**n, float(high) * B**n]})
    triple = [-F(10, 24), F(9, 24), F(0), F(0)]
    lo, hi = enclosure(triple)
    need(lo > 0, 'lo > 0')

    def direct(n, z):
        vals = []
        for m in range(2**n):
            _, _, lam, theta = orbit(m, n)
            vals.append(float(lam) ** 0.25 * math.exp(-z * float(theta - m)))
        return np.fft.fft(np.array(vals))

    def sparse(n, xi, z):

        @lru_cache(None)
        def rec(j, k):
            if not j:
                return 1.0 + 0j
            Q = 2**j
            freq = xi * pow(pow(3, k, Q), -1, Q) % Q
            zz = z * 2 ** (n - j) / 3**k
            d = pow(3, -1, Q)
            return B * rec(j - 1, k) + A * cmath.exp(
                2j * math.pi * (d * freq % Q) / Q - zz / 3
            ) * rec(j - 1, k + 1)

        return rec(n, 0)

    maxerr = 0.0
    pairingerr = 0.0
    for n in range(1, 9):
        Q = 2**n
        for z in (0.0, 2 ** (-n), 0.25, 1.0):
            tr = direct(n, z)
            for xi in range(Q):
                maxerr = max(maxerr, abs(sparse(n, xi, z) - tr[xi]))
            for j in (4, 5):
                if 2**j > Q:
                    continue
                kernel = np.zeros(Q)
                kernel[1 : 2**j] = np.exp(-z * np.arange(1, 2**j))
                signed = np.vdot(np.fft.fft(kernel), tr) / Q
                check = sum(
                    (
                        float(v[2]) ** 0.25 * math.exp(-z * float(v[3]))
                        for m in range(1, 2**j)
                        if (v := orbit(m, n))
                    )
                )
                pairingerr = max(pairingerr, abs(signed - check))
            if Q > 32:
                kernel = np.zeros(Q)
                kernel[17:33] = np.exp(-z * np.arange(17, 33))
                signed = np.vdot(np.fft.fft(kernel), tr) / Q
                check = sum(
                    (
                        float(v[2]) ** 0.25 * math.exp(-z * float(v[3]))
                        for m in range(17, 33)
                        if (v := orbit(m, n))
                    )
                )
                pairingerr = max(pairingerr, abs(signed - check))
    need(maxerr < 1e-10 and pairingerr < 1e-10, 'maxerr < 1e-10 and pairingerr < 1e-10')
    for m in range(4):
        x, o, lam, theta = orbit(m, 2)
        carries = {0: F(0), 1: F(1, 3), 2: F(2, 3), 3: F(5, 9)}
        need(theta - m == carries[m], 'theta - m == carries[m]')
    stress = []
    for m in (27, 31, 63728127):
        for n in (22, 55, 120) if m < 32 else (100, 375, 800):
            x, o, lam, theta = orbit(m, n)
            g = float(lam) ** 0.25 / float(theta)
            need(lam / theta == lam**2 / F(x), 'lam / theta == lam ** 2 / F(x)')
            need(
                lam / theta**4 == lam**5 / F(x) ** 4,
                'lam / theta ** 4 == lam ** 5 / F(x) ** 4',
            )
            stress.append({'m': m, 'n': n, 'theta': float(theta), 'g': g})
    sparse_rows = []
    for n in (22, 40, 55):
        for z in (2 ** (-n), 1.0):
            xi = 3 ** (n // 2) % 2**n
            value = sparse(n, xi, z) / (A + B) ** n
            sparse_rows.append({'n': n, 'z': z, 'abs_normalized_transform': abs(value)})
    moving = []
    for n in (10, 22, 55):
        m = 2**n - 1
        x, o, lam, theta = orbit(m, n)
        carry = 1 - F(2, 3) ** n
        need(theta == 2**n - F(2, 3) ** n, 'theta == 2 ** n - F(2, 3) ** n')
        need(theta - m == carry, 'theta - m == carry')
        moving.append(
            {
                'n': n,
                'actual_g': float(lam) ** 0.25 / float(theta),
                'absolute_majorant_lower': A**n / float(1 + carry),
            }
        )
    minus = []
    for n in (3, 30, 300):
        x, o, lam, theta = orbit(5, n, 3, -1)
        need(
            x == 5 and lam == F(9, 8) ** (n // 3),
            'x == 5 and lam == F(9, 8) ** (n // 3)',
        )
        need(
            lam / theta**4 == lam**5 / F(5**4),
            'lam / theta ** 4 == lam ** 5 / F(5 ** 4)',
        )
        minus.append({'n': n, 'g': float(lam) ** 1.25 / 5})
    need((B + 2.5**0.25) / 2 > 1, '(B + 2.5 ** 0.25) / 2 > 1')
    fixed_blocks = []
    for n in (22, 40, 55, 120):
        for label, starts in [
            ('j4', range(1, 16)),
            ('j5', range(1, 32)),
            ('I16', range(17, 33)),
        ]:
            pairs = [orbit(m, n) for m in starts]
            fixed_blocks.append(
                {
                    'block': label,
                    'n': n,
                    'positive_moment': sum((float(v[2]) ** 0.25 for v in pairs)),
                    'reciprocal_realizer_moment': sum(
                        (float(v[2]) ** 0.25 / float(v[3]) for v in pairs)
                    ),
                }
            )
    print(
        'Realizer: exact lifts and residue signs through 12; Fourier diagnostics',
        maxerr,
        pairingerr,
    )
