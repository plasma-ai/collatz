"""Clearing scan: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from fractions import Fraction as F
from math import lcm
import json

HERE = OUT
import random
import guarded_transport as G

cs = G.cs


def even_slope_case():
    count = 0
    for s in range(4):
        for r in range(1, 7):
            images = ((1 << s + r, 1 << s), (0, 1 << s))
            determinant = cs.combine.det(*images)
            for a in range(-9, 10, 2):
                for b in range(-6, 7):
                    z = (a, b)
                    alpha = F(cs.combine.det(z, images[1]), determinant)
                    beta = F(cs.combine.det(images[0], z), determinant)
                    L = lcm(alpha.denominator, beta.denominator)
                    _require(G.v2(L) == s + r, "G.v2(L) == s + r")
                    count += 1
    _require(count == 3120, "count == 3120")
    return count


def guarded_counterexample():
    M = 1587
    n, N, H = (3, 6, 11)
    f = cs.orbit_coefficients(M, N + 1)
    _require(
        {j: c for j, c in f.items() if c} == {2: 3, 3: 12},
        "{j: c for j, c in f.items() if c} == {2: 3, 3: 12}",
    )
    S = dict(f=f, n=n, N=N, H=H)
    basis, images, weights = G.image_data(S)
    c = min((G.v2(x) for z in images for x in z if x))
    _require(
        c == 0 and G.v2(cs.combine.det(*images)) == 12,
        "c == 0 and G.v2(cs.combine.det(*images)) == 12",
    )
    rows = []
    for z, expectedL, expectedD in [((3, -2713), 3, 1749), ((3, -665), 6, 435)]:
        determinant = cs.combine.det(*images)
        alpha = F(cs.combine.det(z, images[1]), determinant)
        beta = F(cs.combine.det(images[0], z), determinant)
        P = [alpha * basis[0][i] + beta * basis[1][i] for i in range(n + 1)]
        L = lcm(*(p.denominator for p in P))
        pp = [int(L * p) for p in P]
        bb = [
            sum((pp[i] * f.get(j - i, 0) for i in range(j + 1))) for j in range(n + 1)
        ]
        _require(
            (cs.dot(pp, weights), cs.dot(pp, weights) + cs.dot(bb, weights))
            == cs.scale(z, L),
            "(cs.dot(pp, weights), cs.dot(pp, weights) + cs.dot(bb, weights)) == cs.scale(z, L)",
        )
        h1 = F(cs.dot([abs(p) for p in pp], weights), L)
        _require(
            L == expectedL and h1 == expectedD, "L == expectedL and h1 == expectedD"
        )
        _require(
            z[0] % 3 == 0 and z[1] % 3 and z[0] & 1,
            "z[0] % 3 == 0 and z[1] % 3 and z[0] & 1",
        )
        _require((z[0] * M + z[1]) % (1 << H) == 0, "(z[0] * M + z[1]) % (1 << H) == 0")
        rows.append(
            dict(
                pair=list(z),
                P=[str(p) for p in P],
                L=L,
                delta=G.v2(L),
                h1=str(h1),
                nu=G.v2(z[0] * M + z[1]),
                gain_ratio_exponent=H + G.v2(L) - N,
            )
        )
    return dict(
        M=M,
        n=n,
        N=N,
        H=H,
        source_residue=M,
        image_residue=3635,
        intrinsic_precision=12,
        common_two=0,
        f=f,
        rows=rows,
    )


def run():
    rng = random.Random(271032)
    total = normal = no_odd = variable = 0
    records = []
    hist = {}
    for trial in range(256):
        prob = (0.4, 0.6, 0.8)[trial % 3]
        letters = [1] + [int(rng.random() < prob) for _ in range(400)]
        for n in (3, 4, 6, 8, 12, 16):
            total += 1
            N = 2 * n
            f = cs.word_coefficients(letters, N + 1)
            rows = cs.module(f, N)
            if any((cs.degree(row) != n for row in rows)):
                continue
            normal += 1
            H = N + (1 + sum(f.values())).bit_length()
            rho = (
                -1 - sum((c * 2**j * pow(3**j, -1, 1 << H) for j, c in f.items()))
            ) % (1 << H)
            S = dict(f=f, n=n, N=N, H=H)
            basis, images, _ = G.image_data(S)
            c = min((G.v2(x) for z in images for x in z if x))
            images0 = [tuple((x >> c for x in z)) for z in images]
            odd = next((z for z in images0 if z[0] & 1), None)
            if odd is None:
                no_odd += 1
                continue
            det = cs.combine.det(*images)
            r = G.v2(cs.combine.det(*images0))
            rhoI = -odd[1] * pow(odd[0], -1, 1 << r) % (1 << r)
            difference = (rhoI - rho) % (1 << min(H, r))
            tau = G.v2(difference) if difference else None
            fixed = c + r - tau if tau is not None else c if H >= r else None
            key = "mismatch" if tau is not None else "covered" if H >= r else "variable"
            hist[key] = hist.get(key, 0) + 1
            if fixed is None:
                variable += 1
                _require(
                    H < r and (rhoI - rho) % (1 << H) == 0,
                    "H < r and (rhoI - rho) % (1 << H) == 0",
                )
                for j in range(r - H + 1):
                    z = (3, (1 << r - j) - 3 * rhoI)
                    _require(
                        z[1] % 3 and (z[0] * rho + z[1]) % (1 << H) == 0,
                        "z[1] % 3 and (z[0] * rho + z[1]) % (1 << H) == 0",
                    )
                    alpha = F(cs.combine.det(z, images[1]), det)
                    beta = F(cs.combine.det(images[0], z), det)
                    P = [alpha * basis[0][i] + beta * basis[1][i] for i in range(n + 1)]
                    L = lcm(*(p.denominator for p in P))
                    _require(G.v2(L) == c + j, "G.v2(L) == c + j")
            vals = []
            for b in range(-8, 9):
                z = (1, (1 << H) * b - rho)
                alpha = F(cs.combine.det(z, images[1]), det)
                beta = F(cs.combine.det(images[0], z), det)
                P = [alpha * basis[0][i] + beta * basis[1][i] for i in range(n + 1)]
                L = lcm(*(p.denominator for p in P))
                _require(
                    L == lcm(alpha.denominator, beta.denominator),
                    "L == lcm(alpha.denominator, beta.denominator)",
                )
                delta = G.v2(L)
                contact = (rhoI + z[1]) % (1 << r)
                _require(
                    delta == c + r - (G.v2(contact) if contact else r),
                    "delta == c + r - (G.v2(contact) if contact else r)",
                )
                if fixed is not None:
                    _require(delta == fixed, "delta == fixed")
                vals.append(delta)
            if fixed is None or r > H:
                records.append(
                    dict(
                        trial=trial,
                        n=n,
                        N=N,
                        H=H,
                        c=c,
                        r=r,
                        tau=tau,
                        rho=hex(rho),
                        image_rho=hex(rhoI),
                        deltas=vals,
                        letters="".join(map(str, letters)),
                        basis_hex=[[hex(x) for x in p] for p in basis],
                        image_hex=[[hex(x) for x in z] for z in images],
                    )
                )
                print(
                    "exception",
                    trial,
                    n,
                    "H,c,r,tau",
                    H,
                    c,
                    r,
                    tau,
                    "delta",
                    min(vals),
                    max(vals),
                    flush=True,
                )
    out = dict(
        total=total,
        normal=normal,
        no_odd=no_odd,
        variable=variable,
        histogram=hist,
        exceptions=records,
        guarded_counterexample=guarded_counterexample(),
        even_slope_matrix_checks=even_slope_case(),
    )
    (HERE / "clearing_scan.json").write_text(json.dumps(out, indent=2) + "\n")
    print(
        {
            k: v
            for k, v in out.items()
            if k not in ("exceptions", "guarded_counterexample")
        },
        flush=True,
    )
    print("counterexample", out["guarded_counterexample"], flush=True)
