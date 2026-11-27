"""Exact replay of finite mixed-piece fits and native counterexamples.

Profile energies are rebuilt with the retained complete-window histogram
code, separately from the discovery program's fast energy accumulator.
All finite passing statements remain finite; global candidates are refuted.
"""

from __future__ import annotations

import json
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

from util.energies import cd, exit_odd, sample
from util.transport import run_data

HERE = Path(__file__).resolve().parents[1] / "assets"
EXTRA = {514, 560, 517, 523, 578, 580, 584, 586, 590, 596, 602, 608, 610, 632, 634}
require = cd.require


@lru_cache(maxsize=5000)
def obs(n):
    f = cd.model.observations(n)[0]
    rows = cd.table(n, 1)
    Q = tuple(
        sum(h**p * (r[0] - r[1]) ** 2 for h, r in enumerate(rows) if h >= 2)
        for p in (0, 1)
    )
    return f, Q


def make_raw(coefficients, extra_H=Fraction()):
    co = {tuple(key): Fraction(v) for key, v in coefficients}
    require(
        all(v >= 0 for v in co.values()),
        "nonnegative rational coefficients on natural features",
    )
    grouped = defaultdict(list)
    for key, c in co.items():
        grouped[None if key[0] == "H" else key[1]].append((key, c))

    @lru_cache(maxsize=5000)
    def raw(n):
        if n == 1:
            return Fraction()
        f, Q = obs(n)
        q, H = f[:2]
        V = (H * Q[0], Q[1], H**3)
        total = extra_H * H
        for key, c in grouped[None] + grouped[q]:
            if key[0] == "H":
                v = H
            elif key[0] == "f":
                v = int(H <= 64 and key[1:] == tuple(f))
            elif key[0] == "power":
                v = H ** (key[2] + 2)
            elif key[0] == "joint":
                v = max(0, sum(a * b for a, b in zip(key[2:], V)))
            elif key[0] == "hinge":
                p = key[2]
                t = Fraction(key[3])
                sign = key[4]
                v = max(0, sign * (t.denominator * Q[p] - t.numerator * H ** (p + 2)))
            else:
                raise ArithmeticError("unexpected feature family")
            require(v >= 0, "every raw feature is a total natural quantity")
            total += c * v
        return total

    return raw


def rank(raw, n):
    e, k = exit_odd(n)
    return raw(e) + k


def check():
    base, packet = sample()
    out = {}
    for prefix, extra in (("joint_full", set()), ("joint_full_regression", EXTRA)):
        stored = json.loads((HERE / f"{prefix}.json").read_text())
        raw = make_raw(stored["coefficients"])
        sources = sorted(set(base) | extra)
        drops = []
        for n in sources:
            if n % 2:
                e, k = exit_odd(n)
                m = cd.model.step(n)
                em, km = exit_odd(m)
                require(
                    e == em and k == km + 1,
                    "literal odd-run lift gives one unit payment",
                )
            else:
                e, k = exit_odd(n // 2)
                require(n > 1 and n % 3 and e % 3, "literal even unit guard")
                x = cd.model.step(n)
                for _ in range(k):
                    require(
                        x > 1 and x % 2 and x % 3,
                        "composed odd interior and halt guards",
                    )
                    x = cd.model.step(x)
                require(x == e, "actual complete even exit")
                drops.append(raw(n) - raw(e) - k)
        require(min(drops) > 0, "all finite even constraints")
        require(
            all(rank(raw, n) > rank(raw, cd.model.step(n)) for n in packet),
            "191 packet edges",
        )
        failures = []
        for row in stored["native_failures"]:
            n, m, rs, rt = row
            require(m == cd.model.step(n) and n > 1 and n % 3, "literal native failure")
            a, b = rank(raw, n), rank(raw, m)
            require(
                a == Fraction(rs) and b == Fraction(rt) and a <= b,
                "exact stored failure",
            )
            failures.append(n)
        if extra:
            require(
                all(
                    rank(raw, n) > rank(raw, cd.model.step(n))
                    for n in (514, 560, 517, 523)
                ),
                "four initial failures included and paid",
            )
        out[prefix] = {
            "sources": len(sources),
            "even_constraints": len(drops),
            "support": len(stored["coefficients"]),
            "min_even_drop": str(min(drops)),
            "first_native_failure": failures[0],
        }
    # Repair the absent-height backbone while retaining every finite payment.
    eps = Fraction(1, 2**20)
    raw = make_raw(stored["coefficients"], eps)
    sources = sorted(set(base) | EXTRA)
    require(
        all(rank(raw, n) > rank(raw, cd.model.step(n)) for n in sources),
        "positive universal height backbone retains all finite constraints",
    )
    first = None
    for k in range(63, 160):
        for u in range(1, 66, 2):
            n = (1 << (k + 1)) * u - 2
            if n % 3 == 0 or n.bit_length() <= 64:
                continue
            e, clock = exit_odd(n // 2)
            require(clock == k, "native long-run clock")
            if raw(n) - raw(e) <= k:
                first = run_data(n)
                first.update(
                    {
                        "source_raw": str(raw(n)),
                        "target_raw": str(raw(e)),
                        "native_drop": str(raw(n) - raw(e) - k),
                    }
                )
                break
        if first:
            break
    require(first is not None, "explicit large-input failure of height-backbone repair")
    out["positive_height_backbone"] = {"epsilon": str(eps), "failure": first}
    n, m = 5684, 6452
    fn, qn = obs(n)
    fm, qm = obs(m)
    require((fn, qn) == (fm, qm), "full source observation returns")
    flux = [tuple(a - b for a, b in zip(obs(x)[1], obs(x // 2)[1])) for x in (n, m)]
    require(
        flux == [(12, 63), (12, 91)],
        "exact energy flux is not a function of the retained state",
    )
    out["flux_nonclosure"] = {
        "sources": [n, m],
        "source_state": [*fn, *qn],
        "flux": flux,
    }
    controls = []
    for a, b, cycle in cd.model.CONTROL_CYCLES:
        ds = []
        for n, m in zip(cycle, cycle[1:] + cycle[:1]):
            require(
                n > 1 and cd.model.step(n, a, b) == m, "literal signed control cycle"
            )
            ds.append(rank(raw, n) - rank(raw, m))
        require(sum(ds) == 0 and min(ds) <= 0, "no strict descent on a control cycle")
        controls.append(
            {
                "multiplier": a,
                "offset": b,
                "start": cycle[0],
                "length": len(cycle),
                "nonpositive_edges": sum(d <= 0 for d in ds),
            }
        )
    out["controls"] = controls
    repair = json.loads((HERE / "global_piece_repair.json").read_text())
    require(repair["verdict"] == "unsat", "the retained repair is the refuted one")
    raw_fit = make_raw(stored["coefficients"])

    def basis(n):
        if n == 1:
            return (Fraction(), 0, 0)
        f, Q = obs(n)
        H = f[1]
        return (raw_fit(n), H, max(0, 3 * H * Q[0] - H**3))

    gains = [Fraction() for _ in range(3)]
    mass = Fraction()
    clock = Fraction()
    rows = []
    for row in repair["certificate"]:
        n = row["source"]
        w = Fraction(row["weight"])
        e, k = exit_odd(n // 2)
        require(
            n > 1 and n % 2 == 0 and n % 3 and w > 0, "native repair certificate source"
        )
        ds = [a - b for a, b in zip(basis(n), basis(e))]
        for j, d in enumerate(ds):
            gains[j] += w * d
        mass += w
        clock += w * (k + 1)
        rows.append(
            {
                "source": n,
                "H": n.bit_length(),
                "q": obs(n)[0][0],
                "target_H": e.bit_length(),
                "target_q": obs(e)[0][0],
                "height_drop": ds[1],
                "global_piece_drop": ds[2],
            }
        )
    require(
        mass == 1 and max(gains) <= 0 and clock > 0,
        "exact repair obstruction without optimizer",
    )
    out["global_piece_repair"] = {
        "support": len(rows),
        "rows": rows,
        "weighted_gains": list(map(str, gains)),
        "positive_margin": True,
    }
    return {
        key: (
            {"support": value["support"], "positive_margin": True}
            if key == "global_piece_repair"
            else value
        )
        for key, value in out.items()
    }
