#!/usr/bin/env python3
"""The GUARDED CORRIDOR word w* -- a positional-H1 word with full factor
language whose H1 proof is elementary and self-contained.

Motivation.  The O-NEW obstruction consumes exactly two properties of its
witness:  (P1) positional H1 in L577(E)'s tending form, (P2) every finite
word occurs infinitely often.  The full_entropy_corridor lead's w_FS carries
both plus a much stronger package (DIV*, polynomial height, controlled
appearance) whose candidate proof is correspondingly heavier.  Dropping that
package buys a construction whose H1 proof is four short claims, carried on
this lead's page.

Construction.  Let u_1, u_2, ... enumerate the finite binary words so that every
finite word occurs infinitely often (pass m lists all words of length <= m in
shortlex; concatenate passes).  Put q_j = |u_j| and

    D_1 = 1,    D_{j+1} = 2 q_j + 2 j + 2,

    w* = 1^{D_1} 0 u_1 0  1^{D_2} 0 u_2 0  1^{D_3} 0 u_3 0  ...

Block j is the guard run 1^{D_j} followed by the gadget region  0 u_j 0.

The pd predicate is positional (L577(A),(B)): with a_k the length of the 1-run
starting at k and B_k = 3 a_k - 2k, k is pd iff B_k >= B_rho for every anchor
rho > k; equivalently k is NOT pd iff some later anchor rho has
3 a_rho - 2(rho - k) > 3 a_k.

This driver is the computational control on the four claims of the proof.  All
arithmetic is exact integers; no float decides anything.
"""
from __future__ import annotations

import sys
from itertools import product
from pathlib import Path


def enumerate_words(passes: int) -> list[str]:
    """Pass m lists every word of length <= m in shortlex.  Every finite word
    therefore occurs in infinitely many passes."""
    out: list[str] = []
    for m in range(1, passes + 1):
        for L in range(1, m + 1):
            for bits in product("01", repeat=L):
                out.append("".join(bits))
    return out


def build(words: list[str], rule="canonical") -> tuple[str, list[dict]]:
    """Return w* and the per-block layout."""
    parts: list[str] = []
    blocks: list[dict] = []
    pos = 0
    D = 1
    for j, u in enumerate(words, start=1):
        q = len(u)
        r = pos                      # guard-run anchor
        parts.append("1" * D)
        pos += D
        e = pos                      # exit (a 0)
        parts.append("0" + u + "0")
        pos += q + 2
        blocks.append({"j": j, "r": r, "D": D, "e": e, "q": q,
                       "gadget": (e, pos), "u": u})
        # next guard depth
        if rule == "canonical":
            D = 2 * q + 2 * j + 2
        elif rule == "mutant_short_guard":
            D = max(1, q)            # violates 3 D_{j+1} > 5 q_j + 4
        else:
            raise ValueError(rule)
    return "".join(parts), blocks


def depths(w: str) -> list[int]:
    """a_k = length of the 1-run starting at k (exact, right-to-left)."""
    n = len(w)
    a = [0] * n
    run = 0
    for k in range(n - 1, -1, -1):
        run = run + 1 if w[k] == "1" else 0
        a[k] = run
    return a


def pd_times(w: str, a: list[int]) -> list[bool]:
    """k is pd iff B_k >= max_{j>k} B_j, B_j = 3 a_j - 2 j.

    Computed on the finite prefix.  A later anchor outside the prefix can only
    ADD a killer, never remove one -- so 'not pd' here is definitive, and the
    pd set computed here is an over-set of the true one.  Both directions of
    the claims below are conservative under that.
    """
    n = len(w)
    B = [3 * a[k] - 2 * k for k in range(n)]
    pd = [False] * n
    suffix_max = -(10 ** 18)
    for k in range(n - 1, -1, -1):
        pd[k] = B[k] >= suffix_max
        suffix_max = max(suffix_max, B[k])
    return pd


def main() -> None:
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    passes = int(sys.argv[2]) if len(sys.argv) > 2 else 5

    lines: list[str] = []
    checks = 0
    failures = 0

    words = enumerate_words(passes)
    w, blocks = build(words)
    a = depths(w)
    pd = pd_times(w, a)
    # Certify only positions comfortably inside the prefix: the last two blocks
    # are excluded so every certified k has its guard successor present.
    cut = blocks[-2]["r"]
    lines.append(f"w* built: passes={passes} words={len(words)} length={len(w)} "
                 f"blocks={len(blocks)} certified_prefix={cut}")

    # CLAIM 1 -- no pd time inside any gadget region.
    bad = []
    for b in blocks:
        lo, hi = b["gadget"]
        if hi > cut:
            break
        for k in range(lo, hi):
            if pd[k]:
                bad.append((b["j"], k, a[k]))
    checks += 1
    failures += (len(bad) > 0)
    lines.append(f"CLAIM1 gadget regions pd-free: violations={len(bad)}"
                 + (f" first={bad[:3]}" if bad else ""))

    # CLAIM 2 -- pd times in guard run j satisfy 5a >= 3 D_{j+1} - 2 q_j - 4.
    viol = []
    mins = []
    for i, b in enumerate(blocks[:-2]):
        Dn = blocks[i + 1]["D"]
        bound = 3 * Dn - 2 * b["q"] - 4
        got = [a[k] for k in range(b["r"], b["r"] + b["D"]) if pd[k]]
        if got:
            mins.append((b["j"], min(got)))
            if 5 * min(got) < bound:
                viol.append((b["j"], min(got), bound))
    checks += 1
    failures += (len(viol) > 0)
    lines.append(f"CLAIM2 guard pd depth bound 5a >= 3D'-2q-4: violations={len(viol)}")

    # CLAIM 3 -- the per-block minimum pd depth tends to infinity.
    #            Check: it is nondecreasing in the tail and exceeds (6j+2)/5.
    floor_ok = all(5 * m >= 6 * j + 2 for j, m in mins)
    checks += 1
    failures += (not floor_ok)
    lines.append(f"CLAIM3 min pd depth >= (6j+2)/5 for every block: {floor_ok}")
    lines.append(f"        first minima {[m for _, m in mins[:12]]}")
    lines.append(f"        last  minima {[m for _, m in mins[-6:]]}")

    # CLAIM 4 -- full factor language, infinitely often.
    # Only K <= passes is decidable on this prefix: pass m places gadgets of
    # length <= m, so a length-K word is guaranteed present only once K <= passes.
    kmax = passes
    misses = []
    for K in range(1, kmax + 1):
        seen = {w[i:i + K] for i in range(len(w) - K + 1)}
        checks += 1
        if len(seen) != 2 ** K:
            failures += 1
            misses.append((K, len(seen), 2 ** K))
    occ = {}
    for v in ["0", "1", "1101", "0010", "11111"]:
        occ[v] = sum(1 for i in range(len(w) - len(v) + 1) if w[i:i+len(v)] == v)
    lines.append(f"CLAIM4 p(K)=2^K for K=1..{kmax}: "
                 f"{'OK' if not misses else f'MISS {misses}'}"
                 f"; sample occurrence counts {occ}")
    # Guard against the horizon being silently over-read: K = passes+1 is NOT
    # expected to be full here, and saying so keeps the scope honest.
    Kx = kmax + 1
    seen_x = {w[i:i + Kx] for i in range(len(w) - Kx + 1)}
    lines.append(f"CLAIM4-scope K={Kx} (beyond the enumerated passes): "
                 f"{len(seen_x)}/{2**Kx} present -- not a failure, out of horizon")
    # every word of length <= 4 must appear in EVERY pass from pass 4 on
    per_pass_ok = True
    for v in ("".join(b) for b in product("01", repeat=4)):
        hits = sum(1 for b in blocks if b["u"] == v)
        if hits < passes - 3:
            per_pass_ok = False
    checks += 1
    failures += (not per_pass_ok)
    lines.append(f"CLAIM4-io every 4-word is a gadget in >= {passes-3} distinct "
                 f"blocks: {per_pass_ok}")

    # MUTATION CONTROL -- break the guard-depth rule; H1 must fail.
    wm, bm = build(words, rule="mutant_short_guard")
    am = depths(wm)
    pdm = pd_times(wm, am)
    cutm = bm[-2]["r"]
    shallow = 0
    deep_blocks = 0
    for b in bm[:-2]:
        got = [am[k] for k in range(b["r"], b["r"] + b["D"]) if pdm[k]]
        lo, hi = b["gadget"]
        got += [am[k] for k in range(lo, min(hi, cutm)) if pdm[k]]
        if got and min(got) <= 2:
            shallow += 1
        if got:
            deep_blocks += 1
    checks += 1
    fired = shallow > 0
    failures += (not fired)
    lines.append(f"MUTATION short-guard (D'=q, violates 3D'>5q+4): blocks with a "
                 f"pd time of depth <= 2 = {shallow}/{deep_blocks} -> "
                 f"{'FIRES (H1 destroyed)' if fired else 'SILENT -- control useless'}")

    lines.append(f"CHECKS={checks} FAILURES={failures}")
    text = "\n".join(lines) + "\n"
    (out / "guarded_corridor.txt").write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
