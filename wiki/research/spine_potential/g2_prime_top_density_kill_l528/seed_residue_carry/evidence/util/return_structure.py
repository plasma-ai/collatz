"""Exact return-potential, Haar, periodic, and source-carry controls."""

from .checks import require as need
from fractions import Fraction as F
from math import gcd


def step(x, a=3, b=1):
    return (a * x + b) // 2 if x % 2 else x // 2


def v2(x):
    if not x:
        return None
    x = abs(x)
    return (x & -x).bit_length() - 1


def orbit(n, a=3, b=1, count=500):
    xs, seen = ([], {})
    x = n
    while x not in seen and len(xs) < count:
        seen[x] = len(xs)
        xs.append(x)
        x = step(x, a, b)
    return (xs, seen.get(x))


def complete_phi(xs, cycle):
    """One full future cycle suffices: later repetitions lose score."""
    need(cycle is not None, 'cycle is not None')
    out = []
    for t, x in enumerate(xs):
        future = xs[t:] + xs[cycle:]
        ds = [v2(y + 1) for y in future]
        if None in ds:
            out.append(None)
        else:
            out.append(max((3 * d - 2 * j for j, d in enumerate(ds))))
    return out


def probability(d, bound, J):
    """Initial run exactly d, later run starts j<=J bounded by bound+floor(2j/3).

    f(j) starts immediately after a zero. r ones and a zero have probability
    2^(-r-1). Later run starts are disjoint renewal alternatives. No truncation
    of a run crossing J: the whole violating run is tested.
    """
    f = {}
    for j in range(J, d, -1):
        f[j] = sum(
            (
                F(1, 2 ** (r + 1)) * f.get(j + r + 1, 1)
                for r in range(bound + 2 * j // 3 + 1)
            ),
            F(0),
        )
    return F(1, 2 ** (d + 1)) * f.get(d + 1, 1)


def haar_test():
    J = 60
    out = []
    for V in range(5):
        A = sum((probability(d, d, J) for d in range(V + 1)), F(0))
        E = sum((probability(d, V, J) for d in range(V + 1)), F(0))
        base_tail = F(4, 3) * sum(
            (F(1, 2 ** (2 * j // 3)) for j in range(J + 1, J + 4)), F(0)
        )
        Aerr = base_tail * sum((F(1, 2 ** (d + 1)) for d in range(V + 1)), F(0))
        Eerr = base_tail * F(1, 2 ** (V + 1))
        out.append(
            dict(
                V=V,
                pd_lower=float(A - Aerr),
                pd_upper=float(A),
                envelope_lower=float(E - Eerr),
                envelope_upper=float(E),
                pd_error=str(Aerr),
                envelope_error=str(Eerr),
            )
        )
    brute = []
    for V, J in [(0, 5), (1, 4), (2, 4)]:
        K = J + V + 2 * J // 3 + 1
        ca = ce = 0
        for word in range(2**K):
            ds = []
            for j in range(J + 1):
                shifted = word >> j
                d = 0
                while shifted & 1:
                    d += 1
                    shifted >>= 1
                ds.append(d)
            if ds[0] <= V:
                ca += all((3 * d <= 3 * ds[0] + 2 * j for j, d in enumerate(ds)))
                ce += all((3 * d <= 3 * V + 2 * j for j, d in enumerate(ds)))
        A = sum((probability(d, d, J) for d in range(V + 1)), F(0))
        E = sum((probability(d, V, J) for d in range(V + 1)), F(0))
        need(
            A == F(ca, 2**K) and E == F(ce, 2**K),
            'A == F(ca, 2 ** K) and E == F(ce, 2 ** K)',
        )
        brute.append(dict(V=V, J=J, K=K, pd=str(A), envelope=str(E)))
    return dict(intervals=out, brute=brute)


def lift_test():

    def E(x, V):
        if v2(x + 1) > V:
            return False
        for j in range(1, 12):
            x = step(x)
            if 3 * v2(x + 1) > 3 * V + 2 * j:
                return False
        return True

    witnesses = []
    for V in range(5):
        for r in range(2**16):
            x = r + 13 * 2**16
            if E(x, V) != E(x + 2**16, V):
                witnesses.append(
                    dict(
                        V=V,
                        residue=r,
                        x=x,
                        y=x + 2**16,
                        first=E(x, V),
                        second=E(x + 2**16, V),
                    )
                )
                break
    return witnesses


def stopping(n):
    x = step(n)
    s = 1
    while x > n:
        x = step(x)
        s += 1
    return s


def carry_and_defect():
    out = []
    for a, b, n in [
        (3, 1, 1),
        (3, 1, 3),
        (3, 1, 27),
        (3, 1, (4**8 - 1) // 3),
        (3, 1, 2**30),
        (3, 1, -5),
        (3, 1, -17),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 7),
    ]:
        x = n
        p = q = 1
        B = 0
        r = 0
        checks = 0
        bits = []
        centers = []
        for t in range(400):
            need((p * r + B) % q == 0, '(p * r + B) % q == 0')
            C = (p * r + B) // q
            bit = x % 2
            eps = (C + bit) % 2
            r1 = r + eps * q
            p1 = p * a**bit
            q1 = 2 * q
            B1 = a**bit * B + b * bit * q
            C1 = (a**bit * (C + eps * p) + b * bit) // 2
            need(p1 * r1 + B1 == q1 * C1, 'p1 * r1 + B1 == q1 * C1')
            x1 = step(x, a, b)
            need(p1 * n + B1 == q1 * x1, 'p1 * n + B1 == q1 * x1')
            if q > n >= 0:
                need(
                    r == n and C == x and (eps == 0), 'r == n and C == x and (eps == 0)'
                )
            if n < 0 and q > -n:
                need(r == q + n and C == x + p, 'r == q + n and C == x + p')
            if p != q and p1 != q1:
                c = -F(B, p - q)
                c1 = -F(B1, p1 - q1)
                delta = F(
                    q * ((a**bit - 2) * B - b * bit * (p - q)), (p - q) * (p1 - q1)
                )
                need(c1 - c == delta, 'c1 - c == delta')
                centers.append((t, str(c), str(delta)))
            bits.append(eps)
            checks += 1
            x, p, q, B, r = (x1, p1, q1, B1, r1)
        xs, cycle = orbit(n, a, b)
        pd = None
        if cycle is not None:
            ph = complete_phi(xs, cycle)
            pd = [
                (i, y, v2(y + 1), ph[i])
                for i, y in enumerate(xs)
                if ph[i] is not None and ph[i] == 3 * v2(y + 1) and (v2(y + 1) <= 2)
            ]
        out.append(
            dict(
                a=a,
                b=b,
                n=n,
                checks=checks,
                seed_ones=sum(bits),
                finite_cycle=cycle,
                complete_pd=pd,
                last_cycle_center=centers[-1] if centers else None,
            )
        )
    return out


def run():
    xs, cyc = orbit(2)
    phi = complete_phi(xs, cyc)
    bridge_checks = 0
    for n in range(1, 129):
        states, cyc = orbit(n, count=1000)
        need(cyc is not None, 'cyc is not None')
        states = states + states[cyc:] * 50
        ph = complete_phi(states, cyc)
        for V in range(5):
            back = 3 * V // 2 + 1
            for t in range(back, min(100, len(states))):
                if ph[t] <= 3 * V:
                    need(
                        any(
                            (
                                ph[j] == 3 * v2(states[j] + 1)
                                and v2(states[j] + 1) <= V
                                for j in range(t - back, t + 1)
                            )
                        ),
                        'any((ph[j] == 3 * v2(states[j] + 1) and v2(states[j] + 1) <= V for j in range(t - back, t + 1)))',
                    )
                    bridge_checks += 1
    periodic = []
    for k in range(1, 21):
        n = 8**k - 5
        x = n
        for bit in [1, 1, 0] * k:
            need(x % 2 == bit, 'x % 2 == bit')
            x = step(x)
        need(
            x == 9**k - 5 and (n + 5) % 8**k == 0,
            'x == 9 ** k - 5 and (n + 5) % 8 ** k == 0',
        )
        periodic.append(
            dict(k=k, seed=n, endpoint=x, certificate=[1, 5], precision=3 * k)
        )
    out = dict(
        haar=haar_test(),
        lift_counterexamples=lift_test(),
        source2=dict(states=xs, phi=phi),
        potential_to_anchor_checks=bridge_checks,
        periodic_supplier_counterexample=periodic,
        no_drop_off_by_one=[
            dict(n=n, first_drop=stopping(n), strict_survival=stopping(n) - 1)
            for n in [27, 703, 10087, 35655]
        ],
        carry=carry_and_defect(),
    )
    need(bridge_checks == 47250, 'complete potential-to-anchor domain')
    return out
