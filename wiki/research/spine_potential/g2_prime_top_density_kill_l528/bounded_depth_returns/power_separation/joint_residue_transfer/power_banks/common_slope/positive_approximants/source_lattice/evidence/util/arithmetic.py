"""Exact guarded cylinders, approximation gains, switch heights and fixed-source controls."""


import importlib.util
import json
from fractions import Fraction as F
from itertools import product
from math import isqrt, log2
from pathlib import Path


def require(condition, message):
    if not condition:
        raise AssertionError(message)


ROOT = next(
    (
        p
        for p in Path(__file__).resolve().parents
        if (p / "pyproject.toml").is_file() and (p / "wiki").is_dir()
    )
)
BASE = (
    ROOT
    / "wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns"
)


def vp(n, p=2):
    n = abs(n)
    require(n, "exact arithmetic obligation")
    if p == 2:
        return (n & -n).bit_length() - 1
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def data(w, base=3, sign=1):
    T = O = E = 0
    for d in w:
        E = base**d * E + sign * 2 ** (T + d)
        T += d + 1
        O += d
    return (T, O, E)


def in_D(z):
    return z >= 4 and z % 16 in (4, 8, 12)


def replay(z, w, base=3, sign=1):
    for d in w:
        require(in_D(z) and vp(z) == d, "exact arithmetic obligation")
        z = (base**d * z + sign * 2**d) // 2 ** (d + 1)
        require(in_D(z), "exact arithmetic obligation")
    return z


def source_residue(N, precision):
    modulus = 1 << precision
    half = (pow(3, N, 2 * modulus) - 1) // 2
    return 7 * half * pow(11, -1, modulus) % modulus


def modular_future(N, precision=256):
    z = source_residue(N, precision)
    w = []
    T = 0
    while precision > 8 and in_D(z):
        d = vp(z)
        nxt = (3**d * z + 2**d >> d + 1) % 2 ** (precision - d - 1)
        if not in_D(nxt):
            return (tuple(w), d, vp(nxt) if nxt else None)
        w.append(d)
        z = nxt
        T += d + 1
        precision -= d + 1
    raise AssertionError("increase modular precision")


def rational_mod(q, modulus):
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def terminal_residue(w, e):
    T, O, E = data(w)
    precision = T + e + 2
    target = 1 + F(22 * (2 ** (T + e) - E), 7 * 3**O)
    return (precision, rational_mod(target, 2**precision))


def guard_tests():
    total = 0
    for k in range(1, 5):
        for w in product((2, 3), repeat=k):
            T, O, E = data(w)
            for z in range(4, 1024):
                actual = True
                y = z
                for d in w:
                    if not in_D(y) or vp(y) != d:
                        actual = False
                        break
                    y = 3**d * y + 2**d >> d + 1
                actual = actual and in_D(y)
                rhs = 3**O * z + E
                guarded = any((rhs % 2 ** (T + e + 1) == 2 ** (T + e) for e in (2, 3)))
                require(actual == guarded, "exact arithmetic obligation")
                total += 1
    witnesses = []
    for N in (20, 122420, 5334230, 1215047510):
        w, exit_d, exit_e = modular_future(N)
        for k in range(len(w) + 1):
            prefix = w[:k]
            T, O, E = data(prefix)
            z = source_residue(N, T + 20)
            y = replay(z, prefix)
            e = vp(y)
            precision, target = terminal_residue(prefix, e)
            require(pow(3, N, 2**precision) == target, "exact arithmetic obligation")
        rejected = w + (exit_d,)
        T, O, E = data(rejected)
        weak = rational_mod(1 - F(22 * E, 7 * 3**O), 2 ** (T + 1))
        require(pow(3, N, 2 ** (T + 1)) == weak, "exact arithmetic obligation")
        require(
            all(
                (
                    pow(3, N, 2**precision) != target
                    for precision, target in (
                        terminal_residue(rejected, e) for e in (2, 3)
                    )
                )
            ),
            "exact arithmetic obligation",
        )
        witnesses.append(
            dict(
                N=N,
                accepted="".join(map(str, w)),
                rejected="".join(map(str, rejected)),
                rejected_T=T,
                rejected_endpoint_depth=exit_e,
                weak_residue_passes=True,
                full_guard_passes=False,
            )
        )
    overshoot = None
    for z in range(4, 100000):
        if not in_D(z):
            continue
        L = z.bit_length()
        y, T, times, word = (z, 0, [], [])
        while T < L and in_D(y):
            d = vp(y)
            yn = 3**d * y + 2**d >> d + 1
            if not in_D(yn):
                break
            y = yn
            T += d + 1
            times.append(T)
            word.append(d)
        if T > L and L not in times:
            overshoot = dict(
                z=z,
                L=L,
                first_crossing=T,
                word="".join(map(str, word)),
                accepted_times=times,
            )
            break
    require(overshoot is not None, "exact arithmetic obligation")
    require(F(data((2,))[2], 3**2) == F(4, 9), "exact arithmetic obligation")
    require(F(1, 3) + F(2, 9) == F(5, 9), "exact arithmetic obligation")
    return dict(
        exhaustive_guard_cases=total,
        power_witnesses=witnesses,
        overshoot=overshoot,
        single_2_deposit_z="4/9",
        single_2_deposit_x="5/9",
    )


def alpha(prefix, future_period):
    T, O, E = data(prefix)
    t, o, Eu = data(future_period)
    Q = 3**o - 2**t
    return 1 - F(22, 7) * (F(E, 3**O) + F(2**T * Eu, 3**O * Q))


def height_tests():
    rows = []
    tests = 0
    for u, v in (((2, 3), (3, 2)), ((2, 2, 3), (2, 3, 2)), ((2, 3, 3), (3, 2, 3))):
        t, o, Eu = data(u)
        _, _, Ev = data(v)
        Delta = Eu - Ev
        sample = []
        for m in range(1, 10):
            for code in product((0, 1), repeat=m):
                prefix = sum((u if c else v for c in code), ())
                next_s = 1 - code[-1]
                new = alpha(prefix, u if next_s else v)
                old = alpha(prefix, u if code[-1] else v)
                require(
                    vp(new.denominator, 3) == o * m - vp(Delta, 3),
                    "exact arithmetic obligation",
                )
                difference = new - old
                require(
                    vp(difference.numerator) - vp(difference.denominator)
                    == t * m + 1 + vp(Delta),
                    "exact arithmetic obligation",
                )
                if code == (0,) * m and m in (1, 4, 8):
                    sample.append(
                        dict(
                            m=m,
                            v3_denominator=vp(new.denominator, 3),
                            height_bits=max(
                                abs(new.numerator), new.denominator
                            ).bit_length(),
                            v2_difference=t * m + 1 + vp(Delta),
                        )
                    )
                tests += 1
        rows.append(
            dict(
                u="".join(map(str, u)),
                v="".join(map(str, v)),
                t=t,
                o=o,
                v3_Delta=vp(Delta, 3),
                samples=sample,
            )
        )
    return dict(exhaustive_switch_cases=tests, alphabets=rows)


def nearest(n, d):
    return (2 * n + d) // (2 * d)


def gauss(u, v):
    def norm(x):
        return x[0] ** 2 + x[1] ** 2

    while True:
        if norm(v) < norm(u):
            u, v = (v, u)
        k = nearest(u[0] * v[0] + u[1] * v[1], norm(u))
        if not k:
            return (u, v)
        v = (v[0] - k * u[0], v[1] - k * u[1])


def gain_tests():
    out = []
    for T in (28, 56, 84, 112, 140, 168):
        modulus = 2**T
        x = 128 * pow(243, -1, modulus) % modulus
        residue = (
            sum((i.bit_count() % 2 * pow(x, i, modulus) for i in range((T + 6) // 7)))
            % modulus
        )
        u, v = gauss((modulus, 0), (residue, 1))
        det = u[0] * v[1] - u[1] * v[0]
        require(abs(det) == modulus, "exact arithmetic obligation")
        radius = isqrt(v[0] ** 2 + v[1] ** 2) + 1
        center = 2 * radius
        a = F(center * (v[1] - v[0]), det)
        b = F(center * (u[0] - u[1]), det)
        ai, bi = (
            nearest(a.numerator, a.denominator),
            nearest(b.numerator, b.denominator),
        )
        p, q = (ai * u[0] + bi * v[0], ai * u[1] + bi * v[1])
        require(
            p > 0 and q > 0 and (max(p, q) <= 3 * radius), "exact arithmetic obligation"
        )
        require((p - q * residue) % modulus == 0, "exact arithmetic obligation")
        out.append(
            dict(
                T=T,
                certified_gain_lower_bound=T - log2(max(p, q)),
                log2_shortest_norm=log2(u[0] ** 2 + u[1] ** 2) / 2,
            )
        )
    rational_checks = 0
    for A, B in ((1, 1), (5, 3), (13, 7), (1021, 9)):
        for q in range(1, 80):
            for p in range(80):
                I = A * q + B * p
                require(
                    2 ** vp(I) <= I <= (A + B) * max(p, q),
                    "exact arithmetic obligation",
                )
                rational_checks += 1
    return dict(
        positive_lattice_witnesses=out,
        negative_rational_checks=rational_checks,
        exact_saturation="alpha=-5/3, p=q=1, gain=3=log2(5+3)",
    )


def fixtures_and_controls():
    spec = importlib.util.spec_from_file_location(
        "retained_cuts",
        BASE / "power_separation/joint_residue_transfer/evidence/util/cuts.py",
    )
    cuts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cuts)
    periods = []
    for u, n, C in (
        ((2, 3), 58, 68),
        ((2, 3), 59, 76),
        ((2, 2, 3), 151, 268),
        ((2, 2, 3), 149, 352),
        ((2, 2, 3), 213, 940),
        ((2, 3, 3), 33, 2512),
        ((2, 3, 3), 37, 2044),
    ):
        got = cuts.periodic_fixture(u, n, C)
        require(got is not None, "exact arithmetic obligation")
        rec, endpoint = got
        future = tuple(map(int, rec["future_word"]))
        tp, op, Ep = data(u)
        Qp = 3**op - 2**tp
        guards = []
        for k in range(len(future) + 1):
            w = future[:k]
            T, O, E = data(w)
            y = replay(endpoint, w)
            e = vp(y)
            num = C * 3 ** (op * n + O) + Qp * E - Ep * 3**O
            require(num == Qp * 2**T * y, "exact arithmetic obligation")
            require(
                num % 2 ** (T + e + 1) == Qp * 2 ** (T + e) % 2 ** (T + e + 1),
                "exact arithmetic obligation",
            )
            guards.append([T, e])
        K = Qp * 136 - 115 * Ep
        periods.append(
            dict(
                period="".join(map(str, u)),
                n=n,
                C=C,
                future=rec["future_word"],
                t_over_o=f"{tp}/{op}",
                first_boundary=[rec[k] for k in ("s", "d", "kappa", "delta", "e")],
                terminal_guards=guards,
                future23_32_constant_K=K,
                constant_sign=(K > 0) - (K < 0),
            )
        )
    nonpowers = []
    for name in ("weak_fake", "strong_fake"):
        obj = json.loads(
            (BASE / f"terminal_bank/evidence/assets/{name}.json").read_text()
        )
        U = int(obj["U_hex"], 16)
        z, rem = divmod(7 * (U - 1), 22)
        require(rem == 0, "exact arithmetic obligation")
        w = tuple(map(int, obj["word"][:128]))
        y = replay(z, w)
        T, O, E = data(w)
        require(
            22 * 2**T * y - (22 * E - 7 * 3**O) == 7 * 3**O * U,
            "exact arithmetic obligation",
        )
        require(U != 3 ** vp(U, 3), "exact arithmetic obligation")
        nonpowers.append(
            dict(
                label=name,
                bits=U.bit_length(),
                v3_U=vp(U, 3),
                retained_blocks=128,
                T=T,
                terminal_depth=vp(y),
            )
        )
    require(replay(4, (2,) * 24, sign=-1) == 4, "exact arithmetic obligation")
    require(
        replay(14743768, (3, 3, 2, 2, 2, 3), base=5) == 214550063188,
        "exact arithmetic obligation",
    )
    return dict(
        periodic=periods,
        nonpowers=nonpowers,
        signed=dict(z=4, centre=4 - 4),
        quinary=dict(start=14743768, end=214550063188, word="332223"),
    )


def auxiliary_and_real_tests():
    rows = []
    for u, v in (((2, 3), (3, 2)), ((2, 2, 3), (2, 3, 2)), ((2, 3, 3), (3, 2, 3))):
        t, o, Eu = data(u)
        _, _, Ev = data(v)
        a, b = (3**o, 2**t)
        Q, Delta = (a - b, Eu - Ev)
        K = 22 * Ev - 7 * Q
        require(K > 0, "exact arithmetic obligation")
        for p, q in product(range(8), range(1, 8)):
            J = a * K * q + 22 * Q * Delta * p
            require(
                0 < J <= (a * K + 22 * Q * Delta) * max(p, q),
                "exact arithmetic obligation",
            )
        lo, hi = (F(Ev, Q), F(Eu, Q))
        low_upper = F(Ev, a) + F(b, a) * hi
        high_lower = F(Eu, a) + F(b, a) * lo
        overlap = low_upper - high_lower
        require(overlap == (F(2 * b, a) - 1) * (hi - lo), "exact arithmetic obligation")
        rows.append(
            dict(
                u="".join(map(str, u)),
                v="".join(map(str, v)),
                A_const=a * K,
                B_const=22 * Q * Delta,
                H_lower_bound="3^(N+o)/(A_const+B_const)",
                real_band=[str(lo), str(hi)],
                overlap=str(overlap),
                positive_overlap=overlap > 0,
            )
        )
    return rows


def least_source(w):
    t, o, E = data(w + (2,))
    xi = -E * pow(3**o, -1, 2**t) % 2**t
    target = (22 * xi + 7) * pow(7, -1, 2 ** (t + 1)) % 2 ** (t + 1)
    j = 0
    for bit in range(t - 2):
        modulus = 2 ** (bit + 4)
        if pow(9, j, modulus) != target % modulus:
            j += 2**bit
        require(pow(9, j, modulus) == target % modulus, "exact arithmetic obligation")
    period = 2 ** (t - 1)
    N = 2 * j + period * ((5 - 2 * j) * pow(period, -1, 15) % 15)
    if N < 20:
        N += 15 * period
    require(N % 30 == 20 and vp(N) in (1, 2), "exact arithmetic obligation")
    return N


def mixed_lattice_tests():
    rows = []
    code = tuple((i.bit_count() % 2 for i in range(8)))
    sources = iter(
        (2955214307017485620, 69520817685567947846088710, 8181327219405393916548341300)
    )
    for u, v in (((2, 3), (3, 2)), ((2, 2, 3), (2, 3, 2)), ((2, 3, 3), (3, 2, 3))):
        t, o, Eu = data(u)
        _, _, Ev = data(v)
        a, b = (3**o, 2**t)
        Q, Delta = (a - b, Eu - Ev)
        M = Q * Delta
        delta = vp(Delta)
        K = 22 * Ev - 7 * Q
        w = sum((u if c else v for c in code), ())
        N = next(sources)
        require(least_source(w) == N, "retained fixed-source witness")
        z0 = source_residue(N, data(w)[0] + 20)
        replay(z0, w)
        q0 = M // 2**delta
        ell0 = -7 * Q * q0
        s_rows = []
        for m in range(1, len(code) + 1):
            s = t * m - delta
            mod = 2**s
            x = b * pow(a, -1, mod) % mod
            r = sum((code[j] * pow(x, j, mod) for j in range(m))) % mod
            modulus = 22 * M * mod
            residue = (
                pow(3, N + o, modulus) * ell0 - (a * K + 22 * M * r) * q0
            ) % modulus
            require(residue == 0, "exact arithmetic obligation")
            s_rows.append(s)
        rows.append(
            dict(
                u="".join(map(str, u)),
                v="".join(map(str, v)),
                N=N,
                code="".join(map(str, code)),
                same_source_cuts=8,
                short_negative_vector=dict(ell=ell0, q=q0),
                tested_precisions=s_rows,
                interpretation="short vector is outside the positive cone and contains every actual prefix",
            )
        )
    return rows
