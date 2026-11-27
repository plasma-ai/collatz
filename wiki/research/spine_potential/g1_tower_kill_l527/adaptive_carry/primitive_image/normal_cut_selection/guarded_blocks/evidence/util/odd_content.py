"""Odd content: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from fractions import Fraction as F
from math import gcd
import json

HERE = OUT
from functools import reduce
import guarded_transport as G

J, ex, cs = G.J, G.ex, G.cs


def odd(x):
    x = abs(int(x))
    return x >> G.v2(x)


def invariants(images):
    content = reduce(gcd, (abs(x) for v in images for x in v))
    JJ = [tuple((x // content for x in v)) for v in images]
    k = abs(cs.combine.det(*JJ))
    d2 = content * k
    loss = 3 if all((v[0] % 3 == 0 for v in JJ)) else 1
    _require(odd(d2) % loss == 0, "odd(d2) % loss == 0")
    return (content, JJ, k, d2, loss)


def denominator(images, z):
    det = abs(cs.combine.det(*images))
    c, JJ, k, d2, _ = invariants(images)
    raw = det // gcd(det, cs.combine.det(z, images[1]), cs.combine.det(images[0], z))
    reduced = d2 // gcd(k, cs.combine.det(z, JJ[1]), cs.combine.det(JJ[0], z))
    _require(raw == reduced, "raw == reduced")
    return raw


def actual(kind, S):
    P, _ = G.guarded_chart(S)
    data = G.image_data(P)
    basis, images, weights = data
    c, JJ, k, d2, loss = invariants(images)
    target = odd(d2) // loss
    Q = 1 << P["H"]
    phys = [(u[0], Q * u[1] - P["rho"] * u[0]) for u in P["U"]]
    _require(abs(cs.combine.det(*phys)) == Q, "abs(cs.combine.det(*phys)) == Q")
    B = (cs.combine.det(phys[1], JJ[1]), cs.combine.det(JJ[0], phys[1]))
    _require(
        all((x % 3 == 0 for x in B)) == (loss == 3),
        "all((x % 3 == 0 for x in B)) == (loss == 3)",
    )
    records = []
    for t in range(1, 501):
        if t % 3 == 0:
            continue
        z = cs.add(cs.scale(phys[0], 3), phys[1], t)
        _require(
            gcd(*z) == 1 and z[0] & 1 and (z[0] % 3 == 0) and z[1] % 3,
            "gcd(*z) == 1 and z[0] & 1 and (z[0] % 3 == 0) and z[1] % 3",
        )
        L = denominator(images, z)
        _require(target % odd(L) == 0, "target % odd(L) == 0")
        if odd(L) != target:
            continue
        rec = G.lift_record(P, z, data)
        _require(int(rec["content_hex"], 16) == L, "int(rec['content_hex'], 16) == L")
        h = F(*[int(x, 16) for x in rec["h1_hex"]])
        over = h * P["pair_gain"] / Q
        _require(over <= 15 + 8 * t, "over <= 15 + 8 * t")
        rec.update(
            t=t,
            cost_over_sigma=float(over),
            cost_over_sigma_exact=str(over),
            max_odd_content_hex=hex(target),
        )
        records.append(rec)
        if len(records) == 2:
            break
    _require(len(records) == 2, "len(records) == 2")
    zs = [tuple((int(x, 16) for x in r["pair_hex"])) for r in records]
    _require(cs.combine.det(*zs), "cs.combine.det(*zs)")
    previous = []
    for a, b in P["coeffs"]:
        z = (a, Q * b - P["rho"] * a)
        L = denominator(images, z)
        rec = G.lift_record(P, z, data)
        _require(int(rec["content_hex"], 16) == L, "int(rec['content_hex'], 16) == L")
        previous.append(
            dict(
                odd_content_deficit_hex=hex(target // odd(L)),
                delta=rec["delta"],
                nu=rec["nu"],
            )
        )
    out = dict(
        kind=kind,
        N=S["N"],
        H=S["H"],
        g_hex=hex(c),
        k_hex=hex(k),
        d2_hex=hex(d2),
        three_loss=loss,
        old_guarded_pair=previous,
        selected=records,
    )
    print(
        kind,
        S["N"],
        "loss3",
        loss,
        "kbits",
        k.bit_length(),
        "t",
        [r["t"] for r in records],
        "cost/sigma",
        [round(r["cost_over_sigma"], 6) for r in records],
        flush=True,
    )
    return out


def prime_after(n):
    t = max(5, n + 1)
    while True:
        if all((t % d for d in range(2, int(t**0.5) + 1))):
            return t
        t += 1


def abstract_obstruction(bound):
    vectors = [
        (a, b)
        for a in range(3, bound + 1, 6)
        for b in range(-bound, bound + 1)
        if a + abs(b) <= bound and b % 3 and (gcd(a, b) == 1)
    ]
    A, K, p = (0, 1, 3)
    assigned = []
    for a, b in vectors:
        z = (a, 2 * b - a)
        p = prime_after(p)
        while a % p == 0:
            p = prime_after(p)
        r = -z[1] * pow(z[0], -1, p) % p
        A += K * ((r - A) * pow(K, -1, p) % p)
        K *= p
        assigned.append((a, b, p))
    images = [(1, -A), (0, K)]
    _require(K & 1 and K % 3, "K & 1 and K % 3")
    for a, b in vectors:
        z = (a, 2 * b - a)
        _require(odd(denominator(images, z)) < K, "odd(denominator(images, z)) < K")
    t = 1
    while t % 3 == 0 or gcd(K, 3 * A + 2 * t - 3) > 1:
        t += 1
    _require(
        denominator(images, (3, 2 * t - 3)) == K,
        "denominator(images, (3, 2 * t - 3)) == K",
    )
    _require(3 + t > bound, "3 + t > bound")
    print(
        "abstract",
        bound,
        "directions",
        len(vectors),
        "kbits",
        K.bit_length(),
        "first t",
        t,
        flush=True,
    )
    return dict(
        bound=bound,
        sigma2=2,
        number_of_directions=len(vectors),
        image_columns_hex=[[hex(x) for x in v] for v in images],
        exclusions=assigned,
        first_family_witness_t=t,
        scope="arbitrary source norm and image matrix; not a carry-kernel counterexample",
    )


def small_matrix_check():
    count = 0
    for g in (1, 2, 9):
        for q in (1, 3, 9, 45, 105):
            for mode in (0, 1):
                base = [(1, 0), (0, q)] if mode == 0 else [(q, 0), (0, 1)]
                images = [cs.scale(v, g) for v in base]
                _, JJ, k, d2, loss = invariants(images)
                expected = odd(d2) // loss
                found = []
                for a in (3, 9, 15):
                    for b in range(-50, 51):
                        if gcd(a, b) != 1 or b % 3 == 0:
                            continue
                        L = denominator(images, (a, b))
                        _require(expected % odd(L) == 0, "expected % odd(L) == 0")
                        if odd(L) == expected:
                            found.append((a, b))
                        count += 1
                _require(found, "found")
    return count


def run():
    rows = []
    for kind, Ns in [
        ("tm", [100, 200, 400]),
        ("burst", [88, 120, 200]),
        ("seed63728127", [80, 160, 320]),
    ]:
        for S in J.cuts_for(kind, Ns):
            rows.append(actual(kind, S))
    rows.append(actual("seed27", G.seed27_cut()))
    out = dict(
        carry_cuts=rows,
        small_matrix_samples=small_matrix_check(),
        no_uniform_constant=[abstract_obstruction(b) for b in (6, 12, 24, 48)],
    )
    (HERE / "odd_content.json").write_text(json.dumps(out, indent=2) + "\n")
