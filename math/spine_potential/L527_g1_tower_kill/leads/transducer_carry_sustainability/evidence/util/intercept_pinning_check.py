#!/usr/bin/env python3
"""Evidence leg for the staged N20/N20.1/N20.2 (intercept pinning + master
relation) and N21.1 (deficit = height gain), with three subprocess-isolated
mutation controls.

Method: exact integer/`Fraction` arithmetic for every quantified predicate --
no logarithm and no floating comparison enters any claim check.  The master
relation is verified in exponentiated form, where `M` cancels and the
congruence `p_(i') - p_i == m*alpha + G (mod 1)` becomes the exact rational
identity

    (x_(i')/x_i) * r^(k_i - k_(i'))
        = (9/8)^m * PROD_j (1 + (1 - r^(-h_j))/y_j) * r^n ,
    n = SUM_j delta_j - 2m   (an integer computed from the offset word),

because `r^alpha = 9/8` and `r^beta = 2`.  The pinning lemmas' strictness
(`theta_a > 0`, `theta_a < 1`, `z <= 1/2`) is checked against an exact
`Fraction` `M`-sandwich `n_K r^(-K) < M < (n_K + 1) r^(-K)` (N15.0's
theta-law at `K = 400`).  Standard library only.

Named predicates (each computed, never hardcoded):
  E0_M_SANDWICH_NESTED, BATTERY_ALL_REACH_ONE, E1_EXIT_PHASE_PINNED,
  E2_HIT_PHASE_PINNED, E3_MASTER_RELATION_EXACT, E4_NORM_GUARD_AUTOMATIC,
  E5_HIT_HEIGHTS_DISTINCT, N21_DEFICIT_IDENTITY, and one
  MUTATION_*_BREAKS_* receipt per armed mutation.

Armed mutations (subprocess-isolated; each rebuilds the object with the
map's `+1` or the jitter dropped and must fail the named predicate):
  drop_plus_e3      -> E3_MASTER_RELATION_EXACT   (drift factors forced to 1:
                       the odd step treated as multiplication by 3/2, so `G`
                       is absent from the congruence)
  theta_zero        -> E1_EXIT_PHASE_PINNED       (ideal boundary `M r^a`
                       identified with `n_a`, i.e. `theta_a = 0`: strict
                       negativity of the exit phase degenerates)
  three_x_minus_one -> N21_DEFICIT_IDENTITY       (odd step `(3n-1)/2`: the
                       append-1 law fails and the deficit is no longer the
                       height gain)
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

R = Fraction(3, 2)
K_SANDWICH = 400
J_BOUNDARY_SEEDS = 260
N21_SEED_MAX = 400
N21_NAMED_SEEDS = (27, 703, 26623)
STEP_CAP = 1_000_000
MIN_E3_PAIRS = 100  # safety floor against a silently empty pair enumeration
                    # (j <= 260 yields several hundred pairs)


def T(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def T_mut(n: int) -> int:
    # three_x_minus_one mutation: the odd step with the +1 dropped
    # (integrality kept: 3n-1 is even for odd n).
    return n // 2 if n % 2 == 0 else (3 * n - 1) // 2


def build_boundaries(limit: int) -> list[int]:
    # n_1 = 1, n_{k+1} = ceil(3 n_k / 2), continued until the last entry
    # exceeds `limit` (so every value <= limit has a class).
    nb = [1]
    while nb[-1] <= limit:
        n = nb[-1]
        nb.append((3 * n + 1) // 2 if n % 2 else 3 * n // 2)
    return nb


def ell(n: int, nb: list[int]) -> int:
    # N1: ell(n) = k iff n_k <= n < n_{k+1}; bisection over the boundary list.
    lo, hi = 0, len(nb) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if nb[mid] <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo + 1  # nb[0] = n_1


def orbit_passes(seed: int, step_cap: int):
    """Even sources of the shortcut orbit of `seed`, stopped at first 1.

    Returns (passes, reached_one) with passes = list of
    (x, y, h, delta_known_later) tuples in order; h is the odd-run length
    after y (None for the final pass when the orbit stops at 1 before the
    next even source exists -- it never does here, because reaching 1 goes
    through x = 2, y = 1, and the stop is at value 1).
    """
    passes = []
    v = seed
    steps = 0
    # advance to the first even value (or stop at 1)
    while v != 1 and v % 2 == 1 and steps < step_cap:
        v = T(v)
        steps += 1
    while v != 1 and steps < step_cap:
        x = v
        y = x // 2
        steps += 1
        v = y
        h = 0
        while v != 1 and v % 2 == 1 and steps < step_cap:
            v = T(v)
            h += 1
            steps += 1
        passes.append((x, y, h))
        if v == 1:
            break
    return passes, v == 1


def drift_factor(y: int, h: int, mutated: bool) -> Fraction:
    # Exact per-pass drift factor 1 + (1 - r^(-h))/y = (y + 1 - (2/3)^h)/y.
    # Under drop_plus_e3 the odd step is treated as z -> (3/2) z, whose run
    # map is y -> r^h y exactly: the factor collapses to 1 and G = 0.
    if mutated or h == 0:
        return Fraction(1)
    return 1 + (1 - Fraction(2, 3) ** h) / y


def is_power_of_r(q: Fraction, n_expected: int) -> bool:
    # Exact: q == (3/2)^n_expected.
    return q == R ** n_expected


def check_pinning_and_master(mutation: str | None):
    """E0-E5: the sandwich, the two pinnings, the master relation, the guard,
    and the distinctness witness, over the boundary-seed orbit battery."""
    predicates: dict[str, bool] = {}
    details: dict[str, object] = {}

    # ---- boundary list and M-sandwich (N15.0: n_K r^-K < M < (n_K+1) r^-K)
    nb_long = [1]
    while len(nb_long) < K_SANDWICH + 1:
        n = nb_long[-1]
        nb_long.append((3 * n + 1) // 2 if n % 2 else 3 * n // 2)
    sandwich = []
    for k in range(100, K_SANDWICH + 1, 50):
        nk = nb_long[k - 1]
        lo = nk * Fraction(2, 3) ** k
        hi = (nk + 1) * Fraction(2, 3) ** k
        sandwich.append((k, lo, hi))
    nested = all(
        s2[1] >= s1[1] and s2[2] <= s1[2] and (s2[2] - s2[1]) < (s1[2] - s1[1])
        for s1, s2 in zip(sandwich, sandwich[1:])
    )
    m_lo, m_hi = sandwich[-1][1], sandwich[-1][2]
    width_ok = (m_hi - m_lo) < Fraction(1, 10**60)
    predicates["E0_M_SANDWICH_NESTED"] = nested and width_ok
    details["m_sandwich_width_lt_1e60"] = bool(width_ok)

    # ---- orbit battery: boundary seeds n_j, j <= J_BOUNDARY_SEEDS
    seeds = nb_long[:J_BOUNDARY_SEEDS]
    all_passes = []
    reached = True
    max_val = 0
    for s in seeds:
        ps, ok = orbit_passes(s, STEP_CAP)
        reached &= ok
        all_passes.append(ps)
        for x, _y, _h in ps:
            max_val = max(max_val, x)
    predicates["BATTERY_ALL_REACH_ONE"] = reached
    nb = build_boundaries(2 * max_val + 2)
    bset = {v: j + 1 for j, v in enumerate(nb)}  # value -> boundary index

    theta_mutated = mutation == "theta_zero"

    def theta_checks(idx: int) -> tuple[bool, bool, bool]:
        # Exact strictness checks for theta_idx against the sandwich:
        #   pos:   n_idx r^-idx < M_lo            (=> theta_idx > 0)
        #   lt1:   M_hi <= (n_idx + 1) r^-idx     (=> theta_idx < 1)
        #   zhalf: theta_hi r^-idx < M_lo / 2     (=> z <= 1/2 in the lemma)
        # Under theta_zero the ideal boundary is identified with n_idx itself
        # (M replaced by n_idx r^-idx): strict positivity degenerates.
        n_idx = nb[idx - 1]
        pow_r = Fraction(2, 3) ** idx
        ideal_lo = n_idx * pow_r if theta_mutated else m_lo
        pos = n_idx * pow_r < ideal_lo
        lt1 = m_hi <= (n_idx + 1) * pow_r
        theta_hi = m_hi / pow_r - n_idx
        zhalf = theta_hi * pow_r < m_lo / 2
        return pos, lt1, zhalf

    e1_ok = True
    e2_ok = True
    e3_ok = True
    e4_ok = True
    e5_ok = True
    e1_count = 0
    e2_count = 0
    e2_k2_count = 0
    e3_pairs = 0
    e3_failures = 0

    # E4: the guard |tau~_a - tau_k| < 1/2 holds automatically for a >= 2,
    # k >= 3, because n_j r^-j is nondecreasing from n_2 r^-2 = 8/9 (so every
    # theta r^-. involved is <= M - 8/9) and log_r(9M/8) < 1/2 iff
    # (9M/8)^2 < 3/2 -- exact rational checks.
    vals = [nb_long[j] * Fraction(2, 3) ** (j + 1) for j in range(0, 60)]
    monotone = all(a <= b for a, b in zip(vals, vals[1:]))
    base = nb_long[1] * Fraction(2, 3) ** 2  # n_2 r^-2
    e4_ok = monotone and base == Fraction(8, 9) and (9 * m_hi / 8) ** 2 < R

    for ps in all_passes:
        ks = [ell(x, nb) for x, _y, _h in ps]
        exits = []   # (pass index, boundary index a)
        hits = []    # (pass index, height k)
        heights_seen: list[int] = []
        exit_classes: list[int] = []
        for i, ((x, y, _h), k) in enumerate(zip(ps, ks)):
            if x in bset:
                a = bset[x]
                pos, lt1, zhalf = theta_checks(a)
                e1_ok &= a >= 2 and pos and lt1 and zhalf
                e1_count += 1
                exits.append((i, a))
                exit_classes.append(a)
            if y in bset:
                k_hit = k
                e2_ok &= bset[y] == k_hit - 1
                pos, lt1, zhalf = theta_checks(k_hit - 1)
                e2_ok &= pos and lt1 and zhalf
                e2_count += 1
                if k_hit == 2:
                    e2_k2_count += 1
                hits.append((i, k_hit))
                heights_seen.append(k_hit)
        # E5: distinctness within the orbit (census witness of N20.2's leg)
        e5_ok &= len(heights_seen) == len(set(heights_seen))
        e5_ok &= len(exit_classes) == len(set(exit_classes))
        # E3: each exit paired with the first later hit
        for i, a in exits:
            later = [(ii, kk) for ii, kk in hits if ii > i]
            if not later:
                continue
            ii, _kk = later[0]
            m = ii - i
            x_i, x_ii = ps[i][0], ps[ii][0]
            k_i, k_ii = ks[i], ks[ii]
            lhs = Fraction(x_ii, x_i) * R ** (k_i - k_ii)
            core = Fraction(9, 8) ** m
            n_expected = -2 * m
            for j in range(i, ii):
                core *= drift_factor(ps[j][1], ps[j][2], mutation == "drop_plus_e3")
                n_expected += ks[j] - ell(ps[j][1], nb)  # + delta_j
            ok_pair = is_power_of_r(lhs / core, n_expected)
            e3_pairs += 1
            if not ok_pair:
                e3_failures += 1
                e3_ok = False

    predicates["E1_EXIT_PHASE_PINNED"] = e1_ok and e1_count > 0
    predicates["E2_HIT_PHASE_PINNED"] = e2_ok and e2_count > 0
    predicates["E3_MASTER_RELATION_EXACT"] = e3_ok and e3_pairs >= MIN_E3_PAIRS
    predicates["E4_NORM_GUARD_AUTOMATIC"] = e4_ok
    predicates["E5_HIT_HEIGHTS_DISTINCT"] = e5_ok
    details["e1_exit_passes"] = e1_count
    details["e2_hit_passes"] = e2_count
    details["e2_hits_at_terminal_height_2"] = e2_k2_count
    details["e3_pairs"] = e3_pairs
    details["e3_failures"] = e3_failures
    return predicates, details


def check_deficit_identity(mutation: str | None):
    """N21.1: Delta(t) = O(t) - sum delta_i = ell(v_t) - ell(v_0), exactly,
    at every prefix of every battery orbit (D1's identity; the machine leg
    checks the quotation, it does not re-prove D1)."""
    predicates: dict[str, bool] = {}
    step = T_mut if mutation == "three_x_minus_one" else T
    seeds = list(range(1, N21_SEED_MAX + 1)) + list(N21_NAMED_SEEDS)
    ok = True
    prefixes = 0
    max_val = max(seeds)
    # pre-size the class table generously; extend on demand below
    nb = build_boundaries(4 * max_val + 4)

    def ell_dyn(n: int) -> int:
        nonlocal nb
        while n >= nb[-1]:
            nb = build_boundaries(2 * nb[-1])
        return ell(n, nb)

    for s in seeds:
        v = s
        odd_steps = 0
        delta_sum = 0
        ell0 = ell_dyn(s)
        for _ in range(2000):
            if v == 1:
                break
            if v % 2 == 0:
                delta_sum += ell_dyn(v) - ell_dyn(v // 2)
                v = v // 2
            else:
                odd_steps += 1
                v = step(v)
            prefixes += 1
            if odd_steps - delta_sum != ell_dyn(v) - ell0:
                ok = False
                break
        if not ok:
            break
    predicates["N21_DEFICIT_IDENTITY"] = ok and prefixes > 0
    return predicates, {"n21_prefixes_checked": prefixes}


MUTATIONS = {
    "drop_plus_e3": "E3_MASTER_RELATION_EXACT",
    "theta_zero": "E1_EXIT_PHASE_PINNED",
    "three_x_minus_one": "N21_DEFICIT_IDENTITY",
}


def write_report(out_dir: Path, predicates: dict[str, bool], details: dict) -> None:
    payload = {"predicates": predicates, "details": details}
    (out_dir / "predicates.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n"
    )
    lines = [f"{name}={'PASS' if ok else 'FAIL'}" for name, ok in predicates.items()]
    lines.append("STATUS=" + ("PASS" if all(predicates.values()) else "FAIL"))
    (out_dir / "run.log").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def run_mutation_mode(mutation: str, out_dir: Path) -> int:
    if mutation in ("drop_plus_e3", "theta_zero"):
        predicates, details = check_pinning_and_master(mutation)
    elif mutation == "three_x_minus_one":
        predicates, details = check_deficit_identity(mutation)
    else:
        raise AssertionError(mutation)
    write_report(out_dir, predicates, details)
    return 0 if all(predicates.values()) else 1


def run_normal(out_dir: Path) -> int:
    predicates: dict[str, bool] = {}
    details: dict[str, object] = {}
    ps, ds = check_pinning_and_master(None)
    predicates.update(ps)
    details.update(ds)
    ps, ds = check_deficit_identity(None)
    predicates.update(ps)
    details.update(ds)

    receipts = {}
    mutation_root = out_dir / "mutations"
    mutation_root.mkdir(exist_ok=True)
    for mutation, expected_name in MUTATIONS.items():
        mutation_out = mutation_root / mutation
        mutation_out.mkdir(exist_ok=True)
        cmd = [
            sys.executable,
            str(Path(__file__).resolve()),
            "--mutation",
            mutation,
            "--out-dir",
            str(mutation_out),
        ]
        proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
        combined = proc.stdout + proc.stderr
        observed = proc.returncode != 0 and f"{expected_name}=FAIL" in combined
        predicates[f"MUTATION_{mutation.upper()}_BREAKS_{expected_name}"] = observed
        receipts[mutation] = {
            "command": cmd,
            "expected_failed_predicate": expected_name,
            "returncode": proc.returncode,
            "observed": observed,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
        }
    (out_dir / "mutation_receipts.json").write_text(
        json.dumps(receipts, indent=2, sort_keys=True) + "\n"
    )
    write_report(out_dir, predicates, details)
    return 0 if all(predicates.values()) else 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--mutation", choices=sorted(MUTATIONS))
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    if args.mutation:
        return run_mutation_mode(args.mutation, args.out_dir)
    return run_normal(args.out_dir)


if __name__ == "__main__":
    raise SystemExit(main())
