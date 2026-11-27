"""Exact replay of retained witnesses and the all-threshold hinge theorem.

Rational arithmetic checks every threshold of the separable hinge family by
its exact breakpoint reduction. New witness data are recomputed from positive
integers. No floating optimizer verdict or stored matrix is trusted.
"""

from __future__ import annotations

import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from util import dominance as cd
from util.boundary import bottom_energy, data, macro
from util.energies import exit_odd, qenergy
from util.nested import bands, endpoints

HERE = Path(__file__).resolve().parents[1] / "assets"
require = cd.require


def native(n: int, m: int, steps: int) -> None:
    x = n
    for _ in range(steps):
        require(x > 1 and x % 3, "positive native unit and halt guard")
        x = cd.model.step(x)
    require(x == m, "literal native target")


def even_piece_identity(n: int) -> None:
    require(n > 1 and n % 2 == 0, "even identity source")
    H = n.bit_length()
    tab = cd.table(n, 1)
    P = [row[0] - row[1] for row in tab]
    eps = {}
    t = n
    while t:
        h = t.bit_length()
        require(h not in eps, "one ternary row per binary length")
        eps[h] = 1 - 2 * (t % 2)
        t //= 3
    A = [
        sum(h**p * (2 * P[h] * e - e * e) for h, e in eps.items() if h >= 2)
        for p in (0, 1)
    ]
    Q = qenergy(n)
    Qp = qenergy(n // 2)
    require(tuple(Q[j] - A[j] for j in (0, 1)) == Qp, "exact deletion moments")
    for v in ((4, -3, -1), (-5, 6, 1), (-1, 2, 0)):
        src = v[0] * H * Q[0] + v[1] * Q[1] + v[2] * H**3
        dst = v[0] * (H - 1) * Qp[0] + v[1] * Qp[1] + v[2] * (H - 1) ** 3
        drop = (
            v[0] * (Q[0] + (H - 1) * A[0])
            + v[1] * A[1]
            + v[2] * (3 * H * H - 3 * H + 1)
        )
        require(src - dst == drop, "joint-piece exact even difference")


def hinge_certificate(prefix: str = "hinge", include_centroid: bool = False) -> dict:
    record = json.loads((HERE / f"{prefix}_dual_exact.json").read_text())
    cert = record["certificate"]
    local = defaultdict(Fraction)
    measures = defaultdict(list)
    height = Fraction()
    clock = Fraction()
    mass = Fraction()
    for row in cert:
        n = row["source"]
        m, k = exit_odd(n // 2)
        w = Fraction(row["weight"])
        require(
            w > 0 and n > 1 and n % 2 == 0 and n % 3,
            "positive certificate weight and source",
        )
        native(n, m, k + 1)
        mass += w
        clock += w * k
        for x, sign in ((n, 1), (m, -1)):
            if x == 1:
                continue
            f = cd.model.observations(x)[0]
            q, H = f[:2]
            height += sign * w * H
            if H <= 64:
                local[f] += sign * w
            for p, Q in enumerate(qenergy(x)):
                measures[q, p].append(
                    (Fraction(Q, H ** (p + 2)), sign * w * H ** (p + 2))
                )
    require(mass == 1 and clock > 0, "positive native clock demand")
    require(
        height <= 0 and all(v == 0 for v in local.values()),
        "base sign and exact cancellation of arbitrary signed local corrections",
    )
    checks = 0
    for (q, p), pts in measures.items():
        knots = sorted({Fraction(0)} | {t for t, _ in pts})
        total = sum((w for _, w in pts), Fraction())
        require(total <= 0, "right tail for every negative hinge")
        for t in knots:
            for sign in (-1, 1):
                gain = sum((w * max(0, sign * (s - t)) for s, w in pts), Fraction())
                require(gain <= 0, "every hinge breakpoint and orientation")
                checks += 1
    # This escapes the same exact certificate, without changing any source.
    gains_by_q = defaultdict(Fraction)
    for row in cert:
        n = row["source"]
        m, k = exit_odd(n // 2)
        w = Fraction(row["weight"])
        for x, sign in ((n, 1), (m, -1)):
            if x == 1:
                continue
            q = cd.model.observations(x)[0][0]
            Q0, Q1 = qenergy(x)
            gains_by_q[q] += sign * w * max(0, 2 * Q1 - x.bit_length() * Q0)
    if include_centroid:
        require(
            all(v <= 0 for v in gains_by_q.values()), "all added fixed-centroid columns"
        )
    else:
        expected = json.loads((HERE / "joint_hinge_small.json").read_text())
        require(
            gains_by_q[17] == Fraction(expected["gain"]) > 0,
            "exact centered-height escape",
        )
    common = json.loads((HERE / "joint_hinge_common.json").read_text())
    escaped = []
    for item in common:
        gain = Fraction()
        v = item["filter"]
        guard = item["q"]
        for row in cert:
            n = row["source"]
            m, k = exit_odd(n // 2)
            w = Fraction(row["weight"])
            for x, sign in ((n, 1), (m, -1)):
                if x == 1 or cd.model.observations(x)[0][0] != guard:
                    continue
                H = x.bit_length()
                Q0, Q1 = qenergy(x)
                gain += sign * w * max(0, v[0] * H * Q0 + v[1] * Q1 + v[2] * H**3)
        require(
            gain == Fraction(item["gains"][int(include_centroid)]) > 0,
            "exact common mixed escape",
        )
        escaped.append({"q": guard, "filter": v, "gain": str(gain)})
    return {
        "support": len(cert),
        "breakpoint_checks": checks,
        "weighted_clock": str(clock),
        "local_columns_all_zero": all(v == 0 for v in local.values()),
        "common_escapes": escaped,
    }


def check() -> dict:
    result = {}
    for n in range(2, 1002, 2):
        if n % 3:
            even_piece_identity(n)
    for name in ("shadow", "shadow_s5"):
        r = json.loads((HERE / f"w_{name}.json").read_text())
        x, y = endpoints(r["u"], r["k"], r["depth"], r.get("s", 2))
        native(x, y, r["steps"])
        even_piece_identity(x)
        even_piece_identity(y)
        require(cd.local(x) == cd.local(y), "all declared local data match")
        require(x.bit_length() < y.bit_length(), "shadow length growth")
        require(
            data(x)["d"] == data(y)["d"] == 2, "full run-dependent valuation matches"
        )
        for w in r["widths"]:
            a, b = cd.table(x, w), cd.table(y, w)
            require(
                all(v <= vv for ar, br in zip(a, b) for v, vv in zip(ar, br)),
                "all count coordinates",
            )
        for key, expected in r["bands"].items():
            w, B, p = map(int, key.split(","))
            a, b = cd.table(x, w), cd.table(y, w)
            ga, gb = bands(a, w, B, p), bands(b, w, B, p)
            D = [[vb - va for va, vb in zip(ra, rb)] for ra, rb in zip(ga, gb)]
            require(cd.psd(D) == expected, "scoped exact Gram verdict")
        result[name] = {"H": [x.bit_length(), y.bit_length()], "steps": r["steps"]}
    sh = json.loads((HERE / "shadow_return.json").read_text())["2"]
    for n, m in zip(sh["path"], sh["path"][1:]):
        t, k, s, u = macro(n)
        require(t == m, "shadow return macro")
        native(n, m, k + s)
    a, b = sh["path"][0], sh["path"][-1]

    def shfeat(n):
        f = cd.model.observations(n)[0]
        d = data(n)
        return (
            *f,
            d["k"],
            d["s"],
            d["d"] if d["expand"] else 0,
            bottom_energy(n),
            bottom_energy(n, 1),
        )

    require(shfeat(a) == shfeat(b), "full shadow/bottom tuple returns")
    ret = json.loads((HERE / "hinge_return.json").read_text())["1"]
    steps = 0
    for n, m in zip(ret["path"], ret["path"][1:]):
        t, k = exit_odd(n // 2)
        require(t == m, "Q0 return even exit")
        native(n, m, k + 1)
        steps += k + 1
    a, b = ret["path"][0], ret["path"][-1]
    require(
        cd.model.observations(a)[0] == cd.model.observations(b)[0],
        "Q0 local tuple returns",
    )
    require(
        qenergy(a)[0] == qenergy(b)[0] == 31 and steps == 25, "single energy returns"
    )
    result["single_energy_return"] = {
        "source": a,
        "target": b,
        "steps": steps,
        "energies": [qenergy(a), qenergy(b)],
    }
    chain = json.loads((HERE / "height_chain.json").read_text())
    for i, r in enumerate(chain):
        x, y = cd.literal_path(r["u"], r["k"], 0)
        require(
            x.bit_length() == r["Hx"] and y.bit_length() == r["Hy"], "chain heights"
        )
        if i:
            require(chain[i - 1]["Hy"] == r["Hx"], "height link")
        require(cd.local(x)[:4] == cd.local(y)[:4], "chain local match")
        for w in (1, 2):
            a, b = cd.table(x, w), cd.table(y, w)
            require(
                all(v <= vv for ar, br in zip(a, b) for v, vv in zip(ar, br)),
                "chain count dominance",
            )
    result["height_chain"] = {
        "heights": [chain[0]["Hx"]] + [r["Hy"] for r in chain],
        "steps": sum(r["steps"] for r in chain),
    }
    result["hinge_certificate"] = hinge_certificate()
    result["fixed_centroid_certificate"] = hinge_certificate("joint_fit", True)

    def rank(n):
        e, k = exit_odd(n)
        if e == 1:
            return k
        Q0, Q1 = qenergy(e)
        return e.bit_length() + max(0, 2 * Q1 - e.bit_length() * Q0) + k

    for multiplier, offset, cycle in cd.model.CONTROL_CYCLES:
        values = []
        for a, b in zip(cycle, cycle[1:] + cycle[:1]):
            require(cd.model.step(a, multiplier, offset) == b, "actual control cycle")
            values.append(rank(a) - rank(b))
        require(
            sum(values) == 0 and min(values) <= 0, "control excludes strict descent"
        )
    result["control_cycles"] = 4
    result["even_piece_identity"] = (
        "all even units below 1002, and four nested-witness endpoints"
    )
    return result
