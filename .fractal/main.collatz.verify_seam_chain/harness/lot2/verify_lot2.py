#!/usr/bin/env python3
"""Independent exact-integer audit of the even-bank ledger-cap page.

This does not import or execute the frozen evidence driver.  It uses three
different primitives:

* direct algebraic enumeration of legal exit parameters for the half-open
  even-bank telescope;
* an exact rational dyadic-head/geometric-tail enclosure for the fence word;
* exact comparison of powers of 2 and 3 for the stage-doubled word.

The last leg certifies the refutation: in the only stage ordering instantiated
by the frozen evidence, the claimed divergent series is actually convergent.
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction as F


EXPECTED_STAGE_A = [4, 11, 41, 158, 627, 2503, 10006, 40019, 160073]


def require(condition: bool, tag: str, detail: str = "") -> None:
    if not condition:
        raise AssertionError(f"{tag}: {detail}")


def v2(n: int) -> int:
    require(n > 0, "v2-domain", f"n={n}")
    return (n & -n).bit_length() - 1


def telescope_leg(max_a: int, cut_mode: str) -> dict[str, object]:
    """Enumerate exit parameters A directly; no Collatz-orbit simulation."""
    require(9 <= max_a <= 100_000, "telescope-bound", f"max_a={max_a}")
    checked = 0
    sample = None
    for A in range(3, max_a + 1, 2):
        if A % 3:
            continue
        g = v2(A - 1)
        if cut_mode == "exact":
            indices = range(0, g)
        elif cut_mode == "omit-exit":
            indices = range(1, g)
        elif cut_mode == "include-next":
            indices = range(0, g + 1)
        else:
            raise AssertionError(f"unknown-cut-mode: {cut_mode}")

        product = F(1)
        for h in indices:
            x = (A - 1) >> h
            product *= F(x + 2, x + 1)
        target = F(A + (1 << g) - 1, A)
        require(
            product == target,
            "telescope-window-cut",
            f"A={A} g={g} mode={cut_mode} got={product} target={target}",
        )
        checked += 1
        if A == 9:
            sample = (A, g, product)

    require(checked > 0 and sample is not None, "telescope-nonvacuity")
    return {"checked": checked, "sample": sample}


def fence_term(j: int) -> F:
    """2^{-R_j} for d_i=1 at power-of-two i>=1, d_i=2 otherwise, g_i=1."""
    require(j >= 1, "fence-index", f"j={j}")
    kappa = (j - 1).bit_length()
    D = 2 * j - kappa
    E = j
    return F(1 << (D + E), 3**D)


def alternating_ln2_lower(number_of_terms: int) -> F:
    """An even alternating partial sum, hence a strict lower bound on ln 2."""
    require(number_of_terms > 0 and number_of_terms % 2 == 0, "ln2-even-terms")
    value = F(0)
    for k in range(1, number_of_terms + 1):
        value += F(1 if k & 1 else -1, k)
    return value


def fence_series_leg(head_n: int) -> dict[str, object]:
    require(1 <= head_n <= 2_000, "fence-head-bound", f"head_n={head_n}")
    head = sum((fence_term(j) for j in range(1, head_n + 1)), F(0))

    # For every j>=2, kappa_j powers of two lie below j.  Since 3/2 <= 2,
    # (3/2)^kappa <= (3/2)j.  Thus the remaining term is bounded by
    # (3/2)j(8/9)^j.  Sum that tail in closed form from M=head_n+1.
    x = F(8, 9)
    M = head_n + 1
    tail = F(3, 2) * x**M * (F(M, 1) / (1 - x) + x / (1 - x) ** 2)
    enclosure = head + tail
    require(
        enclosure < 31,
        "fence-whole-series-below-31",
        f"head_n={head_n} enclosure={enclosure}",
    )

    ln2_lower = alternating_ln2_lower(128)
    require(ln2_lower > F(31, 45), "bank-below-45", f"lower={ln2_lower}")
    return {
        "head_n": head_n,
        "enclosure_margin": 31 * enclosure.denominator - enclosure.numerator,
        "enclosure_denominator": enclosure.denominator,
        "ln2_margin": 45 * ln2_lower.numerator - 31 * ln2_lower.denominator,
        "ln2_denominator": ln2_lower.denominator,
    }


def stage_net_positive(A: int, B: int) -> bool:
    """A*log2(9/8)-B*log2(4/3)>0, decided by one integer comparison."""
    require(A >= 0 and B >= 1, "stage-net-domain", f"A={A} B={B}")
    return 3 ** (2 * A + B) > 2 ** (3 * A + 2 * B)


def least_positive_A(B: int) -> int:
    """Least A with positive stage net, by a bounded exact binary search."""
    lo, hi = 0, 4 * B + 4
    require(not stage_net_positive(lo, B), "stage-search-lower", f"B={B}")
    require(stage_net_positive(hi, B), "stage-search-upper", f"B={B}")
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if stage_net_positive(mid, B):
            hi = mid
        else:
            lo = mid
    return hi


def log2_3_window(q: int) -> tuple[F, F]:
    """Exact p/q < log2(3) < (p+1)/q, used only to audit endpoint pairing."""
    require(q > 0 and q <= 1 << 21, "window-q-bound", f"q={q}")
    three_q = 3**q
    lo, hi = (3 * q) // 2, (8 * q) // 5
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if three_q > 2**mid:
            lo = mid
        else:
            hi = mid
    require(three_q > 2**lo and three_q < 2 ** (lo + 1), "window-certificate")
    return F(lo, q), F(lo + 1, q)


def stage_counterexample_leg(max_stage: int, extra_gains: int) -> dict[str, object]:
    require(0 <= max_stage <= 8, "stage-bound", f"max_stage={max_stage}")
    require(0 <= extra_gains <= 2, "extra-gains-bound", f"extra={extra_gains}")

    # This is exactly the rational coefficient used by frozen leg (F):
    # A_n=floor(r*B_n)+2.  A second, finer exact window below proves that the
    # resulting true stage net has a positive linear-in-B margin.
    L20, H20 = log2_3_window(1 << 20)
    r = (2 - H20) / (2 * L20 - 3)

    rows: list[tuple[int, int, int]] = []
    for n in range(max_stage + 1):
        B = 4**n
        amin = least_positive_A(B)
        frozen_A = int(r * B) + 2
        # extra_gains=1 reproduces the frozen displayed rows. A mutation of
        # zero removes one safety gain from each formula-generated A.
        A = frozen_A + extra_gains - 1

        # Every frozen displayed A_n has at least one gain beyond the least
        # positive A (stage 8 has two).  One such extra gain is what gives a
        # uniform stage-net lower bound alpha=log2(9/8).
        require(
            stage_net_positive(A - 1, B),
            "stage-extra-gain",
            f"n={n} A={A} amin={amin} B={B} extra_gains={extra_gains}",
        )
        if extra_gains == 1 and n < len(EXPECTED_STAGE_A):
            require(
                A == EXPECTED_STAGE_A[n],
                "frozen-stage-A",
                f"n={n} got={A} frozen={EXPECTED_STAGE_A[n]}",
            )
        rows.append((n, A, B))

    # Exact geometric proof for the infinite extension:
    # gain blocks multiply t_j=2^{-R_j} by U=8/9; loss blocks by V=4/3.
    # Minimality plus one gain makes each stage endpoint < U times its start.
    # Gain terms sum to < U/(1-U)=8 starts; reversing the loss run from its
    # endpoint gives < 1/(1-1/V)=4 endpoints.  Therefore each stage contributes
    # <12 starts and starts are <U^n, giving total <108.
    U, V = F(8, 9), F(4, 3)
    gain_bound = U / (1 - U)
    reverse_loss_bound = F(1, 1) / (1 - F(1, 1) / V)
    per_stage_bound = gain_bound + reverse_loss_bound
    total_bound = per_stage_bound / (1 - U)
    require(gain_bound == 8, "gain-geometric-bound", f"value={gain_bound}")
    require(reverse_loss_bound == 4, "loss-geometric-bound", f"value={reverse_loss_bound}")
    require(total_bound == 108, "stage-total-bound", f"value={total_bound}")

    L21, _ = log2_3_window(1 << 21)
    gamma_lower = (2 * r + 1) * L21 - (3 * r + 2)
    require(gamma_lower > 0, "fixed-stage-rule-positive-margin", f"value={gamma_lower}")

    # Audit the frozen driver's interval-endpoint pairing at its largest stage.
    up_lo, up_hi = 2 * L20 - 3, 2 * H20 - 3
    dn_lo, dn_hi = L20 - 2, H20 - 2
    _, A8, B8 = rows[-1]
    wrong_lo = A8 * up_lo + B8 * dn_hi
    wrong_hi = A8 * up_hi + B8 * dn_lo
    correct_lo = A8 * up_lo + B8 * dn_lo
    correct_hi = A8 * up_hi + B8 * dn_hi
    require(correct_lo < wrong_lo, "cross-paired-lower-not-lower")
    require(wrong_hi < correct_hi, "cross-paired-upper-not-upper")
    require(correct_lo > 0, "corrected-finite-net-positive")

    return {
        "rows": rows,
        "total_bound": total_bound,
        "fixed_rule": r,
        "gamma_lower": gamma_lower,
        "wrong_lower_gap": wrong_lo - correct_lo,
        "wrong_upper_gap": correct_hi - wrong_hi,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--telescope-max-a", type=int, default=4095)
    parser.add_argument(
        "--cut-mode",
        choices=("exact", "omit-exit", "include-next"),
        default="exact",
    )
    parser.add_argument("--fence-head", type=int, default=128)
    parser.add_argument("--max-stage", type=int, default=8)
    parser.add_argument("--stage-extra-gains", type=int, default=1)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        telescope = telescope_leg(args.telescope_max_a, args.cut_mode)
        A, g, product = telescope["sample"]
        print(
            "PASS telescope-cut "
            f"cases={telescope['checked']} sample_A={A} sample_g={g} "
            f"sample_product={product} cut=[0,g)"
        )

        fence = fence_series_leg(args.fence_head)
        print(
            "PASS fence-whole-series "
            f"head={fence['head_n']} exact_margin="
            f"{fence['enclosure_margin']}/{fence['enclosure_denominator']} "
            "proves_sum_lt_31"
        )
        print(
            "PASS bank-log-bound "
            f"alternating_ln2_margin="
            f"{fence['ln2_margin']}/{fence['ln2_denominator']} "
            "proves_31_over_ln2_lt_45"
        )

        stage = stage_counterexample_leg(args.max_stage, args.stage_extra_gains)
        encoded_rows = ",".join(f"{n}:{A}:{B}" for n, A, B in stage["rows"])
        print(f"PASS frozen-stage-match n:A:B={encoded_rows}")
        print(
            "PASS fixed-stage-rule "
            f"r={stage['fixed_rule']} true_net_per_B_gt={stage['gamma_lower']}"
        )
        print(
            "PASS interval-endpoint-attack "
            f"lower_cross_gap={stage['wrong_lower_gap']} "
            f"upper_cross_gap={stage['wrong_upper_gap']}"
        )
        print(
            "REFUTATION CERTIFIED stage-doubled frozen ordering: "
            f"sum_j 2^(-R_j) < {stage['total_bound']}, not infinity"
        )
        print("OVERALL PASS -- page is refuted-as-stated")
        return 0
    except AssertionError as exc:
        print(f"FAIL {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
