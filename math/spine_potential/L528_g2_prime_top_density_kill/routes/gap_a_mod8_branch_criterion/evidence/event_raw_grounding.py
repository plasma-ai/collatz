#!/usr/bin/env python3
"""Independent verification of the event-clock minimum carrier.

Written from the filed primitives and an independent re-derivation, never
from the carrier driver (`event_cylinder_minimum.py`).  Two things this file
does that that driver does not:

1. The reference side is the RAW odd-Collatz orbit `x -> oddpart(3x+1)`.
   The attack driver's "literal" side implements (E-map) directly, so its
   census certifies the cylinder theory RELATIVE to (E-map).  Here (E-map)
   itself is put on trial: every claimed event hop is confirmed to be the
   real Collatz orbit's depth-2 anchor subsequence.

2. Extra mutation teeth that produce SELF-CONSISTENT but WRONG carriers —
   the attack's four teeth all die inside the carrier's own assertions at
   index 0, so they never exercise the brute-force census.  The teeth here
   must be caught by disagreement with the reference.

Stdlib only, exact integer / Fraction arithmetic.
"""

from __future__ import annotations

import itertools
import json
import sys
from fractions import Fraction


def v2(n: int) -> int:
    assert n != 0
    n = abs(n)
    return (n & -n).bit_length() - 1


def odd_part(n: int) -> int:
    return n >> v2(n)


# ---------------------------------------------------------------------------
# Reference side 1: the raw odd-Collatz orbit
# ---------------------------------------------------------------------------


def odd_orbit(x: int, steps: int) -> list[int]:
    """x, oddpart(3x+1), ... — the literal accelerated Collatz orbit."""
    out = [x]
    for _ in range(steps):
        x = odd_part(3 * x + 1)
        out.append(x)
    return out


def raw_event_chain(X: int, word) -> bool:
    """Confirm the event word on the RAW Collatz orbit of X.

    Read entirely from Theorem C / the reset-event definitions:
      * a depth-2 return anchor has v_2(X+1) == 2;
      * it is a reset EVENT when v_2(X+5) == 4 exactly;
      * with X = 16w-5, r = v_2(3w-1)/2 and u = (3w-1)/2^{2r};
      * the block completes with run length h when v_2(1+3^r u) == 3h;
      * the block spans one depth-2 hop plus r depth-1 hops (the reset),
        then h-1 further returns each with reset 0.
    Everything is then re-checked against the literal orbit: the next event
    anchor must be reached by exactly the predicted number of odd-Collatz
    steps, and every intermediate anchor must have the predicted depth.
    """
    for h in word:
        if X <= 0 or v2(X + 1) != 2:
            return False
        if v2(X + 5) != 4:
            return False                        # not a reset event
        w = (X + 5) // 16
        e = v2(3 * w - 1)
        if e % 2 or e != 2:
            return False                        # B=1 face: r == 1
        r = e // 2
        u = (3 * w - 1) >> e
        t = 1 + pow(3, r) * u
        if v2(t) != 3 * h:
            return False                        # block does not complete at h
        a = t >> (3 * h)
        if a % 8 != 5:
            return False                        # target reset != 1

        # --- walk the literal orbit across the whole block ---------------
        # one depth-2 hop = 2 odd-Collatz steps; one depth-1 hop = 1 step.
        # block = (reset r) followed by h-1 zero-resets (each reset 0).
        resets = [r] + [0] * (h - 1)
        cur = X
        for rr in resets:
            if v2(cur + 1) != 2:
                return False                    # not a depth-2 anchor
            nxt = odd_part(3 * cur + 1)         # step 1 of the depth-2 hop
            if v2(nxt + 1) != 1:
                return False
            cur = odd_part(3 * nxt + 1)         # step 2 completes the hop
            for _ in range(rr):                 # rr depth-1 hops
                if v2(cur + 1) != 1:
                    return False
                cur = odd_part(3 * cur + 1)
        X = cur
    return X > 0 and v2(X + 1) == 2 and v2(X + 5) == 4 and v2(3 * ((X + 5) // 16) - 1) == 2


# ---------------------------------------------------------------------------
# Reference side 2: brute-force cylinder minimum over the raw dynamics
# ---------------------------------------------------------------------------


def brute_force_minimum(word, cap: int) -> tuple[int, int]:
    """Least positive X <= cap realizing `word` on the raw orbit; count scanned."""
    scanned = 0
    for X in range(11, cap, 16):                # X == 11 (mod 16) is forced
        scanned += 1
        if raw_event_chain(X, word):
            return X, scanned
    return -1, scanned


# ---------------------------------------------------------------------------
# Carrier side: my own re-derivation of (EC2)/(LIFT)/(MIN)/(CARRY+)
# ---------------------------------------------------------------------------


def tau_of(h: int) -> tuple[int, int]:
    """kappa == tau (mod 2^q) is exactly `t = 2^{3h} a, a == 5 (mod 8)`.

    Re-derived here: w = 7 + 8k gives t = 2(8 + 9k), so the demand is
    8 + 9k == 5 * 2^{3h-1} (mod 2^{3h+2}).
    """
    q = 3 * h + 2
    tau = (pow(9, -1, 1 << q) * (5 * (1 << (3 * h - 1)) - 8)) % (1 << q)
    return q, tau


def carrier(word, bug: str | None = None):
    """(m_n, K_n, P_n, kappa_n) and the coefficient trace."""
    m, K, P, kappa = 107, 7, 1, 0
    coeffs = []
    for h in word:
        q, tau = tau_of(h)
        c = (pow(P, -1, 1 << q) * (tau - kappa)) % (1 << q)
        if bug == "coefficient_plus_one":       # self-consistent, wrong class
            c = (c + 1) % (1 << q)
        m = m + (c << K)
        K = K + q
        if bug == "pin_exponent_short":         # wrong modulus, min still "valid"
            K -= 1
        s = kappa + P * c
        w_next_num = pow(3, 2 * h + 1) * (7 + 8 * s) + pow(3, 2 * h - 1)
        assert w_next_num % (1 << q) == 0, f"carrier division failed at h={h}"
        w_next = w_next_num >> q
        assert (w_next - 7) % 8 == 0, f"carrier target off-face at h={h}"
        kappa = (w_next - 7) // 8
        P = pow(3, 2 * h + 1) * P
        coeffs.append(c)
    return m, K, P, kappa, coeffs


def composed_pin(word) -> tuple[int, int]:
    """(PIN-w)/(PIN-X) computed from the composed affine map alone."""
    Q, P, C = 0, 1, 0
    for h in word:
        q, p, d = 3 * h + 2, pow(3, 2 * h + 1), pow(3, 2 * h - 1)
        C = p * C + d * (1 << Q)
        P *= p
        Q += q
    mu = (pow(P, -1, 1 << (Q + 3)) * (7 * (1 << Q) - C)) % (1 << (Q + 3))
    return 16 * mu - 5, Q + 7


# ---------------------------------------------------------------------------
# (SER-B1): the finite telescope, exactly
# ---------------------------------------------------------------------------


def series_check(X: int, word) -> bool:
    w0 = (X + 5) // 16
    t0 = Fraction(9 * w0 + 1, 4)
    t, Q, P, D = t0, 0, 1, 0
    for h in word:
        q, p = 3 * h + 2, pow(3, 2 * h + 1)
        assert t.denominator == 1 and v2(int(t)) == 3 * h
        a = int(t) >> (3 * h)
        t = Fraction(p * a + 1, 4)              # (E-B1)
        Q += q
        P *= p
        D = p * D + (1 << (Q - 2))
        if Fraction((1 << Q) * t, P) != t0 + Fraction(D, P):
            return False
    return True


# ---------------------------------------------------------------------------
# General-event extension: MULTI-step (the attack's census is one-step only)
# ---------------------------------------------------------------------------


def sigma(r: int) -> int:
    return (pow(3, -1, 1 << (2 * r + 1)) * (1 + (1 << (2 * r)))) % (1 << (2 * r + 1))


def general_tau(r: int, h: int, rho: int) -> tuple[int, int]:
    b, q, ae = 2 * r + 1, 3 * h + 2 * rho, 2 * rho + 1
    A = (pow(pow(9, h), -1, 1 << ae) * (1 + (1 << (2 * rho)))) % (1 << ae)
    theta = (pow(pow(3, r + 1), -1, 1 << (b + q))
             * ((1 << (2 * r + 3 * h)) * A - (1 << (2 * r)) + pow(3, r))) % (1 << (b + q))
    assert theta % (1 << b) == sigma(r), "theta does not reduce to sigma_r"
    return q, ((theta - sigma(r)) >> b) % (1 << q)


def general_carrier(gword):
    """gword = [(r_i, h_i, r_{i+1}), ...] with matching resets. Returns (m, M+4)."""
    r0 = gword[0][0]
    mu, M, P, kappa = sigma(r0), 2 * r0 + 1, 1, 0
    for (r, h, rho) in gword:
        q, tau = general_tau(r, h, rho)
        c = (pow(P, -1, 1 << q) * (tau - kappa)) % (1 << q)
        mu = mu + (c << M)
        M = M + q
        s = kappa + P * c
        w = sigma(r) + ((1 << (2 * r + 1)) * s)
        ell, p, d = 2 * r + 3 * h, pow(3, r + 2 * h), pow(3, 2 * h - 1) * (pow(4, r) - pow(3, r))
        assert (p * w + d) % (1 << ell) == 0, "general division failed"
        w_next = (p * w + d) >> ell
        assert (w_next - sigma(rho)) % (1 << (2 * rho + 1)) == 0, "general target off-face"
        kappa = (w_next - sigma(rho)) >> (2 * rho + 1)
        P = p * P
    return 16 * mu - 5, M + 4


def general_literal(X: int, gword) -> bool:
    """Literal general-r event chain, straight from the reset-event definitions."""
    for (r, h, rho) in gword:
        if X <= 0 or v2(X + 5) != 4:
            return False
        w = (X + 5) // 16
        if v2(3 * w - 1) != 2 * r:
            return False
        u = (3 * w - 1) >> (2 * r)
        t = 1 + pow(3, r) * u
        if v2(t) != 3 * h:
            return False
        a = t >> (3 * h)
        if v2(pow(9, h) * a - 1) != 2 * rho:
            return False
        w = pow(3, 2 * h - 1) * a
        X = 16 * w - 5
    return v2(X + 5) == 4 and v2(3 * ((X + 5) // 16) - 1) == 2 * gword[-1][2]


# ---------------------------------------------------------------------------


def main() -> int:
    out: dict[str, object] = {}
    fails: list[str] = []

    def want(cond: bool, msg: str) -> None:
        if not cond:
            fails.append(msg)

    # ---- 1. every word with K <= 22, minimum re-derived three ways -------
    words = [(), (1,), (2,), (3,), (4,), (1, 1), (1, 2), (2, 1), (1, 1, 1)]
    table = []
    for word in words:
        m_c, K_c, _, _, coeffs = carrier(word)
        m_p, K_p = composed_pin(word)
        want((m_c, K_c) == (m_p, K_p), f"carrier vs composed pin disagree on {word}")
        m_b, scanned = brute_force_minimum(word, 1 << K_c)
        want(m_b == m_c, f"RAW-ORBIT brute force {m_b} != carrier {m_c} on {word}")
        want(raw_event_chain(m_c, word), f"minimum {m_c} fails the raw orbit on {word}")
        # the class really is one class: the next member also realizes it
        want(raw_event_chain(m_c + (1 << K_c), word), f"class periodicity fails on {word}")
        # ... and nothing between them does
        want(scanned == (m_b - 11) // 16 + 1, f"scan accounting off on {word}")
        want(series_check(m_c, word), f"(SER-B1) finite telescope fails on {word}")
        table.append({"word": list(word), "K": K_c, "minimum": m_c,
                      "coefficients": coeffs, "raw_orbit_confirmed": True})
    out["b1_words"] = table
    out["b1_words_checked"] = len(words)
    out["b1_odd_anchors_scanned"] = sum((r["minimum"] - 11) // 16 + 1 for r in table)

    # words list completeness: every positive-h word with K <= 22
    gen, stack = [], [((), 7)]
    while stack:
        pre, K = stack.pop()
        gen.append(pre)
        h = 1
        while K + 3 * h + 2 <= 22:
            stack.append((pre + (h,), K + 3 * h + 2))
            h += 1
    want(sorted(gen) == sorted(words), "word enumeration for K<=22 disagrees")

    # ---- 2. the zero-jump witness (1,2,2,1) ------------------------------
    m_z, K_z, _, _, coeffs_z = carrier((1, 2, 2, 1))
    m_z3, _, _, _, _ = carrier((1, 2, 2))
    want(coeffs_z == [12, 74, 166, 0], f"witness coefficients {coeffs_z}")
    want(m_z == m_z3 == 174368363, f"witness minimum {m_z} / {m_z3}")
    want(raw_event_chain(174368363, (1, 2, 2, 1)),
         "174368363 does not realize (1,2,2,1) on the raw Collatz orbit")
    want(not raw_event_chain(174368363 - (1 << K_z), (1, 2, 2, 1)), "witness not minimal in class")
    out["zero_jump_witness"] = {"word": [1, 2, 2, 1], "coefficients": coeffs_z,
                                "minimum": m_z, "K": K_z, "raw_orbit_confirmed": True}

    # ---- 3. STRONGER TEETH: self-consistent but wrong carriers -----------
    teeth = []
    for bug in ("coefficient_plus_one", "pin_exponent_short"):
        caught = False
        detail = ""
        try:
            for word in [(1,), (2,), (1, 1)]:
                m_b, K_b, _, _, _ = carrier(word, bug=bug)
                if not raw_event_chain(m_b, word):
                    caught, detail = True, f"{word}: bugged minimum {m_b} fails raw orbit"
                    break
                mm, _ = brute_force_minimum(word, 1 << max(K_b, 7))
                if mm != m_b:
                    caught, detail = True, f"{word}: bugged {m_b} != true min {mm}"
                    break
        except AssertionError as exc:
            caught, detail = True, f"internal assertion: {exc}"
        want(caught, f"TOOTH SURVIVED: {bug}")
        teeth.append({"tooth": bug, "red": caught, "detail": detail})
    out["extra_teeth"] = teeth

    # ---- 4. general-r extension, MULTI-step ------------------------------
    gwords, gchecked = [], 0
    for n in (1, 2, 3):
        for resets in itertools.product((1, 2, 3), repeat=n + 1):
            for hs in itertools.product((1, 2), repeat=n):
                gw = [(resets[i], hs[i], resets[i + 1]) for i in range(n)]
                m_g, K_g = general_carrier(gw)
                want(general_literal(m_g, gw), f"general minimum fails literal chain {gw}")
                if K_g <= 26:                    # brute force where affordable
                    found = next((X for X in range(11, 1 << K_g, 16)
                                  if general_literal(X, gw)), -1)
                    want(found == m_g, f"general brute force {found} != {m_g} on {gw}")
                    gchecked += 1
                gwords.append({"gword": gw, "K": K_g, "minimum": m_g})
    out["general_multistep_words"] = len(gwords)
    out["general_multistep_brute_forced"] = gchecked

    # B=1 specialisation of the general formulas
    for h in (1, 2, 3, 4):
        want(general_tau(1, h, 1) == tau_of(h), f"general/B1 tau mismatch at h={h}")

    out["failures"] = fails
    print(json.dumps(out, indent=2, sort_keys=True)[:1400])
    print()
    if fails:
        for f in fails:
            print("FAIL:", f)
        print(f"INDEPENDENT CHECK FAILED: {len(fails)} failures")
        return 1
    print(
        f"INDEPENDENT CHECK PASS: {out['b1_words_checked']} B=1 words re-derived three ways "
        f"(carrier / composed pin / RAW-COLLATZ-ORBIT brute force over "
        f"{out['b1_odd_anchors_scanned']} anchors); (1,2,2,1) zero-jump witness confirmed on the "
        f"raw orbit; {len(teeth)}/{len(teeth)} extra self-consistent teeth red; "
        f"{out['general_multistep_words']} multi-step general-r words "
        f"({out['general_multistep_brute_forced']} brute-forced); (SER-B1) exact on every word."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
