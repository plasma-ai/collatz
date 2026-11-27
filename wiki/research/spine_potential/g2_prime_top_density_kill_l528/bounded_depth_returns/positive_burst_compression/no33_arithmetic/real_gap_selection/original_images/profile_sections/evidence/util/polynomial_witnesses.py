"""Exact profile-lattice construction and checks; reductions are upper bounds."""

from __future__ import annotations
import contextlib
import io
import json
import math
import sys
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mat, nmod_mat
from common import (
    ASSETS,
    OUTPUT,
    P,
    Pricer,
    fmpz_mat,
    l1,
    phi_bits,
    poly_kernel_ok,
    window_ok,
    system,
    require,
    credit,
    tail_cert,
    bits_for,
    from_vector,
    reduce_affine,
    encode,
    prefix_data,
    el,
)

HERE = ASSETS


def decode(row):
    out = []
    for pp in row:
        a = [0] * (max((e for e, c in pp), default=-1) + 1)
        for e, c in pp:
            a[e] = c
        out.append(P(a))
    return out


def check_row(n, t, bits, rec):
    R = decode(rec["row"])
    require(
        window_ok(n, t, R) and poly_kernel_ok(n, phi_bits(n, bits), R),
        "Both boundaries and every equation",
    )
    pr = Pricer(n, t, bits)
    pair = pr.profile_pair(R)
    require(list(pair) == rec["originals"], "Complete original pair")
    hh = l1(R)
    require(hh == rec["H"], "Complete lift height")
    E = 68 * n * n + 46 * n
    require(
        max(abs(x) for x in pair) * 9 ** (n * n)
        <= 5 * hh * 3 ** (E + 2 * t) * 8 ** (n * n),
        "Uniform profile price, with all odd factors",
    )
    D = max(p.degree() for p in R)
    cert = tail_cert(n, bits, R, pr.rv(R, 3, D))
    require(
        (cert[0] < cert[1]) == rec["certified"]
        and cert[0] - cert[2] == rec["tail_excess"],
        "Exact first-tail certificate",
    )
    require(
        pr.native(R, 3)[2] == rec["native3"] and pr.native(R, 5)[2] == rec["native5"],
        "Full native three/five price",
    )
    require(rec["native5"] < 0, "Five price remains negative")
    return R


def main():
    counts = dict(weighted=0, adic=0, jet_classes=0, shift_rows=0)
    for path in HERE.glob("weighted_*.json"):
        data = json.loads(path.read_text())
        n, t, bits = data["n"], data["t"], data["prefix"]
        ph = phi_bits(n, bits)
        for rec in data.get("sections", []):
            R = check_row(n, t, bits, rec)
            level = data["level"]
            require(
                all(
                    e + ph[n + 1 - k] >= level
                    for k, p in enumerate(R)
                    for e in range(p.degree() + 1)
                    if p[e]
                ),
                "Weighted order restriction",
            )
            c = sum(
                int(R[k][level - ph[n + 1 - k]])
                for k in range(2 * n + 1)
                if level >= ph[n + 1 - k]
            )
            require(c == rec["chi"], "Full scalar character")
            counts["weighted"] += 1
    for path in HERE.glob("adic_*.json"):
        data = json.loads(path.read_text())
        bits = data["prefix"]
        for rec in data["rows"]:
            if not rec["odd_count"]:
                continue
            n, t, B = rec["n"], rec["t"], rec["B"]
            R = check_row(n, t, bits, rec)
            ph = phi_bits(n, bits)
            chi = 0
            for k, p in enumerate(R):
                for e in range(p.degree() + 1):
                    m = 3 * (e + ph[n + 1 - k])
                    div = 2 ** max(0, B - m)
                    require(int(p[e]) % div == 0, "All coefficient congruences")
                    if m <= B:
                        chi += int(p[e]) // div
            require(chi % 2 == 1 and chi == rec["chi"], "Odd exact weighted character")
            counts["adic"] += 1
    data = json.loads((HERE / "jet_expensive_10_2.json").read_text())
    n, t, bits = data["n"], data["t"], data["prefix"]
    coords, _ = system(n, phi_bits(n, bits), t)
    K = decode(data["kernel_rows"][0])
    kv = [int(K[k][e]) for k, e in coords]
    kn = sum(x * x for x in kv)
    require(len(data["kernel_rows"]) == 1, "Rank-one fibre")
    require(
        window_ok(n, t, K) and poly_kernel_ok(n, phi_bits(n, bits), K),
        "Kernel row equations",
    )
    with contextlib.redirect_stdout(io.StringIO()):
        _, previous = el.eliminate(n, bits, t - 1)
    previous_shift = [[p * P([0, 1]) for p in R] for R in previous]
    full_kernel = fmpz_mat([[int(R[k][e]) for k, e in coords] for R in previous_shift])
    require(
        full_kernel.hnf() == fmpz_mat([kv]).hnf(),
        "The entire primitive jet fibre is retained",
    )
    largest_lower = 0
    for rec in data["jets"]:
        R = decode(rec["row"])
        require(
            window_ok(n, t, R) and poly_kernel_ok(n, phi_bits(n, bits), R),
            "Jet representative satisfies every equation and boundary",
        )
        rv = [int(R[k][e]) for k, e in coords]
        dot = sum(a * b for a, b in zip(rv, kv))
        q = dot // kn
        sq = min(sum((a - z * b) ** 2 for a, b in zip(rv, kv)) for z in (q, q + 1))
        require(sq == rec["euclidean_min_sq"], "Exact closest integer multiple")
        require(
            [int(R[k][n * n - k * k // 4]) for k in range(2 * n + 1)] == rec["jet"],
            "Prescribed jet",
        )
        largest_lower = max(largest_lower, sq)
        counts["jet_classes"] += 1
    require(largest_lower > (2 * n + 1) * 2**848, "One full jet needs H > 2^424")
    require(
        data["det_gram"] < data["previous_det_gram"] * 2**136,
        "Projected determinant is below 2^68",
    )
    data = json.loads((HERE / "shift_drop_tm_8_2.json").read_text())
    n, t, bits = data["n"], data["t"], data["prefix"]
    coords, _ = system(n, phi_bits(n, bits), t)
    old = [decode(R) for R in data["old_rows"]]
    new = [decode(R) for R in data["new_rows"]]
    O = fmpz_mat([[int(R[k][e]) for k, e in coords] for R in old])
    G = fmpz_mat(
        [
            [int(R[k][e]) for k, e in coords]
            for R in old + [[p * P([0, 1]) for p in R] for R in old]
        ]
    )
    N = fmpz_mat([[int(R[k][e]) for k, e in coords] for R in new])
    with contextlib.redirect_stdout(io.StringIO()):
        _, full_old = el.eliminate(n, bits, t - 1)
        _, full_new = el.eliminate(n, bits, t)
    for held, fresh in ((O, full_old), (N, full_new)):
        complete = fmpz_mat([[int(R[k][e]) for k, e in coords] for R in fresh])
        require(
            held.hnf() == complete.hnf(),
            "Retained rows span the whole polynomial profile lattice",
        )
    C = fmpz_mat(data["combinations"])
    require(C * G == N, "Explicit integer shift combinations")
    dg = int((O * O.transpose()).det())
    h = max(l1(R) for R in new)
    require(dg == data["old_det_gram"] and h == 8257, "Exact determinant/height")
    require(
        dg > ((2 * n + 1) * h * h) ** len(old), "Strict drop of the actual last minimum"
    )
    require(
        dg > ((2 * n + 1) * 2**28) ** len(old) and h < 2**14,
        "Old last minimum exceeds 2^14; new is below 2^14",
    )
    require(N.rank() == len(new) == 25, "New rows span")
    for R in old:
        require(
            window_ok(n, t - 1, R) and poly_kernel_ok(n, phi_bits(n, bits), R),
            "Old full row",
        )
    for R in new:
        require(
            window_ok(n, t, R) and poly_kernel_ok(n, phi_bits(n, bits), R),
            "New full row",
        )
    counts["shift_rows"] = len(old) + len(new)
    blocks = {}
    for w in ("110", "101", "11110111000", "11110110100", "1101110", "1110110"):
        a, b, d = 1, 0, 1
        for c in w:
            if c == "1":
                a, b = 3 * a, 3 * b + d
            d *= 2
        blocks[w] = [a, b, d]
    print(json.dumps(dict(verified=counts, block_maps=blocks)), flush=True)


if __name__ == "__main__":
    main()
