#!/usr/bin/env python3
"""Evidence for L166 (the repaired attribution guard).

What this checks (every certificate exact)
------------------------------------------
1. M* EXCLUSION AND GAP: M*'s truth set restricted to live O-sources
   at k = 2 is {2}, with nu-image {7} -- a different set; the named
   witness walk (the O-walk from 7 exists at eps = -1 and is denied);
   the +1 bracket [28061/25000, 112247/100000] verifies certificate
   by certificate with the bigint straddle of 2^(1/6); the -1 system
   is pure doubling with rate exactly 1; the gap is >= 3/25.
2. LIFT-PINS: the nu-relabeling of the t-pinned sign-(+1) system is
   the (2-t)-pinned sign-(-1) system (structural, k = 2 and k = 3);
   the t = 2 pin's certified per-sign brackets are DISJOINT
   ([1338350132, 1338350133]/10^9 at +1 vs
   [1403602124, 1403602125]/10^9 at -1) and equal the mirrored t = 0
   brackets; the t = 1 pin (nu-fixed) certifies the IDENTICAL bracket
   [1288540586, 1288540587]/10^9 at both signs, and its +1 floor
   transports through nu to an exact -1 floor.
3. SYMMETRIZED M* (the semantic point): the rule {2, 7} mod 9 is
   label-reading with nu-stable live truth set; its signed systems
   are nu-identified; its +1 system coincides with M*'s +1 system;
   equal brackets [28061/25000, 112247/100000] verify at BOTH signs
   (the -1 certificates are the nu-transports of the +1 ones),
   straddling 2^(1/6) by bigint 6th powers.
4. DEAD-LABEL BOUNDARY: at k = 2 the label 5 is dead at both signs,
   so the rule {2, 7, 5} induces the same permitted systems as
   {2, 7} at each sign -- the truth set is read on live O-sources.
5. K = 3 NON-VACUOUSNESS: {2, 25} mod 27 is nu-stable (nu(2) = 25),
   label-reading, and its signed min-systems are nu-identified.

Certificate vectors for the pinned (deterministic linear) systems
come from float power iteration, rationalized; every certified
inequality is exact integer/Fraction arithmetic. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.05 s (--quick: k = 2 checks only), ~0.1 s (default =
full, adds the k = 3 structural checks).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# ------------------------------------------------------------- tables


def units(k):
    return [a for a in range(1, 3**k) if a % 3 != 0]


def nu(a, k):
    return -a % 3**k


def live_trio(a, eps, k):
    """(determined class, lift trio) of the table O-edge at a, or
    None -- the underlying level-k tables, before any engine rule."""
    m = 3**k
    if (2 * a - eps) % 3 != 0:
        return None
    c = (2 * a - eps) // 3 % (m // 3)
    if c % 3 == 0:
        return None
    return c, [c + t * (m // 3) for t in range(3)]


def live_sources(eps, k):
    return [a for a in units(k) if live_trio(a, eps, k)]


# ----------------------------------------------- engines on the tables


def label_rule_f(u, eps, k, labels, mod):
    """Min-system of the label rule 'O only from a == labels (mod)'."""
    out = {}
    for a in units(k):
        s = u[2 * a % 3**k]
        lt = live_trio(a, eps, k)
        if lt is not None and a % mod in labels:
            s = s + min(u[b] for b in lt[1])
        out[a] = s
    return out


def pin_target(a, eps, k, t):
    """O-target of the t-lift-pinned engine at a, or None."""
    lt = live_trio(a, eps, k)
    return lt[1][t] if lt else None


def pin_f(u, eps, k, t):
    """Deterministic linear system of the t-lift-pinned engine."""
    return {
        a: u[2 * a % 3**k]
        + (u[pin_target(a, eps, k, t)] if pin_target(a, eps, k, t) else 0)
        for a in units(k)
    }


def pin_bracket(eps, k, t):
    """Exact certified Perron bracket (r_lo, r_hi) of the t-pinned
    system: float power iteration, rationalized positive vector v,
    then the exact Collatz-Wielandt bounds min/max of F(v)/v."""
    v = {a: 1.0 for a in units(k)}
    for _ in range(2000):
        w = pin_f(v, eps, k, t)
        mx = max(w.values())
        v = {a: w[a] / mx for a in units(k)}
    vf = {a: Fraction(v[a]).limit_denominator(10**15) for a in units(k)}
    wf = pin_f(vf, eps, k, t)
    ratios = [wf[a] / vf[a] for a in units(k)]
    return min(ratios), max(ratios)


def system_signature(eps, k, engine):
    """The full constraint system of an engine at sign eps, as data:
    {a: (E-target, O-part)} with O-part a frozenset (min-system trio)
    or single label (pin) or None. engine = ('label', labels, mod) or
    ('pin', t)."""
    sig = {}
    for a in units(k):
        lt = live_trio(a, eps, k)
        o_part = None
        if lt is not None:
            if engine[0] == "label":
                if a % engine[2] in engine[1]:
                    o_part = frozenset(lt[1])
            else:
                o_part = lt[1][engine[1]]
        sig[a] = (2 * a % 3**k, o_part)
    return sig


def nu_relabel(sig, k):
    """Push a system signature through the gauge, vertex-wise."""
    out = {}
    for a, (e_t, o_part) in sig.items():
        if o_part is None:
            o_new = None
        elif isinstance(o_part, frozenset):
            o_new = frozenset(nu(b, k) for b in o_part)
        else:
            o_new = nu(o_part, k)
        out[nu(a, k)] = (nu(e_t, k), o_new)
    return out


# --------------------------------------------------------------- main

UNITS9 = [1, 2, 4, 5, 7, 8]
# doubling cycle order from 4 (geometric certificates index along it)
CYCLE_FROM_4 = [4, 8, 7, 5, 1, 2]


def geometric(r):
    return {a: r**j for j, a in enumerate(CYCLE_FROM_4)}


def main():
    arguments = evidence_parser(
        "Verify L166: the semantic nu-equivariance clause of D'_k, "
        "its sharpness quartet (M* out with the 3/25 gap, t = 2 pin "
        "out with disjoint per-sign rates, t = 1 pin and symmetrized "
        "M* in with equal rates), the dead-label boundary, and k = 3 "
        "non-vacuousness."
    ).parse_args()
    checker = Checker()
    pin_levels = (2,) if arguments.quick else (2, 3)

    # 1. M* exclusion and gap ------------------------------------
    checker.check(
        "M*: live O-sources at k = 2 are {2, 8} (+1) and {1, 7} (-1)",
        live_sources(+1, 2) == [2, 8] and live_sources(-1, 2) == [1, 7],
    )
    checker.check(
        "M*: truth set on live O-sources is {2} at +1, empty at -1; "
        "nu-image of {2} is {7} -- a different set",
        [a for a in live_sources(+1, 2) if a % 9 == 2] == [2]
        and [a for a in live_sources(-1, 2) if a % 9 == 2] == []
        and nu(2, 2) == 7,
    )
    checker.check(
        "M*: witness walk -- the O-walk from 7 exists at eps = -1 "
        "and the sign-uniform rule denies it",
        live_trio(7, -1, 2) is not None and 7 % 9 != 2,
    )
    r = Fraction(28061, 25000)
    u = geometric(r)
    checker.check(
        "M* (+1) floor at 28061/25000: bigint 28061^6 < 2 * 25000^6 "
        "and F(u) >= r u exactly",
        28061**6 < 2 * 25000**6
        and all(
            label_rule_f(u, +1, 2, {2}, 9)[a] >= r * u[a] for a in UNITS9
        ),
    )
    s = Fraction(112247, 100000)
    v = geometric(s)
    mv = {a: v[2 * a % 9] + (v[4] if a == 2 else 0) for a in UNITS9}
    checker.check(
        "M* (+1) ceiling at 112247/100000: bigint 112247^6 > "
        "2 * 100000^6 and M_sigma v <= s v exactly (sigma(2) = 4)",
        112247**6 > 2 * 100000**6
        and all(mv[a] <= s * v[a] for a in UNITS9),
    )
    one = {a: Fraction(1) for a in UNITS9}
    checker.check(
        "M* (-1): pure doubling, u == 1 feasible at 1 and dominating "
        "above 1 -- rate exactly 1",
        all(label_rule_f(one, -1, 2, {2}, 9)[a] == 1 for a in UNITS9),
    )
    checker.check(
        "M* gap: 28061/25000 - 1 >= 3/25",
        Fraction(28061, 25000) - 1 >= Fraction(3, 25),
    )

    # 2. lift-pins ------------------------------------------------
    for k in pin_levels:
        for t in (0, 1, 2):
            image = nu_relabel(system_signature(+1, k, ("pin", t)), k)
            target = system_signature(-1, k, ("pin", 2 - t))
            checker.check(
                f"pins k={k}: nu-image of the t={t} (+1) system is "
                f"the t={2 - t} (-1) system",
                image == target,
            )
    brackets = {
        (t, eps): pin_bracket(eps, 2, t)
        for t in (0, 1, 2)
        for eps in (+1, -1)
    }
    pinned = {
        (2, +1): (1338350132, 1338350133),
        (2, -1): (1403602124, 1403602125),
        (0, +1): (1403602124, 1403602125),
        (0, -1): (1338350132, 1338350133),
        (1, +1): (1288540586, 1288540587),
        (1, -1): (1288540586, 1288540587),
    }
    for (t, eps), (lo, hi) in pinned.items():
        r_lo, r_hi = brackets[(t, eps)]
        checker.check(
            f"pins k=2: t={t} eps={eps:+d} certified bracket inside "
            f"[{lo}, {hi}]/10^9",
            r_lo >= Fraction(lo, 10**9) and r_hi <= Fraction(hi, 10**9),
        )
    checker.check(
        "pins k=2: the t=2 per-sign brackets are DISJOINT "
        "(1338350133 < 1403602124)",
        Fraction(1338350133, 10**9) < Fraction(1403602124, 10**9),
    )
    checker.check(
        "pins k=2: the t=1 bracket is IDENTICAL at both signs",
        pinned[(1, +1)] == pinned[(1, -1)],
    )
    # t=1 floor transport: the +1 CW vector pushed through nu is an
    # exact -1 floor at the certified lower endpoint
    pv = {a: 1.0 for a in UNITS9}
    for _ in range(2000):
        w = pin_f(pv, +1, 2, 1)
        mx = max(w.values())
        pv = {a: w[a] / mx for a in UNITS9}
    pvf = {a: Fraction(pv[a]).limit_denominator(10**15) for a in UNITS9}
    r_lo = min(pin_f(pvf, +1, 2, 1)[a] / pvf[a] for a in UNITS9)
    pv_nu = {a: pvf[nu(a, 2)] for a in UNITS9}
    checker.check(
        "pins k=2: the t=1 (+1) floor vector transports through nu "
        "to an exact (-1) floor at the same rate",
        all(pin_f(pv_nu, -1, 2, 1)[a] >= r_lo * pv_nu[a] for a in UNITS9),
    )

    # 3. symmetrized M* --------------------------------------------
    checker.check(
        "sym: truth set on live O-sources is {2} at +1 and {7} at "
        "-1; nu carries one onto the other (nu-stable walk truth set)",
        [a for a in live_sources(+1, 2) if a % 9 in {2, 7}] == [2]
        and [a for a in live_sources(-1, 2) if a % 9 in {2, 7}] == [7]
        and nu(2, 2) == 7,
    )
    checker.check(
        "sym: nu-image of the (+1) system is the (-1) system "
        "(structural identification)",
        nu_relabel(system_signature(+1, 2, ("label", {2, 7}, 9)), 2)
        == system_signature(-1, 2, ("label", {2, 7}, 9)),
    )
    checker.check(
        "sym: the (+1) system coincides with M*'s (+1) system",
        system_signature(+1, 2, ("label", {2, 7}, 9))
        == system_signature(+1, 2, ("label", {2}, 9)),
    )
    u_nu = {a: u[nu(a, 2)] for a in UNITS9}
    v_nu = {a: v[nu(a, 2)] for a in UNITS9}
    checker.check(
        "sym (-1) floor at 28061/25000: the nu-transported +1 floor "
        "verifies exactly",
        all(
            label_rule_f(u_nu, -1, 2, {2, 7}, 9)[a] >= r * u_nu[a]
            for a in UNITS9
        ),
    )
    mv_nu = {
        a: v_nu[2 * a % 9] + (v_nu[5] if a == 7 else 0) for a in UNITS9
    }
    checker.check(
        "sym (-1) ceiling at 112247/100000: the nu-transported "
        "selection sigma(7) = 5 = nu(4) and vector verify exactly",
        nu(4, 2) == 5 and all(mv_nu[a] <= s * v_nu[a] for a in UNITS9),
    )
    checker.check(
        "sym: the common bracket straddles 2^(1/6) -- bigint "
        "28061^6 < 2 * 25000^6 < ... and 112247^6 > 2 * 100000^6",
        28061**6 < 2 * 25000**6 and 112247**6 > 2 * 100000**6,
    )

    # 4. dead-label boundary ---------------------------------------
    checker.check(
        "dead label: 5 is dead at both signs at k = 2 (no table "
        "O-edge)",
        live_trio(5, +1, 2) is None and live_trio(5, -1, 2) is None,
    )
    checker.check(
        "dead label: the rule {2, 7, 5} induces the same permitted "
        "systems as {2, 7} at each sign",
        all(
            system_signature(eps, 2, ("label", {2, 7, 5}, 9))
            == system_signature(eps, 2, ("label", {2, 7}, 9))
            for eps in (+1, -1)
        ),
    )

    # 5. k = 3 non-vacuousness -------------------------------------
    if not arguments.quick:
        checker.check(
            "k=3: nu(2) = 25 mod 27 -- the label set {2, 25} is "
            "nu-stable",
            nu(2, 3) == 25,
        )
        checker.check(
            "k=3: the {2, 25} mod 27 member's signed systems are "
            "nu-identified (label-reading member of D'_3)",
            nu_relabel(system_signature(+1, 3, ("label", {2, 25}, 27)), 3)
            == system_signature(-1, 3, ("label", {2, 25}, 27)),
        )

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
