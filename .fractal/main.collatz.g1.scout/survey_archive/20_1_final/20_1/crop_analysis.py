#!/usr/bin/env python3
"""Exact-arithmetic crop/transfer analysis on the RT 593-window census.

Traces the two killing artifacts (661,27,17) and (4325,65,41) through the
candidate cropping constructions, and runs the census-wide checks the
survey report needs.  Exhaustiveness for n <= 10^9 is IMPORTED from the
paper; this script re-derives every window from its (n, j) start.
"""

from __future__ import annotations

import math
import re
from fractions import Fraction
from pathlib import Path

SRC = Path(
    "/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.scout/"
    ".fractal/main.collatz.g1.scout/tmp/survey_archive/pre19_4/19_3/"
    "fetch_04/rt_v5.txt"
)

EXPECTED_PAIR_COUNTS = {
    (8, 5): 5, (27, 17): 50, (46, 29): 231, (54, 34): 2,
    (65, 41): 244, (73, 46): 56, (92, 58): 5,
}


def T(n: int) -> int:
    return (3 * n + 1) // 2 if n & 1 else n // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def parse_appendix(text: str) -> list[tuple[int, int, int]]:
    start = text.index("C     Computational data")
    end = text.index("\nReferences", start)
    section = "\n".join(
        line for line in text[start:end].splitlines()
        if line.strip() not in {"22", "23", "24"}
    )
    pattern = re.compile(
        r"^\s*\((\d+),\s*(\d+)\)\s+(.*?)(?=^\s*\(\d+,\s*\d+\)|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    rows, counts = [], {}
    for mt in pattern.finditer(section):
        j, q = int(mt.group(1)), int(mt.group(2))
        ns = [int(z) for z in re.findall(r"\d+", mt.group(3))]
        counts[(j, q)] = len(ns)
        rows.extend((j, q, n) for n in ns)
    assert counts == EXPECTED_PAIR_COUNTS, counts
    assert len(rows) == 593 and len(set(rows)) == 593
    return rows


def window(n: int, j: int, q_exp: int) -> dict:
    xs = [n]
    for _ in range(j):
        xs.append(T(xs[-1]))
    core = xs[:]
    odd_idx = [i for i in range(j) if xs[i] & 1]
    q = len(odd_idx)
    assert q == q_exp
    assert 3 ** q < 2 ** j and xs[j] >= n and n > 2
    # extend to terminal enclosing anchor
    k = j
    while not (xs[k] & 1 and not (xs[k - 1] & 1)) and not (k == 0 and xs[0] & 1):
        xs.append(T(xs[-1]))
        k = len(xs) - 1
        if xs[k] & 1 and not (xs[k - 1] & 1):
            break
        if len(xs) > j + 4000:
            raise RuntimeError("extension cap")
    # anchors: maximal-odd-run starts
    anchors = []
    for r in range(len(xs)):
        if xs[r] & 1 and (r == 0 or not (xs[r - 1] & 1)):
            d = v2(xs[r] + 1)
            anchors.append({"r": r, "x": xs[r], "d": d, "m": (xs[r] + 1) >> d})
    active = [a for a in anchors if a["r"] < j]
    terminal = next(a for a in anchors if a["r"] >= j)
    chain = active + ([] if terminal is active[-1] else [terminal])
    odd_terms = [xs[i] for i in odd_idx]
    rec = sum((Fraction(1, x) for x in odd_terms), Fraction())
    h = Fraction(q, 1) / rec
    return {
        "n": n, "j": j, "q": q, "core": core, "xs": xs,
        "odd_idx": odd_idx, "odd_terms": odd_terms,
        "h": h, "chain": chain, "active": active, "terminal": terminal,
    }


def sub_stats(xs: list[int], r1: int, r2: int) -> dict:
    """Exact (j', q', coefficient verdict, growth verdict) on times [r1, r2]."""
    jj = r2 - r1
    qq = sum(1 for i in range(r1, r2) if xs[i] & 1)
    return {
        "steps": jj, "odd": qq,
        "coeff_below_1": 3 ** qq < 2 ** jj,
        "growth_ge_1": xs[r2] >= xs[r1],
        "paradox": (3 ** qq < 2 ** jj) and (xs[r2] >= xs[r1]),
        "x_start": xs[r1], "x_end": xs[r2],
        "min_val": min(xs[r1:r2 + 1]),
    }


def trace(w: dict, label: str) -> None:
    h1 = w["h"] + 1
    print(f"\n=== ARTIFACT {label}: (n,j,q) = ({w['n']},{w['j']},{w['q']}) ===")
    print(f"h   = {w['h'].numerator}/{w['h'].denominator} "
          f"~ {float(w['h']):.4f};  h+1 ~ {float(h1):.4f}")
    print(f"window endpoint T^j(n) = {w['core'][w['j']]}  (>= n = {w['n']})")
    print(f"min odd iterate = {min(w['odd_terms'])} at core index "
          f"{w['odd_idx'][w['odd_terms'].index(min(w['odd_terms']))] if True else '?'}")
    print("anchor chain (r, x, d, m)  [* = active/contained, T = terminal]:")
    for a in w["chain"]:
        tag = "T" if a is w["terminal"] and a not in w["active"] else "*"
        print(f"  {tag} r={a['r']:>3} x={a['x']:>12} d={a['d']:>2} m={a['m']:>10}"
              + ("   m<=h+1" if Fraction(a["m"]) <= h1 else ""))
    ch = w["chain"]
    banks = [a["m"] for a in ch]
    vals = [a["x"] for a in ch]
    iv = vals.index(min(vals))            # argmin VALUE anchor
    ib = banks.index(min(banks))          # argmin BANK anchor
    print(f"argmin-value anchor: idx {iv} (r={ch[iv]['r']}, x={ch[iv]['x']}, "
          f"m={ch[iv]['m']});  argmin-bank anchor: idx {ib} "
          f"(r={ch[ib]['r']}, x={ch[ib]['x']}, m={ch[ib]['m']})")
    sb = sorted(banks)
    print(f"sorted banks: {sb}")
    print(f"second-smallest bank = {sb[1]};  <= h+1 ? "
          f"{Fraction(sb[1]) <= h1}")
    small = [i for i, m in enumerate(banks) if Fraction(m) <= h1]
    print(f"anchors with bank <= h+1: idx {small} "
          f"(count {len(small)}; two-endpoint crop at F=h+1 exists iff >= 2)")
    # (a) the argmin crops, both flavours, exact sub-window paradox fragments
    for tag, ic in (("argmin-value", iv), ("argmin-bank", ib)):
        rC = ch[ic]["r"]
        for side, (r1, r2) in (
            ("LEFT  [start..crop]", (0, rC)),
            ("RIGHT [crop..chain-end]", (rC, ch[-1]["r"])),
        ):
            if r1 == r2:
                print(f"  crop@{tag} {side}: empty")
                continue
            s = sub_stats(w["xs"], r1, r2)
            eb = (ch[0]["m"], ch[ic]["m"]) if side.startswith("LEFT") \
                else (ch[ic]["m"], ch[-1]["m"])
            print(f"  crop@{tag} {side}: steps={s['steps']} odd={s['odd']} "
                  f"coeff<1:{s['coeff_below_1']} growth>=1:{s['growth_ge_1']} "
                  f"PARADOX:{s['paradox']}  endpoint banks={eb} "
                  f"x_min={s['min_val']}")
    # running-min prefix/suffix crop (fallback d.1): maximal prefix whose
    # bank-minimum is an endpoint == prefix up to (not incl.) first index
    # where a strictly smaller bank than both current endpoints appears
    # inside; report the maximal t with min(banks[0..t]) in {banks[0],banks[t]}
    best_t = 0
    for t in range(1, len(ch)):
        if min(banks[:t + 1]) in (banks[0], banks[t]):
            best_t = t
    print(f"  maximal prefix [0..t] with running bank min at an endpoint: "
          f"t={best_t} of {len(ch)-1}; endpoint banks="
          f"({banks[0]},{banks[best_t]}), both <= h+1 ? "
          f"{Fraction(max(banks[0],banks[best_t])) <= h1}")


def main() -> None:
    rows = parse_appendix(SRC.read_text())
    windows = [window(n, j, q) for (j, q, n) in rows]

    # --- census-wide checks ---
    dip_fail = box_fail = back_fail = 0
    second_bank_ok = 0
    two_small = 0
    argmin_differ = 0
    max_h = Fraction(0)
    h_over_520 = 0
    min_anchor_val_gt_h = []
    for w in windows:
        h, h1 = w["h"], w["h"] + 1
        ch, banks = w["chain"], [a["m"] for a in w["chain"]]
        vals = [a["x"] for a in ch]
        # DIP LEMMA: least CONTAINED anchor value <= h (harmonic >= min odd;
        # run start <= every odd value of its run)
        if not (Fraction(min(a["x"] for a in w["active"])) <= h):
            dip_fail += 1
            min_anchor_val_gt_h.append((w["n"], w["j"]))
        # distinctness majorization: sum 1/x_i <= sum_{t=1..q} 1/(2t-1), exact
        rec = Fraction(w["q"], 1) / h
        maj = sum((Fraction(1, 2 * t - 1) for t in range(1, w["q"] + 1)),
                  Fraction())
        if not (rec <= maj):
            box_fail += 1
        # backward doubling: x_i <= 2 x_{i+1} on the core
        if any(w["core"][i] > 2 * w["core"][i + 1] for i in range(w["j"])):
            back_fail += 1
        sb = sorted(banks)
        if Fraction(sb[1]) <= h1:
            second_bank_ok += 1
        if sum(1 for m in banks if Fraction(m) <= h1) >= 2:
            two_small += 1
        if vals.index(min(vals)) != banks.index(min(banks)):
            argmin_differ += 1
        if h > max_h:
            max_h = h
        if h > 520:
            h_over_520 += 1

    print("=== CENSUS-WIDE (593 windows; chain = contained + terminal) ===")
    print(f"dip lemma (min contained-anchor value <= h): failures {dip_fail}")
    print(f"distinctness majorization (q/h <= sum 1/(2t-1)): failures {box_fail}")
    print(f"backward doubling x_i <= 2 x_(i+1): failures {back_fail}")
    print(f"windows whose SECOND-smallest chain bank <= h+1: {second_bank_ok}/593")
    print(f"windows with >= 2 chain anchors of bank <= h+1: {two_small}/593")
    print(f"windows where argmin-value anchor != argmin-bank anchor: "
          f"{argmin_differ}/593")
    print(f"max h over census ~ {float(max_h):.4f} "
          f"(= {max_h.numerator}/{max_h.denominator} truncated); "
          f"windows with h > 520: {h_over_520}")

    # explicit box-theorem numerics at the census's own h values
    worst_q_slack = None
    for w in windows:
        M = float(w["h"])
        rhs = M * (1 + math.log(2 * M))
        slack = rhs - w["q"]
        if worst_q_slack is None or slack < worst_q_slack[0]:
            worst_q_slack = (slack, w["n"], w["j"], w["q"], M)
    print(f"box theorem q <= h(1+ln 2h): min slack {worst_q_slack[0]:.2f} at "
          f"(n,j,q,h)=({worst_q_slack[1]},{worst_q_slack[2]},"
          f"{worst_q_slack[3]},{worst_q_slack[4]:.2f})")

    # --- the two killing artifacts, by hand ---
    for (j, q, n) in [(27, 17, 661), (65, 41, 4325)]:
        w = next(x for x in windows if x["n"] == n and x["j"] == j)
        trace(w, f"({n},{j},{q})")


if __name__ == "__main__":
    main()
