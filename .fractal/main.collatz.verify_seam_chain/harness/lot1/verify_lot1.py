"""Independent exact-arithmetic attack on the reset-toll ceiling page.

This is deliberately not the author's forward-orbit battery:

* admissible one-hop tuples are generated backwards from the hop equation;
* the quantifier seam is tested in the max-plus anchor ledger directly, using
  periodic words whose infinite clearance is computed over one full period;
* a small forward-orbit scan is included only as corroboration, not as the
  verdict carrier.

Every search bound is a required command-line input.  There is no floating
point, random seed, network input, or third-party dependency.
"""

from __future__ import annotations

import argparse
from fractions import Fraction


class Failure(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise Failure(message)


def v2(n: int) -> int:
    require(n > 0, f"v2 domain error: n={n}")
    return (n & -n).bit_length() - 1


def reverse_hop_leg(
    max_depth: int, max_gap: int, max_next_depth: int, max_mantissa: int
) -> int:
    """Generate hops from (g,d',m') rather than from shortcut-T orbits."""
    count = 0
    identity = 0
    strict = 0
    for d in range(1, max_depth + 1):
        power3 = 3**d
        for g in range(1, max_gap + 1):
            carry = 2**g - 1
            for dp in range(1, max_next_depth + 1):
                for mp in range(1, max_mantissa + 1, 2):
                    B = 2 ** (dp + g) * mp
                    A = B - carry
                    if A <= 0 or A % power3:
                        continue
                    m = A // power3
                    if not (m & 1):
                        continue
                    count += 1
                    q = max(0, 3 * dp - 2 * g)
                    theta = 2 * g + q - 3 * dp
                    require(v2(A - 1) == g, f"gap mismatch on {(d,m,g,dp,mp)}")
                    require(B == A + carry, f"hop mismatch on {(d,m,g,dp,mp)}")
                    require(
                        3 * dp <= 2 * g + q,
                        f"local toll mismatch on {(d,m,g,dp,mp)}",
                    )
                    require(theta >= 0, f"negative theta on {(d,m,g,dp,mp)}")
                    require(
                        (theta == 0) == (3 * dp >= 2 * g),
                        f"identity-branch iff mismatch on {(d,m,g,dp,mp)}",
                    )
                    require(
                        2 ** (3 * (dp + g)) * mp**3 == B**3,
                        f"cubed hop mismatch on {(d,m,g,dp,mp)}",
                    )
                    require(
                        2 ** (5 * g + q) * mp**3 == 2**theta * B**3,
                        f"slack identity mismatch on {(d,m,g,dp,mp)}",
                    )
                    require(
                        A**3 < 2 ** (5 * g + q) * mp**3,
                        f"Archimedean toll mismatch on {(d,m,g,dp,mp)}",
                    )
                    if theta == 0:
                        identity += 1
                    else:
                        strict += 1

    require(count > 0, "reverse enumeration generated no admissible hops")
    # A mutation control that must be rejected.
    A, g, q, mp = 27, 1, 1, 7
    require(
        not (A**3 < 2 ** (4 * g + q) * mp**3),
        "coefficient-4g mutation unexpectedly survived",
    )
    print(
        "PASS reverse-hop leg "
        f"admissible={count} identity_branch={identity} strict_branch={strict}"
    )
    print(
        "  FAIL_INPUT reverse-hop: accepting exponent 4g+q at "
        "(d,m,g,d',m')=(3,1,1,1,7) would fail this leg"
    )
    return count


def tie_inclusive_leg() -> None:
    """Audit the live L577(C) tie witness without an exclusive case split."""
    d, g, dp, q_clear, q_next = 4, 1, 1, 1, 5
    reset = max(0, 3 * dp - 2 * g)
    carry = q_next - 2 * (dp + g)
    require(reset == carry == q_clear == 1, "L577(C) tie witness changed")
    require(q_clear == max(0, reset, carry), "inclusive maximum failed")
    require(not (reset > carry), "exclusive reset mutation accepted the tie")

    # The page's theta split includes equality and does not require reset to be
    # the unique maximizer.
    A, B, mp = 891, 892, 223
    q = max(0, 3 * dp - 2 * g)
    theta = 2 * g + q - 3 * dp
    require(theta == 0, "tie witness left the identity branch")
    require(B == 2 ** (dp + g) * mp == A + 2**g - 1, "tie hop failed")
    require(2 ** (5 * g + q) * mp**3 == B**3, "tie cube identity failed")
    print(
        "PASS tie-inclusive leg seed=27 anchor=18 "
        f"d={d} g={g} d'={dp} Q={q_clear} Q'={q_next} "
        f"reset={reset} carry={carry} theta={theta}"
    )
    print(
        "  FAIL_INPUT tie-inclusive: the mutation `reset > carry` rejects this "
        "actual equality case and would fail this leg"
    )


def periodic_clearances(ds: tuple[int, ...], gs: tuple[int, ...]) -> tuple[int, ...]:
    """Exact Q at each phase of an infinite periodic anchor ledger.

    In one period every future phase appears once.  The same phase in a later
    period is farther away by the positive period length and has the same depth,
    so its score is smaller.  Hence one full period computes the infinite max.
    """
    require(len(ds) == len(gs) and ds, "malformed periodic ledger")
    period = len(ds)
    out: list[int] = []
    for source in range(period):
        distance = 0
        best = 0
        for offset in range(1, period + 1):
            prev = (source + offset - 1) % period
            target = (source + offset) % period
            if offset == 1:
                distance = gs[source]
            else:
                distance += ds[prev] + gs[prev]
            best = max(best, 3 * ds[target] - 2 * distance)
        out.append(best)
    return tuple(out)


def check_recursion(
    ds: tuple[int, ...], gs: tuple[int, ...], clearances: tuple[int, ...]
) -> None:
    for i, q_clear in enumerate(clearances):
        nxt = (i + 1) % len(ds)
        reset = max(0, 3 * ds[nxt] - 2 * gs[i])
        carry = clearances[nxt] - 2 * (ds[nxt] + gs[i])
        require(
            q_clear == max(0, reset, carry),
            f"periodic recursion failed at phase={i}",
        )


def slope_runaway_one_period(ds: tuple[int, ...], gs: tuple[int, ...]) -> bool:
    odd = sum(ds)
    even = sum(gs)
    # (log2(3)-1) O - E > 0, without evaluating a logarithm.
    return 3**odd > 2 ** (odd + even)


def telescope_rhs_below_sampled_depth(
    sampled_depth: int, odd: int, even: int, sampled_q: int
) -> bool:
    """Check D > (c/5)O + E + Q/5 with c=5-3log2(3), exactly."""
    exponent = 5 * odd + 5 * even + sampled_q - 5 * sampled_depth
    if exponent >= 0:
        return 3 ** (3 * odd) > 2**exponent
    return 3 ** (3 * odd) * 2 ** (-exponent) > 1


def quantifier_seam_leg() -> None:
    """Exhibit cofinal bounded-Q phases not forming a bounded-Q tail."""
    # V=1 seam: the selected phase has depth 9 and Q=4, while intervening
    # phases carry the large clearances.  Repetition makes the phase cofinal.
    ds1 = (9, 2, 2, 2, 2)
    gs1 = (1, 1, 1, 1, 1)
    qs1 = periodic_clearances(ds1, gs1)
    check_recursion(ds1, gs1, qs1)
    require(qs1 == (4, 7, 13, 19, 25), f"unexpected V=1 Q vector: {qs1}")
    require(qs1[0] <= 5 and 5 * ds1[0] >= qs1[0], "selected V=1 phase not pd")
    require(slope_runaway_one_period(ds1, gs1), "V=1 word lacks slope runaway")
    # The page's claimed cap would give 9 <= 5/(5-2log2(3)).
    require(2**40 > 3**18, "exact refutation of claimed average cap failed")
    require(
        telescope_rhs_below_sampled_depth(
            ds1[0], sum(ds1), sum(gs1), qs1[0]
        ),
        "V=1 selected telescope has no bite with zero boundary term",
    )

    # V=0 seam: selected Q is identically zero on the cofinal selected phases,
    # yet skipped phases carry Q and the whole word has linear slope excess.
    ds0 = (9, 1, 2, 2, 2, 2)
    gs0 = (2, 1, 1, 1, 1, 1)
    qs0 = periodic_clearances(ds0, gs0)
    check_recursion(ds0, gs0, qs0)
    require(qs0 == (0, 4, 7, 13, 19, 25), f"unexpected V=0 Q vector: {qs0}")
    require(qs0[0] == 0 and 5 * ds0[0] >= qs0[0], "selected V=0 phase not pd")
    require(slope_runaway_one_period(ds0, gs0), "V=0 word lacks slope runaway")
    # The page's all-consecutive conclusion E >= (3/2)(O-d_source) fails
    # because Q=0 was supplied only at the selected, cofinal phases.
    require(
        2 * sum(gs0) < 3 * (sum(ds0) - ds0[0]),
        "V=0 cofinal/consecutive counterexample disappeared",
    )
    require(
        telescope_rhs_below_sampled_depth(
            ds0[0], sum(ds0), sum(gs0), qs0[0]
        ),
        "V=0 selected telescope has no bite with zero boundary term",
    )

    # Removing one filler is the exact negative control: the selected Q rises.
    short1_q = periodic_clearances((9, 2, 2, 2), (1, 1, 1, 1))[0]
    short0_q = periodic_clearances((9, 1, 2, 2, 2), (2, 1, 1, 1, 1))[0]
    require(short1_q == 7 > 5, f"V=1 negative control did not fire: {short1_q}")
    require(short0_q == 1 > 0, f"V=0 negative control did not fire: {short0_q}")

    print(
        "COUNTEREXAMPLE quantifier seam V=1 "
        f"d={ds1} g={gs1} Q={qs1} selected_phase=0 "
        f"sampled_depth={ds1[0]} O={sum(ds1)} E={sum(gs1)}"
    )
    print(
        "  exact slope certificate "
        f"3^{sum(ds1)}={3**sum(ds1)} > "
        f"2^{sum(ds1)+sum(gs1)}={2**(sum(ds1)+sum(gs1))}"
    )
    print(
        "  exact cap refutation "
        f"2^40={2**40} > 3^18={3**18}; hence "
        "9 > 5/(5-2log2(3))"
    )
    print(
        "COUNTEREXAMPLE quantifier seam V=0 "
        f"d={ds0} g={gs0} Q={qs0} selected_phase=0 "
        f"O={sum(ds0)} E={sum(gs0)}; "
        f"2E={2*sum(gs0)} < 3(O-d_selected)="
        f"{3*(sum(ds0)-ds0[0])}"
    )
    print(
        "  FAIL_INPUT quantifier seam: removing one depth-2 filler gives "
        f"selected Q={short1_q} (>5) in the V=1 word and Q={short0_q} (>0) "
        "in the V=0 word; either mutation must fail this leg"
    )


def bank_sign_leg() -> None:
    """Test the direction of the ceiling's exact P-slack identity."""
    s1 = 1
    sum_q = 0
    bank = Fraction(4, 3)
    ratio = Fraction(2) ** (sum_q - s1) * bank**3
    require(ratio == Fraction(32, 27) > 1, "bank-slack countermodel changed")
    require(not (sum_q >= s1), "synthetic summed-entry mutation did not fail")
    no_bank = Fraction(2) ** (sum_q - s1)
    require(no_bank == Fraction(1, 2) < 1, "P=1 negative control changed")
    print(
        "COUNTEREXAMPLE bank-sign inference "
        f"S1={s1} sumQ={sum_q} P={bank} "
        f"2^(sumQ-S1)P^3={ratio}>1 but sumQ>=S1 is false"
    )
    print(
        "  FAIL_INPUT bank-sign: setting P=1 gives ratio=1/2, so the window "
        "toll fails; the leg is sensitive to the sign of the bank slack"
    )


def shortcut_step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def actual_witness_leg(max_seed: int, step_cap: int) -> None:
    """Corroboration only: bounded scan for actual large-d, low-Q anchors."""
    witnesses: list[tuple[int, int, int, int]] = []
    seed63_data: tuple[list[int], list[int]] | None = None
    for seed in range(1, max_seed + 1):
        xs = [seed]
        for _ in range(step_cap):
            if xs[-1] == 1:
                break
            xs.append(shortcut_step(xs[-1]))
        else:
            raise Failure(f"actual scan hit step cap at seed={seed}")
        for _ in range(12):
            xs.append(shortcut_step(xs[-1]))
        depths = [v2(x + 1) for x in xs]
        if seed == 63:
            seed63_data = (xs, depths)
        anchors = [
            i
            for i, depth in enumerate(depths)
            if depth >= 1 and (i == 0 or depths[i - 1] == 0)
        ]
        for r in anchors:
            d = depths[r]
            e = r + d
            if e >= len(depths):
                continue
            q_clear = max(
                3 * depths[e + h] - 2 * h for h in range(len(depths) - e)
            )
            if d >= 6 and q_clear <= 5:
                witnesses.append((seed, r, d, q_clear))
                if len(witnesses) == 5:
                    break
        if len(witnesses) == 5:
            break
    require(len(witnesses) == 5, "bounded actual scan found fewer than five witnesses")
    require(seed63_data is not None, "actual scan did not reach seed 63")
    xs63, depths63 = seed63_data
    anchors63 = [
        i
        for i, depth in enumerate(depths63)
        if depth >= 1 and (i == 0 or depths63[i - 1] == 0)
    ]
    require(anchors63[:4] == [0, 9, 12, 16], "seed-63 anchor prefix changed")
    exit0 = depths63[0]
    q0 = max(
        3 * depths63[exit0 + h] - 2 * h
        for h in range(len(depths63) - exit0)
    )
    odd = sum(xs63[t] & 1 for t in range(0, 16))
    even = 16 - odd
    require((depths63[0], q0, odd, even) == (6, 0, 11, 5), "seed-63 seam changed")
    require(3**odd > 2 ** (odd + even), "seed-63 window lacks slope excess")
    require(
        2 * even < 3 * (odd - depths63[0]),
        "seed-63 window no longer exposes the selected/consecutive index seam",
    )
    print(
        f"PASS actual corroboration seeds=1..{max_seed} step_cap={step_cap} "
        f"witnesses={witnesses}"
    )
    print(
        "COUNTEREXAMPLE actual finite selected window "
        f"seed=63 selected_anchors=(0,16) source_d={depths63[0]} Q_source={q0} "
        f"O={odd} E={even} 3^O={3**odd}>2^(O+E)={2**(odd+even)} "
        f"but 2E={2*even}<3(O-d_source)={3*(odd-depths63[0])}"
    )
    print(
        "  FAIL_INPUT actual corroboration: --actual-max-seed 62 contains no "
        "depth>=6,Q<=5 witness and must fail this five-witness leg"
    )


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-depth", type=int, required=True)
    ap.add_argument("--max-gap", type=int, required=True)
    ap.add_argument("--max-next-depth", type=int, required=True)
    ap.add_argument("--max-mantissa", type=int, required=True)
    ap.add_argument("--actual-max-seed", type=int, required=True)
    ap.add_argument("--step-cap", type=int, required=True)
    args = ap.parse_args()
    for name, value in vars(args).items():
        require(value >= 1, f"{name} must be positive")
    return args


def main() -> int:
    args = parse_args()
    print("LOT 1 INDEPENDENT ATTACK -- exact integers/Fraction only")
    print(
        "bounds "
        f"d<={args.max_depth} g<={args.max_gap} d'<={args.max_next_depth} "
        f"odd_m'<={args.max_mantissa} actual_seeds=1..{args.actual_max_seed} "
        f"step_cap={args.step_cap}"
    )
    try:
        reverse_hop_leg(
            args.max_depth,
            args.max_gap,
            args.max_next_depth,
            args.max_mantissa,
        )
        tie_inclusive_leg()
        quantifier_seam_leg()
        bank_sign_leg()
        actual_witness_leg(args.actual_max_seed, args.step_cap)
    except Failure as exc:
        print(f"OVERALL FAIL -- {exc}")
        return 1
    print("OVERALL PASS -- both counterexamples and all mutation controls reproduced")
    print(
        "SCOPE: the max-plus countermodel refutes the cofinal-to-consecutive "
        "absorption step; it does not claim realization by a positive integer "
        "orbit or decide Collatz."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
