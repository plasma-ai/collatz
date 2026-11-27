"""Single-row dyadic denominator repair, its literal control, and shift prices.

No lattice search. Exact scalar comparisons and direct constructed outputs.
"""

import json
import math
from fractions import Fraction as Q
from pathlib import Path

from . import arithmetic as ft
from . import arithmetic as scan
from .arithmetic import CHECK

HERE = Path(__file__).resolve().parents[1] / "assets"
checks = 0


def require(value, message):
    global checks
    checks += 1
    if not CHECK.check(message, bool(value)):
        raise RuntimeError(message)


def v2(n):
    return (n & -n).bit_length() - 1 if n else math.inf


def half_clock_gain():
    L = 8000
    cutoff = 4096
    c = ft.half_clock(L)
    fs = [c, ft.conv(c, c, L)]
    support = [k for k, x in enumerate(c) if x]
    records = []
    for j, f in enumerate(fs, 1):
        best = (Q(0), None)
        M = math.inf
        arg = None
        gains = []
        # M(r) means k>r, not k>=r.
        table = [None] * cutoff
        for r in range(L - 2, -1, -1):
            k = r + 1
            if f[k] and k + v2(f[k]) < M:
                M, arg = k + v2(f[k]), k
            if r < cutoff:
                table[r] = (M, arg)
        for r in range(1, cutoff):
            M, arg = table[r]
            nxt = next(k for k in support if k > r)
            require(f[nxt] > 0, "next support survives nonnegative power")
            require(nxt + v2(f[nxt]) < L, "finite tail covers global minimum")
            require(M <= nxt + v2(f[nxt]) and M < L, "global tail precision attained")
            if f[r] % 3 == 0:
                continue
            ratio = Q(2**M, 3**r)
            if ratio > best[0]:
                best = (ratio, r)
            gains.append({"r": r, "M": M, "argmin": arg, "coefficient_mod3": f[r] % 3})
        r = best[1]
        M, arg = table[r]
        records.append(
            {
                "source_power": j,
                "max_gain_r": r,
                "max_gain_M": M,
                "max_gain_argmin": arg,
                "max_gain_ratio": str(best[0]),
                "max_log2_gain": ft.lg(best[0]),
                "eligible_rows": len(gains),
                "rows": gains,
            }
        )
        print(
            json.dumps({k: v for k, v in records[-1].items() if k != "rows"}),
            flush=True,
        )
    # Elementary constants used for the all-orders analytic tail bound.
    require(3**12 > 2**19, "log2(3)>19/12")
    require(Q(4096, 32) ** 2 >= 2 * 4096, "sqrt(2r)<=r/32 at threshold")
    require(Q(4096, 32) + 3 <= Q(4096, 24), "next support <=25r/24")
    require(3 + 12 <= Q(4096, 256), "3+log2(r)<=r/256 at threshold")
    # For r>=4096, monotonicity gives M_j(r)-alpha*r <=-13*r/768.
    require(Q(1, 48) - Q(1, 256) == Q(13, 768), "strict negative tail rate")
    return {
        "length": L,
        "cutoff": cutoff,
        "records": records,
        "tail_bound": "M_j(r)-log2(3)*r <= -13*r/768 for r>=4096, j=1,2",
    }


def actual_linear_identity():
    data = json.loads((HERE / "unit_scalar.json").read_text())
    controls = [("unit327", data["c"], int(data["C"]))]
    c, C = scan.integer_source(27, 180)
    controls.append(("x27", c, C))
    records = []
    for name, c, C in controls:
        support = [k for k, cc in enumerate(c) if cc]
        partial = Q(C)
        E = 0
        best = None
        rows = []
        for ix, r in enumerate(support[:-1]):
            cc = c[r]
            partial += cc * ft.RHO**r
            total = 1 + sum(c[: r + 1])
            require(total & (total - 1) == 0, "literal complete even clock")
            E = total.bit_length() - 1
            b = support[ix + 1]
            y = partial / (2**E * ft.RHO**r)
            require(y.denominator == 1 and y > 0, "actual state after even block")
            unit = y / 2 ** (b - r)
            require(
                unit.denominator == 1 and int(unit) % 2 == 1,
                "full next odd run and positive odd unit",
            )
            gain = Q(2 ** (b + E), 3**r)
            require(gain == partial / unit, "exact first-row endpoint gain")
            require(gain <= partial, "positive integer odd unit pays endpoint gain")
            row = {
                "r": r,
                "next": b,
                "E": E,
                "odd_unit": str(unit),
                "W": str(partial),
                "gain_ratio": str(gain),
            }
            rows.append(row)
            if best is None or gain > Q(best["gain_ratio"]):
                best = row
        print(
            json.dumps(
                {
                    "source": name,
                    "verified_blocks": len(rows),
                    "max_gain_log2": ft.lg(Q(best["gain_ratio"])),
                }
            ),
            flush=True,
        )
        records.append({"source": name, "C": str(C), "rows": rows, "max_row": best})
    return records


def shifted_prices():
    records = []
    for name in ("half_clock", "four_block", "unit_scalar", "x27", "nonliteral3"):
        obj = json.loads((HERE / f"{name}.json").read_text())
        for row in obj["seeds"]:
            m, s = row["m"], row["surplus"]
            n = m + s
            norm = Q(row["norm"])
            P = row["form"]
            Qform = [[0] * s + p for p in P]
            require(ft.wnorm(Qform) == norm * ft.RHO**s, "full transported norm")
            fs = {1: obj["c"], 2: ft.conv(obj["c"], obj["c"], len(obj["c"]))}
            require(
                not any(ft.contact_series(Qform, fs, 2 * n - 2)),
                "full endpoint normal contact",
            )
            im = scan.image(Qform, n)
            require(
                im == tuple(2**s * x for x in row["image"]), "complete endpoint image"
            )
            # (4/3)^(n-1)/||z^s A||=(4/3)^(m-1)*2^s/||A|| exactly.
            factor = Q(4, 3) ** (n - 1) / ft.wnorm(Qform)
            require(
                factor == Q(4, 3) ** (m - 1) * 2**s / norm,
                "shift-invariant consumer margin",
            )
            rec = {
                "source": name,
                "m": m,
                "s": s,
                "output_order": n,
                "endpoint_log2_norm": ft.lg(ft.wnorm(Qform)),
                "contact_margin_ratio": str(factor),
                "contact_margin_bits": ft.lg(factor),
                "same_fixed_C": obj.get("C") is not None,
            }
            if name == "four_block" and m == 56:
                # Exact finite affordability at the second shift.
                require(
                    norm * ft.RHO**2 < Q(4, 3) ** (m + 1),
                    "surplus13 already affordable at m=58",
                )
            records.append(rec)
            if m == 56:
                print(
                    json.dumps(
                        {k: v for k, v in rec.items() if k != "contact_margin_ratio"}
                    ),
                    flush=True,
                )
    repair = json.loads((HERE / "repairs.json").read_text())[
        "fixed_class_shorter_surplus"
    ]
    factor = Q(4, 3) ** 55 * 2**10 / Q(repair["norm"])
    old = next(x for x in records if x["source"] == "four_block" and x["m"] == 56)
    require(
        Q(old["contact_margin_ratio"]) > factor,
        "surplus13 has larger endpoint margin than surplus10",
    )
    base = json.loads((HERE / "four_block.json").read_text())
    for lo, hi, seed in (
        (52, 56, base["seeds"][1]),
        (56, 66, repair),
        (58, 69, base["seeds"][2]),
    ):
        for n in range(lo, hi + 1):
            t = n - seed["m"]
            require(
                0 <= t <= seed["surplus"]
                and Q(seed["norm"]) * ft.RHO**t < Q(4, 3) ** (n - 1),
                "every claimed affordable normal output",
            )
    return {"records": records, "four_block_surplus10_margin_bits": ft.lg(factor)}


def main():
    out = {
        "half_clock": half_clock_gain(),
        "actual_linear": actual_linear_identity(),
        "transport": shifted_prices(),
    }
    out["checks"] = checks
    require(
        out["half_clock"]["records"][0]["max_gain_ratio"] == str(Q(2**93, 3**54)),
        "exact finite first-power maximum",
    )
    require(
        out["half_clock"]["records"][1]["max_gain_ratio"] == str(Q(2**11, 3**5)),
        "exact finite second-power maximum",
    )
    print(f"{checks} ENDPOINT GAIN AND TRANSPORT CHECKS PASS", flush=True)


if __name__ == "__main__":
    main()
