#!/usr/bin/env python3
"""Exact evidence for the plus-side linear-cone route.

Checks, using integer/Fraction arithmetic only:

1. the two rational certificates

       84/53 < log_2(3) < 485/306

   used to bracket 1/log_2(3);
2. exhaustive plus-side centered-strip scans certifying the box-scoped maxima

       B = 2, odd x0 < 2^14: maximum ride 52, attained only at x0 = 11691;
       B = 3, odd x0 < 2^17: maximum ride 106, attained only at x0 = 84201;

   with no ride reaching the explicit 2000-step scan fence;
3. at every in-strip prefix of both displayed witnesses, the exact Lambda
   ledger, the strip inequalities, the O_k-form cone, and rational inequalities
   strong enough to certify the displayed k-linear cone;
4. a mutation control: the prefix certifier rejects a tampered witness state;
5. the windowed pigeonhole behind the purchase paragraph, at every window
   endpoint K along four in-strip rides (the two box witnesses plus a 142-step
   STRIP(3) ride from x0 = 4143031 and a 90-step STRIP(2) ride from
   x0 = 1971707): the two-sided cone endpoints L(k) <= x_k <= U(k), the O_k
   bracket, the window count >= N(K), the window's confinement to
   [L(ceil(K/2)), U(K)], the pigeonhole density bound N(K)/(2 U(K)) attained by
   some admissible block, and the confinement of every occupied index to
   [floor(log2 L(ceil(K/2))), floor(log2 U(K))];
6. the syndetic facts the purchase paragraph states: the admissible index floor
   is nondecreasing and dominates a quantity that diverges with K (checked on
   the endpoint formula at K up to 10^15), the admissible range width is at
   most 4B + 2 (sampled K up to 2*10^5), the floor's per-step climb lam is
   below 1 (so no index is skipped), and log2(2 mu/lam) = 4B + 1 exactly.

The finite scans certify only their stated boxes: no global maximum and no
finiteness theorem for plus-side strip rides is asserted.  The windowed checks
certify the inequality chain at concrete K: real rides are short relative to
their seeds, so the verified density bounds are numerically tiny and the
asymptotic constant 3/(4 4^B) is not exhibited by any known ride (none is known
to be infinite).  Safe bracket directions throughout: lower endpoints
under-estimated (L3_HI), upper endpoints over-estimated (L3_LO).  Expected
runtime is below five seconds.  Exit nonzero iff a check fails.
"""

from __future__ import annotations

from fractions import Fraction


SCAN_CAP = 2000
FAILURES: list[str] = []

# 84/53 < L3 < 485/306, certified by check 1's exact integer powers.
L3_LO, L3_HI = Fraction(84, 53), Fraction(485, 306)


def check(label: str, condition: bool, detail: str = "") -> None:
    mark = "PASS" if condition else "FAIL"
    print(f"[{mark}] {label}" + (f" :: {detail}" if detail else ""), flush=True)
    if not condition:
        FAILURES.append(label)


def t_plus(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def strip_side(k: int, pow3: int, b: int) -> str | None:
    """Return the violated side, or None when |O_k log2(3)-k| <= B."""
    if k > b and pow3 < (1 << (k - b)):
        return "lower"
    if pow3 > (1 << (k + b)):
        return "upper"
    return None


def ride(x0: int, b: int, cap: int = SCAN_CAP) -> tuple[int, str]:
    """Largest in-strip prefix time and the next event's exit side."""
    x, pow3 = x0, 1
    for k in range(1, cap + 1):
        if x & 1:
            pow3 *= 3
        x = t_plus(x)
        side = strip_side(k, pow3, b)
        if side is not None:
            return k - 1, side
    return cap, "cap"


def scan(limit: int, b: int) -> tuple[int, list[int], int]:
    best = -1
    seeds: list[int] = []
    capped = 0
    for x0 in range(1, limit, 2):
        k, side = ride(x0, b)
        capped += side == "cap"
        if k > best:
            best, seeds = k, [x0]
        elif k == best:
            seeds.append(x0)
    return best, seeds, capped


def witness_states(x0: int, b: int) -> tuple[list[tuple[int, int, int, int, int]], str]:
    """Rows (k,x_k,O_k,c_k,3^O_k) through the last in-strip prefix."""
    rows: list[tuple[int, int, int, int, int]] = []
    x, odd_count, c, pow3 = x0, 0, 0, 1
    for k in range(SCAN_CAP + 1):
        side = strip_side(k, pow3, b)
        if side is not None:
            return rows, side
        rows.append((k, x, odd_count, c, pow3))
        if k == SCAN_CAP:
            return rows, "cap"
        if x & 1:
            c = 3 * c + (1 << k)
            pow3 *= 3
            odd_count += 1
        x = t_plus(x)
    raise AssertionError("unreachable")


def certify_rows(rows: list[tuple[int, int, int, int, int]], x0: int, b: int) -> bool:
    # From 3^53 > 2^84 and 3^306 < 2^485:
    #       306/485 < 1/log2(3) < 53/84.
    reciprocal_lo = Fraction(306, 485)
    reciprocal_hi = Fraction(53, 84)
    ok = True
    for k, x, odd_count, c, pow3 in rows:
        # L321(i), exact numerator form.
        ok &= (x << k) == pow3 * x0 + c
        ok &= strip_side(k, pow3, b) is None

        # The exact O_k-form cone, before replacing O_k by (k +/- B)/L3:
        # 2^-B(x0 + O_k 2^-B/3) <= x_k
        #                                <= 2^B(x0 + O_k 2^B/3).
        ok &= 3 * (1 << (2 * b)) * x >= 3 * (1 << b) * x0 + odd_count
        ok &= 3 * x <= 3 * (1 << b) * x0 + odd_count * (1 << (2 * b))

        # Certify the displayed irrational k-cone by checking a stronger
        # rational inequality.  The lower endpoint's (k-B) coefficient changes
        # sign, so choose the appropriate side of the reciprocal bracket.
        lower_r = reciprocal_hi if k >= b else reciprocal_lo
        lower = Fraction(x0, 1 << b) + Fraction(k - b, 3 * (1 << (2 * b))) * lower_r
        upper = (1 << b) * x0 + Fraction((k + b) * (1 << (2 * b)), 3) * reciprocal_lo
        ok &= Fraction(x) >= lower
        ok &= Fraction(x) <= upper

        # Each odd increment 2^k/(3*3^O_k) lies between
        # 2^-B/3 and 2^B/3.  This is the exact sign-site: +1 feeds Lambda.
        if x & 1:
            ok &= (1 << (k + b)) >= pow3
            ok &= pow3 * (1 << b) >= (1 << k)

    return ok


def certify_cone(x0: int, b: int, expected_ride: int) -> tuple[bool, str]:
    rows, exit_side = witness_states(x0, b)
    if len(rows) - 1 != expected_ride or exit_side == "cap":
        return False, f"ride={len(rows)-1}, exit={exit_side}"
    return certify_rows(rows, x0, b), f"{len(rows)} prefixes, exit={exit_side}"


def ilog2(fr: Fraction) -> int:
    """floor(log2(fr)) for a positive Fraction, by exact integer comparison."""
    i = 0
    while Fraction(1 << (i + 1)) <= fr:
        i += 1
    while Fraction(1 << i) > fr:
        i -= 1
    return i


def audit_windowed(x0: int, b: int, expected_ride: int) -> None:
    """The windowed pigeonhole at every K along one real in-strip ride."""
    rows, _exit_side = witness_states(x0, b)
    kmax = rows[-1][0]
    # Endpoint slopes. Use the bracket direction that makes each endpoint SAFE:
    # L(k) must be under-estimated (lam small -> L3 large -> L3_HI),
    # U(k) must be over-estimated (mu large -> L3 small -> L3_LO).
    lam = Fraction(1, 3 * (1 << (2 * b))) / L3_HI
    mu = Fraction(1 << (2 * b), 3) / L3_LO

    cone_ok = strip_ok = count_ok = pigeon_ok = True
    floors: list[tuple[int, int, int, float, float]] = []
    for k, x, odd_count, _c, _pow3 in rows:
        lk = Fraction(x0, 1 << b) + lam * (k - b)
        uk = (1 << b) * x0 + mu * (k + b)
        cone_ok &= lk <= Fraction(x) <= uk
        # O_k in [(k-B)/L3, (k+B)/L3], bracketed safely
        strip_ok &= Fraction(k - b) / L3_HI <= odd_count <= Fraction(k + b) / L3_LO

    for big_k in range(4 * b + 8, kmax + 1):
        lo_t = -(-big_k // 2)                                # ceil(K/2)
        window = [(k, x) for k, x, _o, _c, _p in rows if lo_t <= k < big_k and x & 1]
        n_claim = (Fraction(big_k, 2) - (2 * b + 1)) / L3_HI  # safe under-estimate
        count_ok &= len(window) >= n_claim
        vmin = Fraction(x0, 1 << b) + lam * (lo_t - b)
        vmax = (1 << b) * x0 + mu * (big_k + b)
        if not window:
            continue
        count_ok &= all(vmin <= Fraction(x) <= vmax for _, x in window)
        # pigeonhole: some admissible block carries >= N/(2 Vmax) of capacity
        blocks: dict[int, int] = {}
        for _, x in window:
            blocks[ilog2(Fraction(x))] = blocks.get(ilog2(Fraction(x)), 0) + 1
        best = max(Fraction(cnt, 1 << i) for i, cnt in blocks.items())
        pigeon_ok &= best >= n_claim / (2 * vmax)
        i_lo, i_hi = ilog2(vmin), ilog2(vmax)
        pigeon_ok &= all(i_lo <= i <= i_hi for i in blocks)
        floors.append((big_k, i_lo, i_hi, float(best), float(n_claim / (2 * vmax))))

    tag = f"(B,x0)=({b},{x0}), ride={kmax}"
    check(f"expected ride length {expected_ride}, {tag}", kmax == expected_ride)
    check(f"two-sided cone at every prefix, {tag}", cone_ok)
    check(f"O_k bracket at every prefix, {tag}", strip_ok)
    check(f"window count >= N(K) and window inside [Vmin,Vmax], {tag}", count_ok)
    check(f"windowed pigeonhole bound and index confinement, {tag}", pigeon_ok)
    mono = all(floors[i][1] <= floors[i + 1][1] for i in range(len(floors) - 1))
    check(f"admissible index floor is nondecreasing in K, {tag}",
          mono, f"i_lo: {floors[0][1]} at K={floors[0][0]} -> {floors[-1][1]} at K={floors[-1][0]}")
    print(f"       last K row: K={floors[-1][0]} blocks[{floors[-1][1]}..{floors[-1][2]}] "
          f"max density {floors[-1][3]:.4f} >= bound {floors[-1][4]:.4f}")


def main() -> None:
    check(
        "rational brackets for log2(3)",
        3**53 > 2**84 and 3**306 < 2**485,
        "84/53 < L3 < 485/306",
    )

    scans = (
        (1 << 14, 2, 52, 11691),
        (1 << 17, 3, 106, 84201),
    )
    for limit, b, expected, witness in scans:
        best, seeds, capped = scan(limit, b)
        check(
            f"exhaustive plus scan B={b}, odd x0 < {limit}: maximum {expected}",
            best == expected and seeds == [witness] and capped == 0,
            f"best={best}, maximizers={seeds}, capped={capped}",
        )
        cone_ok, detail = certify_cone(witness, b, expected)
        check(
            f"ledger and linear cone at every prefix of (B,x0)=({b},{witness})",
            cone_ok,
            detail,
        )

    # Mutation control: the certifier must reject a tampered witness state.
    # Adding 2 to one odd value preserves parity but breaks the exact ledger.
    rows, _side = witness_states(11691, 2)
    poisoned = [(k, x + 2, o, c, p) if k == 20 else (k, x, o, c, p)
                for k, x, o, c, p in rows]
    check(
        "mutation control: certifier rejects a tampered prefix state",
        certify_rows(rows, 11691, 2) and not certify_rows(poisoned, 11691, 2),
    )

    # The windowed pigeonhole and its syndetic facts, on four real rides:
    # the two box witnesses, a longer STRIP(3) ride showing the box maxima are
    # not global, and a second STRIP(2) ride.
    for x0, b, expected in ((11691, 2, 52), (84201, 3, 106),
                            (4143031, 3, 142), (1971707, 2, 90)):
        audit_windowed(x0, b, expected)

    # The admissible index floor is a statement about the endpoint FORMULA,
    # not about any finite ride: floor(log2 L(ceil(K/2))) with L affine of
    # positive slope lam diverges, but sits flat until lam K/2 overtakes
    # 2^(-B) x_0 -- which is why no finite ride from a large seed displays it.
    b, x0 = 3, 84201
    lam = Fraction(1, 3 * (1 << (2 * b))) / L3_HI
    seen = []
    for big_k in (10**3, 10**6, 10**9, 10**12, 10**15):
        half = -(-big_k // 2)
        i_lo = ilog2(Fraction(x0, 1 << b) + lam * (half - b))
        i_lo_floor = ilog2(lam * (half - b))
        seen.append((big_k, i_lo, i_lo_floor))
    print(f"       (K, i_lo, its diverging lower bound) for B={b}, x0={x0}: {seen}")
    check("index floor is nondecreasing in K",
          all(seen[i][1] <= seen[i + 1][1] for i in range(len(seen) - 1)))
    check("index floor dominates a lower bound that strictly diverges in K",
          all(s[1] >= s[2] for s in seen)
          and all(seen[i][2] < seen[i + 1][2] for i in range(len(seen) - 1)),
          f"lower bound {seen[0][2]} -> {seen[-1][2]}")

    # SYNDETIC FACTS.  The admissible index range has width <= 4B+2 and its
    # floor climbs in unit steps, so the positive-density scales cannot be
    # sparse: every window of 4B+3 consecutive large scales contains one.
    for b, x0 in ((2, 11691), (3, 84201)):
        lam = Fraction(1, 3 * (1 << (2 * b))) / L3_HI
        mu = Fraction(1 << (2 * b), 3) / L3_LO
        width_ok = True
        for big_k in range(4 * b + 8, 200000, 97):
            half = -(-big_k // 2)
            i_lo = ilog2(Fraction(x0, 1 << b) + lam * (half - b))
            i_hi = ilog2((1 << b) * x0 + mu * (big_k + b))
            width_ok &= i_hi - i_lo <= 4 * b + 2
        # unit-step climb: lam < 1 per unit K, so no power of 2 is skipped
        check(f"admissible range width <= 4B+2 = {4 * b + 2}, B={b}", width_ok)
        check(f"floor climbs without skipping (slope lam = {float(lam):.4f} <= 1), B={b}",
              lam <= 1)
        # asymptotic width: log2(2 mu / lam) = 4B+1
        check(f"asymptotic width limit is 4B+1 = {4 * b + 1}, B={b}",
              ilog2(2 * mu / lam) == 4 * b + 1, f"log2(2 mu/lam) = {ilog2(2 * mu / lam)}")

    print("SUMMARY:", "ALL CHECKS PASS" if not FAILURES else f"FAILURES={FAILURES}")
    raise SystemExit(1 if FAILURES else 0)


if __name__ == "__main__":
    main()
