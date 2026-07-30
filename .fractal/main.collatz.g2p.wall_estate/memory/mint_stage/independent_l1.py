#!/usr/bin/env python3
"""CONVERGE 21.3 -- independent re-derivation of the l=1 arm finite audit.

Written from the STATED RULE, not from the attack's driver:

  * the steering gap is read off a mod-9 lookup table (a = min{a >= 0 :
    2^a x = 2 or 8 mod 9}), not found by a trial loop;
  * deep/shallow is decided by the margin m = x - 3*2^(bitlen-2) <= 0,
    not by a re-measured bit-length drop;
  * in-window is decided by the staged window law W directly
    (A_j <= beta_j + 2l - 2), not by the offset;
  * the offset identity d = j + D - bitlen(h) + 2 is CHECKED against
    d = A - beta + 2 rather than assumed.

It also censuses the event population by margin class, which the attack's
driver does not, so the record can say which margin families the finite
floor d >= 4 actually rests on.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from fractions import Fraction

# a(x mod 9) for the base sign: least a >= 0 with 2^a x = 2 or 8 (mod 9).
GAP_PLUS = {1: 1, 2: 0, 4: 1, 5: 2, 7: 3, 8: 0}
# twin sign: least a >= 0 with 2^a x = 1 or 7 (mod 9).
GAP_MINUS = {1: 0, 2: 3, 4: 2, 5: 1, 7: 0, 8: 1}


def gap(x: int, sign: int) -> int:
    return (GAP_PLUS if sign == 1 else GAP_MINUS)[x % 9]


def margin(x: int) -> int:
    """m(x) = x - 3*2^(bitlen(x)-2); deep iff m <= 0."""
    return x - 3 * (1 << (x.bit_length() - 2))


def up(x: int, sign: int) -> tuple[int, int]:
    """One steered backstep: 3*x' = 2^(a+1) x - sign."""
    a = gap(x, sign)
    q, r = divmod((x << (a + 1)) - sign, 3)
    assert r == 0 and q & 1 and q % 3, (x, a, q, r)
    return a, q


def first_event(head: int, ell: int, sign: int, cap: int | None = None) -> dict | None:
    """First deep/shallow disagreement between head and its 4^ell companion."""
    b = head.bit_length()
    if cap is None:
        cap = 3 * b
    x, y = head, head << (2 * ell)
    j = 0
    S = 0          # sum of base gaps
    D = 0          # number of deep base epochs strictly before j
    c = 0          # base carry
    cc = 0         # companion carry
    while j <= cap:
        if x < 2 or y < 2:
            return {"degenerate": True, "head": head, "ell": ell, "epoch": j}
        mx, my = margin(x), margin(y)
        if (mx <= 0) != (my <= 0):
            beta = x.bit_length()
            A = j + S
            d_offset = A - beta + 2
            # independent ledger identity
            assert beta == b + S - D, (head, ell, j, beta, b, S, D)
            assert d_offset == j + D - b + 2
            # window law W, read straight off the staged lemma
            in_window = A <= beta + 2 * ell - 2
            in_l1_window = A <= beta
            assert in_l1_window == (d_offset <= 2)
            row = {
                "head": head, "ell": ell, "epoch": j, "A": A, "beta": beta,
                "t": beta - 2, "offset": d_offset, "deep_count": D, "S": S,
                "margin": mx, "in_window": in_window,
                "in_l1_window": in_l1_window,
            }
            if sign == 1:
                # carry identity, independently reconstructed
                assert (1 << A) * head == 3**j * x + c
                e = y.bit_length() - beta
                eta = Fraction(y, 1 << e) if e >= 0 else Fraction(y << -e)
                eta -= x
                zeta = Fraction(c, 3**j)
                zetac = Fraction(cc, 3**j)
                # the identity eta = zeta - zeta' * 2^-e  (proved in the record)
                scale = Fraction(1, 1 << e) if e >= 0 else Fraction(1 << -e)
                assert eta == zeta - zetac * scale, (head, ell, j, e)
                assert abs(eta) >= abs(mx) and (eta > 0) == (mx < 0)
                row.update({
                    "e": e, "eta": str(eta), "zeta": str(zeta),
                    "eta_lt_zeta": eta < zeta,
                    "zeta_cap_ok": zeta < (1 << (A - j)),
                    "supercritical": 3 ** (j + 1) < 1 << (j + D + 2),
                    "H3_equiv_S_ge_3": (S >= 3),
                })
            return row
        D += int(mx <= 0)
        a, x = up(x, sign)
        at, y = up(y, sign)
        if sign == 1:
            c = (1 << (a + 1)) * c + 3**j
            cc = (1 << (at + 1)) * cc + 3**j
        S += a
        j += 1
    return None


def margin_class(m: int) -> str:
    if m == -1:
        return "m=-1"
    if m > 0:
        return "m>0"
    return "m<=-5"


def scan(bits: int, sign: int) -> dict:
    rows: list[dict] = []
    degenerate: list[dict] = []
    for head in range(2, 1 << bits):
        if head % 3 == 0:
            continue
        for ell in (1, 2):
            row = first_event(head, ell, sign)
            if row is None:
                continue
            if row.get("degenerate"):
                degenerate.append(row)
                continue
            rows.append(row)
    per_ell = {}
    for ell in (1, 2):
        sub = [r for r in rows if r["ell"] == ell]
        per_ell[str(ell)] = {
            "events": len(sub),
            "min_offset": min((r["offset"] for r in sub), default=None),
            "in_l1_window": sum(r["in_l1_window"] for r in sub),
            "in_own_window": sum(r["in_window"] for r in sub),
            "argmin": sorted(
                ((r["head"], r["epoch"], r["offset"], r["margin"])
                 for r in sub if r["offset"] == min(x["offset"] for x in sub))
            )[:6],
            "margin_census": dict(Counter(margin_class(r["margin"]) for r in sub)),
            "offset_census": dict(sorted(Counter(r["offset"] for r in sub).items())),
        }
    out = {
        "sign": sign, "bits": bits, "events": len(rows),
        "min_offset": min((r["offset"] for r in rows), default=None),
        "in_l1_window_total": sum(r["in_l1_window"] for r in rows),
        "degenerate_heads": sorted({r["head"] for r in degenerate}),
        "per_ell": per_ell,
    }
    if sign == 1:
        out["all_eta_lt_zeta"] = all(r["eta_lt_zeta"] for r in rows)
        out["all_zeta_cap_ok"] = all(r["zeta_cap_ok"] for r in rows)
        out["all_supercritical"] = all(r["supercritical"] for r in rows)
        out["all_H3_equiv_S_ge_3"] = all(r["H3_equiv_S_ge_3"] for r in rows)
        out["min_S"] = min(r["S"] for r in rows)
        out["e_census"] = dict(sorted(Counter(r["e"] for r in rows).items()))
        out["min_offset_by_margin_class"] = {
            k: min(r["offset"] for r in rows if margin_class(r["margin"]) == k)
            for k in sorted({margin_class(r["margin"]) for r in rows})
        }
    return out


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--bits", type=int, default=18)
    p.add_argument("--output", default="out/independent_l1.json")
    args = p.parse_args()

    plus = scan(args.bits, 1)
    twin = scan(args.bits, -1)
    result = {"plus": plus, "twin": twin}
    with open(args.output, "w") as fh:
        json.dump(result, fh, indent=1)
    print("INDEPENDENT L1 SCAN bits=", args.bits, sep="")
    print(" plus: events=", plus["events"], " min_offset=", plus["min_offset"],
          " in_l1_window=", plus["in_l1_window_total"],
          " degenerate=", plus["degenerate_heads"], sep="")
    print(" plus per-ell:", json.dumps(plus["per_ell"], indent=1))
    print(" plus min_offset_by_margin_class:",
          plus["min_offset_by_margin_class"])
    print(" plus e_census:", plus["e_census"])
    print(" plus min_S=", plus["min_S"],
          " all_eta_lt_zeta=", plus["all_eta_lt_zeta"],
          " all_zeta_cap_ok=", plus["all_zeta_cap_ok"],
          " all_supercritical=", plus["all_supercritical"],
          " all_H3_equiv_S_ge_3=", plus["all_H3_equiv_S_ge_3"], sep="")
    print(" twin: events=", twin["events"], " min_offset=", twin["min_offset"],
          " in_l1_window=", twin["in_l1_window_total"], sep="")
    print(" twin per-ell:", json.dumps(twin["per_ell"], indent=1))
    print(" output=", args.output, sep="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
