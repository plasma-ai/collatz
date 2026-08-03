#!/usr/bin/env python3
"""CONVERGE 3.17 new work: three laws beyond the attack product.

N1  the zero-carry closed form of the segment defect
      delta(v) = -K0(v),  K0(v) = sum_{j: v_j=0} 2^j 3^{o(v_{>j})},
    with the append recursion delta(u0)=delta(u)-2^{|u|}, delta(u1)=3 delta(u),
    delta(empty)=0; hence delta(v) <= 0 with equality iff v = 1^q, the carry
    identity 3^{o(v)} = K(v) + 2^{|v|} - K0(v), and the POSITIVE-TERM form of
    the hit recurrence   2^{h+L'} H' = 3^{L+b} H + K0(v).

N2  totalisation of the transfer law over the FULL pd stream: for two forced
    windows with t <= t' <= t+L (nested / overlapping, the case the attack's
    nonoverlap hypothesis excludes) the segment is 1^s, so delta = 0, the
    centre is unchanged, A(t',L') = A(t,L), and H' = 3^s H.

N3  the depth/clearance valuation law at consecutive EXACT-depth pd anchors:
      L' = v2(3^{L+b} H + K0(v)) - h,
    so H1's TENDING horn along the pd-anchor stream is exactly
      v2(3^{L_i+b_i} H_i + K0(v_i)) - h_i -> infinity.

Every law is checked exhaustively on words and on real integer orbits.  Mutation
controls at the end: falsifying each law must make this program exit nonzero.
Stdlib only, exact integers.
"""

from __future__ import annotations

import sys


MUTATIONS = ("none", "n1_zero_carry_sign", "n2_nested_center", "n3_valuation_off_by_one")
MUT = "none"


def fail(law: str, ctx: str) -> None:
    raise AssertionError(f"{law}: {ctx}")


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    return (x & -x).bit_length() - 1


def K(seg) -> int:
    """K(u) of DERIVATION (1.2): sum over ONE positions."""
    out = 0
    for j, bit in enumerate(seg):
        out = 3 * out + (1 << j) if bit else out
    return out


def K0(seg) -> int:
    """N1's zero-carry, from the closed form: the 3-weight counts ONES after j,
    while the sum runs over the ZERO positions."""
    ones_after = [0] * (len(seg) + 1)
    for j in range(len(seg) - 1, -1, -1):
        ones_after[j] = ones_after[j + 1] + seg[j]
    closed = sum(
        (1 << j) * 3 ** ones_after[j + 1] for j in range(len(seg)) if not seg[j]
    )
    return closed


def K0_by_recursion(seg) -> int:
    """-delta by N1's append recursion: d(u0)=d(u)-2^|u|, d(u1)=3 d(u)."""
    d = 0
    for j, bit in enumerate(seg):
        d = 3 * d if bit else d - (1 << j)
    return -d


def prefix(word):
    odd = [0]
    carry = [0]
    for n, bit in enumerate(word):
        odd.append(odd[-1] + bit)
        carry.append(3 * carry[-1] + (1 << n) if bit else carry[-1])
    return odd, carry


def least_rep(odd, carry, n):
    if n == 0:
        return 0
    mod = 1 << n
    return (-carry[n] * pow(3, -odd[n], mod)) % mod


def one_runs(word):
    out = []
    j = 0
    while j < len(word):
        if not word[j]:
            j += 1
            continue
        s = j
        while j < len(word) and word[j]:
            j += 1
        out.append((s, j - s))
    return out


# ------------------------------------------------------------------ N1 checks

def check_N1_exhaustive(max_len: int) -> int:
    checked = 0
    for n in range(0, max_len + 1):
        for mask in range(1 << n):
            v = [(mask >> j) & 1 for j in range(n)]
            b, k = sum(v), K(v)
            delta = 3 ** b - k - (1 << n)
            k0 = K0(v)
            if MUT == "n1_zero_carry_sign":
                k0 = -k0
            if delta != -k0:
                fail("N1/zero-carry-closed-form", f"n={n} mask={mask}")
            if K0_by_recursion(v) != k0:
                fail("N1/append-recursion", f"n={n} mask={mask}")
            # 3^{o(v)} = K(v) + 2^{|v|} - K0(v)
            if 3 ** b != k + (1 << n) - k0:
                fail("N1/carry-identity", f"n={n} mask={mask}")
            # sign law: delta <= 0, equality iff v is all ones
            all_ones = all(v)
            if (delta == 0) != all_ones or delta > 0:
                fail("N1/sign-law", f"n={n} mask={mask} delta={delta}")
            checked += 1
    return checked


# --------------------------------------------------------- N2 and N3 on orbits

def orbit(seed: int):
    x = seed
    vals = []
    while x != 1:
        vals.append(x)
        x = T(x)
    for _ in range(6):
        vals.append(x)
        x = T(x)
    return vals


def pd_times(vals):
    depth = [v2(y + 1) for y in vals]
    score = [3 * depth[j] - 2 * j for j in range(len(vals))]
    flag = [False] * len(vals)
    run = None
    for j in range(len(vals) - 1, -1, -1):
        flag[j] = run is None or score[j] >= run
        run = score[j] if run is None else max(run, score[j])
    return depth, flag


def check_orbits(seed_max: int) -> dict[str, int]:
    tally = {
        "seeds": 0,
        "pd_times": 0,
        "nested_pairs": 0,
        "boundary_pairs": 0,
        "valuation_law_exact_depth": 0,
        "positive_term_form": 0,
    }
    for seed in range(1, seed_max + 1):
        vals = orbit(seed)
        depth, flag = pd_times(vals)
        odd, carry = prefix([y & 1 for y in vals])
        word = [y & 1 for y in vals]
        times = [j for j in range(len(vals)) if flag[j] and depth[j] >= 1]
        tally["pd_times"] += len(times)
        for a, bb in zip(times, times[1:]):
            L, Lp = depth[a], depth[bb]
            end = a + L
            if bb <= end:
                # N2: nested / overlapping windows.  Segment is 1^s.
                s = bb - a
                seg = word[a:bb]
                if any(x == 0 for x in seg):
                    fail("N2/nested-segment-all-ones", f"seed={seed} {a}->{bb}")
                if 3 ** sum(seg) - K(seg) - (1 << s) != 0:
                    fail("N2/nested-delta-zero", f"seed={seed} {a}->{bb}")
                # centres coincide exactly (cross-multiplied)
                lhs = -(carry[bb] + (1 << bb)) + (carry[a] + (1 << a)) * 3 ** (
                    odd[bb] - odd[a]
                )
                target = 0
                if MUT == "n2_nested_center":
                    target = 1
                if lhs != target:
                    fail("N2/nested-centre-unchanged", f"seed={seed} {a}->{bb}")
                # H' = 3^s H
                H = (vals[a] + 1) >> L
                Hp = (vals[bb] + 1) >> Lp
                if Lp != L - s or Hp != 3 ** s * H:
                    fail("N2/nested-hit", f"seed={seed} {a}->{bb}")
                tally["nested_pairs"] += 1
            else:
                seg = word[end:bb]
                h = len(seg)
                b, k = sum(seg), K(seg)
                k0 = K0(seg)
                H = (vals[a] + 1) >> L
                Hp = (vals[bb] + 1) >> Lp
                # N1 positive-term form of the hit recurrence
                if (1 << (h + Lp)) * Hp != 3 ** (L + b) * H + k0:
                    fail("N1/positive-term-hit", f"seed={seed} {a}->{bb}")
                tally["positive_term_form"] += 1
                # N3 valuation law, at EXACT depth on both sides (H, H' odd)
                if H & 1 and Hp & 1:
                    lhs = v2(3 ** (L + b) * H + k0) - h
                    rhs = Lp + (1 if MUT == "n3_valuation_off_by_one" else 0)
                    if lhs != rhs:
                        fail("N3/valuation-law", f"seed={seed} {a}->{bb}")
                    tally["valuation_law_exact_depth"] += 1
                tally["boundary_pairs"] += 1
        tally["seeds"] += 1
    return tally


def main() -> int:
    global MUT
    MUT = sys.argv[1] if len(sys.argv) > 1 else "none"
    if MUT not in MUTATIONS:
        print(f"unknown mutation {MUT}")
        return 2
    print(f"mutation = {MUT}")
    n = check_N1_exhaustive(14)
    print(f"N1: zero-carry closed form, append recursion, carry identity and")
    print(f"    sign law verified on all {n} words of length <= 14")
    tally = check_orbits(4095)
    print("N2/N3 on the FULL pd stream of every orbit, seeds 1..4095:")
    for key in sorted(tally):
        print(f"    {key} = {tally[key]}")
    print("PASS")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except AssertionError as exc:
        print(f"FAIL {exc}")
        sys.exit(1)
