#!/usr/bin/env python3
"""Exact finite checks for the T16 gap-one deposit-ledger transfer.

All arithmetic is stdlib integer/Fraction arithmetic.  The program takes its
output destination as an argument.  A mutation deliberately corrupts one
load-bearing identity and must exit nonzero.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import product
from pathlib import Path
from typing import Iterable

MUTATIONS = (
    "shift_deposit",
    "drop_initial_raw_one",
    "forecast_ignores_word",
    "clock_off_by_one",
    "window_four_steps",
)


def bits_for_depths(ds: Iterable[int]) -> list[int]:
    return [w for d in ds for w in ([1] * d + [0])]


def cylinder(word: list[int]) -> tuple[int, int, list[dict[str, int]]]:
    """Direct canonical-cylinder recursion, independent of the ledger."""
    R = y = O = 0
    rows: list[dict[str, int]] = []
    for t, w in enumerate(word):
        O += w
        b = (y + w) & 1
        R += b << t
        num = 3**w * y + w + 3**O * b
        assert num % 2 == 0
        y = num // 2
        assert 0 <= y < 3**O
        rows.append({"t": t + 1, "R": R, "y": y, "O": O, "seed_bit": b})
    return R, y, rows


def replay(seed: int, word: list[int]) -> int:
    x = seed
    for w in word:
        assert (x & 1) == w, (seed, w, x)
        x = (3 * x + 1) // 2 if w else x // 2
    return x


def block_clocks(ds: list[int]) -> tuple[list[int], list[int], list[int]]:
    Ns = [0]
    Ds = [0]
    ps = []
    for d in ds:
        ps.append(Ns[-1] + d)
        Ns.append(Ns[-1] + d + 1)
        Ds.append(Ds[-1] + d)
    return Ns, Ds, ps


def ledger_residue(ds: list[int], T: int, mutation: str | None = None) -> int:
    """nu mod 2^T from the deposit ledger; deposits p>=T vanish."""
    modulus = 1 << T
    _, Ds, ps = block_clocks(ds)
    raw = 1
    for j, p in enumerate(ps):
        if mutation == "shift_deposit":
            p += 1
        if p >= T:
            continue
        raw += (1 << p) * pow(3 ** Ds[j + 1], -1, modulus)
    return (-raw) % modulus


def tape_sigma(word: list[int]) -> Fraction:
    O = 0
    ans = Fraction(0)
    for k, w in enumerate(word):
        O += w
        if w:
            ans += Fraction(1 << k, 3**O)
    return ans


def q_value(j: int, D_next: int) -> Fraction:
    return Fraction(1 << (j + D_next), 3**D_next)


def block_sigma_formula(ds: list[int]) -> Fraction:
    """Equation (16.4) at the end of all listed blocks."""
    J = len(ds)
    if J == 0:
        return Fraction(0)
    D = 0
    qs = []
    for j, d in enumerate(ds):
        D += d
        qs.append(q_value(j, D))
    return 1 + sum(qs[:-1], Fraction(0)) - qs[-1]


def fraction_record(x: Fraction) -> dict[str, str]:
    return {"numerator": str(x.numerator), "denominator": str(x.denominator)}


def floor_pstar_times(n: int) -> int:
    """floor(p_* n), using lambda(n+k)<n iff 3^(n+k)<2^(2n+k)."""
    good = [k for k in range(n + 1) if 3 ** (n + k) < 2 ** (2 * n + k)]
    assert good
    k = good[-1]
    assert k == n or 3 ** (n + k + 1) > 2 ** (2 * n + k + 1)
    return k


def critical_convergent_k(n: int) -> int:
    """Least k satisfying q_(n-1)<=n^-2, equation (16.8)."""
    for k in range(n + 1):
        if (1 << (2 * n + k - 1)) * n * n <= 3 ** (n + k):
            return k
    raise AssertionError((n, "critical convergent threshold exceeds n"))


def make_count_path(counts: list[int]) -> list[int]:
    assert counts[0] == 0
    ds = []
    for a, b in zip(counts, counts[1:]):
        assert b - a in (0, 1), (len(ds), a, b)
        ds.append(1 + b - a)
    return ds


def leg_ledger(mutation: str | None) -> dict[str, object]:
    checks = 0
    a1_gap_min: Fraction | None = None
    fixtures = []
    for J in range(1, 10):
        for ds_tuple in product((1, 2), repeat=J):
            ds = list(ds_tuple)
            word = bits_for_depths(ds)
            T = len(word)
            R, y, _ = cylinder(word)
            R_ledger = ledger_residue(ds, T, mutation)
            assert R == R_ledger, (ds, R, R_ledger, mutation)
            sigma = tape_sigma(word)
            assert sigma == block_sigma_formula(ds)
            D = sum(ds)
            phi = Fraction(R) + sigma
            assert Fraction(y, 3**D) == phi / (1 << T)
            assert 1 <= y < 3**D
            gap = Fraction(1 << T) - phi
            assert gap > 0
            a1_gap_min = gap if a1_gap_min is None else min(a1_gap_min, gap)
            replay(R, word)
            checks += 1
            if J in (1, 5, 9) and ds in ([1] * J, [2] * J):
                fixtures.append({"depths": ds, "R": str(R), "y": str(y),
                                 "sigma": fraction_record(sigma)})
    return {"checks": checks, "min_phi_top_gap": fraction_record(a1_gap_min or Fraction(0)),
            "fixtures": fixtures}


def leg_threshold() -> dict[str, object]:
    # Strict regimes: ratios q_(j+1)/q_j are exactly 4/3 and 8/9.
    strict_n = 96
    sub_ds = [1] * strict_n
    sup_ds = [2] * strict_n
    sub_sig = tape_sigma(bits_for_depths(sub_ds))
    sup_sig = tape_sigma(bits_for_depths(sup_ds))
    assert q_value(1, 2) / q_value(0, 1) == Fraction(4, 3)
    assert q_value(1, 4) / q_value(0, 2) == Fraction(8, 9)
    assert sub_sig > 1 << 20
    assert sup_sig < 5

    # Critical divergent mechanical word through n=384.
    horizon = 384
    kd = [0] + [floor_pstar_times(n) for n in range(1, horizon + 1)]
    ddiv = make_count_path(kd)
    qdiv = []
    D = 0
    for j, d in enumerate(ddiv):
        D += d
        q = q_value(j, D)
        qdiv.append(q)
        assert q >= Fraction(1, 2)
    sig_div = tape_sigma(bits_for_depths(ddiv))

    # Critical convergent word.  Patch a legal prefix to the exact n=128 row.
    n0 = 128
    k0 = critical_convergent_k(n0)
    assert 0 <= k0 <= n0
    kc = [max(0, n - (n0 - k0)) for n in range(n0 + 1)]
    kc.extend(critical_convergent_k(n) for n in range(n0 + 1, horizon + 1))
    dconv = make_count_path(kc)
    qconv = []
    D = 0
    for j, d in enumerate(dconv):
        D += d
        q = q_value(j, D)
        qconv.append(q)
        n = j + 1
        if n >= n0:
            assert q <= Fraction(1, n * n)
            k = kc[n]
            assert (1 << (2 * n + k - 1)) * n * n <= 3 ** (n + k)
            if k:
                assert (1 << (2 * n + k - 2)) * n * n > 3 ** (n + k - 1)
    sig_conv = tape_sigma(bits_for_depths(dconv))

    # Exact finite manifestations of convergence/divergence.
    assert sum(qdiv[-32:], Fraction(0)) >= 16
    assert sum(qconv[-32:], Fraction(0)) <= sum(
        (Fraction(1, n * n) for n in range(horizon - 31, horizon + 1)), Fraction(0)
    )
    return {
        "strict_subcritical": {"blocks": strict_n, "sigma": fraction_record(sub_sig),
                               "q_ratio": "4/3"},
        "strict_supercritical": {"blocks": strict_n, "sigma": fraction_record(sup_sig),
                                 "q_ratio": "8/9", "bound": "<5"},
        "critical_divergent": {"blocks": horizon, "K": kd[-1],
                               "sigma": fraction_record(sig_div),
                               "last_32_q_sum": fraction_record(sum(qdiv[-32:], Fraction(0))),
                               "exact_rule": "K_n=max{k:3^(n+k)<2^(2n+k)}"},
        "critical_convergent": {"blocks": horizon, "K_128": k0, "K": kc[-1],
                                "sigma": fraction_record(sig_conv),
                                "last_32_q_sum": fraction_record(sum(qconv[-32:], Fraction(0))),
                                "exact_rule": "min k:2^(2n+k-1)n^2<=3^(n+k)"},
    }


def raw_carry(ds: list[int], mutation: str | None = None) -> dict[str, object]:
    word = bits_for_depths(ds)
    T = len(word)
    R, _, rows = cylinder(word)
    _, Ds, ps = block_clocks(ds)
    kappa = 0
    inv_bits = []
    failures = []
    invariant_lhs = 0
    for t in range(T):
        a = 0 if (mutation == "drop_initial_raw_one" or t != 0) else 1
        for j, p in enumerate(ps):
            if p > t:
                continue
            r = t - p
            inv = pow(3 ** Ds[j + 1], -1, 1 << (r + 1))
            a += (inv >> r) & 1
        b = (a + kappa) & 1
        invariant_lhs += (a + b) << t
        next_kappa = (a + kappa + b) // 2
        assert invariant_lhs == (1 << (t + 1)) * next_kappa
        assert b == ((R >> t) & 1), (ds, t, b, (R >> t) & 1, mutation)
        forecast_b = ((rows[t - 1]["y"] if t else 0) + word[t]) & 1
        # rows[t-1].y is y_t; y_0=0.
        if mutation == "forecast_ignores_word":
            forecast_b = (rows[t - 1]["y"] if t else 0) & 1
        assert forecast_b == b, (ds, t, forecast_b, b, mutation)
        if b:
            failures.append(t)
        inv_bits.append({"t": t, "a": a, "kappa": kappa, "b": b})
        kappa = next_kappa
    gap_support = [t for t in failures if word[t] == 0]
    odd_support = [t for t in failures if word[t] == 1]
    return {"columns": T, "support_in_prefix": failures,
            "gap_support": gap_support, "odd_run_support": odd_support,
            "last_carry": str(kappa), "sample": inv_bits[:12]}


def band_rows(ds: list[int], mutation: str | None = None) -> list[dict[str, object]]:
    """T6 clock/carry weld and the mapped margin inequality."""
    D = H = C = 0
    tape_D = tape_L = tape_c = 0
    rows = []
    d0 = ds[0]
    for N in range(1, len(ds)):
        prev = ds[N - 1]
        C = 3**prev * C + (1 << H)
        H += 1 + ds[N]
        D += prev
        tape_c = 3**prev * tape_c + (1 << tape_L) * (3**prev - 2**prev)
        tape_D += prev
        tape_L += prev + 1
        assert D == tape_D
        P = 3**D
        expected_clock = tape_L + ds[N]
        if mutation == "clock_off_by_one":
            expected_clock += 1
        assert d0 + H == expected_clock, (ds, N, d0, H, expected_clock, mutation)
        assert tape_c == P + (1 << d0) * C - (1 << tape_L)
        sigma = tape_sigma(bits_for_depths(ds[:N]))
        band_sigma = Fraction(C, P)
        assert sigma == 1 + (1 << d0) * band_sigma - Fraction(1 << tape_L, P)
        R, y, crow = cylinder(bits_for_depths(ds[:N]))
        phi = Fraction(R) + sigma
        assert phi == Fraction((1 << tape_L) * y, P)
        # A deliberately lifted positive finite-prefix realizer, including
        # the current driving block d_N (which b_N depends on).
        full_word = bits_for_depths(ds[: N + 1])
        full_R, _, _ = cylinder(full_word)
        n = full_R + 3 * (1 << len(full_word))
        replay(n, full_word)
        assert (n - R) % (1 << tape_L) == 0
        lift = (n - R) // (1 << tape_L)
        m0 = Fraction(n + 1, 1 << d0)
        assert m0.denominator == 1
        mapped = Fraction(phi) + (1 << tape_L) * (lift + Fraction(1, P))
        assert (1 << d0) * (m0 + band_sigma) == mapped
        assert (m0 + band_sigma >= 1 << H) == (mapped >= 1 << (tape_L + ds[N]))
        b_band = C * pow(1 << H, -1, P) % P if P > 1 else 0
        gap_pos = tape_L + ds[N]
        seed_gap = (full_R >> gap_pos) & 1
        assert (b_band % 2 == 0) == (seed_gap == 1)
        if b_band % 2 == 0:
            assert m0 + band_sigma >= 1 << H
        rows.append({"N": N, "L": tape_L, "D": D, "H": H,
                     "b": str(b_band), "b_even": b_band % 2 == 0,
                     "gap_position": gap_pos, "seed_gap_bit": seed_gap,
                     "phi": fraction_record(phi),
                     "margin_lhs": fraction_record(m0 + band_sigma),
                     "margin_rhs": str(1 << H)})
    return rows


def fixture_support() -> dict[str, object]:
    # Positive realizer 1: word (10)^infinity, finite support but Sigma diverges.
    d1 = [1] * 64
    w1 = bits_for_depths(d1)
    R1, _, _ = cylinder(w1)
    assert R1 == 1
    assert ledger_residue(d1, len(w1)) == 1
    sig1 = tape_sigma(w1)
    phi1 = Fraction(R1) + sig1
    assert phi1 > 1 << 10

    # Pure depth two: nu=-5 in Z_2, Sigma tends to 5, Phi and R diverge.
    d2 = [2] * 64
    w2 = bits_for_depths(d2)
    R2, _, _ = cylinder(w2)
    assert R2 == (1 << len(w2)) - 5
    assert ledger_residue(d2, len(w2)) == R2
    sig2 = tape_sigma(w2)
    assert sig2 < 5
    assert Fraction(R2) + sig2 > 1 << (len(w2) - 1)

    # Constructed finite-prefix realizers: this is deliberately not an
    # assertion of an infinite supercritical positive realizer.
    finite = []
    for ds in ([2] * 14, [1, 2] * 9, [2, 2, 1, 2, 1, 2, 2, 2]):
        word = bits_for_depths(ds)
        R, _, _ = cylinder(word)
        n = R + 5 * (1 << len(word))
        end = replay(n, word)
        sigma = tape_sigma(word)
        assert R <= n
        assert Fraction(R) + sigma <= Fraction(n) + sigma
        finite.append({"depths": ds, "seed": str(n), "endpoint": str(end),
                       "prefix_length": len(word)})
    return {
        "positive_realizer": {"seed": 1, "word": "depth 1 constant",
                              "support": [0], "sigma_64": fraction_record(sig1),
                              "phi_64": fraction_record(phi1),
                              "scope": "subcritical blindness fixture"},
        "positive_nonrealizer": {"two_adic_seed": "-5", "word": "depth 2 constant",
                                 "R_mod_2T": str(R2), "sigma_64": fraction_record(sig2),
                                 "scope": "supercritical infinite-support fixture"},
        "finite_prefix_realizers": finite,
    }


def powers_depths(blocks: int) -> list[int]:
    powers = {1 << m for m in range(0, blocks.bit_length() + 1)}
    return [1 if j in powers else 2 for j in range(blocks)]


def leg_windows(mutation: str | None) -> dict[str, object]:
    ds = powers_depths(140)
    rows = []
    for m in range(2, 7):
        j = (1 << m) + 1
        r = (1 << m) - 1
        assert all(d == 2 for d in ds[j : j + r])
        D_j = sum(ds[:j])
        # Exact exponential excess coordinate 2^E.
        excess_ratio = Fraction(1 << (3 * r + D_j), 3**D_j)
        end_block = j + r
        prefix = bits_for_depths(ds[:end_block])
        R, _, _ = cylinder(prefix)
        replay(R, prefix)
        start_word = bits_for_depths(ds[:j])
        x = replay(R, start_word)
        steps = 3 * r
        if mutation == "window_four_steps":
            steps = 4 * r
        assert (x + 5) % (1 << steps) == 0, (m, j, r, mutation)
        if mutation is None:
            assert (x + 5) % (1 << (3 * r)) == 0
            assert 1 << (3 * r) <= x + 5
            upper = 3 * (R + 1) * Fraction(3**D_j, 1 << D_j)
            assert x + 5 <= upper
        rows.append({"m": m, "j": j, "r": r, "D_j": D_j,
                     "seed_bits": R.bit_length(), "x_start_bits": x.bit_length(),
                     "v2_x_plus_5": ((x + 5) & -(x + 5)).bit_length() - 1,
                     "two_to_excess": fraction_record(excess_ratio)})
    for a, b in zip(rows, rows[1:]):
        # The displayed powers fixture has excess tending upward strongly.
        assert Fraction(int(b["two_to_excess"]["numerator"]),
                        int(b["two_to_excess"]["denominator"])) > \
               Fraction(int(a["two_to_excess"]["numerator"]),
                        int(a["two_to_excess"]["denominator"]))
    return {"fixture": "d_j=1 at powers of two, otherwise d_j=2", "windows": rows}


def run(mutation: str | None = None) -> dict[str, object]:
    ledger = leg_ledger(mutation)
    threshold = leg_threshold()
    support = fixture_support()
    carry_fixtures = {
        "mixed": raw_carry([1, 2, 1, 2, 2, 1, 2, 1, 1, 2, 2, 2], mutation),
        "pure_depth_two": raw_carry([2] * 18, mutation),
        "pure_depth_one": raw_carry([1] * 18, mutation),
    }
    margin_words = ([1, 2, 1, 2, 2, 1, 2, 2], [2, 2, 1, 1, 2, 1, 2, 1],
                    [2] * 9)
    margin_rows = [band_rows(list(ds), mutation) for ds in margin_words]
    windows = leg_windows(mutation)
    gap_events = sum(row["b_even"] for group in margin_rows for row in group)
    odd_events = sum(len(v["support_in_prefix"]) for v in carry_fixtures.values())
    assert gap_events > 0 and odd_events > gap_events
    assert not carry_fixtures["pure_depth_one"]["gap_support"]
    assert carry_fixtures["pure_depth_one"]["odd_run_support"] == [0]
    assert carry_fixtures["pure_depth_two"]["gap_support"]
    assert carry_fixtures["pure_depth_two"]["odd_run_support"]
    return {
        "status": "PASS",
        "scope": "finite exact checks only; infinite claims are proved in T16_DRAFT.md",
        "ledger_and_A1": ledger,
        "threshold_fixtures": threshold,
        "support_and_phi_fixtures": support,
        "C4_spacing_2_3": carry_fixtures,
        "margin_coordinate_map": {"words": len(margin_rows), "rows": margin_rows,
                                  "gap_events": gap_events},
        "T8_consistency": {"gap_window_events": gap_events,
                           "all_support_events_in_C4_fixtures": odd_events,
                           "fixtures": {
                               name: {"gap": len(row["gap_support"]),
                                      "odd_run": len(row["odd_run_support"])}
                               for name, row in carry_fixtures.items()
                           },
                           "reading": "gap events are one disjunct; all support is the union"},
        "window_certificates": windows,
        "mutation_teeth": list(MUTATIONS),
    }


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--output", type=Path,
                   default=Path(__file__).with_name("deposit_ledger_output.json"))
    p.add_argument("--run-stamp", default="unstamped",
                   help="provenance label copied into the JSON record")
    p.add_argument("--mutation", choices=MUTATIONS)
    return p.parse_args()


def main() -> int:
    args = parse_args()
    result = run(args.mutation)
    result["run_stamp"] = args.run_stamp
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"[{args.run_stamp}] T16 DEPOSIT LEDGER PROBE PASS: "
          f"ledger={result['ledger_and_A1']['checks']} "
          f"gap_events={result['margin_coordinate_map']['gap_events']} "
          f"teeth={len(MUTATIONS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
