#!/usr/bin/env python3
"""Leg A -- structurally disjoint reproduction of L204 clause (i).

Route (disjoint from the author's): the author derives residue-class
identities algebraically and sums closed forms in Fractions, spot-replaying
big members. This leg instead scans full dyadic windows [1, N] integer by
integer, testing each family's DEFINING property (nu2 of x+1 / x / 3z+1,
computed from the definition) and, independently, generating members
parametrically; window lengths are chosen as multiples of every class
modulus involved, so every count is EXACT (a residue class mod M with
M | N has exactly N/M members in [1, N]) -- density claims become exact
integer equalities, no tolerance, no sampling.

Exact arithmetic discipline: int and fractions.Fraction only; no floats
anywhere.

Checks (each named; would-fail input named in the message):
  A1  per-depth CLIMB slice = the claimed class, exact count N/2^(t+1)
  A2  four union sets: definitional scan == claimed class form, exact
      counts == claimed densities (2^-(K+m+6), 2^-(K+m+6),
      2^-(2K+m+6), 2^-(2K+m+6))
  A3  pairwise disjointness of the four unions (all six pairs, enumerated)
  A4  d_total(K, m) = 2^-(K+m+6)(2 + 2^(1-K)) as an exact Fraction
      equality against the enumerated union-of-all count
  A5  JUMP_X per-layer class + exact density 2^-(K+t+1), with z_t built
      by a CRT route (solve 3z == -1 mod 2^(t+1), then pick the odd-w
      branch) -- NOT the author's closed form
  A6  deep-tail cost from depth T: exact count == N (2^(1-T) + 2^(1-(K+T)))
  A7  EVEN3X1 (K = 1): the DISPLAYED constants are false and the corrected
      ones hold -- the depth-t slice of {2z : nu2(3z+1) = t+1} equals one
      residue class mod 2^(t+3) (count N/2^(t+3)), is strictly contained
      in (not equal to) its class mod 2^(t+2); the union over t >= t_min
      has exact density 2^-(t_min+2), NOT the displayed 2^-(t_min+1);
      the displayed figure instead matches the z-PARAMETER set
      {z : nu2(3z+1) >= t_min+1} (density 2^-(t_min+1)) -- the diagnostic
      that the card priced the parameter set, not the family.

A1-A6 fail if any displayed four-family ledger fact is wrong; A7 fails if
the displayed EVEN3X1 constants are RIGHT (it asserts the refutation).
"""

import sys
from fractions import Fraction


def nu2(n):
    assert n > 0
    return (n & -n).bit_length() - 1


FAILURES = []


def check(name, ok):
    print(f"{'PASS' if ok else 'FAIL'}  {name}")
    if not ok:
        FAILURES.append(name)


def z_sel(t):
    """JUMP_X z-class representative mod 2^(t+2), by CRT + odd-w branch
    (independent of the author's closed form (2^(t+1) r_t - 1)/3)."""
    mod = 1 << (t + 1)
    z0 = (-pow(3, -1, mod)) % mod  # 3 z0 == -1 mod 2^(t+1)
    for z in (z0, z0 + mod):
        w, rem = divmod(3 * z + 1, mod)
        if rem == 0 and w % 2 == 1:
            return z
    raise AssertionError(f"no odd-w branch at t={t}")


def run_template(K, m):
    tmin = K + m + 6
    L = tmin + K + 5
    N = 1 << L
    label = f"(K={K}, m={m}, t_min={tmin}, N=2^{L})"

    # Definitional scan: one pass, membership by nu2 of the definition.
    climb_def, desc_def, jx1_def, jx_def = set(), set(), set(), set()
    for x in range(1, N + 1):
        if nu2(x + 1) >= tmin:
            climb_def.add(x)
        v = nu2(x)
        if v >= tmin:
            desc_def.add(x)
        if v == K and nu2((x >> K) + 1) >= tmin:
            jx1_def.add(x)
        if v == K - 1 and nu2(3 * (x >> (K - 1)) + 1) >= tmin + 1:
            jx_def.add(x)

    # A1: per-depth CLIMB slices, definitional == class == parametric.
    ok = True
    for t in (tmin, tmin + 1, tmin + 2):
        slice_def = {x for x in range(1, N + 1) if nu2(x + 1) == t}
        slice_cls = {
            x for x in range(1, N + 1)
            if x % (1 << (t + 1)) == (1 << t) - 1
        }
        slice_par = set()
        w = 0
        while (member := (1 << t) * (2 * w + 1) - 1) <= N:
            slice_par.add(member)
            w += 1
        ok &= slice_def == slice_cls == slice_par
        ok &= len(slice_def) == N >> (t + 1)
    check(f"A1 CLIMB depth slices exact {label}", ok)

    # A2: unions == class forms, exact counts == displayed densities.
    climb_cls = {
        x for x in range(1, N + 1)
        if x % (1 << tmin) == (1 << tmin) - 1
    }
    desc_cls = {x for x in range(1, N + 1) if x % (1 << tmin) == 0}
    jx1_rep = ((1 << K) * ((1 << tmin) - 1)) % (1 << (K + tmin))
    jx1_cls = {
        x for x in range(1, N + 1)
        if x % (1 << (K + tmin)) == jx1_rep
    }
    zeta = (-pow(3, -1, 1 << (tmin + 1))) % (1 << (tmin + 1))
    jx_rep = ((1 << (K - 1)) * zeta) % (1 << (K + tmin))
    jx_cls = {
        x for x in range(1, N + 1)
        if x % (1 << (K + tmin)) == jx_rep
    }
    check(
        f"A2 union sets: definitional == class forms {label}",
        climb_def == climb_cls and desc_def == desc_cls
        and jx1_def == jx1_cls and jx_def == jx_cls,
    )
    d = Fraction(1, 1 << (K + m + 6))
    dj = Fraction(1, 1 << (2 * K + m + 6))
    check(
        f"A2 union densities exact: 2^-(K+m+6) twice, 2^-(2K+m+6) twice "
        f"{label}",
        Fraction(len(climb_def), N) == d
        and Fraction(len(desc_def), N) == d
        and Fraction(len(jx1_def), N) == dj
        and Fraction(len(jx_def), N) == dj,
    )

    # A3: pairwise disjoint, all six pairs.
    sets = [climb_def, desc_def, jx1_def, jx_def]
    ok = all(
        not (sets[i] & sets[j])
        for i in range(4) for j in range(i + 1, 4)
    )
    check(f"A3 four unions pairwise disjoint {label}", ok)

    # A4: d_total closed form against the enumerated union-of-all.
    total = len(climb_def | desc_def | jx1_def | jx_def)
    d_total = Fraction(2 + Fraction(2, 1 << K), 1 << (K + m + 6))
    check(
        f"A4 d_total = 2^-(K+m+6)(2 + 2^(1-K)) exact {label}",
        Fraction(total, N) == d_total
        and total == sum(len(s) for s in sets),
    )

    # A5: JUMP_X per-layer class and density via the CRT-route z_t.
    ok = True
    for t in (tmin, tmin + 1, tmin + 2):
        zt = z_sel(t)
        layer_def = {
            x for x in range(1, N + 1)
            if nu2(x) == K - 1
            and nu2(3 * (x >> (K - 1)) + 1) == t + 1
        }
        rep = ((1 << (K - 1)) * zt) % (1 << (K + t + 1))
        layer_cls = {
            x for x in range(1, N + 1)
            if x % (1 << (K + t + 1)) == rep
        }
        ok &= layer_def == layer_cls
        ok &= len(layer_def) == N >> (K + t + 1)
    check(f"A5 JUMP_X layers: class + density 2^-(K+t+1) {label}", ok)

    # A6: deep-tail cost from depth T, exact.
    ok = True
    for T in (tmin + 1, tmin + 3):
        cnt = 0
        for x in range(1, N + 1):
            v = nu2(x)
            if (
                nu2(x + 1) >= T or v >= T
                or (v == K and nu2((x >> K) + 1) >= T)
                or (v == K - 1 and nu2(3 * (x >> (K - 1)) + 1) >= T + 1)
            ):
                cnt += 1
        cost = Fraction(2, 1 << T) + Fraction(2, 1 << (K + T))
        ok &= Fraction(cnt, N) == cost
    check(f"A6 deep-tail cost 2^(1-T) + 2^(1-(K+T)) exact {label}", ok)


def run_even3x1(m):
    """A7: the EVEN3X1 refutation, at K = 1 for this m."""
    tmin = 1 + m + 6
    L = tmin + 5
    N = 1 << L
    label = f"(K=1, m={m}, t_min={tmin}, N=2^{L})"

    ok_corr, ok_disp_false = True, True
    for t in (tmin, tmin + 1):
        slice_ = {
            2 * z for z in range(1, N // 2 + 1)
            if nu2(3 * z + 1) == t + 1
        }
        slice_ = {x for x in slice_ if x <= N}
        xt = (2 * z_sel(t)) % (1 << (t + 3))
        cls_corr = {
            x for x in range(1, N + 1) if x % (1 << (t + 3)) == xt
        }
        # corrected: slice IS one class mod 2^(t+3), count N/2^(t+3)
        ok_corr &= slice_ == cls_corr and len(slice_) == N >> (t + 3)
        # displayed refuted: members all agree mod 2^(t+2), but the
        # slice is strictly SMALLER than that class on the window
        reps = {x % (1 << (t + 2)) for x in slice_}
        ok_disp_false &= len(reps) == 1
        ok_disp_false &= len(slice_) != N >> (t + 2)
    check(
        f"A7a EVEN3X1 depth slice = one class mod 2^(t+3), count "
        f"N/2^(t+3) {label}", ok_corr,
    )
    check(
        f"A7b EVEN3X1 depth slice is NOT a full class mod 2^(t+2) "
        f"(displayed modulus refuted) {label}", ok_disp_false,
    )

    union = {
        2 * z for z in range(1, N // 2 + 1)
        if nu2(3 * z + 1) >= tmin + 1
    }
    union = {x for x in union if x <= N}
    check(
        f"A7c EVEN3X1 union density = 2^-(t_min+2) exactly, and != the "
        f"displayed 2^-(t_min+1) {label}",
        len(union) == N >> (tmin + 2)
        and len(union) != N >> (tmin + 1),
    )
    z_union = {
        z for z in range(1, N + 1) if nu2(3 * z + 1) >= tmin + 1
    }
    check(
        f"A7d diagnostic: the z-PARAMETER set has the displayed density "
        f"2^-(t_min+1) {label}",
        len(z_union) == N >> (tmin + 1),
    )


def main():
    for (K, m) in ((1, 0), (2, 0), (3, 0), (1, 4), (4, 2)):
        run_template(K, m)
    for m in (0, 2, 4):
        run_even3x1(m)
    if FAILURES:
        print(f"\nleg_a: {len(FAILURES)} FAILURE(S)")
        return 1
    print("\nleg_a: all checks pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
