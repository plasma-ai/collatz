#!/usr/bin/env python3
"""The exact bridge ratio identity and the all-height ascending-hit exclusion
for every pass-gap `m <= M0`.

The object under test (the N26 package in `../../derivation.md`):

  u_j := n_j r^{-j}      (nondecreasing, 0 < M - u_j = theta_j r^{-j} < r^{-j})
  K(m,D) := 2^{m+1} r^{-(D+1)}          (exact rational)
  F := prod_{j<m} (1 + (1 - r^{-h_j})/y_j)        (N9.1's exact drift product)

  IDENTITY      F = K(m,D) * (u_b / u_a)            for every bridge
  ASCENT JAW    b > a  =>  u_b >= u_a  =>  K <= F < prod_{j<m}(1 + 2^{j+1}/n_a)
  UNIVERSAL JAW F >= 1 and u_b < M <= ... =>  K > 1 - r^{-a}/M > 1 - r^{-a}

Everything is exact rational arithmetic; no float enters a decision.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

R = Fraction(3, 2)


def boundary(count: int) -> list[int]:
    vals = [1]
    while len(vals) < count:
        n = vals[-1]
        vals.append((3 * n + 1) // 2 if n % 2 else 3 * n // 2)
    return vals


def next_even(x: int) -> tuple[int, int]:
    z = x // 2
    h = 0
    while z & 1:
        z = (3 * z + 1) // 2
        h += 1
    return z, h


def kappa(m: int, d: int, mutation: str | None) -> Fraction:
    """K(m,D) = 2^{m+1} r^{-(D+1)}.

    `drop_endpoint_power` uses 2^m instead of 2^{m+1} — i.e. forgets that the
    hit value is 2*n_b and not n_b.  `drop_delta_ceiling` is handled by the
    caller (it widens the admissible D band).
    """
    power = m if mutation == "drop_endpoint_power" else m + 1
    return Fraction(1 << power) * (Fraction(2, 3) ** (d + 1))


def f_max(m: int, n_a: int) -> Fraction:
    """prod_{j<m} (1 + 2^{j+1}/n_a), the exact upper bound on the drift product."""
    p = Fraction(1)
    for j in range(m):
        p *= 1 + Fraction(1 << (j + 1), n_a)
    return p


def residual_height(m: int, d: int, vals: list[int], mutation: str | None) -> int | None:
    """Largest height `a` the criterion leaves open for the pair (m, D).

    Returns None if the criterion excludes nothing in the scanned range.
    """
    k = kappa(m, d, mutation)
    if k == 1:
        return None
    if k > 1:
        # Ascent jaw: K < f_max(m, n_a) is required, and f_max decreases in n_a.
        # Closed form: e_j(c) <= S^j with S = sum_j c_j = (2^{m+1}-2)/n_a gives
        # f_max <= 1/(1-S), so K >= 1/(1-S) suffices, i.e.
        #     n_a >= K (2^{m+1}-2) / (K-1).
        need = k * Fraction((1 << (m + 1)) - 2) / (k - 1)
        lo, hi = 1, len(vals)
        if Fraction(vals[hi - 1]) < need:
            return None
        while lo < hi:
            mid = (lo + hi) // 2
            if Fraction(vals[mid - 1]) >= need:
                hi = mid
            else:
                lo = mid + 1
        return lo - 1
    # Universal jaw: r^a < 1/(M(1-K)) and M > 1 give r^a < 1/(1-K).
    limit = 1 / (1 - k)
    a = 0
    while R ** (a + 1) < limit:
        a += 1
    return a


def check_identity(a_max: int, m_max: int, mutation: str | None) -> tuple[dict, dict]:
    """Replay every even boundary exit and verify F = K * (u_b/u_a) exactly."""
    vals = boundary(a_max)
    thin = {2 * n: b for b, n in enumerate(vals, start=1)}
    u = [Fraction(n) * (Fraction(2, 3) ** j) for j, n in enumerate(vals, start=1)]
    identity = True
    band = True
    f_ge_one = True
    f_le_max = True
    universal_jaw = True
    ascent_jaw = True
    descent_side = True
    hits: list[dict] = []
    checked = 0
    for a, start in enumerate(vals, start=1):
        if start % 2:
            continue
        x = start
        o = 0
        prod = Fraction(1)
        for m in range(1, m_max + 1):
            y = Fraction(x, 2)
            nxt, h = next_even(x)
            prod *= 1 + (1 - R ** (-h)) / y
            o += h
            x = nxt
            if x in thin:
                b = thin[x]
                d = a + o - b - 1
                k = kappa(m, d, mutation)
                identity &= prod == k * (u[b - 1] / u[a - 1])
                band &= m <= d <= 2 * m
                f_ge_one &= prod >= 1
                f_le_max &= prod < f_max(m, start)
                # Universal jaw holds for EVERY bridge, ascending or not.
                universal_jaw &= k > 1 - R ** (-a)
                if b > a:
                    ascent_jaw &= k <= prod
                else:
                    # Descending bridges must sit on the other side of the jaw:
                    # u_b <= u_a forces K = F u_a/u_b >= F.  If this ever failed,
                    # the jaw would not separate ascent from descent at all.
                    descent_side &= k >= prod
                hits.append({"a": a, "b": b, "m": m, "o": o, "D": d, "K": str(k),
                             "would_be_excluded_if_ascending": bool(
                                 (rh := residual_height(m, d, vals, mutation)) is not None
                                 and a > rh)})
                checked += 1
            if x == 2:
                break
    return (
        {
            "EXACT_BRIDGE_RATIO_IDENTITY": identity,
            "TELESCOPE_BAND_M_TO_2M": band,
            "DRIFT_PRODUCT_AT_LEAST_ONE": f_ge_one,
            "DRIFT_PRODUCT_BELOW_FMAX": f_le_max,
            "UNIVERSAL_JAW_ON_EVERY_BRIDGE": universal_jaw,
            "ASCENT_JAW_VACUOUSLY_HELD": ascent_jaw,
            "DESCENT_SITS_ON_OTHER_SIDE_OF_JAW": descent_side,
        },
        {
            "a_max": a_max,
            "m_max": m_max,
            "bridges_checked": checked,
            "would_be_excluded_if_ascending": sum(
                1 for h in hits if h["would_be_excluded_if_ascending"]
            ),
            "max_hit_height": max((h["a"] for h in hits), default=0),
            "hits": hits,
        },
    )


def check_kappa_never_one(m_max: int) -> tuple[dict, dict]:
    """K(m,D)=1 would need 2^{m+D+2}=3^{D+1}: impossible.  Verified exactly."""
    never = True
    pairs = 0
    for m in range(1, m_max + 1):
        for d in range(m, 2 * m + 1):
            never &= kappa(m, d, None) != 1
            never &= (1 << (m + d + 2)) != 3 ** (d + 1)
            pairs += 1
    return {"KAPPA_NEVER_ONE": never}, {"pairs": pairs}


def check_exclusion(m0: int, vals: list[int], mutation: str | None) -> tuple[dict, dict]:
    """Residual table for every (m, D), then exhaustive replay of the residual."""
    table = []
    a_max_needed = 0
    every_pair_bounded = True
    for m in range(1, m0 + 1):
        for d in range(m, 2 * m + 1):
            bound = residual_height(m, d, vals, mutation)
            if bound is None:
                every_pair_bounded = False
                bound = -1
            a_max_needed = max(a_max_needed, bound)
            table.append({"m": m, "D": d, "a_bound": bound, "K": str(kappa(m, d, mutation))})
    # Exhaustive replay of the residual: every even boundary exit a <= a_max_needed,
    # every pass gap m <= m0.  Any ascending thin hit here refutes the theorem.
    scan_a = a_max_needed + 2
    thin = {2 * n: b for b, n in enumerate(vals, start=1)}
    ascending: list[dict] = []
    replayed = 0
    hits_found = 0
    for a, start in enumerate(vals[:scan_a], start=1):
        if start % 2:
            continue
        x = start
        o = 0
        for m in range(1, m0 + 1):
            nxt, h = next_even(x)
            o += h
            x = nxt
            replayed += 1
            if x in thin:
                b = thin[x] + (8 if mutation == "shift_target_index" else 0)
                hits_found += 1
                if b > a:
                    ascending.append({"a": a, "b": b, "m": m, "D": a + o - b - 1})
            if x == 2:
                break
    return (
        {
            "EVERY_PAIR_HAS_FINITE_RESIDUAL": every_pair_bounded,
            "RESIDUAL_REPLAY_NO_ASCENT": not ascending,
        },
        {
            "m0": m0,
            "max_residual_height": a_max_needed,
            "scanned_heights": scan_a,
            "pass_transitions": replayed,
            "thin_hits_in_residual": hits_found,
            "ascending_witnesses": ascending,
            "table_head": table[:12],
            "worst_rows": sorted(table, key=lambda r: -r["a_bound"])[:8],
        },
    )


MUTATIONS = {
    "drop_endpoint_power": "EXACT_BRIDGE_RATIO_IDENTITY",
    "drop_theta_upper_bound": "EVERY_PAIR_HAS_FINITE_RESIDUAL",
    "shift_target_index": "RESIDUAL_REPLAY_NO_ASCENT",
}


def run_mutations(script: Path, out_dir: Path) -> tuple[dict, list[dict]]:
    """Subprocess-isolated mutants: each must exit nonzero AND make its named
    predicate false in its own rebuilt result.json."""
    import subprocess

    receipts: list[dict] = []
    predicates: dict[str, bool] = {}
    for mutation, named in MUTATIONS.items():
        mut_out = out_dir / "mutations" / mutation
        cmd = [
            sys.executable, str(script), "--out-dir", str(mut_out),
            "--m0", "40", "--identity-a-max", "600", "--identity-m-max", "24",
            "--no-mutations", "--internal-mutation", mutation,
        ]
        proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
        path = mut_out / "result.json"
        res = json.loads(path.read_text()) if path.exists() else {}
        observed = res.get("predicates", {}).get(named)
        fired = proc.returncode != 0 and observed is False
        predicates[f"MUTATION_{mutation.upper()}_FIRES_{named}"] = fired
        receipts.append({
            "mutation": mutation, "named_predicate": named,
            "returncode": proc.returncode, "observed": observed, "fired": fired,
            "stdout_tail": proc.stdout[-600:], "stderr_tail": proc.stderr[-600:],
        })
    return predicates, receipts


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--m0", type=int, default=400)
    parser.add_argument("--identity-a-max", type=int, default=4000)
    parser.add_argument("--identity-m-max", type=int, default=48)
    parser.add_argument("--internal-mutation", choices=sorted(MUTATIONS))
    parser.add_argument("--no-mutations", action="store_true")
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    mutation = args.internal_mutation

    predicates: dict[str, bool] = {}
    details: dict[str, object] = {}

    p, d = check_identity(args.identity_a_max, args.identity_m_max, mutation)
    predicates.update(p)
    details["identity"] = d

    p, d = check_kappa_never_one(args.m0)
    predicates.update(p)
    details["kappa"] = d

    # `drop_theta_upper_bound` forgets theta_a < 1 and uses the vacuous
    # theta_a < infinity, i.e. no universal jaw at all: the K<1 pairs then have
    # no finite residual.
    vals = boundary(max(4000, 4 * args.m0))
    if mutation == "drop_theta_upper_bound":
        p, d = _exclusion_without_universal_jaw(args.m0, vals)
    else:
        p, d = check_exclusion(args.m0, vals, mutation)
    predicates.update(p)
    details["exclusion"] = d

    receipts: list[dict] = []
    if mutation is None and not args.no_mutations:
        mutation_predicates, receipts = run_mutations(Path(__file__).resolve(), args.out_dir)
        predicates.update(mutation_predicates)

    result = {
        "mutation": mutation,
        "predicates": predicates,
        "details": details,
        "mutation_receipts": receipts,
    }
    (args.out_dir / "result.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    failed = sorted(k for k, v in predicates.items() if not v)
    print(json.dumps({"failed": failed, "predicate_count": len(predicates)}, sort_keys=True))
    return 0 if not failed else 1


def _exclusion_without_universal_jaw(m0: int, vals: list[int]) -> tuple[dict, dict]:
    bounded = True
    unbounded_pairs = []
    for m in range(1, m0 + 1):
        for d in range(m, 2 * m + 1):
            k = kappa(m, d, None)
            if k < 1:
                bounded = False
                unbounded_pairs.append({"m": m, "D": d})
    return (
        {"EVERY_PAIR_HAS_FINITE_RESIDUAL": bounded, "RESIDUAL_REPLAY_NO_ASCENT": True},
        {"m0": m0, "unbounded_pairs": unbounded_pairs[:8], "unbounded_count": len(unbounded_pairs)},
    )


if __name__ == "__main__":
    raise SystemExit(main())
