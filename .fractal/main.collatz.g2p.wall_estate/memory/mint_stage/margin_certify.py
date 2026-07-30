#!/usr/bin/env python3
"""Exact drift-ledger and margin certification on L247 constructor stages.

This is finite evidence only. It rebuilds the seven committed chains and one
fresh z-ladder chain, compares each accepted stage with its 4^l companions for
l=1,2, and checks the fixed-scale and dynamic-scale drift recurrences.
All arithmetic is Python integer/Fraction arithmetic.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

N0 = 1 << 60
ENVELOPES = {1: 85, 2: 131, 3: 199, 5: 445, 8: 1372, 12: 6193, 16: 28836}
DIGESTS = {
    12: "a8a45118202e281876d06d64b6d46f2b5d1d27874e3fadc9e936ebd0815e1472",
    16: "822c595e2f8629222776c6ab12a1a25607c4cb2b1dc774a0eb27cf9686efe52a",
}
STEER = {1: 1, 2: 0, 4: 1, 5: 2, 7: 3, 8: 0}
sys.set_int_max_str_digits(0)


def pow2(e: int) -> Fraction:
    return Fraction(1 << e) if e >= 0 else Fraction(1, 1 << (-e))


def T(n: int) -> int:
    return (3 * n + 1) // 2 if n & 1 else n // 2


def hop(x: int) -> int:
    y = x
    for _ in range(x.bit_length() - 1):
        y = T(y)
    return y


def steer_gap(v: int) -> int:
    assert v % 3
    a = STEER[v % 9]
    assert (v << a) % 9 in (2, 8)
    return a


def stage_trace(head: int, n0: int, final_double: bool) -> dict:
    v, steps = head, 0
    d = v.bit_length() - 1
    rows = []
    deep_run = 0
    while d > 0:
        a = steer_gap(v)
        w = v << a
        steps += a
        u, rem = divmod(2 * w - 1, 3)
        assert rem == 0 and u & 1 and u % 3
        drop = w.bit_length() - u.bit_length()
        assert drop in (0, 1)
        decrement = drop + 1
        rows.append(
            {
                "state": v,
                "gap": a,
                "steered": w,
                "after": u,
                "deep": bool(drop),
                "deficit_before": d,
            }
        )
        if d - decrement < 0:
            return {"status": "jam", "rows": rows, "value": None}
        d -= decrement
        v, steps = u, steps + 1
        deep_run = deep_run + 1 if drop else 0
        assert deep_run <= 2
        assert d == v.bit_length() - steps - 1
    assert v & 1
    if final_double:
        v, steps = v << 1, steps + 1
        assert v % 4 == 2
    if v < n0:
        return {"status": "floor", "rows": rows, "value": None}
    assert v.bit_length() - 1 == steps
    return {"status": "land", "rows": rows, "value": v}


def itinerary_rows(head: int, count: int) -> list[dict]:
    """Continue the odd-backstep itinerary independent of stage landing."""
    v = head
    rows = []
    for _ in range(count):
        a = steer_gap(v)
        w = v << a
        u, rem = divmod(2 * w - 1, 3)
        assert rem == 0 and u & 1 and u % 3
        drop = w.bit_length() - u.bit_length()
        assert drop in (0, 1)
        rows.append(
            {
                "state": v,
                "gap": a,
                "steered": w,
                "after": u,
                "deep": bool(drop),
            }
        )
        v = u
    return rows


def build_chain(z: int, r: int, n0: int) -> tuple[list[int] | None, list[dict]]:
    assert z >= n0 and z % 4 == 2 and z % 3
    chain = [z]
    accepted = []
    for s in range(r):
        head = chain[0]
        placed = False
        for ell in range(7):
            if ell and s == 0:
                return None, []
            run = stage_trace(head << (2 * ell), n0, s == r - 1)
            if run["status"] == "land":
                chain[0] = head << (2 * ell)
                chain.insert(0, run["value"])
                accepted.append(
                    {
                        "base_head": head,
                        "chosen_l": ell,
                        "final_double": s == r - 1,
                    }
                )
                placed = True
                break
        if not placed:
            return None, []
    return chain, accepted


def build_ladder(
    r: int, n0: int, z0: int, step: int, tries: int
) -> tuple[list[int], list[dict], int]:
    assert z0 % 4 == 2 and z0 % 3 and step % 12 == 0
    z = z0
    for attempt in range(1, tries + 1):
        chain, accepted = build_chain(z, r, n0)
        if chain is not None:
            return chain, accepted, attempt
        z += step
    raise AssertionError(("z-ladder exhausted", r, z0, tries))


def sha_int(x: int) -> str:
    return hashlib.sha256(x.to_bytes((x.bit_length() + 7) // 8, "big")).hexdigest()


def compare_stage(head: int, ell: int, final_double: bool) -> dict:
    comp = stage_trace(head << (2 * ell), N0, final_double)
    # The base itinerary must be conceptually continued beyond its own landing:
    # bump l adds deficit 2l, so the companion may need later symbols.
    base_rows = itinerary_rows(head, len(comp["rows"]))
    base = stage_trace(head, N0, final_double)
    q = 1 << (2 * ell)
    pairs = len(comp["rows"])
    max_window = Fraction(0)
    min_margin = None
    min_scaled_slack = None
    steering_divergences = 0
    mismatches = 0
    recurrence_checks = 0
    for j in range(pairs):
        xrow, yrow = base_rows[j], comp["rows"][j]
        x, y = xrow["state"], yrow["state"]
        a, at = xrow["gap"], yrow["gap"]
        e = y.bit_length() - x.bit_length()
        scale = pow2(e)
        delta = y - scale * x
        b = x.bit_length()
        margin = abs(x - 3 * (1 << (b - 2)))
        window = Fraction(abs(delta), scale)
        slack = scale * margin - abs(delta)
        min_margin = margin if min_margin is None else min(min_margin, margin)
        max_window = max(max_window, window)
        min_scaled_slack = (
            slack if min_scaled_slack is None else min(min_scaled_slack, slack)
        )
        # Exact steering-divergence criterion.
        assert a == STEER[x % 9] and at == STEER[y % 9]
        assert scale * x + delta == y
        assert (a != at) == (STEER[x % 9] != STEER[y % 9])
        steering_divergences += a != at
        same_branch = xrow["deep"] == yrow["deep"]
        mismatches += not same_branch
        # The exact margin lemma: positive slack forces the same branch.
        assert not (slack > 0 and not same_branch)

        # Fixed-q ledger, aligned by odd-backstep index and allowing a != at.
        fixed = y - q * x
        numerator = (
            q * x * ((1 << (at + 1)) - (1 << (a + 1)))
            + (1 << (at + 1)) * fixed
            + q
            - 1
        )
        assert numerator % 3 == 0
        assert yrow["after"] - q * xrow["after"] == numerator // 3

        if same_branch:
            # Dynamic-scale ledger. Steering changes the scale exponent by at-a.
            e_pre = e + at - a
            delta_pre = (1 << at) * delta
            numerator2 = 2 * delta_pre + pow2(e_pre) - 1
            e_next = yrow["after"].bit_length() - xrow["after"].bit_length()
            assert e_next == e_pre
            assert (
                yrow["after"] - pow2(e_next) * xrow["after"]
                == numerator2 / 3
            )
            recurrence_checks += 1

        # Synchronized doubling sends fixed drift d to 2d.
        assert (2 * y) - q * (2 * x) == 2 * fixed

    return {
        "ell": ell,
        "pairs": pairs,
        "base_status": base["status"],
        "companion_status": comp["status"],
        "min_margin": min_margin,
        "max_window": str(max_window),
        "min_scaled_slack": str(min_scaled_slack),
        "steering_divergences": steering_divergences,
        "itinerary_mismatches": mismatches,
        "recurrence_checks": recurrence_checks,
    }


def aggregate(label: str, r: int, chain: list[int], accepted: list[dict], attempt: int):
    rows = []
    for stage, meta in enumerate(accepted):
        for ell in (1, 2):
            row = compare_stage(meta["base_head"], ell, meta["final_double"])
            row["stage"] = stage
            row["chosen_l"] = meta["chosen_l"]
            rows.append(row)
    assert all(hop(chain[i]) == chain[i + 1] for i in range(len(chain) - 1))
    assert chain[0] % 4 == chain[-1] % 4 == 2
    min_margin = min(x["min_margin"] for x in rows if x["min_margin"] is not None)
    max_window = max(Fraction(x["max_window"]) for x in rows)
    min_slack = min(
        Fraction(x["min_scaled_slack"])
        for x in rows
        if x["min_scaled_slack"] is not None
    )
    return {
        "label": label,
        "r": r,
        "ladder_attempt": attempt,
        "start_bitlen": chain[0].bit_length(),
        "stage_comparisons": rows,
        "pairs": sum(x["pairs"] for x in rows),
        "min_margin": min_margin,
        "min_margin_bits": min_margin.bit_length(),
        "max_window": str(max_window),
        "max_window_bits": [
            max_window.numerator.bit_length(),
            max_window.denominator.bit_length(),
        ],
        "min_scaled_slack": str(min_slack),
        "min_scaled_slack_bits": [
            min_slack.numerator.bit_length(),
            min_slack.denominator.bit_length(),
        ],
        "steering_divergences": sum(x["steering_divergences"] for x in rows),
        "itinerary_mismatches": sum(x["itinerary_mismatches"] for x in rows),
        "recurrence_checks": sum(x["recurrence_checks"] for x in rows),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output", type=Path, default=Path(__file__).with_name("margin_data.json")
    )
    args = parser.parse_args()
    results = []
    z0 = (1 << 60) + 6
    step = ((1 << 60) // 64 // 12) * 12
    for r in (1, 2, 3, 5, 8, 12, 16):
        chain, accepted, attempt = build_ladder(r, N0, z0, step, 64)
        assert chain[0].bit_length() == ENVELOPES[r]
        if r in DIGESTS:
            assert sha_int(chain[0]) == DIGESTS[r]
        results.append(aggregate(f"committed-r{r}", r, chain, accepted, attempt))

    fresh_z0 = (1 << 80) + 10  # 2 mod 12, outside the committed ladder.
    fresh_step = ((1 << 80) // 128 // 12) * 12
    chain, accepted, attempt = build_ladder(8, N0, fresh_z0, fresh_step, 128)
    results.append(aggregate("fresh-z80-r8", 8, chain, accepted, attempt))

    # Executed negative control: outside the strict margin, branches can differ.
    nx, ny = 23, 97
    ne = ny.bit_length() - nx.bit_length()
    nscale = pow2(ne)
    ndelta = ny - nscale * nx
    nmargin = abs(nx - 3 * (1 << (nx.bit_length() - 2)))
    nslack = nscale * nmargin - abs(ndelta)
    ndeep_x = nx <= 3 * (1 << (nx.bit_length() - 2))
    ndeep_y = ny <= 3 * (1 << (ny.bit_length() - 2))
    assert nslack <= 0 and ndeep_x != ndeep_y

    payload = {
        "scope": "seven committed chains plus one fresh z-ladder chain",
        "arithmetic": "Python int and Fraction only",
        "negative_control": {
            "x": nx,
            "y": ny,
            "scale": str(nscale),
            "delta": str(ndelta),
            "margin": nmargin,
            "scaled_slack": str(nslack),
            "branches_differ": True,
        },
        "results": results,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(
        "label             r pairs margin_bits window_bits slack_bits "
        "steer_div mismatch recurrence"
    )
    for x in results:
        print(
            f"{x['label']:<17} {x['r']:>2} {x['pairs']:>5} "
            f"{x['min_margin_bits']:>11} "
            f"{str(x['max_window_bits']):>11} "
            f"{str(x['min_scaled_slack_bits']):>10} "
            f"{x['steering_divergences']:>9} "
            f"{x['itinerary_mismatches']:>8} {x['recurrence_checks']:>10}"
        )
    certified = all(
        x["itinerary_mismatches"] == 0
        and Fraction(x["min_scaled_slack"]) > 0
        for x in results
    )
    print(
        "RESULT: every compared stage is margin-certified; no mismatch observed"
        if certified
        else "RESULT: at least one finite stage is not margin-certified; see JSON"
    )
    print("NEGATIVE CONTROL: x=23, y=97 has scaled slack -1 and opposite branches")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
