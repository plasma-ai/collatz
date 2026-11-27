"""Exact scalar Pade repair at a shifted argument of the actual ramp bank.

Finite diagnostics, not an asymptotic conclusion. Dense Pade coefficients
are solved over Q. The primitive affine form is pulled back to the original
bank before its norm or its actual dyadic value is measured.
"""

from checks import require
from math import gcd, lcm
from flint import fmpq, fmpq_mat


def ev(cs, x):
    s = fmpq(0)
    for c in reversed(cs):
        s = s * x + c
    return s


def val2(q):
    if not q:
        return 10**12
    a, b = (abs(int(q.numerator)), int(q.denominator))
    return (a & -a).bit_length() - (b & -b).bit_length()


def dense(l, n, h, c=3):
    q = fmpq(c, 2)
    aa = [q ** (-phi(j, h)) for j in range(l + n + 2)]

    def a(j):
        return aa[j] if j >= 0 else fmpq(0)

    mat = fmpq_mat([[a(l + 1 + j - i) for i in range(1, n + 1)] for j in range(n)])
    if not mat.det():
        return None
    sol = mat.solve(fmpq_mat([[-a(l + 1 + j)] for j in range(n)]))
    Q = [fmpq(1)] + [sol[i, 0] for i in range(n)]
    P = [sum((Q[i] * a(j - i) for i in range(n + 1))) for j in range(l + 1)]
    require(
        all(
            (
                not sum((Q[i] * a(j - i) for i in range(n + 1)))
                for j in range(l + 1, l + n + 1)
            )
        ),
        'pade:44: all((not sum((Q[i] * a(j - i) for i in range(n + 1))) for j in range(l + 1, l + n + 1)))',
    )
    return (P, Q)


def sparse(l, m, h, c=3):
    """h-step denominator from product_(r=l+1)^(l+m) (1-q^(-r) T)."""
    require(l >= h * m - h, 'pade:51: l >= h * m - h')
    q = fmpq(c, 2)
    bs = [fmpq(1)]
    for r in range(l + 1, l + m + 1):
        bs = (
            [bs[0]]
            + [bs[i] - q ** (-r) * bs[i - 1] for i in range(1, len(bs))]
            + [-(q ** (-r)) * bs[-1]]
        )
    Q = [fmpq(0)] * (h * m + 1)
    for i, b in enumerate(bs):
        Q[h * i] = b * q ** (h * i * (i - 1) // 2)

    def a(j):
        return q ** (-phi(j, h)) if j >= 0 else fmpq(0)

    P = [sum((Q[i] * a(j - i) for i in range(len(Q)))) for j in range(l + 1)]
    require(
        all(
            (
                not sum((Q[i] * a(j - i) for i in range(len(Q))))
                for j in range(l + 1, l + m + 1)
            )
        ),
        'pade:62: all((not sum((Q[i] * a(j - i) for i in range(len(Q)))) for j in range(l + 1, l + m + 1)))',
    )
    return (P, Q)


def monic(kink, n, h, c=3):
    require(kink >= n and kink % h == 0, 'pade:68: kink >= n and kink % h == 0')
    q = fmpq(c, 2)

    def a(j):
        return q ** (-phi(j, h)) if j >= 0 else fmpq(0)

    mat = fmpq_mat([[a(kink + j - i) for i in range(n)] for j in range(n)])
    det = mat.det()
    require(val2(det) == n * phi(kink, h), 'pade:74: val2(det) == n * phi(kink, h)')
    sol = mat.solve(fmpq_mat([[-a(kink + j - n)] for j in range(n)]))
    Q = [sol[i, 0] for i in range(n)] + [fmpq(1)]
    P = [sum((Q[i] * a(j - i) for i in range(n + 1))) for j in range(kink)]
    require(
        all(
            (
                not sum((Q[i] * a(j - i) for i in range(n + 1)))
                for j in range(kink, kink + n)
            )
        ),
        'pade:78: all((not sum((Q[i] * a(j - i) for i in range(n + 1))) for j in range(kink, kink + n)))',
    )
    require(
        val2(sum((Q[i] * a(kink + n - i) for i in range(n + 1)))) == phi(kink, h),
        'pade:80: val2(sum((Q[i] * a(kink + n - i) for i in range(n + 1)))) == phi(kink, h)',
    )
    return (P, Q)


def tail_radius(P, Q, h, c=3):
    """Exact sufficient radius with an all-tail proof, not truncation alone.

    Beyond j >= len(Q), min_i(v2(Q_i)+phi(j-i)) is nondecreasing.
    Once it exceeds the first residual order, every remaining coefficient
    does too. Thus the finite loop bounds the whole Newton polygon.
    """
    q = fmpq(c, 2)
    j = len(P)
    first = None
    slopes = []
    orders = []
    while j < 10000:
        rr = sum((Q[i] * q ** (-phi(j - i, h)) for i in range(min(j, len(Q) - 1) + 1)))
        if rr and first is None:
            first = (j, val2(rr))
        elif rr:
            slopes.append(fmpq(first[1] - val2(rr), j - first[0]))
        if first is not None:
            orders.append((j, val2(rr)))
            if (
                j >= len(Q)
                and min((val2(z) + phi(j - i, h) for i, z in enumerate(Q) if z))
                > first[1]
            ):
                break
        j += 1
    require(
        first is not None and j < 10000, 'pade:107: first is not None and j < 10000'
    )
    return dict(
        first_degree=first[0],
        first_v=first[1],
        radius_slope=str(max([fmpq(0)] + slopes)),
        tail_cut=j,
    )


def pullback(P, Q, k, h, c=3, d=1, eta=1):
    q = fmpq(c, 2)
    w0 = 2 * q ** (-d)
    w = w0 * q ** (-k)
    A, B = (fmpq(1), fmpq(0))
    for r in range(abs(k)):
        z = (w0 if k >= 0 else w) * q ** (-r)
        B += A * sum(((z / q) ** s for s in range(h)))
        A *= (z / q) ** h
    if k >= 0:
        slope = -eta * c**d * ev(Q, w)
        constant = -B * ev(Q, w) - A * ev(P, w)
    else:
        slope = -eta * c**d * A * ev(Q, w)
        constant = B * ev(Q, w) - ev(P, w)
    den = lcm(int(slope.denominator), int(constant.denominator))
    z = [int(constant * den), int(slope * den)]
    cont = gcd(*z)
    require(cont, 'pade:132: cont')
    z = [x // cont for x in z]
    H = sum((abs(x) for x in z)).bit_length()
    prec = max(512, 2 * H + 512)
    r = residue(c, d, eta, h, prec)
    e = (z[0] + z[1] * r) % (1 << prec)
    require(e, 'pade:138: e')
    V = (e & -e).bit_length() - 1
    return dict(k=k, V=V, H=H, margin=V - H, root_positive=z[0] * z[1] < 0)


def run(h, n):
    records = []
    for kink in sorted(
        set(
            (
                h * ((n + h - 1) // h),
                h * ((3 * n // 2 + h - 1) // h),
                h * ((2 * n + h - 1) // h),
            )
        )
    ):
        P, Q = monic(kink, n, h)
        rad = tail_radius(P, Q, h)
        require(
            rad['first_degree'] == kink + n and rad['first_v'] == phi(kink, h),
            "pade:148: rad['first_degree'] == kink + n and rad['first_v'] == phi(kink, h)",
        )
        require(
            fmpq(rad['radius_slope']) == 0, "pade:149: fmpq(rad['radius_slope']) == 0"
        )
        tests = [pullback(P, Q, k, h) for k in range(-kink // h - 2, 3 * n // h + 4)]
        records.append(
            dict(
                h=h,
                n=n,
                l=kink - 1,
                method='monic_kink',
                radius=rad,
                best=max(tests, key=lambda z: z['margin']),
                tests=tests,
            )
        )
    for l in sorted(set((n, n + h, 2 * n))):
        pp = dense(l, n, h)
        if pp is None:
            records.append(dict(h=h, n=n, l=l, singular=True))
            continue
        P, Q = pp
        rad = tail_radius(P, Q, h)
        tests = [pullback(P, Q, k, h) for k in range(0, 3 * n // h + 4)]
        records.append(
            dict(
                h=h,
                n=n,
                l=l,
                method='dense',
                radius=rad,
                best=max(tests, key=lambda z: z['margin']),
                tests=tests,
            )
        )
    return records


from residue import residue


def phi(j, h):
    b, s = divmod(j, h)
    return h * b * (b + 1) // 2 + s * (b + 1)
