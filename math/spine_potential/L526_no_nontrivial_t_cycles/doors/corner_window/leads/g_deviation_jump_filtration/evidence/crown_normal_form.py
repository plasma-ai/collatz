#!/usr/bin/env python3
"""121.2 ATTACK evidence: crown classification and telescope obstruction.

Re-run from the worktree root:

  python3 .fractal/main.collatz.g0.r3_pushforward/tmp/attack/main.py [OUTDIR]

The driver is Python-stdlib only.  It exhausts all admissible words at the 62
cells (K < A < 2K, gcd(A,K)=1, A<=20, |2^A-3^K|>1), computes rather than
installs every verdict, and writes report.json only below OUTDIR.  With no
argument OUTDIR defaults to output/ beside this file.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction as F
import itertools
import json
import math
from pathlib import Path
import sys


STAMP = "121.2"
LO = F(2) - F(1, 10**22)
HI = F(767, 125)

checks: list[dict] = []
failures = 0


def check(name: str, cond: bool, detail="") -> None:
    global failures
    ok = bool(cond)
    failures += int(not ok)
    row = {"name": name, "ok": ok, "detail": detail}
    checks.append(row)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))


def p2(d: int) -> F:
    return F(2**d) if d >= 0 else F(1, 2**(-d))


def rho(word, base=3) -> int:
    k = len(word)
    return sum(base ** (k - 1 - s) * 2 ** q for s, q in enumerate(word))


class Cell:
    """The standard coordinate for one coprime slope cell."""

    def __init__(self, a: int, k: int, base: int = 3):
        assert math.gcd(a, k) == 1 and k < a < 2 * k
        self.a, self.k, self.base = a, k, base
        self.alpha, self.beta = a - k, 2 * k - a
        self.t = a - k - 1
        self.n = abs(2**a - base**k)
        self.E = [(s * a + self.t) // k for s in range(k)]
        self.m = [k - 1 - ((s * a + self.t) % k) for s in range(k)]
        self.s_of_m = {m: s for s, m in enumerate(self.m)}

    def dev(self, word) -> tuple[int, ...]:
        delta = [word[s] - self.E[s] for s in range(self.k)]
        return tuple(delta[self.s_of_m[m]] for m in range(self.k))

    def word(self, d) -> tuple[int, ...]:
        return tuple(self.E[s] + d[self.m[s]] for s in range(self.k))

    def admissible(self, word) -> bool:
        return (len(word) == self.k and word[0] >= 0 and word[-1] < self.a
                and all(word[s] < word[s + 1] for s in range(self.k - 1)))

    def sigma(self, m: int) -> int:
        return (m - self.alpha) % self.k


def satisfies_C(C: Cell, d) -> bool:
    if len(d) != C.k or d[C.beta] < 0 or d[0] > 1:
        return False
    if any(d[m - C.alpha] < d[m] for m in range(C.alpha, C.k)):
        return False
    if any(d[m + C.beta] < d[m] - 1 for m in range(C.alpha)):
        return False
    return True


def crown_data(d):
    U = {m for m, x in enumerate(d) if x >= 0}
    labels = {m: d[m] for m in U}
    E = sum(2 ** labels[m] for m in U)
    sig = tuple(sum(x == j for x in d) for j in range(3))
    return U, labels, E, sig


def crown_core(C: Cell, d) -> bool:
    """Local crown implications of C1--C3 (valid at every slope cell)."""
    U, labels, _, _ = crown_data(d)
    if C.beta not in U or (0 in U and labels[0] > 1):
        return False
    for m in U:
        if m >= C.alpha:
            if m - C.alpha not in U or labels[m - C.alpha] < labels[m]:
                return False
        elif labels[m] >= 1:
            v = m + C.beta
            if v not in U or labels[v] < labels[m] - 1:
                return False
    return True


def position_form(C: Cell, d, require_binary: bool = True) -> bool:
    """The R sqcup (alpha+T) normal form when 2 alpha > K.

    ``require_binary`` selects the actual-corridor specialization.  With it
    false the same parameterization checks arbitrary nonnegative crown levels,
    as needed to contain all eleven twin closures honestly.
    """
    if not (2 * C.alpha > C.k):
        return False
    U, labels, _, _ = crown_data(d)
    if not U or (require_binary and max(labels.values()) > 1):
        return False
    R = {m for m in U if m < C.alpha}
    T = {m - C.alpha for m in U if m >= C.alpha}
    if U != R | {C.alpha + t for t in T}:
        return False
    if not (T <= set(range(C.beta)) and T <= R and C.beta in R):
        return False
    if any(labels[t] < labels[C.alpha + t] for t in T):
        return False
    delta = C.alpha - C.beta
    for r in R:
        if labels[r] < 1:
            continue
        if r < delta:
            target = r + C.beta
            if target not in R or labels[target] < labels[r] - 1:
                return False
        else:
            root = r - delta
            target = C.alpha + root
            if root not in T or labels[target] < labels[r] - 1:
                return False
    return True


def sigma_runs(C: Cell, d) -> int:
    U, _, _, _ = crown_data(d)
    return sum(1 for m in U if C.sigma(m) not in U)


def minimal_extension(C: Cell, d):
    """Pointwise-minimal valley extension for d's prescribed crown."""
    U, labels, _, _ = crown_data(d)
    if C.beta not in U:
        return None
    out = [None] * C.k
    out[C.beta] = labels[C.beta]
    u = C.beta
    for _ in range(C.k - 1):
        v = C.sigma(u)
        eps = int(u < C.alpha)
        forced = out[u] - eps
        if v in U:
            if labels[v] < forced:
                return None
            out[v] = labels[v]
        else:
            out[v] = forced
            if out[v] >= 0:
                return None
        u = v
    # Closing edge back to beta.
    if labels[C.beta] < out[u] - int(u < C.alpha):
        return None
    return tuple(out)


def cell_min_cap(k: int) -> int:
    """Largest integer e for which k*2^e < HI (the cell's own min cap)."""
    vals = [e for e in range(-100, 10) if k * p2(e) < HI]
    assert vals
    return max(vals)


CELLS = [(a, k) for a in range(3, 21) for k in range(2, a)
         if math.gcd(a, k) == 1 and k < a < 2 * k
         and abs(2**a - 3**k) > 1]

CORNER_SIGNATURES = {
    (1, 0),
    (2, 0),
    (3, 0), (1, 1),
    (4, 0), (2, 1),
}

# What the finite 62-cell battery actually attains under the normalized mass
# slab.  Seven E=5/E=6 rows are explicitly analogue-only; the deep-arc theorem
# eliminates them at the actual corner.
BATTERY_SIGNATURES = CORNER_SIGNATURES | {
    (5, 0), (3, 1), (1, 2),
    (6, 0), (4, 1), (2, 2), (0, 3),
}


report = {
    "stamp": STAMP,
    "outcome_scope": "candidate proof awaiting adversarial audit",
    "cells": CELLS,
}

print("=== Leg A: exhaustive analogue crown battery ===")
check("requested cell list has exactly 62 cells", len(CELLS) == 62,
      f"cells={len(CELLS)}")

word_count = 0
corridor_count = 0
bad_C = bad_core = bad_tail = bad_min = 0
bad_pos = bad_minext = 0
pos_tested = minext_tested = 0
sig_counts = Counter()
sig_cells = defaultdict(set)
sig_examples = {}
run_counts = Counter()
structure_seed = None

for a, k in CELLS:
    C = Cell(a, k)
    emin = cell_min_cap(k)
    for word in itertools.combinations(range(a), k):
        word_count += 1
        d = C.dev(word)
        if not satisfies_C(C, d):
            bad_C += 1
        if not crown_core(C, d):
            bad_core += 1
        M = sum(p2(x) for x in d)
        if not (LO < M < HI):
            continue
        corridor_count += 1
        U, labels, E, sig3 = crown_data(d)
        # All observed nonnegative levels are 0 or 1; retain the explicit test.
        if any(j >= 2 and n for j, n in enumerate(sig3)):
            bad_tail += 1
        sig = (sig3[0], sig3[1])
        sig_counts[sig] += 1
        sig_cells[sig].add((a, k))
        sig_examples.setdefault(sig, {"cell": [a, k], "word": list(word),
                                      "d": list(d), "mass": str(M)})
        if min(d) > emin:
            bad_min += 1
        # Each cell's own tail caps, derived directly from its own mass.
        for j in range(0, 4):
            if sum(x >= j for x in d) * (2**j) >= HI:
                bad_tail += 1
        if 2 * C.alpha > C.k and max(labels.values()) <= 1:
            pos_tested += 1
            if not position_form(C, d):
                bad_pos += 1
            run_counts[(E, sigma_runs(C, d))] += 1
            dm = minimal_extension(C, d)
            minext_tested += 1
            if (dm is None or crown_data(dm)[0] != U
                    or any(d[m] < dm[m] for m in range(k))
                    or sum(p2(x) for x in dm) > M):
                bad_minext += 1
            if structure_seed is None and len(U) >= 1:
                structure_seed = (C, d)

check("C1-C3 hold on every enumerated admissible word", bad_C == 0,
      f"words={word_count} violations={bad_C}")
check("local crown implications hold on every enumerated word", bad_core == 0,
      f"violations={bad_core}")
check("each normalized-corridor word obeys its cell's own min/tail caps",
      bad_min == 0 and bad_tail == 0,
      f"corridor_words={corridor_count} min_bad={bad_min} tail_bad={bad_tail}")
check("R,T position normal form holds at every 2alpha>K corridor instance",
      bad_pos == 0, f"tested={pos_tested} violations={bad_pos}")
check("minimal extension is same-crown, pointwise minimal, and no heavier",
      bad_minext == 0, f"tested={minext_tested} violations={bad_minext}")

observed = set(sig_counts)
check("62-cell crown-signature list is exhaustive and exactly attained",
      observed == BATTERY_SIGNATURES,
      f"observed={sorted(observed)} expected={sorted(BATTERY_SIGNATURES)}")
check("every one of the six corner signatures is attained in the analogue battery",
      CORNER_SIGNATURES <= observed,
      f"corner_rows_seen={len(CORNER_SIGNATURES & observed)}")

# Verdict-flipping control 1: mutate the classification list through the same
# set-comparison path.  Removing an actually attained row must be detected.
def classification_diff(candidate):
    return {"unexpected": sorted(observed - candidate),
            "missing": sorted(candidate - observed)}


real_class_diff = classification_diff(BATTERY_SIGNATURES)
mutated_list = set(BATTERY_SIGNATURES)
mutated_list.remove((1, 0))
mutated_class_diff = classification_diff(mutated_list)
check("classification mutation control is silent on real list and fires on deletion",
      real_class_diff == {"unexpected": [], "missing": []}
      and bool(mutated_class_diff["unexpected"] or mutated_class_diff["missing"]),
      f"real={real_class_diff} mutated={mutated_class_diff}")

# Verdict-flipping control 3: an unrelated same-size crown is rejected by the
# same R,T predicate.  Move all crown labels to roots beginning at zero; search
# deterministically until a false profile is found.
assert structure_seed is not None
SC, sd = structure_seed
sU, slabels, _, _ = crown_data(sd)
blind = list(sd)
for m in sU:
    blind[m] = -1
replacement = list(range(len(sU)))
for m, lev in zip(replacement, sorted(slabels.values(), reverse=True)):
    blind[m] = lev
blind_ok = position_form(SC, blind)
# If the first deterministic relocation accidentally respects the form, force
# beta out while preserving cardinality and levels.
if blind_ok:
    blind = list(sd)
    levels = sorted(slabels.values(), reverse=True)
    for m in sU:
        blind[m] = -1
    replacement = [m for m in range(SC.k) if m != SC.beta][:len(levels)]
    for m, lev in zip(replacement, levels):
        blind[m] = lev
    blind_ok = position_form(SC, blind)
check("structure-blind same-size crown control: real accepted, relocation rejected",
      position_form(SC, sd) and len(crown_data(blind)[0]) == len(sU) and not blind_ok,
      f"cell={(SC.a, SC.k)} size={len(sU)} relocated={sorted(crown_data(blind)[0])}")

report["analogue_battery"] = {
    "cells": len(CELLS),
    "words": word_count,
    "corridor_words": corridor_count,
    "signature_counts": {str(k): v for k, v in sorted(sig_counts.items())},
    "signature_first_examples": {str(k): v for k, v in sorted(sig_examples.items())},
    "analogue_only_rows": sorted(BATTERY_SIGNATURES - CORNER_SIGNATURES),
    "position_instances": pos_tested,
    "minimal_extension_instances": minext_tested,
    "run_counts": {str(k): v for k, v in sorted(run_counts.items())},
    "classification_control": {"real": real_class_diff,
                               "mutated": mutated_class_diff},
    "structure_blind_control": {
        "cell": [SC.a, SC.k], "real_crown": sorted(sU),
        "relocated_crown": sorted(crown_data(blind)[0]),
        "real_accepted": position_form(SC, sd), "relocated_accepted": blind_ok,
    },
}


print("\n=== Actual-corner symbolic inequalities ===")
A = 325919355854421968365
K = 205632218873398596256
ALPHA = A - K
BETA = 2 * K - A
corner_arith = {
    "A": A, "K": K, "alpha": ALPHA, "beta": BETA,
    "2alpha-K": 2 * ALPHA - K,
    "2beta-alpha": 2 * BETA - ALPHA,
    "3beta-2alpha": 3 * BETA - 2 * ALPHA,
}
check("corner rotation inequalities are exact and positive",
      all(corner_arith[x] > 0 for x in
          ("2alpha-K", "2beta-alpha", "3beta-2alpha")),
      str(corner_arith))

deep_r = (ALPHA - 6) // 6
deep_lower = F(11, 8) - F(1, 2**75)
check("coarse six-site pigeonhole leaves a valley arc with >75 long sources",
      deep_r > 75, f"floor((alpha-6)/6)={deep_r}")
check("deep-arc mass kills every crown mass E>=5",
      F(5) + deep_lower > HI,
      f"5+11/8-2^-75 - 767/125 = {F(5)+deep_lower-HI}")
check("E=4 and three crown runs violate the mass ceiling",
      F(4) + deep_lower + 1 > HI,
      f"4+11/8-2^-75+1 - 767/125 = {F(4)+deep_lower+1-HI}")
check("six-row list is exactly the integer solution set E=n0+2n1<=4, n0>=1",
      {(n0, n1) for n0 in range(1, 5) for n1 in range(0, 3)
       if n0 + 2 * n1 <= 4} == CORNER_SIGNATURES)
check("baseline lower-tail comparison is on the required side",
      ALPHA > 75 and F(1, 2**74) < F(1, 10**22))
check("tail mass bound uses the certified exact bit size K<2^68",
      K < 2**68 and F(4) + F(1, 2**82) < HI)

report["corner_symbolic"] = {
    **corner_arith,
    "deep_arc_floor": deep_r,
    "deep_valley_lower": str(deep_lower),
    "corner_signatures": sorted(CORNER_SIGNATURES),
    "E4_max_sigma_runs": 2,
    "valley_intervals": {
        str(E): {"lower": str(deep_lower), "upper": str(HI - E)}
        for E in range(1, 5)
    },
}


print("\n=== Twin and translated-target controls ===")
T = Cell(11, 7)
twin_words = [w for w in itertools.combinations(range(11), 7)
              if rho(w) % T.n == 0]
twin_rows = []
for w in twin_words:
    d = T.dev(w)
    U, labels, E, sig3 = crown_data(d)
    M = sum(p2(x) for x in d)
    twin_rows.append({
        "word": list(w), "d": list(d), "mass": str(M), "E": E,
        "signature": list(sig3), "crown": sorted(U),
        "core_ok": crown_core(T, d),
        "position_ok": position_form(T, d, require_binary=False),
        "in_normalized_corridor": LO < M < HI,
    })
check("twin duty: all eleven true closures detected and structurally contained",
      len(twin_rows) == 11 and all(r["core_ok"] and r["position_ok"] for r in twin_rows),
      f"closures={len(twin_rows)} normalized_corridor={sum(r['in_normalized_corridor'] for r in twin_rows)}")

# Perturb one twin crown while preserving its size: remove beta, plant the same
# label at the first available non-beta site.  The containment predicate fires.
td = list(T.dev(twin_words[0]))
tU, tlab, _, _ = crown_data(td)
assert T.beta in tU
level = td[T.beta]
td[T.beta] = -1
plant = next(m for m in range(T.k) if m not in tU and m != T.beta)
td[plant] = level
twin_mutant_fires = not crown_core(T, td)
check("twin containment control fires on same-size crown mutation",
      len(crown_data(td)[0]) == len(tU) and twin_mutant_fires,
      f"real={sorted(tU)} mutant={sorted(crown_data(td)[0])}")

def target_failures(words, target):
    return sum((rho(w) % T.n) != target for w in words)


target0_fail = target_failures(twin_words, 0)
target1_fail = target_failures(twin_words, 1)
translated_words = [w for w in itertools.combinations(range(11), 7)
                    if rho(w) % T.n == 1]
translated_at1_fail = target_failures(translated_words, 1)
translated_at0_fail = target_failures(translated_words, 0)
check("translated-target control: both t=0 and inhabited t=1 detectors flip",
      target0_fail == 0 and target1_fail == len(twin_words)
      and len(translated_words) > 0 and translated_at1_fail == 0
      and translated_at0_fail == len(translated_words),
      f"closures={len(twin_words)} t0_as_t1_fail={target1_fail}; "
      f"translated_hits={len(translated_words)} t1_fail={translated_at1_fail} "
      f"t1_as_t0_fail={translated_at0_fail}")
report["twin"] = {
    "N": T.n, "rows": twin_rows,
    "same_size_mutation": {"real": sorted(tU),
                           "mutant": sorted(crown_data(td)[0]),
                           "fired": twin_mutant_fires},
    "translation_control": {"t0_failures": target0_fail,
                            "t0_words_as_t1_failures": target1_fail,
                            "translated_target": 1,
                            "translated_hits": [list(w) for w in translated_words],
                            "t1_failures": translated_at1_fail,
                            "t1_words_as_t0_failures": translated_at0_fail},
}


print("\n=== Leg B: universal unit-gap telescope ===")

def construct_family(a: int, k: int, n: int, buffer: int):
    C = Cell(a, k)
    al = C.alpha
    D = n + buffer
    L = [((s + 1) * al - 1) // k for s in range(k)]
    s0 = next(s for s, x in enumerate(L) if x >= D)
    r = [min(n, max(0, s - s0 + 1)) for s in range(k)]
    q = tuple(s + r[s] for s in range(k))
    d = C.dev(q)
    splits = [s for s in range(k - 1) if q[s + 1] - q[s] != 1]
    terms = [3 ** (k - 1 - s) * 2 ** q[s] for s in range(k)]
    direct = sum(terms)
    middle = sum(2 * terms[s] for s in splits)
    telescope = 3**k - 2 ** (q[-1] + 1) + middle
    monomial_keys = [(0, k, 1)] + [
        (q[s] + 1, k - 1 - s, 1) for s in splits
    ] + [(q[-1] + 1, 0, -1)]
    return {
        "cell": C, "n": n, "buffer": buffer, "D": D, "s0": s0,
        "q": q, "d": d, "L": L, "splits": splits,
        "direct": direct, "telescope": telescope, "terms": terms,
        "keys": monomial_keys,
    }


synthetic_rows = []
synthetic_objects = []
for n in (1, 2, 5, 13):
    obj = construct_family(160, 101, n, 20)
    synthetic_objects.append(obj)
    C = obj["cell"]
    M = sum(p2(x) for x in obj["d"])
    U, labels, E, sig3 = crown_data(obj["d"])
    row = {
        "cell": [C.a, C.k], "n": n, "s0": obj["s0"],
        "splits": obj["splits"], "mass": str(M), "min_d": min(obj["d"]),
        "crown": sorted(U), "E": E, "signature": list(sig3),
        "admissible": C.admissible(obj["q"]) and satisfies_C(C, obj["d"]),
        "corridor": LO < M < HI,
        "formula": obj["direct"] == obj["telescope"],
        "distinct_terms": len(set(obj["keys"])),
        "term_count": len(obj["keys"]),
    }
    synthetic_rows.append(row)

check("finite family analogues are admissible corridor profiles with fixed crown {beta}",
      all(r["admissible"] and r["corridor"] and r["crown"] == [42]
          for r in synthetic_rows), str(synthetic_rows))
check("exact endpoint telescope holds and has n+2 distinct formal monomials",
      all(r["formula"] and r["distinct_terms"] == r["n"] + 2
          and r["term_count"] == r["n"] + 2 for r in synthetic_rows))

# Verdict-flipping formula control: alter one computed boundary coefficient.
mut = synthetic_objects[2]  # n=5
mutated_telescope = mut["telescope"] + mut["terms"][mut["splits"][0]]
check("telescope coefficient control is silent on exact formula and fires on mutation",
      mut["direct"] == mut["telescope"] and mut["direct"] != mutated_telescope,
      f"difference_after_mutation={mutated_telescope-mut['direct']}")

def ceildiv(x, y):
    return -(-x // y)


actual_family = []
nmax = min(ALPHA - 151, (K - 302) // 3)
for n in (1, 13, 1000, 10**6):
    D = n + 150
    s0 = ceildiv(D * K + 1, ALPHA) - 1
    L0 = ((s0 + 1) * ALPHA - 1) // K
    Lprev = (s0 * ALPHA - 1) // K if s0 else -1
    row = {
        "n": n, "D": D, "s0": s0, "L_s0": L0, "L_prev": Lprev,
        "n_le_nmax": n <= nmax,
        "changes_fit": s0 + n <= K,
        "q_last": K - 1 + n,
        "q_last_lt_A": K - 1 + n < A,
        "tail_max_d": -D + n,
        "last_d": n - ALPHA + 1,
        "term_count": n + 2,
    }
    actual_family.append(row)

check("compressed actual-corner family satisfies every integer side condition",
      all(r["n_le_nmax"] and r["changes_fit"] and r["q_last_lt_A"]
          and r["L_prev"] < r["D"] <= r["L_s0"]
          and r["tail_max_d"] <= -150 and r["last_d"] <= -150
          for r in actual_family), f"nmax={nmax}")
check("the proposed <=13 universal telescope cap is falsified inside the family",
      next(r for r in actual_family if r["n"] == 13)["term_count"] > 13,
      str(next(r for r in actual_family if r["n"] == 13)))

report["unit_gap_telescope"] = {
    "named_class": "universal unit-gap telescopes",
    "synthetic_exact_rows": synthetic_rows,
    "actual_nmax": nmax,
    "actual_compressed_rows": actual_family,
    "formula_mutation_control": {
        "n": mut["n"], "real_equal": mut["direct"] == mut["telescope"],
        "mutated_equal": mut["direct"] == mutated_telescope,
        "difference": mutated_telescope - mut["direct"],
    },
    "oriented_identity": (
        "sum_j 2^(q_(b_j+1)+1) 3^(K-1-b_j) + 2^A - 2^(K+n) "
        "= (x+1) Delta for any demand closure in the family"
    ),
    "honesty": (
        "walls only universal unit-gap endpoint sparsification; full-modulus "
        "phase cancellation among the middle monomials remains open"
    ),
}


# Persist all computed values.  The destination is caller-selected and no
# tracked path is touched.
report["checks"] = checks
report["failures"] = failures
report["status"] = "pass" if failures == 0 else "fail"
outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
outdir.mkdir(parents=True, exist_ok=True)
(outdir / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")

print(f"\nreport={outdir / 'report.json'}")
print(f"failures={failures}")
print(f"status={'pass' if failures == 0 else 'fail'}")
raise SystemExit(0 if failures == 0 else 1)
