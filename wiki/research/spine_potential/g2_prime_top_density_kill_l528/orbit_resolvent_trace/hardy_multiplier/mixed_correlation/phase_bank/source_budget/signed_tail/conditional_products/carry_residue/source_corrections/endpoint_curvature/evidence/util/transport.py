"""Exact forcing, endpoint phases and nonlinear weight transport controls.

All point arithmetic is in Q(sqrt(-3)).  No grid or floating point value
decides a mathematical sign.  The accompanying proof treats Haar integrals.
"""

from fractions import Fraction as Q
from collections import Counter
from math import comb
from orbit_data import T, orbit, full_pd


class C:
    def __init__(self, a=0, b=0):
        self.a, self.b = (Q(a), Q(b))

    @staticmethod
    def cast(x):
        return x if isinstance(x, C) else C(x)

    def __add__(self, o):
        o = C.cast(o)
        return C(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __neg__(self):
        return C(-self.a, -self.b)

    def __sub__(self, o):
        return self + -C.cast(o)

    def __rsub__(self, o):
        return C.cast(o) + -self

    def __mul__(self, o):
        o = C.cast(o)
        return C(self.a * o.a - 3 * self.b * o.b, self.a * o.b + self.b * o.a)

    __rmul__ = __mul__

    def conj(self):
        return C(self.a, -self.b)

    def norm(self):
        return self.a * self.a + 3 * self.b * self.b

    def __truediv__(self, o):
        o = C.cast(o)
        q = self * o.conj()
        return C(q.a / o.norm(), q.b / o.norm())

    def __pow__(self, n):
        if n < 0:
            return (self.conj() / self.norm()) ** (-n)
        acc = C(1)
        z = self
        while n:
            if n & 1:
                acc *= z
            z *= z
            n //= 2
        return acc

    def __eq__(self, o):
        o = C.cast(o)
        return self.a == o.a and self.b == o.b


def F(xs, s, u):
    return sum((s**t * u**x for t, x in enumerate(xs)), C())


def alpha_cut(Y, J=2):
    return sum(
        (
            Q(comb(2 * j, j), j + 1) * Y**j / (Y + 2) ** (2 * j + 1)
            for j in range(J + 1)
        ),
        Q(0),
    )


def point_checks(xs, N, a, c, s, u, actual=True):
    pre = xs[:N]
    f = F(pre, s, u)
    m = s**N * u ** xs[N]
    Qnext = s * F([T(x, a, c) for x in pre], s, u)
    successor = Qnext == f + m - u ** xs[0]
    forced = (
        F(pre, s, u**2)
        == u ** (2 * xs[0])
        - s**N * u ** (2 * xs[N])
        + s
        * (F(pre, s, u) + F(pre, s, -u) + u**c * (F(pre, s, u**a) - F(pre, s, -(u**a))))
        / 2
    )
    if actual:
        if not (successor and forced):
            raise AssertionError('Required check: successor and forced')
        next_m = s ** (N + 1) * u ** T(xs[N], a, c)
        if xs[N] % 2:
            if not next_m**2 == s ** (2 - (a - 2) * N) * u**c * m**a:
                raise AssertionError(
                    'Required check: next_m ** 2 == s ** (2 - (a - 2) * N) * u ** c * m ** a'
                )
        elif not next_m**2 == s ** (N + 2) * m:
            raise AssertionError('Required check: next_m ** 2 == s ** (N + 2) * m')
    A = sum((s**t * u**x for t, x in enumerate(pre) if x % 2 == 0), C())
    B = f - A
    fp, fm = (A + B, A - B)
    ap, am = (alpha_cut(fp.norm()), alpha_cut(fm.norm()))
    ae, ao = ((ap + am) / 2, (ap - am) / 2)
    if not (fp.conj() * ap + fm.conj() * am) / 2 == A.conj() * ae + B.conj() * ao:
        raise AssertionError(
            'Required check: (fp.conj() * ap + fm.conj() * am) / 2 == A.conj() * ae + B.conj() * ao'
        )
    if not (fp.conj() * ap - fm.conj() * am) / 2 == A.conj() * ao + B.conj() * ae:
        raise AssertionError(
            'Required check: (fp.conj() * ap - fm.conj() * am) / 2 == A.conj() * ao + B.conj() * ae'
        )
    omega = C(Q(-1, 2), Q(1, 2))
    if not (omega**3 == 1 and omega != 1):
        raise AssertionError('Required check: omega ** 3 == 1 and omega != 1')
    nums = []
    dens = []
    for h in range(3):
        v = (omega**h * u) ** 4
        fv = F(pre, s, v)
        mv = s**N * v ** xs[N]
        nums.append(mv * fv * fv.conj() ** 2)
        dens.append((fv.norm() + 2) ** 3)
    direct = sum((p / d for p, d in zip(nums, dens)), C()) / 3
    product = dens[0] * dens[1] * dens[2]
    combined = sum((nums[h] * (product / dens[h]) for h in range(3)), C()) / (
        3 * product
    )
    if not direct == combined:
        raise AssertionError('Required check: direct == combined')
    return successor and forced


def run(spec):
    s = C(Q(1, 7), Q(4, 7))
    omega = C(Q(-1, 2), Q(1, 2))
    if not s.norm() == omega.norm() == 1:
        raise AssertionError('Required check: s.norm() == omega.norm() == 1')
    controls = spec['transport_controls']
    out = []
    for name, n, N, a, c in controls:
        xs = [n]
        for _ in range(N + 1):
            xs.append(T(xs[-1], a, c))
        checks = 0
        for u in [C(1), omega, -omega]:
            if not point_checks(xs, N, a, c, s, u):
                raise AssertionError('Required check: point_checks(xs, N, a, c, s, u)')
            checks += 1
        row = dict(control=name, source=n, N=N, a=a, c=c, exact_points=checks)
        if a == 3 and c == 1:
            complete, (K, repeated) = orbit(n)
            period = len(complete) - K
            idx = N if N < len(complete) else K + (N - K) % period
            row['full_pd_cut'] = full_pd(complete, K, idx)
            if not row['full_pd_cut']:
                raise AssertionError('Every chosen ternary cut must be full pd')
            row['preperiod'] = K
            row['period'] = period
        out.append(row)
    tape = [4 * (t + 5) ** 2 + 1 for t in range(7)]
    if not T(tape[0]) != tape[1]:
        raise AssertionError('Required check: T(tape[0]) != tape[1]')
    if not not point_checks(tape, 1, 3, 1, s, s, actual=False):
        raise AssertionError(
            'Required check: not point_checks(tape, 1, 3, 1, s, s, actual=False)'
        )
    xs, (K, _) = orbit(27)
    N = 61

    def diagonal_energy(shift):
        co = Counter()
        for i in range(N):
            for j in range(N):
                if xs[i] % 2 == xs[j] % 2:
                    co[i - j, xs[i + shift] - xs[j + shift]] += 1
        return sum((v * v for v in co.values()))

    EF, EQ = (diagonal_energy(0), diagonal_energy(1))
    if not (EF, EQ) == (5709, 5705):
        raise AssertionError('Required check: (EF, EQ) == (5709, 5705)')
    o = sum((x % 2 for x in xs[:N]))
    e = N - o
    if not (full_pd(xs, K, N) and 10 * o > 17 * e):
        raise AssertionError('Required check: full_pd(xs, K, N) and 10 * o > 17 * e')
    bound = o * o + e * e
    lam = Q(1, 4**8)
    joining_lower = lam * lam * (EF - EQ) / 16 - lam**4 * bound**2 * EF / 512
    if not joining_lower > lam * lam / 5:
        raise AssertionError('Required check: joining_lower > lam * lam / 5')
    sigma4 = Q(2**4 * 17, 3**3)
    sigma6 = Q(2**6 * 13, 3**4)
    if not sigma6 / sigma4 - 1 == Q(1, 51) < Q(1, 5):
        raise AssertionError(
            'Required check: sigma6 / sigma4 - 1 == Q(1, 51) < Q(1, 5)'
        )
    return dict(
        controls=out,
        nonorbit_forcing_failure=[tape[0], tape[1], T(tape[0])],
        phi_joining=dict(
            n=27,
            N=N,
            EF=EF,
            EQ=EQ,
            lambda_value=str(lam),
            lower=str(joining_lower),
            simple_lower='lambda^2/5',
        ),
        phi_sigma_failure=dict(
            n=9, window=[4, 6], phi_lower='1/5', log_sigma_ratio_upper='1/51'
        ),
        standing='Exact finite checks; no mass supplier or infinite quinary claim.',
    )
