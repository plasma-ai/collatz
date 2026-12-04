"""Complete finite source-only join of capped terminating prefixes and actual proper arcs."""

from .common import require
from collections import deque
from math import gcd
from .common import cycle, word, data, canonical_seed


def step(x, a, d):
    return (a * x + d) // 2 if x % 2 else x // 2


def basin(M, a, d):
    depth = {1: 0}
    todo = deque([1])
    while todo:
        z = todo.popleft()
        parents = [2 * z]
        num = 2 * z - d
        if num % a == 0 and num // a % 2:
            parents.append(num // a)
        for x in parents:
            if 1 < x < M and x not in depth:
                require(step(x, a, d) == z, "step(x, a, d) == z")
                depth[x] = depth[z] + 1
                todo.append(x)
    return depth


def seed_prefixes(depth, M, a, d):
    library = {}
    for y in sorted(depth):
        if y == 1 or y % 2 == 0:
            continue
        c, u, A, S, Q = (y, "", 1, 0, 1)
        for _ in range(depth[y]):
            b = c % 2
            if b:
                A, S = (a * A, a * S + Q)
            Q *= 2
            c = step(c, a, d)
            u += str(b)
            if Q <= M - 1 - y and A <= M - 1 - c:
                library.setdefault(u, (y, c, A, S, Q))
            if Q > M - 1 - y:
                break
    return library


def join(a, d, x):
    src = cycle(x, d, a)
    M, ws = (max(src), word(src))
    As, Ss, Qs = data(ws, a)
    Ds = Qs - As
    require(d * Ss == Ds * src[0], "d * Ss == Ds * src[0]")
    depth = basin(M, a, d)
    library = seed_prefixes(depth, M, a, d)
    arcs = []
    for i, m in enumerate(src):
        R, ar, sr, qr = ("", 1, 0, 1)
        for lr in range(1, len(src)):
            b = int(ws[(i + lr - 1) % len(src)])
            if b:
                ar, sr = (a * ar, a * sr + qr)
            qr *= 2
            R += str(b)
            if max(qr, ar) > M - 1:
                break
            n = src[(i + lr) % len(src)]
            require(qr * n == ar * m + d * sr, "qr * n == ar * m + d * sr")
            arcs.append((i, m, n, R, ar, sr, qr))
    certificates, pairs, integral = ({}, 0, 0)
    old_power_cycles = set()
    new_power_fail = []
    for i, m, n, R, ar, sr, qr in arcs:
        for U, (y, c, A, S, Q) in library.items():
            pairs += 1
            Delta = qr * Q - ar * A
            if Delta == 0 or Delta * d <= 0:
                continue
            J = Q * m - A * n - d * S
            if J % Delta:
                continue
            integral += 1
            h = J // Delta
            if h == 0:
                continue
            Z, entry = (n - ar * h, m - qr * h)
            if not (y < Z < M and 0 < entry < M):
                continue
            require((Z - y) % Q == 0, "(Z - y) % Q == 0")
            t = (Z - y) // Q
            E = qr * (n - y) - ar * (m - c)
            require(
                E == Delta * t and entry == c + A * t,
                "E == Delta * t and entry == c + A * t",
            )
            wnew, vals, z = (U + R, [], Z)
            ok = True
            for bit in wnew:
                if not (0 < z < M and z % 2 == int(bit)):
                    ok = False
                    break
                vals.append(z)
                z = step(z, a, d)
            if not ok or z != Z or 1 in vals:
                continue
            if (
                a == 3
                and d > 0
                and all(
                    (wnew[j] != wnew[(j + 1) % len(wnew)] for j in range(len(wnew)))
                )
            ):
                continue
            At, St, Qt = data(wnew, a)
            require(
                d * St == (Qt - At) * Z and Delta == Qt - At,
                "d * St == (Qt - At) * Z and Delta == Qt - At",
            )
            require(qr * Z == ar * entry + d * sr, "qr * Z == ar * entry + d * sr")
            actual = cycle(Z, d, a)
            key = min(actual)
            rec = dict(
                a=a,
                d=d,
                srcmin=min(src),
                M=M,
                Ds=Ds,
                n=n,
                m=m,
                U=U,
                R=R,
                y=y,
                c=c,
                Delta=Delta,
                J=J,
                E=E,
                h=h,
                t=t,
                Z=Z,
                target_min=key,
                target_max=max(actual),
                target_D=2 ** len(actual) - a ** word(actual).count("1"),
            )
            certificates.setdefault(key, rec)
            ep, yp, cp = canonical_seed(U, d, a)
            if yp < Z:
                old_power_cycles.add(key)
            if yp >= Z and len(new_power_fail) < 3:
                rec = dict(
                    rec, power_seed=yp, power_exponent=ep, target=vals, seed_trace=[]
                )
                s = y
                while s != 1:
                    rec["seed_trace"].append(s)
                    s = step(s, a, d)
                rec["seed_trace"].append(1)
                require(max(rec["seed_trace"]) < M, "max(rec['seed_trace']) < M")
                new_power_fail.append(rec)
    summary = dict(
        a=a,
        d=d,
        source_min=min(src),
        source_max=M,
        source_D=Ds,
        source_conductor=abs(Ds) // gcd(Ds, Ss),
        basin_size=len(depth),
        words=len(library),
        arcs=len(arcs),
        pairs=pairs,
        full_modulus_hits=integral,
        accepted_cycles=sorted(((k, v["target_max"]) for k, v in certificates.items())),
        with_power_endpoint_seed=sorted(old_power_cycles),
        only_arbitrary_endpoint_here=sorted(set(certificates) - old_power_cycles),
    )
    print("source-only-summary", summary, flush=True)
    for rec in new_power_fail:
        print("new-affordable-prefix", rec, flush=True)
    for rec in certificates.values():
        print("one-certificate-per-target", rec, flush=True)
    return (summary, certificates, new_power_fail)


def main():
    for a, d, x in (
        (3, 1, 1),
        (3, 71, 31),
        (3, 233, 647),
        (3, 13, 283),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
    ):
        summary, certs, new = join(a, d, x)
        if (a, d, x) == (3, 233, 647):
            require(1907 in certs and new, "1907 in certs and new")
        if (a, d, x) in ((3, -1, 5), (5, 1, 17)):
            require(not certs, "not certs")
    print("All source-only construction checks passed.")
