#!/usr/bin/env python3
"""Independent audit of the five-state base-3/2 halving realizer.

Written fresh as an independent implementation: it shares no code with the
derivation's driver `evidence/main.py` and imports nothing from the route's
probe utility. Every table is rebuilt from the *stated arithmetic law* and
compared against the *printed* tables of the derivation page
`../../derivation.md` (A2's matrix, T's terminal words), transcribed below as
the constants PRINTED_A2 and PRINTED_T; the page itself is not read.

Exit 0 means every named predicate V1--V7 passed and every mutation control
flipped the predicate it was designed to flip.  All arithmetic is exact.

V6 is new in this audit: the STRICT right-sequentiality claim (a deterministic
transducer with NO final output function), which the derivation left at
subsequentiality.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from fractions import Fraction
from pathlib import Path

R = Fraction(3, 2)
CARRIES = (0, 1, 2)
DIGITS = (0, 1, 2)


class Broken(AssertionError):
    def __init__(self, predicate: str, detail: str):
        self.predicate = predicate
        self.detail = detail
        super().__init__(f"{predicate}: {detail}")


def need(predicate: str, ok: bool, detail: str) -> None:
    if not ok:
        raise Broken(predicate, detail)


# --------------------------------------------------------------------------
# The numeration, from A1's stated recursion only.
# --------------------------------------------------------------------------
def canon(n: int) -> tuple[int, ...]:
    """LSD-first canonical base-3/2 word of n >= 0, by A1's recursion."""
    need("V0_INPUT", n >= 0, f"negative {n}")
    word: list[int] = []
    while n:
        a = (2 * n) % 3
        word.append(a)
        n = (2 * n - a) // 3
    return tuple(word)


def val(word) -> Fraction:
    """[u]_{3/2} = sum_j (a_j/2) r^j."""
    total = Fraction(0)
    p = Fraction(1)
    for a in word:
        total += Fraction(a, 2) * p
        p *= R
    return total


def in_L(word) -> bool:
    """True iff `word` is the canonical word of a nonnegative integer."""
    v = val(word)
    return v.denominator == 1 and canon(int(v)) == tuple(word)


# --------------------------------------------------------------------------
# The two transitions, from (D) verbatim.
# --------------------------------------------------------------------------
def dbl(c: int, a: int) -> tuple[int, int]:
    b = (2 * (a + c)) % 3
    num = 2 * c + 2 * a - b
    need("V1_LAW", num % 3 == 0, f"non-integral carry at double({c},{a})")
    return b, num // 3


def hlf(c: int, b: int) -> tuple[int, int]:
    a = (2 * b - c) % 3
    num = 2 * c + 2 * a - b
    need("V1_LAW", num % 3 == 0, f"non-integral carry at half({c},{b})")
    return a, num // 3


DOUBLE = {(c, a): dbl(c, a) for c in CARRIES for a in DIGITS}
HALF = {(c, b): hlf(c, b) for c in CARRIES for b in DIGITS}

# The carry matrix as PRINTED in the derivation page, A2 (rows c, columns a).
PRINTED_A2 = ((0, 0, 1), (0, 1, 2), (1, 2, 2))
# The terminal words as PRINTED in (T).
PRINTED_T = {0: (), 1: (2,), 2: (1, 2)}


def sample_set(seed: int) -> list[int]:
    """Structured + random integers well past the attack's exhaustive bound."""
    rng = random.Random(seed)
    pool: list[int] = []
    for j in range(1, 61):
        pool += [3**j, 2 * 3**j, 3**j - 1, 3**j + 1]  # long canonical zero runs
    pool += [2**k for k in range(1, 200)]
    pool += [2**k - 1 for k in range(1, 200)]
    for bits in (64, 128, 256, 512, 1024):
        pool += [rng.getrandbits(bits) | 1 for _ in range(20)]

    def T(x: int) -> int:
        return x // 2 if x % 2 == 0 else (3 * x + 1) // 2

    for seed_x in (27, 703, 26623, 2**300 + 27, 2**500 + 703):
        x = seed_x
        for _ in range(400):
            pool.append(x)
            x = T(x)
    return sorted({p for p in pool if p > 0})


# --------------------------------------------------------------------------
# V1: the printed tables are the arithmetic law's tables.
# --------------------------------------------------------------------------
def v1_printed_tables(double=DOUBLE, half=HALF, printed=PRINTED_A2, terminal=PRINTED_T) -> dict:
    for c in CARRIES:
        for a in DIGITS:
            b, cp = double[c, a]
            need("V1_LAW", 3 * cp + b == 2 * (a + c), f"(3) fails at c={c}, a={a}")
            need("V1_LAW", b in DIGITS and cp in CARRIES, f"range at c={c}, a={a}")
            need(
                "V1_LAW",
                cp == printed[c][a],
                f"printed A2 matrix disagrees at c={c}, a={a}: law {cp}, printed {printed[c][a]}",
            )
    for c in CARRIES:
        need("V1_LAW", terminal[c] == canon(c), f"printed (T) disagrees at c={c}: {terminal[c]}")
    reached, frontier = {0}, [0]
    while frontier:
        c = frontier.pop()
        for a in DIGITS:
            nxt = double[c, a][1]
            if nxt not in reached:
                reached.add(nxt)
                frontier.append(nxt)
    need("V1_LAW", reached == set(CARRIES), f"reachable carries {sorted(reached)}")
    for c in CARRIES:
        for a in DIGITS:
            b, cp = double[c, a]
            need("V1_LAW", half[c, b] == (a, cp), f"inversion fails at c={c}, a={a}")
    return {"transitions": len(double), "reachable_carries": sorted(reached), "inverted_cases": 9}


# --------------------------------------------------------------------------
# V2: Lemma A on every tested n, with the invariant checked at every position.
# --------------------------------------------------------------------------
def forward_run(n: int, double=DOUBLE) -> tuple[tuple[int, ...], int]:
    c = 0
    out: list[int] = []
    for a in canon(n):
        b, c = double[c, a]
        out.append(b)
    return tuple(out), c


def v2_doubling(ns, double=DOUBLE) -> dict:
    offsets: dict[int, int] = {}
    for n in ns:
        w = canon(n)
        c, Nk, Np = 0, n, 2 * n
        emitted: list[int] = []
        for k, a in enumerate(w):
            need("V2_DOUBLING", Np == 2 * Nk + c, f"invariant broken n={n} k={k}")
            need("V2_DOUBLING", a == (2 * Nk) % 3, f"digit mismatch n={n} k={k}")
            b, c = double[c, a]
            need("V2_DOUBLING", b == (2 * Np) % 3, f"emitted digit not canonical n={n} k={k}")
            emitted.append(b)
            Nk, Np = (2 * Nk - a) // 3, (2 * Np - b) // 3
        need("V2_DOUBLING", Nk == 0, f"main run did not exhaust n={n}")
        need("V2_DOUBLING", Np == c, f"(6) fails n={n}: N'_m={Np}, c_m={c}")
        if n > 0:
            need("V2_DOUBLING", c in (1, 2), f"terminal carry {c} outside {{1,2}} at n={n}")
        whole = tuple(emitted) + canon(c)
        need("V2_DOUBLING", whole == canon(2 * n), f"word mismatch n={n}: {whole} vs {canon(2*n)}")
        need("V2_DOUBLING", whole == () or whole[-1] != 0, f"output not trimmed n={n}")
        offsets[len(canon(c))] = offsets.get(len(canon(c)), 0) + 1
    return {"tested": len(ns), "offset_histogram": dict(sorted(offsets.items()))}


# --------------------------------------------------------------------------
# V3: Lemma B -- exactly one accepting split with output in L, and odd exclusion.
# --------------------------------------------------------------------------
def raw_splits(word, half=HALF, terminal=PRINTED_T) -> list[tuple[int, tuple[int, ...]]]:
    """Every accepting split of the RAW five-state relation (no L-restriction)."""
    c = 0
    out: list[int] = []
    hits: list[tuple[int, tuple[int, ...]]] = []
    for k in range(len(word) + 1):
        if tuple(word[k:]) == terminal[c]:
            hits.append((k, tuple(out)))
        if k < len(word):
            a, c = half[c, word[k]]
            out.append(a)
    return hits


def v3_lemma_b(ns, max_odd: int, half=HALF) -> dict:
    raw_total = 0
    for n in ns:
        inp = canon(2 * n)
        hits = raw_splits(inp, half)
        raw_total += len(hits)
        for _, out in hits:
            need("V3_LEMMA_B", val(inp) == 2 * val(out), f"value identity fails n={n}")
        good = [(k, o) for k, o in hits if in_L(o)]
        need("V3_LEMMA_B", len(good) == 1, f"n={n}: L-outputs {good}")
        k, out = good[0]
        need("V3_LEMMA_B", out == canon(n), f"n={n}: output {out}")
        need("V3_LEMMA_B", k == len(canon(n)), f"n={n}: split at {k}")
    odd_acc = 0
    for m in range(1, max_odd + 1, 2):
        inp = canon(m)
        for _, out in raw_splits(inp, half):
            odd_acc += 1
            q = val(out)
            need("V3_LEMMA_B", q == Fraction(m, 2), f"odd N'={m}: half value {q}")
            need("V3_LEMMA_B", q.denominator == 2, f"odd N'={m}: integral output {q}")
            need("V3_LEMMA_B", not in_L(out), f"odd N'={m}: output {out} lies in L")
    return {
        "even_inputs": len(ns),
        "raw_splits_seen": raw_total,
        "odd_inputs": (max_odd + 1) // 2,
        "odd_raw_acceptances": odd_acc,
    }


# --------------------------------------------------------------------------
# V4: canonical = trimmed with integer value (exhaustive over short words).
# --------------------------------------------------------------------------
def v4_trimmed_uniqueness(max_len: int) -> dict:
    integer_valued = 0
    for length in range(1, max_len + 1):
        for code in range(3**length):
            word, rest = [], code
            for _ in range(length):
                word.append(rest % 3)
                rest //= 3
            if word[-1] == 0:
                continue  # not trimmed
            v = val(tuple(word))
            if v.denominator != 1:
                continue
            integer_valued += 1
            need(
                "V4_UNIQUENESS",
                canon(int(v)) == tuple(word),
                f"trimmed integer-valued word {tuple(word)} is not canonical for {int(v)}",
            )
    return {"words_scanned": sum(3**k for k in range(1, max_len + 1)), "integer_valued_trimmed": integer_valued}


# --------------------------------------------------------------------------
# V5: the offset is exactly len<c_m>, and (10)'s two-sided bounds hold.
# --------------------------------------------------------------------------
def v5_offsets(ns) -> dict:
    seen: dict[int, int] = {}
    for n in ns:
        m = len(canon(n))
        gap = len(canon(2 * n)) - m
        _, cm = forward_run(n)
        need("V5_OFFSET", gap == len(canon(cm)), f"n={n}: gap {gap} != len<c_m>={len(canon(cm))}")
        need("V5_OFFSET", gap in (1, 2), f"n={n}: gap {gap}")
        need("V5_OFFSET", R ** (m - 1) <= n, f"n={n}: lower bound (10)")
        need("V5_OFFSET", n <= 2 * R**m - 2, f"n={n}: upper bound (10)")
        seen[gap] = seen.get(gap, 0) + 1
    need("V5_OFFSET", set(seen) == {1, 2}, f"both offsets not attained: {seen}")
    return {"gap_counts": dict(sorted(seen.items()))}


# --------------------------------------------------------------------------
# V6 (new): STRICT right-sequentiality -- no final output function.
# --------------------------------------------------------------------------
def sequential_run(word, cap: int = 2, half=HALF) -> tuple[tuple[int, ...], int, int]:
    """Deterministic transducer, state (carry, pending-zero count z <= cap).

    On input digit b: (a, c') = half(c, b).  If a != 0 emit 0^z a and set z = 0;
    else z += 1 and, if z > cap, emit one 0 and set z = cap.  At end of input
    NOTHING is emitted: there is no final output function.  Returns the emitted
    word, the final carry, and the maximum z reached.
    """
    c, z, zmax = 0, 0, 0
    out: list[int] = []
    for b in word:
        a, c = half[c, b]
        if a != 0:
            out.extend([0] * z)
            out.append(a)
            z = 0
        else:
            z += 1
            if z > cap:
                out.append(0)
                z = cap
        zmax = max(zmax, z)
    return tuple(out), c, zmax


def uncapped_pending(word, half=HALF) -> int:
    """Max pending zeros of the naive (no-cap) withholding machine."""
    c, z, zmax = 0, 0, 0
    for b in word:
        a, c = half[c, b]
        z = 0 if a != 0 else z + 1
        zmax = max(zmax, z)
    return zmax


def v6_strict_sequentiality(ns, cap: int = 2) -> dict:
    zmax_all, worst = 0, None
    for n in ns:
        emitted, c, zmax = sequential_run(canon(2 * n), cap)
        need("V6_SEQUENTIAL", emitted == canon(n), f"n={n}: emitted {emitted} != <n>")
        need("V6_SEQUENTIAL", c == 0, f"n={n}: final carry {c}")
        need("V6_SEQUENTIAL", zmax <= cap, f"n={n}: pending {zmax} > cap {cap}")
        if zmax > zmax_all:
            zmax_all, worst = zmax, n
    # The delay lower bound: offset 2 is attained, so >= 2 symbols must be
    # withheld at end of input.  Exhibited, not assumed.
    witness = next(n for n in ns if len(canon(2 * n)) - len(canon(n)) == 2)
    need(
        "V6_SEQUENTIAL",
        len(canon(2 * witness)) - len(canon(witness)) == 2,
        f"delay witness {witness} lost its offset",
    )
    # Why the cap is needed for finite-stateness: the naive machine's pending
    # counter is unbounded on canonical words with long zero runs.
    long_run = 3**40
    naive = uncapped_pending(canon(2 * long_run))
    need("V6_SEQUENTIAL", naive >= 40, f"expected an unbounded-pending witness, got {naive}")
    return {
        "tested": len(ns),
        "states": 3 * (cap + 1),
        "cap": cap,
        "max_pending_observed": zmax_all,
        "max_pending_at_n": worst,
        "delay_lower_bound_witness": witness,
        "uncapped_pending_at_3_pow_40": naive,
        "final_output_function": "none",
    }


# --------------------------------------------------------------------------
# V7: mutation controls -- every leg must flip a NAMED predicate.
# --------------------------------------------------------------------------
def mutation_controls(small_ns) -> list[dict]:
    def m1():  # printed A2 matrix contradicted by the law
        bad = ((0, 0, 1), (0, 1, 2), (1, 2, 1))
        v1_printed_tables(printed=bad)

    def m2():  # carry update shifted by one on a single transition
        bad = dict(DOUBLE)
        b, cp = bad[1, 2]
        bad[1, 2] = (b, cp - 1)
        v1_printed_tables(double=bad)

    def m3():  # terminal word (T) mutated
        bad = dict(PRINTED_T)
        bad[2] = (2, 1)
        v1_printed_tables(terminal=bad)

    def m4():  # emitted digit wrong => Lemma A word mismatch
        bad = dict(DOUBLE)
        b, cp = bad[0, 0]
        bad[0, 0] = ((b + 1) % 3, cp)
        v2_doubling(small_ns, double=bad)

    def m5():  # inverse transition perturbed => Lemma B breaks
        bad = dict(HALF)
        a, cp = bad[0, 2]
        bad[0, 2] = ((a + 1) % 3, cp)
        v3_lemma_b(small_ns, 101, half=bad)

    def m6():  # trimmed-uniqueness predicate armed against a false canon
        v4_trimmed_uniqueness_mutated(6)

    def m7():  # delay cap 1 is not enough: strict sequentiality fails
        v6_strict_sequentiality(small_ns, cap=1)

    def m8():  # cap 0 (emit the raw run) fails too
        v6_strict_sequentiality(small_ns, cap=0)

    legs = [
        ("M1_printed_carry_matrix", "V1_LAW", m1),
        ("M2_carry_update_shift", "V1_LAW", m2),
        ("M3_terminal_word", "V1_LAW", m3),
        ("M4_emitted_digit", "V2_DOUBLING", m4),
        ("M5_inverse_transition", "V3_LEMMA_B", m5),
        ("M6_canonical_identification", "V4_UNIQUENESS", m6),
        ("M7_delay_cap_one", "V6_SEQUENTIAL", m7),
        ("M8_delay_cap_zero", "V6_SEQUENTIAL", m8),
    ]
    receipts: list[dict] = []
    for name, expected, run in legs:
        observed, detail = None, ""
        try:
            run()
        except Broken as exc:
            observed, detail = exc.predicate, exc.detail
        need("V7_MUTATION", observed is not None, f"{name}: mutation did not fail any predicate")
        need(
            "V7_MUTATION",
            observed == expected,
            f"{name}: flipped {observed!r}, expected {expected!r} ({detail})",
        )
        receipts.append({"name": name, "expected": expected, "observed": observed, "detail": detail})
    return receipts


def v4_trimmed_uniqueness_mutated(max_len: int) -> None:
    """V4 with a deliberately wrong canonical map, to prove V4 can fail."""
    for length in range(1, max_len + 1):
        for code in range(3**length):
            word, rest = [], code
            for _ in range(length):
                word.append(rest % 3)
                rest //= 3
            if word[-1] == 0:
                continue
            v = val(tuple(word))
            if v.denominator != 1:
                continue
            wrong = canon(int(v) + 1)  # mutated identification
            need(
                "V4_UNIQUENESS",
                wrong == tuple(word),
                f"trimmed integer-valued word {tuple(word)} is not canonical for {int(v)}",
            )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-n", type=int, default=200000)
    ap.add_argument("--max-odd", type=int, default=200001)
    ap.add_argument("--word-len", type=int, default=13)
    ap.add_argument("--seed", type=int, default=20260731)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--quick", action="store_true")
    args = ap.parse_args()
    if args.quick:
        args.max_n, args.max_odd, args.word_len = 2000, 2001, 9
    args.out_dir.mkdir(parents=True, exist_ok=True)

    exhaustive = list(range(0, args.max_n + 1))
    structured = sample_set(args.seed)
    every = exhaustive + structured
    report: dict = {}
    try:
        report["V1_LAW"] = v1_printed_tables()
        report["V2_DOUBLING"] = v2_doubling(every)
        report["V3_LEMMA_B"] = v3_lemma_b(every, args.max_odd)
        report["V4_UNIQUENESS"] = v4_trimmed_uniqueness(args.word_len)
        report["V5_OFFSET"] = v5_offsets([n for n in every if n > 0])
        report["V6_SEQUENTIAL"] = v6_strict_sequentiality([n for n in every if n > 0])
        report["V7_MUTATION"] = mutation_controls(list(range(0, 200)))
        report["status"] = "PASS"
        code = 0
    except Broken as exc:
        report["status"] = "FAIL"
        report["error"] = str(exc)
        code = 1
    report["bounds"] = {
        "exhaustive_n": [0, args.max_n],
        "exhaustive_odd": args.max_odd,
        "structured_sample": len(structured),
        "largest_structured": max(structured),
        "word_len_exhaustive": args.word_len,
        "seed": args.seed,
    }
    report["python"] = sys.version
    (args.out_dir / "audit_report.json").write_text(json.dumps(report, indent=2, sort_keys=True, default=str) + "\n")
    print(f"STATUS={report['status']}")
    for key in ("V1_LAW", "V2_DOUBLING", "V3_LEMMA_B", "V4_UNIQUENESS", "V5_OFFSET", "V6_SEQUENTIAL"):
        if key in report:
            print(f"{key}=PASS {report[key]}")
    for receipt in report.get("V7_MUTATION", []):
        print(f"{receipt['name']}=FLIPPED {receipt['observed']} :: {receipt['detail'][:90]}")
    print(f"BOUNDS={report['bounds']}")
    if report["status"] == "FAIL":
        print(f"ERROR={report['error']}")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
