#!/usr/bin/env python3
"""Evidence for the whole-history weld escape lead.

Three legs, every verdict exact integer arithmetic, no third-party imports:

  A. THE BOUNDED WHOLE-HISTORY SWEEP.  For every odd seed n < 20000, from
     the full executed orbit (L577's definitions: anchors =
     maximal-odd-run starts; pd over anchors only, per L577(A); clearance
     Q from L577(B)'s closed anchor form), the COMPLIANT PREFIX at
     threshold V is the longest prefix of the pd-anchor list with every
     Q > V, and a compliant pd anchor is POST-TAPE when its clock index is
     >= bitlength(n).  The sweep reproduces the recorded census exactly:
     best witnesses and the full nonzero histograms at V = 1, 2, 3, 5, 7,
     and the emptiness at V = 10 in this range.

  B. THE THREE NAMED WITNESSES, verified directly from their full orbits:
     seed 1853211 (13 post-tape compliant pd anchors at V = 1), seed
     655961 (k = 2 at V = 10), seed 7429887 (k = 2 at V = 12 — the witness
     the measured ~1.4-1.6 bits/V cost law predicted near 2^22; it is at
     2^22.8).

  C. PROPOSITION Delta (the exact deficit law).  Over ALL 2^{N-1} parity
     words of length N with w_0 = 1, the dictionary map w -> R_N (L600:
     R_N = -C_N 3^{-O_N} mod 2^N) is a bijection onto the odd residues
     mod 2^N, and with Delta(w) = N - bitlength(R_N):
     #{Delta >= K} = 2^{N-1-K} for every K -- P(Delta >= K) = 2^{-K}
     EXACTLY.  Checked at N = 12 and 14.  Reconciliation: enumerating
     words as the bits of value in [2^{N-1}, 2^N) silently conditions on
     w_{N-1} = 1 as well; that conditioned family's histogram deviates
     from the exact powers of two -- the measured deviations of a
     value-enumeration sweep are entirely the last-letter conditioning.

Runs from its own directory with no arguments; writes only into ./output/;
prints PASS lines and exits 0 iff every check is green.  Expected runtime:
under a minute.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

OUT_DIR = Path(__file__).resolve().parent / "output"
FAILURES: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    tag = "PASS" if ok else "FAIL"
    print(f"  [{tag}] {name}" + (f" -- {detail}" if detail else ""))
    if not ok:
        FAILURES.append(name)


# --------------------------------------------------------------------------
# L577 primitives: anchors, pd, clearance, from the card definitions.
# --------------------------------------------------------------------------


def anchors_pd_Q(seed: int) -> list[tuple[int, int, bool, int]]:
    """Return [(rho, d, pd, Q)] for the whole orbit, in O(len) after the run.

    pd_i <=> B_i >= max_{j>i} B_j over ANCHORS only (L577(A): pd is an
    anchor-only record); Q_i = max(0, max_{j>i}[3 d_j - 2 rho_j] + 2 e_i)
    (L577(B) closed anchor form).
    """
    rho: list[int] = []
    dep: list[int] = []
    x, t, prev_even = seed, 0, True
    while True:
        if x & 1:
            if prev_even:
                # maximal odd run starts here; depth = v2(x+1) = run length
                u, d = x + 1, 0
                while not u & 1:
                    u >>= 1
                    d += 1
                rho.append(t)
                dep.append(d)
            prev_even = False
        else:
            prev_even = True
        if x == 1 and t > 0:
            break
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        t += 1
        if t > 100_000:
            raise RuntimeError(f"orbit too long for {seed}")

    n = len(rho)
    out: list[tuple[int, int, bool, int]] = [(0, 0, False, 0)] * n
    suffix = None                            # max over LATER anchors of 3d-2rho
    for i in range(n - 1, -1, -1):
        b = 3 * dep[i] - 2 * rho[i]
        pd = suffix is None or b >= suffix
        e = rho[i] + dep[i]
        # The orbit stops at its first arrival at 1, so the terminal
        # anchor's reported clearance 0 is 1 in truth (the next anchor of
        # the 1-2 cycle has depth 1 after a gap of 1) and immaterial for
        # V >= 1, where neither 0 nor 1 exceeds V.
        q = 0 if suffix is None else max(0, suffix + 2 * e)
        out[i] = (rho[i], dep[i], pd, q)
        suffix = b if suffix is None else max(suffix, b)
    return out


def score(seed: int, thresholds: list[int]) -> dict[int, dict[str, Any]]:
    rows = anchors_pd_Q(seed)
    pd = [r for r in rows if r[2]]
    bits = seed.bit_length()
    res: dict[int, dict[str, Any]] = {}
    for V in thresholds:
        k = 0
        while k < len(pd) and pd[k][3] > V:
            k += 1
        post = [r for r in pd[:k] if r[0] >= bits]
        res[V] = {
            "seed": seed,
            "bitlength": bits,
            "pd_anchors": len(pd),
            "compliant_prefix": k,
            "post_tape_compliant": len(post),
            "first_post_tape_clock": post[0][0] if post else None,
            "post_tape_depths": [r[1] for r in post],
            "post_tape_Qs": [r[3] for r in post],
        }
    return res


# --------------------------------------------------------------------------
# Leg A: the bounded sweep.
# --------------------------------------------------------------------------

SWEEP_LIMIT = 20000
SWEEP_THRESHOLDS = [1, 2, 3, 5, 7, 10]
# the recorded census this sweep must reproduce
EXPECTED_BEST = {1: (7, 17691), 2: (4, 2727), 3: (3, 5371),
                 5: (3, 8161), 7: (1, 111), 10: (0, None)}
EXPECTED_HIST = {
    1: {1: 346, 2: 204, 3: 45, 4: 10, 6: 1, 7: 1},
    2: {1: 234, 2: 124, 3: 23, 4: 5},
    3: {1: 201, 2: 76, 3: 14},
    5: {1: 78, 2: 19, 3: 2},
    7: {1: 15},
    10: {},
}
EXPECTED_FIRST2 = {1: 795, 2: 889, 3: 889, 5: 1915, 7: None, 10: None}


def leg_a() -> dict[str, Any]:
    print(f"A. whole-history sweep over odd seeds < {SWEEP_LIMIT}")
    best: dict[int, dict[str, Any]] = {}
    first2: dict[int, int | None] = dict.fromkeys(SWEEP_THRESHOLDS, None)
    hist: dict[int, dict[int, int]] = {V: {} for V in SWEEP_THRESHOLDS}
    for n in range(1, SWEEP_LIMIT, 2):
        for V, r in score(n, SWEEP_THRESHOLDS).items():
            k = r["post_tape_compliant"]
            if k:
                hist[V][k] = hist[V].get(k, 0) + 1
            cur = best.get(V)
            if cur is None or k > cur["post_tape_compliant"]:
                best[V] = r
            if k >= 2 and first2[V] is None:
                first2[V] = n
    for V in SWEEP_THRESHOLDS:
        k_exp, seed_exp = EXPECTED_BEST[V]
        got_k = best[V]["post_tape_compliant"]
        got_seed = best[V]["seed"] if got_k else None
        check(f"V={V}: best k={k_exp} at least seed {seed_exp}",
              got_k == k_exp and (k_exp == 0 or got_seed == seed_exp),
              f"got k={got_k} seed={got_seed}")
        check(f"V={V}: nonzero histogram reproduced",
              hist[V] == EXPECTED_HIST[V], f"{sorted(hist[V].items())}")
        check(f"V={V}: least seed with k>=2 is {EXPECTED_FIRST2[V]}",
              first2[V] == EXPECTED_FIRST2[V], f"got {first2[V]}")
    return {
        "limit": SWEEP_LIMIT,
        "best": {str(V): best[V] for V in SWEEP_THRESHOLDS},
        "histograms": {str(V): {str(k): c for k, c in sorted(hist[V].items())}
                       for V in SWEEP_THRESHOLDS},
        "least_seed_with_two": {str(V): first2[V] for V in SWEEP_THRESHOLDS},
    }


# --------------------------------------------------------------------------
# Leg B: the three named witnesses.
# --------------------------------------------------------------------------

WITNESSES = [
    # (seed, V, expected k, depths, Qs, first post-tape clock, bits)
    (1853211, 1, 13, [10, 3, 2, 5, 8, 6, 4, 4, 4, 4, 5, 3, 4],
     [5, 4, 3, 6, 14, 2, 10, 6, 6, 5, 7, 8, 3], 23, 21),
    (655961, 10, 2, [11, 5], [11, 19], 20, 20),
    (7429887, 12, 2, [10, 5], [13, 14], 28, 23),
]


def leg_b() -> list[dict[str, Any]]:
    print("B. the three named witnesses, verified from their full orbits")
    out = []
    for seed, V, k_exp, deps, qs, clock, bits in WITNESSES:
        r = score(seed, [V])[V]
        ok = (
            r["post_tape_compliant"] == k_exp
            and r["post_tape_depths"] == deps
            and r["post_tape_Qs"] == qs
            and r["first_post_tape_clock"] == clock
            and r["bitlength"] == bits
        )
        check(f"seed {seed} at V={V}: k={k_exp}, depths/Qs/clock/bits", ok,
              f"k={r['post_tape_compliant']} depths={r['post_tape_depths']} "
              f"Qs={r['post_tape_Qs']} clock={r['first_post_tape_clock']} "
              f"bits={r['bitlength']}")
        out.append(r)
    return out


# --------------------------------------------------------------------------
# Leg C: Proposition Delta, the exact deficit law.
# --------------------------------------------------------------------------


def cylinder_residue(word: list[int]) -> int:
    """L600's dictionary residue R_N = -C_N 3^{-O_N} mod 2^N."""
    C, O = 0, 0
    for k, w in enumerate(word):
        C = (3 if w else 1) * C + (w << k)
        O += w
    mod = 1 << len(word)
    return (-C * pow(pow(3, O, mod), -1, mod)) % mod


def leg_c() -> dict[str, Any]:
    print("C. Proposition Delta: the exact deficit law and its reconciliation")
    out: dict[str, Any] = {}
    for N in (12, 14):
        # full family: all words with w_0 = 1  <->  all odd residues mod 2^N
        cnt: dict[int, int] = {}
        cond: dict[int, int] = {}
        seen: set[int] = set()
        for value in range(0, 1 << N):
            word = [(value >> k) & 1 for k in range(N)]
            if word[0] != 1:
                continue
            R = cylinder_residue(word)
            seen.add(R)
            d = N - R.bit_length()
            cnt[d] = cnt.get(d, 0) + 1
            if word[N - 1] == 1:               # the conditioned sub-family
                cond[d] = cond.get(d, 0) + 1
        bij = len(seen) == 1 << (N - 1) and all(r % 2 == 1 for r in seen)
        law = all(
            sum(v for k, v in cnt.items() if k >= K) == 1 << (N - 1 - K)
            for K in range(0, N)
        )
        check(f"N={N}: word->residue is a bijection onto the odd residues",
              bij, f"{len(seen)} residues")
        check(f"N={N}: #(Delta >= K) = 2^(N-1-K) for every K", law,
              f"histogram {sorted(cnt.items())}")
        # reconciliation: conditioning on w_{N-1} = 1 as well (what a
        # value-in-[2^{N-1}, 2^N) enumeration sweeps) deviates from the law
        cond_size_ok = sum(cond.values()) == 1 << (N - 2)
        cond_deviates = any(
            sum(v for k, v in cond.items() if k >= K) != 1 << (N - 2 - K)
            for K in range(0, N - 1)
        )
        check(f"N={N}: the w_(N-1)=1 conditioned family (size 2^(N-2)) "
              f"deviates from the exact law",
              cond_size_ok and cond_deviates,
              f"conditioned histogram {sorted(cond.items())}")
        out[str(N)] = {
            "full_histogram": {str(k): v for k, v in sorted(cnt.items())},
            "conditioned_histogram": {str(k): v for k, v in sorted(cond.items())},
        }
    return out


def main() -> None:
    print("WHOLE-HISTORY WELD ESCAPE EVIDENCE")
    results = {
        "sweep": leg_a(),
        "witnesses": leg_b(),
        "proposition_delta": leg_c(),
    }
    results["failures"] = FAILURES
    results["status"] = "PASS" if not FAILURES else "FAIL"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "results.json").write_text(
        json.dumps(results, indent=2, sort_keys=True) + "\n"
    )
    if FAILURES:
        print(f"FAIL: {len(FAILURES)} check(s) failed: {FAILURES}")
        sys.exit(1)
    print("PASS: bounded whole-history sweep reproduced, the three named "
          "witnesses verified, Proposition Delta exact at N = 12 and 14 "
          "with the conditioned-family reconciliation")


if __name__ == "__main__":
    main()
