#!/usr/bin/env python3
"""CONVERGE 133.3: independent exact re-derivation of the toy annealed moment.

Written from the RULE as stated in `moment_and_stratification.md` sections 1
and 6 and the engine docstring -- not from the engine's code path.  Structural
differences from `annealed_moment.py` are deliberate:

  * the block map is written from the identity  f^s(x) = 3^s u - 1  for
    x + 1 = 2^s u, f(t) = (3t+1)/2, and that identity is *checked* per block by
    literally iterating f;
  * the modulus is recomputed at each depth as math.lcm(*conductors) over the
    whole prefix, never streamed;
  * admissibility is evaluated as a standalone predicate on the residual cell;
  * quantiles/mass shares are computed by explicit sorting and Fraction sums.

Everything is exact: Python ints and fractions.Fraction only.
"""

from __future__ import annotations

import sys
from decimal import Decimal, localcontext
from fractions import Fraction
from math import lcm

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

WINDOW = 8192
CELLS = ((41, 65), (306, 485))          # (K, A)
FAILS: list[str] = []


def sig18(q: Fraction) -> str:
    with localcontext() as ctx:
        ctx.prec = 18
        return str(Decimal(q.numerator) / Decimal(q.denominator))


def check(name: str, ok: bool, detail: str = "") -> None:
    print(f"CHECK {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAILS.append(name)


def three_free(n: int) -> int:
    while n % 3 == 0:
        n //= 3
    return n


def block(x: int, *, audit: bool = False) -> tuple[int, int, int, int]:
    """One crossing block from odd x > 1.  Returns (next, s, d, conductor)."""
    assert x > 1 and x % 2 == 1
    s = (x + 1 & -(x + 1)).bit_length() - 1     # v2(x+1)
    u = (x + 1) >> s
    y = 3**s * u - 1
    if audit:
        # independent check of the ascent identity: iterate f s times
        t = x
        for _ in range(s):
            assert t % 2 == 1
            t = (3 * t + 1) // 2
        assert t == y, "ascent identity failed"
        assert y % 2 == 0 or y == 0
    d = (y & -y).bit_length() - 1               # v2(y)
    nxt = y >> d
    assert nxt % 2 == 1
    return nxt, s, d, three_free(u)


def census(K: int, A: int, audit_blocks: int = 0) -> dict[int, list[tuple[int, int, int]]]:
    """Return depth -> list of (x, endpoint, L'_r(x)) for admissible prefixes."""
    delta = 2**A - 3**K
    assert delta > 0
    floor = Fraction(3**K - 2**K, delta)
    start = -(-floor.numerator // floor.denominator)          # ceil
    if start % 2 == 0:
        start += 1
    out: dict[int, list[tuple[int, int, int]]] = {}
    audited = 0
    for x in range(start, start + 2 * WINDOW, 2):
        cur, letters, ones, conds = x, 0, 0, []
        for depth in range(1, K + 1):
            if cur <= 1:
                break
            do_audit = audited < audit_blocks
            audited += do_audit
            cur, s, d, c = block(cur, audit=do_audit)
            conds.append(c)
            letters += s + d
            ones += s
            # residual tail cell must stay nonempty: k >= 1 and a >= k
            if K - ones < 1 or A - letters < K - ones:
                break
            if cur == 1:
                break
            out.setdefault(depth, []).append((x, cur, lcm(*conds)))
    return out, start


def blocks_to_one(x: int, cap: int = 16) -> int | None:
    cur = x
    for h in range(1, cap + 1):
        if cur <= 1:
            return h - 1
        cur = block(cur)[0]
        if cur == 1:
            return h
    return None


def main() -> int:
    for K, A in CELLS:
        tag = f"cell_{A}_{K}"
        rows, start = census(K, A, audit_blocks=2000)
        depths = sorted(rows)
        horizon = max(depths)
        xs = sorted({x for r in rows[1] for x in (r[0],)})
        print(f"\n== {tag}: window [{start},{start + 2 * WINDOW - 2}] "
              f"horizon={horizon} ==")

        r7 = rows[7]
        n = len(r7)
        moduli = sorted(m for _, _, m in r7)
        total = sum((Fraction(1, m) for m in moduli), Fraction(0))
        mean = total / n
        scaled = mean * 46**7

        # median: left-continuous empirical quantile, index ceil(n/2)-1
        median = moduli[(n + 1) // 2 - 1]
        # smallest 1% reciprocal mass
        k1 = max(1, (n + 99) // 100)
        mass1 = sum((Fraction(1, m) for m in moduli[:k1]), Fraction(0))
        # next-block-to-1 mass, keyed on the endpoint after 7 blocks
        nb = [m for _, e, m in r7 if blocks_to_one(e, 16) == 1]
        massnb = sum((Fraction(1, m) for m in nb), Fraction(0))

        print(f"   |X_7| = {n}")
        print(f"   46^7 E[1/L'_7] = {sig18(scaled)}")
        print(f"   median L'_7    = {median}")
        print(f"   smallest 1% reciprocal-mass share = {sig18(mass1 / total)} "
              f"(k={k1})")
        print(f"   next-block-to-1 share = {sig18(massnb / total)} "
              f"(population={len(nb)})")

        # finite-horizon prefactor C(1/46) = max_r 46^r m_r over the horizon
        best_r, best_v = None, None
        tail = {}
        for r in depths:
            mr = sum((Fraction(1, m) for _, _, m in rows[r]), Fraction(0)) \
                / len(rows[r])
            v = mr * 46**r
            tail[r] = v
            if best_v is None or v > best_v:
                best_r, best_v = r, v
        print(f"   C_min(1/46) = {sig18(best_v)} at r={best_r}")
        first_over = min((r for r in depths if tail[r] > 1), default=None)
        print(f"   first depth with 46^r m_r > 1: {first_over}")
        print(f"   last depth value 46^{horizon} m_{horizon} = "
              f"{sig18(tail[horizon])}")
        if 40 in tail:
            print(f"   46^40 m_40 = {sig18(tail[40])}")

        # ---- the summary's filed numbers, checked exactly ----
        filed = {
            (41, 65): dict(n=7236, scaled="8644.75028914529994",
                           median=7313761985755225, m1="0.977090899",
                           nb="0.916785171", horizon=20, cmin_r=17,
                           cmin="405135253.513963605", first_over=3),
            (306, 485): dict(n=7349, scaled="5204.04312136491091",
                             median=16282899186404305, m1="0.990343776",
                             nb="0.936584030", horizon=45, cmin_r=30,
                             cmin="159564685335.113884", first_over=4),
        }[(K, A)]
        check(f"{tag}_population", n == filed["n"],
              f"independent={n} filed={filed['n']}")
        check(f"{tag}_scaled_mean", sig18(scaled) == filed["scaled"],
              f"independent={sig18(scaled)} filed={filed['scaled']}")
        check(f"{tag}_median", median == filed["median"],
              f"independent={median} filed={filed['median']}")
        # the summary displays these rounded to 9 decimals, so compare rounded
        def r9(q: Fraction) -> str:
            return str(Decimal(q.numerator * 10**9 // q.denominator
                               + (2 * (q.numerator * 10**9 % q.denominator)
                                  >= q.denominator)).scaleb(-9))

        check(f"{tag}_one_percent_mass", r9(mass1 / total) == filed["m1"],
              f"independent={sig18(mass1 / total)} ->9dp={r9(mass1 / total)} "
              f"filed={filed['m1']}")
        check(f"{tag}_next_block_mass", r9(massnb / total) == filed["nb"],
              f"independent={sig18(massnb / total)} ->9dp={r9(massnb / total)} "
              f"filed={filed['nb']}")
        check(f"{tag}_horizon", horizon == filed["horizon"],
              f"independent={horizon} filed={filed['horizon']}")
        check(f"{tag}_prefactor_argmax", best_r == filed["cmin_r"],
              f"independent r={best_r} filed r={filed['cmin_r']}")
        check(f"{tag}_prefactor_value", sig18(best_v).startswith(filed["cmin"]),
              f"independent={sig18(best_v)} filed~{filed['cmin']}")
        check(f"{tag}_first_crossing_depth", first_over == filed["first_over"],
              f"independent={first_over} filed={filed['first_over']}")
        check(f"{tag}_median_exceeds_46_7", median > 46**7,
              f"median={median} 46^7={46**7}")

    # ---- Candidate Lemma 0, checked as an identity on live prefixes ----
    # L_r(f) = 3^{max_nu (b_nu - f_nu)_+} L'_r  for both removal budgets.
    bad = 0
    tested = 0
    for K, A in CELLS:
        delta = 2**A - 3**K
        floor = Fraction(3**K - 2**K, delta)
        start = -(-floor.numerator // floor.denominator)
        if start % 2 == 0:
            start += 1
        for x in range(start, start + 2 * 400, 2):
            cur, free, loc, cum, ones = x, [], [], [], 0
            for _ in range(7):
                if cur <= 1:
                    break
                s = (cur + 1 & -(cur + 1)).bit_length() - 1
                u = (cur + 1) >> s
                b = 0
                w = u
                while w % 3 == 0:
                    w //= 3
                    b += 1
                ones += s
                free.append(w)
                loc.append(u // 3**min(b, s))          # block-one count f=s
                cum.append(u // 3**min(b, ones))       # cumulative-one count
                y = 3**s * u - 1
                cur = y >> ((y & -y).bit_length() - 1)
            if len(free) < 7:
                continue
            tested += 1
            Lfree = lcm(*free)
            for budget, name in ((loc, "block"), (cum, "cumulative")):
                Lmix = lcm(*budget)
                e = 0
                for cfree, cmix in zip(free, budget):
                    q = cmix // cfree
                    assert cmix == cfree * q
                    ee = 0
                    while q % 3 == 0:
                        q //= 3
                        ee += 1
                    assert q == 1, "mixed cofactor is not a power of three"
                    e = max(e, ee)
                if Lmix != 3**e * Lfree:
                    bad += 1
    check("candidate_lemma_0_factorization", bad == 0 and tested > 0,
          f"L_r(f) = 3^E L'_r on {tested} live depth-7 prefixes, "
          f"{bad} violations")

    print(f"\nRESULT: {'PASS' if not FAILS else 'FAIL'} "
          f"({'0' if not FAILS else str(len(FAILS))} failures)")
    if FAILS:
        print("FAILED: " + ", ".join(FAILS))
    return 1 if FAILS else 0


if __name__ == "__main__":
    raise SystemExit(main())
