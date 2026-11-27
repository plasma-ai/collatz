"""Exact finite floors and a full-digit scalar-firing witness."""

import json
import math
from pathlib import Path
from .common import need, seed_mod, divide_source, P, Q, R


def census(kmax=20):
    residues = [(0, 0)]
    mod = 1
    records = []
    for k in range(1, kmax + 1):
        mod = mod * Q
        invP = pow(P, -1, mod)
        residues = [
            ((Q * y - R * b) * invP % mod, bits << 1 | b)
            for y, bits in residues
            for b in (0, 1)
        ]
        y, bits = min(((y if y else mod, bits) for y, bits in residues))
        eps = [bits >> j & 1 for j in range(k)]
        z = y
        for b in eps:
            need((P * z + R * b) % Q == 0, "census realization")
            z = (P * z + R * b) // Q
        row = dict(
            k=k,
            minimum=y,
            bits=eps,
            log2_min=math.log2(y),
            gap_from_6k=math.log2(y) - 6 * k,
            terminal=z,
        )
        records.append(row)
    return records


def mitm(k):
    """Exact least positive binary seed using two cyclic subset-sum lists."""
    mod = Q**k
    inv = pow(P, -1, mod)
    weights = [-R * Q**j * pow(inv, j + 1, mod) % mod for j in range(k)]
    h = k // 2
    banks = []
    for start, end in ((0, h), (h, k)):
        bank = [(0, 0)]
        for j in range(start, end):
            bank += [((v + weights[j]) % mod, b | 1 << j) for v, b in bank]
        banks.append(sorted(bank))
    a, b = banks
    best = (mod, 0)
    for aa in a[:2]:
        for bb in b[:2]:
            value = (aa[0] + bb[0]) % mod
            if value and value < best[0]:
                best = (value, aa[1] | bb[1])
    j = len(b) - 1
    for av, ab in a:
        while j >= 0 and av + b[j][0] >= mod:
            value = av + b[j][0] - mod
            if value and value < best[0]:
                best = (value, ab | b[j][1])
            j -= 1
    y, bits = best
    eps = [bits >> j & 1 for j in range(k)]
    need(seed_mod([R * x for x in eps], P, Q, k) == y % mod, "MITM witness")
    row = dict(
        k=k,
        minimum=y,
        bits=eps,
        log2_min=math.log2(y),
        gap_from_6k=math.log2(y) - 6 * k,
        bank_sizes=[len(a), len(b)],
    )
    return row


def run():
    assets = Path(__file__).resolve().parents[1] / "assets"
    retained = json.loads((assets / "finite_floors.json").read_text())
    baseline = census(20)
    for record in retained:
        computed = mitm(record["k"])
        need(computed["minimum"] == record["minimum"], "retained exact seed floor")
        if record["k"] <= 20:
            need(
                computed["minimum"] == baseline[record["k"] - 1]["minimum"],
                "MITM versus exhaustive residues",
            )
        need(
            seed_mod([R * b for b in record["bits"]], P, Q, record["k"])
            == record["minimum"],
            "retained minimizing word",
        )
    witness = json.loads((assets / "scalar_firing.json").read_text())
    ys = [4]
    for _ in range(60):
        ys.append((P * ys[-1] + Q - 1) // Q)
    digits = [Q * b - P * a for a, b in zip(ys, ys[1:])]
    gam, t = witness["gam"], witness["t"]
    need(
        len(gam) == 37 and sum(map(abs, gam)) == 476 and t == 7015,
        "scalar witness domain",
    )
    need(divide_source(gam) is None, "scalar witness has no source factor")
    need(
        R * sum(c * ys[i] for i, c in enumerate(gam)) + t == 0,
        "scalar witness is on the seed-four zero line",
    )
    residual = [
        sum(c * digits[i + s] for i, c in enumerate(gam)) - t for s in range(17)
    ]
    need(
        residual[:16] == [0] * 16 and residual[16] == -256,
        "scalar witness first firing",
    )
    need(
        abs(residual[16]) <= sum(map(abs, gam)),
        "binary scalar bound alone does not reject the full-digit witness",
    )
    return len(retained)
