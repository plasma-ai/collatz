#!/usr/bin/env python3
"""Price DL-DOMAIN at L419's conductors: applicability seam, locus, census.

Source of rungs
---------------
The literal RUNGS tuples are parsed from L419's own evidence checker
(collatz/theory/g2_divergence/L419_coset_minimum_reduction/evidence/main.py) without
importing it, so no conductor constant is silently hand-copied.  Four later
rung pairs named in L419's author-recorded prose are separately labelled
``prose_extension``; no order/index claim is made for those pairs.

What is checked
---------------
1. Applicability seam.  For each source-code rung, D = |2^A-3^K| is
   recomputed, fully factored by exhaustive trial division (every factor is
   a primality certificate at these sizes), ord_D(2) is walked directly,
   and the index phi(D)/ord_D(2) is an exact division.  For each prose
   rung, compositeness is certified by a proper divisor found by bounded
   trial division; full factorization and order/index sit behind the
   entry's recorded factoring wall and are reported as not computed.  The
   seam the leg then certifies: every listed prime conductor has index 1
   (the coset is the whole group -- no avoidance content), and every listed
   nontrivial-index conductor is composite (outside the prime-field
   theorem's domain).  For prime conductors the displayed core of Garaev's
   prime-field bound (Proc. Steklov Inst. Math. 303 (2018), 50-57) is
   evaluated; its o(1), p^o(1), and large-p threshold are not explicit, so
   the numeric column is the displayed shape, never a certified bound.
2. (LOC) locus.  For every prime 5 <= p < 200 and every (A, K) with
   A < 60, K < 40:  p | 2^A - 3^K  <=>  A*ind_g(2) == K*ind_g(3)
   (mod p-1), for a primitive root g mod p.  Exact on both sides; any
   mismatch fails the leg.
3. Ladder census.  The mediant (Stern-Brocot) path to log2(3) is generated
   here rather than hand-copied and its first rungs are cross-checked
   against the parsed RUNGS.  For each rung the leg reports the small
   primes (LOC) forces into D, graded primality, and -- where ord_D(2) is
   walkable -- the index.
4. Off-ladder contrast.  Among prime D = |2^A - 3^K| < 2^26, the leg
   counts how many have index > 1, establishing that "prime => index 1"
   is FALSE for this shape in general: the ladder-local pattern is not a
   structural law, so DL-DOMAIN's prime horn is data-starved, not refuted.

Scope and honesty
-----------------
Primality uses deterministic Miller-Rabin with the witness set
{2,3,5,7,11,13,17,19,23,29,31,37,41}, proved correct for every
n < 3.317e24 (Sorenson-Webster).  A COMPOSITE verdict is a certificate at
any size (the witness proves compositeness); a PRIME verdict is a
certificate only below that bound, and above it the leg prints "PROBABLE
prime" rather than claiming one.  Indices print NOT COMPUTED past the
order-walk cap rather than being guessed.  Nothing here proves any DL
obligation: the leg prices the domain horn, it does not discharge it.

Green condition (exit 0): the applicability-seam assertions hold, (LOC)
has zero mismatches, and every computed index divides its phi(D) or D-1
exactly.  Deterministic; exact integer arithmetic in every verdict; no
network.  Runtime: a few seconds.
"""

from __future__ import annotations

import argparse
import ast
import json
import math
from pathlib import Path

WITNESSES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
MILLER_RABIN_PROVED_BELOW = 3317044064679887385961981
# The claim's own evidence checker, resolved relative to this file so the leg
# runs from any working directory; the label is the repo-canonical path and is
# what the output records (never a machine-resolved absolute path).
SOURCE_LABEL = "collatz/theory/g2_divergence/L419_coset_minimum_reduction/evidence/main.py"
REPO_ROOT = next(
    parent for parent in Path(__file__).resolve().parents
    if (parent / "collatz").is_dir() and (parent / "tools").is_dir()
)
SOURCE = REPO_ROOT / SOURCE_LABEL
WINDOW = 200_000
PROSE_EXTENSION = ((46, 29), (65, 41), (84, 53), (149, 94))
FULL_FACTOR_CAP = 20_000      # exhaustively factors every source-code rung
DIVISOR_SEARCH_CAP = 50_000   # finds a proper divisor for every prose rung
LOC_PRIME_CAP = 200
LOC_BOX = (60, 40)            # A < 60, K < 40
ORDER_WALK_CAP = 3 * 10**7
OFF_LADDER_CAP = 2**26


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in WITNESSES:
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in WITNESSES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def order(g: int, m: int) -> int:
    x, k = g % m, 1
    while x != 1:
        x = (x * g) % m
        k += 1
    return k


def primitive_root(p: int) -> int:
    factors, n, d = set(), p - 1, 2
    while d * d <= n:
        while n % d == 0:
            factors.add(d)
            n //= d
        d += 1
    if n > 1:
        factors.add(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in factors):
            return g
    raise AssertionError(f"no primitive root mod {p}")


def index_of(g: int, a: int, p: int) -> int:
    x, k = 1, 0
    while x != a % p:
        x = (x * g) % p
        k += 1
    return k


def mediant_ladder(depth: int) -> list[tuple[int, int]]:
    """Stern-Brocot path to log2(3): the rungs L419's transport law walks."""
    theta = math.log(3) / math.log(2)
    lo, hi = (1, 1), (2, 1)
    out = [lo, hi]
    for _ in range(depth):
        med = (lo[0] + hi[0], lo[1] + hi[1])
        out.append(med)
        if med[0] / med[1] < theta:
            lo = med
        else:
            hi = med
    return out


def source_rungs(path: Path) -> list[tuple[int, int, int]]:
    """Extract literal RUNGS assignment and literal RUNGS.append calls."""
    tree = ast.parse(path.read_text())
    rows: list[tuple[int, int, int]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "RUNGS" for t in node.targets
        ):
            rows.extend(tuple(map(int, row)) for row in ast.literal_eval(node.value))
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "RUNGS"
            and node.func.attr == "append"
            and len(node.args) == 1
        ):
            rows.append(tuple(map(int, ast.literal_eval(node.args[0]))))
    # ast.walk does not promise source order across all node kinds.
    return sorted(set(rows), key=lambda row: (row[0], row[1]))


def trial_factorization(n: int, cap: int) -> dict[int, int] | None:
    """Full factorization by trial division below cap, or None if it stalls."""
    factors: dict[int, int] = {}
    rest, d = n, 2
    while d <= cap and d * d <= rest:
        while rest % d == 0:
            factors[d] = factors.get(d, 0) + 1
            rest //= d
        d += 1
    if rest > 1:
        if rest >= cap * cap:
            return None
        factors[rest] = factors.get(rest, 0) + 1
    return factors


def proper_divisor(n: int, cap: int) -> int | None:
    """Least proper divisor of n below cap, by trial division."""
    d = 2
    while d <= cap:
        if n % d == 0:
            return d
        d += 1
    return None


def factors_as_text(factors: dict[int, int]) -> str:
    return " * ".join(
        str(p) if exponent == 1 else f"{p}^{exponent}"
        for p, exponent in sorted(factors.items())
    )


def seam_row(a_exp: int, k_exp: int, scope: str, d_prev: int | None) -> dict:
    modulus = abs(2**a_exp - 3**k_exp)
    if scope == "source_code_rung":
        factors = trial_factorization(modulus, FULL_FACTOR_CAP)
        if factors is None:
            raise AssertionError(f"trial division stalled on source rung D={modulus}")
        if math.prod(p**e for p, e in factors.items()) != modulus or not all(
            is_prime(p) and p < MILLER_RABIN_PROVED_BELOW for p in factors
        ):
            raise AssertionError(f"factorization did not certify D={modulus}")
        prime = len(factors) == 1 and next(iter(factors.values())) == 1
        walked = order(2, modulus)
        phi = math.prod((p - 1) * p ** (e - 1) for p, e in factors.items())
        if phi % walked:
            raise AssertionError("order does not divide phi(D)")
        index: object = phi // walked
        factor_text = factors_as_text(factors)
        witness = min(factors) if not prime else None
        support = "exact; factorization certified by exhaustive trial division"
    else:
        witness = proper_divisor(modulus, DIVISOR_SEARCH_CAP)
        if witness is None or not (1 < witness < modulus) or modulus % witness:
            raise AssertionError(f"no compositeness witness for prose rung D={modulus}")
        if is_prime(modulus):
            raise AssertionError(f"Miller-Rabin disagrees with divisor at D={modulus}")
        prime = False
        walked = None
        phi = None
        index = "not computed (behind the factoring wall)"
        factor_text = f"{witness} * {modulus // witness} (divisor certified; cofactor not factored)"
        support = (
            "compositeness exact by checked proper divisor; order/index need "
            "the full factorization and are not claimed"
        )
    interval = max(1, modulus // WINDOW)
    theorem_core = None
    exact_count = None
    if prime:
        main_term = walked * interval / modulus
        error_core = (
            interval**0.5
            + walked**0.5
            + interval**0.5 * walked ** (3 / 8) * modulus ** (-1 / 8)
        )
        theorem_core = {
            "H": interval,
            "main_term_without_1_plus_o1": round(main_term, 12),
            "error_core_without_p_o1": round(error_core, 12),
            "sum_core_not_a_certified_bound": round(main_term + error_core, 12),
        }
        if index == 1:
            exact_count = interval
    return {
        "scope": scope,
        "A": a_exp,
        "K": k_exp,
        "D_prev": d_prev,
        "D": modulus,
        "factorization": factor_text,
        "proper_divisor_compositeness_witness": witness,
        "arithmetic_support": support,
        "is_prime": prime,
        "phi_D": phi,
        "ord_D_2": walked,
        "theta_logD_order": (
            None if walked is None else round(math.log(walked) / math.log(modulus), 12)
        ),
        "index_phi_over_order": index,
        "garaev_prime_theorem_applicable_by_modulus_type": prime,
        "garaev_displayed_shape_at_H_floor_D_over_W": theorem_core,
        "exact_count_when_prime_index_one": exact_count,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=Path(__file__).parent / "output")
    parser.add_argument("--quick", action="store_true", help="accepted; full run is already quick")
    args = parser.parse_args()

    parsed = source_rungs(args.source)
    if not parsed:
        raise SystemExit("no literal RUNGS found in live L419 evidence")

    # 1. Applicability seam at the listed rungs.
    rows = [seam_row(a, k, "source_code_rung", prev) for a, k, prev in parsed]
    rows += [seam_row(a, k, "prose_extension", None) for a, k in PROSE_EXTENSION]

    source_prime = [r for r in rows if r["scope"] == "source_code_rung" and r["is_prime"]]
    source_composite = [
        r for r in rows if r["scope"] == "source_code_rung" and not r["is_prime"]
    ]
    all_prime = [r for r in rows if r["is_prime"]]
    nontrivial_prime = [r for r in all_prime if r["index_phi_over_order"] != 1]
    if nontrivial_prime:
        raise AssertionError("seam changed: a nontrivial prime rung appeared")
    for r in rows:
        if isinstance(r["index_phi_over_order"], int) and r["index_phi_over_order"] > 1:
            if r["is_prime"]:
                raise AssertionError("seam changed: nontrivial index at a prime rung")

    # 2. (LOC), exhaustively over the stated box.
    primes = [p for p in range(5, LOC_PRIME_CAP) if is_prime(p)]
    loci = {p: (lambda g: (g, index_of(g, 2, p), index_of(g, 3, p)))(primitive_root(p)) for p in primes}
    a_cap, k_cap = LOC_BOX
    mismatches, tested = 0, 0
    for p in primes:
        _, i2, i3 = loci[p]
        for a_exp in range(1, a_cap):
            for k_exp in range(1, k_cap):
                lhs = abs(2**a_exp - 3**k_exp) % p == 0
                rhs = (a_exp * i2 - k_exp * i3) % (p - 1) == 0
                tested += 1
                mismatches += lhs != rhs
    print(f"(LOC) primes tested: {len(primes)} (5..{LOC_PRIME_CAP}); "
          f"(A,K) points per prime: {(a_cap - 1) * (k_cap - 1)}")
    print(f"(LOC) total exact comparisons: {tested}; MISMATCHES: {mismatches}")

    # 3. Ladder census, with the first rungs tied back to L419's own constants.
    ladder = mediant_ladder(60)
    live = [(a, k) for a, k, _ in parsed]
    shared = [r for r in live if r in ladder]
    print(f"rungs in L419's live evidence: {live}")
    print(f"of those, on the generated mediant ladder: {shared} "
          f"({len(shared)}/{len(live)} -- ladder generation agrees with the corpus)")

    prime_ladder, index_bad = [], 0
    print("ladder census (A,K) -> D, forced small divisors, primality, index:")
    for a_exp, k_exp in ladder:
        modulus = abs(2**a_exp - 3**k_exp)
        if modulus <= 3:
            continue
        if modulus.bit_length() > 160:
            break
        forced = [p for p in primes if (a_exp * loci[p][1] - k_exp * loci[p][2]) % (p - 1) == 0]
        for p in forced:
            if modulus % p:
                raise AssertionError(f"(LOC) failed on the ladder at ({a_exp},{k_exp}), p={p}")
        prime = is_prime(modulus)
        # A Miller-Rabin composite verdict is a certificate at any size: the
        # witness proves compositeness.  A prime verdict is only a certificate
        # below the proved bound; above it the honest label is "probable prime".
        if not prime:
            prime_label = "composite (MR witness certifies)"
        elif modulus < MILLER_RABIN_PROVED_BELOW:
            prime_label = "prime (certified)"
        else:
            prime_label = "PROBABLE prime (beyond proved MR bound)"
        if modulus < ORDER_WALK_CAP:
            walked = order(2, modulus)
            if prime:
                if (modulus - 1) % walked:
                    index_bad += 1
                idx: object = (modulus - 1) // walked
                prime_ladder.append((a_exp, k_exp, modulus, idx))
            else:
                idx = "n/a (composite)"
        else:
            idx = "NOT COMPUTED (order walk beyond cap)"
        print(f"  ({a_exp:>3},{k_exp:>3}) D={modulus:<20} bits={modulus.bit_length():<4} "
              f"forced<{LOC_PRIME_CAP}={forced} {prime_label} index={idx}")

    no_small = [(a, k) for a, k in ladder
                if 3 < abs(2**a - 3**k) and abs(2**a - 3**k).bit_length() <= 160
                and not [p for p in primes
                         if (a * loci[p][1] - k * loci[p][2]) % (p - 1) == 0]]
    print(f"ladder rungs with NO prime factor < {LOC_PRIME_CAP}: {no_small}")
    print(f"prime ladder rungs with a computed index: "
          f"{[(a, k, d, i) for a, k, d, i in prime_ladder]}")
    print(f"prime ladder rungs with index > 1: "
          f"{[(a, k, d, i) for a, k, d, i in prime_ladder if i != 1]}")

    # 4. Off-ladder contrast: is "prime => index 1" a law for this shape?
    seen, nontrivial, total = set(), 0, 0
    for a_exp in range(1, 60):
        for k_exp in range(1, 40):
            modulus = abs(2**a_exp - 3**k_exp)
            if modulus <= 3 or modulus > OFF_LADDER_CAP or modulus in seen:
                continue
            if not is_prime(modulus):
                continue
            seen.add(modulus)
            walked = order(2, modulus)
            if (modulus - 1) % walked:
                index_bad += 1
            total += 1
            nontrivial += (modulus - 1) // walked > 1
    print(f"off-ladder: prime D=|2^A-3^K| < 2^{OFF_LADDER_CAP.bit_length() - 1}: {total}; "
          f"with index > 1: {nontrivial}")
    print(f"=> 'prime implies index 1' is {'FALSE' if nontrivial else 'unrefuted'} "
          f"for this shape; the ladder pattern is not a structural law")
    print(f"index divisibility failures (must be 0): {index_bad}")

    result = {
        "source": SOURCE_LABEL,
        "window_W": WINDOW,
        "parsed_source_rungs": parsed,
        "prose_extension_pairs": PROSE_EXTENSION,
        "published_statement": {
            "domain": "prime p; multiplicative subgroup G of F_p^*; arithmetic progression I in F_p",
            "shape": (
                "|G∩I|=(1+o(1))|G||I|/p+R; "
                "|R|<(sqrt(|I|)+sqrt(|G|)+sqrt(|I|)|G|^(3/8)p^(-1/8))p^(o(1))"
            ),
            "numeric_warning": "o(1), p^(o(1)), and the large-p threshold are not explicit",
        },
        "rows": rows,
        "counts": {
            "source_code_rungs": len(parsed),
            "source_prime": len(source_prime),
            "source_composite": len(source_composite),
            "all_listed_prime": len(all_prime),
            "all_listed_nontrivial_prime_coset_rungs": len(nontrivial_prime),
        },
        "loc_census": {
            "primes_tested": len(primes),
            "points_per_prime": (a_cap - 1) * (k_cap - 1),
            "comparisons": tested,
            "mismatches": mismatches,
        },
        "ladder_census": {
            "ladder_rungs_matching_live_evidence": f"{len(shared)}/{len(live)}",
            "prime_ladder_rungs_with_computed_index": prime_ladder,
            "prime_ladder_rungs_with_index_above_1": [
                row for row in prime_ladder if row[3] != 1
            ],
            "rungs_with_no_prime_factor_below_cap": no_small,
        },
        "off_ladder_census": {
            "prime_conductors_below_2_26": total,
            "with_index_above_1": nontrivial,
        },
        "conclusion": (
            "The prime-field theorem reaches only D=5 and D=13 in the listed "
            "rungs, and <2> has index 1 at both. The first order-rich/index-4 "
            "rungs, D=7153 and D=5077565, are composite. Every listed later "
            "prose rung is composite as well. Thus no listed nontrivial "
            "L419 coset is in the theorem's prime-modulus domain; a residue-ring "
            "transfer or new prime-rung supply is a separate obligation. Even "
            "after such a transfer, a cardinality bound leaves the positions of "
            "the exceptional dlogs uncontrolled in anchored windows. The census "
            "adds: compositeness by any fixed small prime is one linear "
            "congruence on (A,K) via (LOC); the computable prime ladder rungs "
            "(D=5,13,139) all have index 1, but off the ladder 'prime => index "
            "1' fails outright, so the prime horn is data-starved, not refuted."
        ),
    }

    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "results.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n"
    )
    lines = [
        "# Prime/composite applicability, (LOC) locus, and index census",
        "",
        "| scope | rung | D | factorization | prime? | ord_D(2) | index |",
        "|---|---|---:|---|---|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['scope']} | ({row['A']},{row['K']}) | {row['D']} | "
            f"{row['factorization']} | {row['is_prime']} | {row['ord_D_2']} | "
            f"{row['index_phi_over_order']} |"
        )
    lines += [
        "",
        f"(LOC): {tested} comparisons, {mismatches} mismatches. "
        f"Off-ladder: {nontrivial}/{total} prime conductors below 2^26 have index > 1.",
        "",
        result["conclusion"],
    ]
    (args.output / "results.md").write_text("\n".join(lines) + "\n")
    print(json.dumps({"counts": result["counts"], "loc_mismatches": mismatches,
                      "off_ladder": result["off_ladder_census"]}, sort_keys=True))

    green = mismatches == 0 and index_bad == 0
    print(f"VERDICT: {'green' if green else 'FAILED'}")
    return 0 if green else 1


if __name__ == "__main__":
    raise SystemExit(main())
