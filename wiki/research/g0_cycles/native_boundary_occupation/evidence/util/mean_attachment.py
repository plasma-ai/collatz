"""Two actual phases and a negative phase give a relaxed closed mean attachment.
No independently chosen source lift.  The charts are generally outside the
fixed native negative-anchor palette.  This is not an L526 construction.
"""

from paths import output_path
from fractions import Fraction as F
from math import gcd
import json
from repair_graph import orbit
from nb import P


def attach(mult, q, start, target=1):
    X0 = orbit(mult, q, start)
    Y = orbit(mult, q, target)
    i = next((i for i, x in enumerate(X0) if x % 2 == 0 and x // 2 > max(Y)))
    X = X0[i:] + X0[:i]
    x = X[0]
    u = x // 2
    y = Y[0]
    a = q if q > 0 and mult == 3 else 1
    if not -a in orbit(mult, q, -a):
        raise ArithmeticError('Failed exact obligation: -a in orbit(mult, q, -a)')
    N, K = (len(X), sum((t % 2 for t in X)))
    L, H = (len(Y), sum((t % 2 for t in Y)))
    A = F(mult**K, 2**N)
    B = F(mult**H, 2**L)
    lo = F(y + a, 2 * (u + a))
    hi = F(y + a, 2 * u + a)
    found = None
    Ar = F(1)
    Bs = {0: F(1)}
    for r in range(1, 301):
        Ar *= A
        for s in range(1, 1001):
            if s not in Bs:
                Bs[s] = Bs[s - 1] * B
            lam = Bs[s] / Ar
            low = max(lo, lo / lam)
            high = min(hi, hi / lam)
            if low >= high:
                continue
            d = 1
            while True:
                z = (low * d / a).numerator // (low * d / a).denominator + 1
                rho = F(a * z, d)
                if rho < high:
                    break
                d *= 2
            found = (r, s, lam, rho)
            break
        if found:
            break
    if not found is not None:
        raise ArithmeticError('Failed exact obligation: found is not None')
    r, s, lam, rho0 = found
    rho1 = lam * rho0
    charts = []
    for rho in (rho0, rho1):
        alpha = (2 * (u + a) * rho - (y + a)) / a
        beta = (2 * (y + a) - 2 * (2 * u + a) * rho) / a
        gamma = 1 - alpha - beta
        if not (alpha > 0 and beta > 0 and (gamma > 0)):
            raise ArithmeticError(
                'Failed exact obligation: alpha > 0 and beta > 0 and (gamma > 0)'
            )
        C = (
            alpha.denominator
            * beta.denominator
            // gcd(alpha.denominator, beta.denominator)
        )
        C = C * gamma.denominator // gcd(C, gamma.denominator)
        aa, bb, cc = (int(C * alpha), int(C * beta), int(C * gamma))
        if not (aa + bb + cc == C and min(aa, bb, cc) > 0):
            raise ArithmeticError(
                'Failed exact obligation: aa + bb + cc == C and min(aa, bb, cc) > 0'
            )
        rem = C
        for p in (2, mult):
            while rem % p == 0:
                rem //= p
        if not rem == 1:
            raise ArithmeticError('Failed exact obligation: rem == 1')
        if not F(aa * x + bb * u - cc * a, C) == y:
            raise ArithmeticError(
                'Failed exact obligation: F(aa * x + bb * u - cc * a, C) == y'
            )
        intercept = F((aa + bb) * a, C) - a
        if not (F(2 * aa + bb, 2 * C) == rho and rho * x + intercept == y):
            raise ArithmeticError(
                'Failed exact obligation: F(2 * aa + bb, 2 * C) == rho and rho * x + intercept == y'
            )
        charts.append(
            dict(rho=str(rho), intercept=str(intercept), weights=[aa, bb, cc], total=C)
        )
    ax = A**r
    by = B**s
    b0 = F(charts[0]['intercept'])
    b1 = F(charts[1]['intercept'])
    if not by * rho0 == rho1 * ax:
        raise ArithmeticError('Failed exact obligation: by * rho0 == rho1 * ax')
    if not by * b0 + (1 - by) * y == rho1 * (1 - ax) * x + b1:
        raise ArithmeticError(
            'Failed exact obligation: by * b0 + (1 - by) * y == rho1 * (1 - ax) * x + b1'
        )
    if not max(Y) < max(X):
        raise ArithmeticError('Failed exact obligation: max(Y) < max(X)')
    native = None
    if mult == 3 and q > 0:
        native = []
        for c in charts:
            rr, bb = (F(c['rho']), F(c['intercept']))
            native.append(
                [(ai, ao) for ai in P for ao in P if rr * ai * q - ao * q == bb]
            )
    return dict(
        mult=mult,
        q=q,
        original_start=start,
        input_phase=x,
        next_input=u,
        output_start=y,
        source_type=[N, K],
        output_type=[L, H],
        windings=[r, s],
        maxima=[max(X), max(Y)],
        negative_phase=-a,
        charts=charts,
        native_representations=native,
    )


if __name__ == '__main__':
    reports = []
    for args in [
        (3, 71, 3985, 71),
        (3, 1753, 6431, 1753),
        (3, 5, 19, 5),
        (3, -1, 5, 1),
        (3, -1, 17, 1),
        (5, 1, 13, 1),
        (5, 1, 17, 1),
    ]:
        r = attach(*args)
        reports.append(r)
        print({k: v for k, v in r.items() if k != 'charts'}, flush=True)
        print(' charts', r['charts'], flush=True)
    with open(output_path(__file__), 'w') as f:
        json.dump(reports, f, indent=2)
