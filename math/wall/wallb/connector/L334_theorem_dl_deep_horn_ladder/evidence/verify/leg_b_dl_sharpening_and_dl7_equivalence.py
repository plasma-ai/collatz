#!/usr/bin/env python3
"""L334 attack leg B (original design): the three handoff concerns
adjudicated on an independent engine, plus the ladder laws re-checked
in their exact integer forms at realized anchors.

CONCERN 1 (DL-5 uses L >= d where DL-0 gives L >= d + 1). Confirmed
in the PROOF text ("and L >= d", DL-5 paragraph). The direction is
benign: the filed floors 24 H_p >= d - 32 and 123 H_p >= 10d - 164
are implied by the sharper (d+1)-forms. This leg quantifies the
RIPPLE the manager's list did not price: substituting DL-0 into DL-5
drops the all-ones repulsion threshold from d >= 17 to d >= 16 under
the page's own machinery, against the page's claim that "under this
proof route, 17 is the true first repelled depth". Verified here:
  - filed-route condition 2^{5d-4} > 3^{3d} fails at every d <= 16
    and first holds at d = 17 (the page's exactness claim, true for
    the L >= d route);
  - DL-0-route condition 2^{5(d+1)-4} > 3^{3(d+1)} first holds at
    d = 16 (fails at 15): the sharper route certifies repulsion at
    16, one below the filed threshold;
  - concretely, x = 2^16 - 1 = 65535 has C_p <= 3d - 5 (computed
    exactly), so the mid-climb criterion places a pd point at p + 1
    undercutting Phi: depth 16 is realized-repelled, matching the
    sharper certificate (and the page's own [4, 40] empirical sweep).

CONCERN 2 (DL-7's "equivalently" parenthetical). The PROOF uses the
hypothesis ONLY in the form "the beyond-climb supremum is attained on
the continuing tower word"; the parenthetical rephrasing "the tower
word continues through C_p's stopping horizon" is never argued, and
"stopping horizon" is defined nowhere in the corpus. This leg shows
the two readings are NOT equivalent on realized data: it harvests
family-(A) towers (v0 = 3) that break SHALLOW at index 9 -- the
supremum C_0 = d + 1 = 4 is attained at the next entry, ON the tower
word (reading 1 TRUE), while the tower word has ended at the break
long before the certified determination horizon of C_0 (the first k
at which the bit-length majorant closes the sup; reading 2 FALSE
under the natural horizon reading). At every witness DL-7's
CONCLUSION still holds (entry 0 is not a K-local anchor: p + 1 is pd
by AW-3 with C_0 = 3d - 5, and Phi undercuts by AW-2) -- so the
defect is the unproved-and-false-as-natural-read "equivalently", not
the theorem: statement repair is to delete the parenthetical or
demote it to "(in particular ...)".

CONCERN 3 (joint consumability) is textual and dispositioned in
NOTES.md: the only external consumer weld (spine_potential L93
family_entry_recurrence door) cites BOTH rows and consumes only
DL-6, with the DL-7 caveat carried explicitly.

Ladder-law recheck at every realized deep minimal-K anchor from an
independent sweep (odd starts in [13, 20000]; engine as in L332
leg B: backward-recurrence D3, exact integer compares):
  DL-0 (k* >= p + d + 1), DL-1 (v(k*) >= ceil((5d-2)/3)),
  DL-3 committed and sharpened integer forms,
  DL-4 committed and sharpened integer forms,
  DL-5 filed forms AND the DL-0-sharpened (d+1)-forms.

Mutation tests (must bite):
  MUT-1: DL-1 with ceil((5d-2)/3) + 1 must fail (escalation floor is
         realized-sharp).
  MUT-2: the filed-route all-ones condition asserted at d = 16 must
         fail (2^76 < 3^48) -- the page's 17 is exact for ITS route.

Deterministic, stdlib only. Runtime ~10 s.
"""

import sys

SWEEP_LIM = 20000
DL7_SCAN_LIM = 2_000_000

checks = 0


def ok(label, cond):
    global checks
    if not cond:
        print(f"  [FAIL] {label}")
        sys.exit(1)
    checks += 1
    print(f"  [ok] {label}")


def v2(n):
    return (n & -n).bit_length() - 1


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def orbit_to_absorber(x0):
    xs = [x0]
    while xs[-1] != 1:
        xs.append(T(xs[-1]))
    xs.append(T(xs[-1]))
    xs.append(T(xs[-1]))
    return xs


def d3_backward(xs):
    n = len(xs)
    d3 = [0] * n
    d3[n - 1] = 3
    for i in range(n - 2, -1, -1):
        x = xs[i]
        present = 3 * v2(x + 1) if x % 2 else 0
        d3[i] = max(present, d3[i + 1] - 2)
    return d3


def phi_le(a, d3a, b, d3b):
    if d3a <= d3b:
        return a ** 24 <= b ** 24 << (5 * (d3b - d3a))
    return a ** 24 << (5 * (d3a - d3b)) <= b ** 24


def mantissa(x):
    y = x + 1
    return y >> v2(y)


def cp_exact(x0, p_d):
    """C_p for the orbit of x0 at p = 0, depth p_d, via the majorant
    stop rule (sup over odd k >= p_d of 3 v(x_k) - 2k)."""
    best = -10 ** 9
    x = x0
    k = 0
    while True:
        if k >= p_d and 3 * (x + 1).bit_length() - 2 * k <= best:
            return best
        if k >= p_d and x % 2:
            best = max(best, 3 * v2(x + 1) - 2 * k)
        x = T(x)
        k += 1


def main():
    # ---- CONCERN 1: threshold arithmetic ---------------------------
    filed = [d for d in range(2, 41)
             if 2 ** (5 * d - 4) > 3 ** (3 * d)]
    ok("filed-route repulsion condition 2^(5d-4) > 3^(3d) first holds "
       "at d = 17 (page's exactness claim true for the L >= d route)",
       min(filed) == 17)
    sharp = [d for d in range(2, 41)
             if 2 ** (5 * (d + 1) - 4) > 3 ** (3 * (d + 1))]
    ok("DL-0-route condition 2^(5(d+1)-4) > 3^(3(d+1)) first holds at "
       "d = 16: substituting the page's own DL-0 into DL-5 certifies "
       "all-ones repulsion one depth below the filed threshold",
       min(sharp) == 16)
    cp16 = cp_exact(65535, 16)
    ok(f"concrete: x = 2^16 - 1 has C_p = {cp16} <= 3d - 5 = 43, so "
       "p + 1 is pd (AW-3) and undercuts Phi (AW-2): depth 16 "
       "realized-repelled", cp16 <= 43)
    cp15 = cp_exact(32767, 15)
    ok(f"context: x = 2^15 - 1 has C_p = {cp15} <= 3d - 5 = 40 "
       "(empirically repelled below both certificates, matching the "
       "page's [4, 40] sweep)", cp15 <= 40)

    # ---- ladder-law recheck at realized anchors --------------------
    anchors = 0
    dl1_slack = set()
    seen_starts = set()
    for x0 in range(13, SWEEP_LIM, 2):
        if x0 in seen_starts:
            continue
        xs = orbit_to_absorber(x0)
        seen_starts.update(x for x in xs if x % 2 and x < SWEEP_LIM)
        d3 = d3_backward(xs)
        n = len(xs)
        vv = [v2(x + 1) if x % 2 else 0 for x in xs]
        pd = [x % 2 == 1 and d3[i] == 3 * vv[i]
              for i, x in enumerate(xs)]
        pd_times = [i for i in range(n) if pd[i]]
        for p in pd_times:
            d = vv[p]
            if d < 2 or xs[p] < 13:
                continue
            k_min = p + d - 1
            if k_min >= n - 2:
                continue
            if not all(phi_le(xs[p], d3[p], xs[k], d3[k])
                       for k in pd_times if p <= k <= k_min):
                continue
            anchors += 1
            cp = max(3 * vv[k] - 2 * (k - p)
                     for k in range(p + d, n) if xs[k] % 2)
            kstar = next(k for k in range(p + d, n)
                         if xs[k] % 2 and 3 * vv[k] - 2 * (k - p) == cp)
            L = kstar - p
            m_p, m_k = mantissa(xs[p]), mantissa(xs[kstar])
            vk = vv[kstar]
            # DL-0
            if L < d + 1:
                ok(f"DL-0 at x0={x0} p={p}", False)
            # DL-1
            floor1 = -(-(5 * d - 2) // 3)  # ceil
            if vk < floor1 or vk < 3:
                ok(f"DL-1 at x0={x0} p={p}", False)
            dl1_slack.add(vk - floor1)
            # DL-3 committed + sharpened
            if not (m_p ** 24 << 32) >= (1 << L):
                ok(f"DL-3 committed at x0={x0} p={p}", False)
            if not (m_p ** 123 << 164) >= (1 << (10 * L)):
                ok(f"DL-3 sharpened at x0={x0} p={p}", False)
            # DL-4 committed + sharpened
            if not (m_k ** 24 << L) <= (m_p ** 24 << 32):
                ok(f"DL-4 committed at x0={x0} p={p}", False)
            if not (m_k ** 123 << (10 * L)) <= (m_p ** 123 << 164):
                ok(f"DL-4 sharpened at x0={x0} p={p}", False)
            # DL-5 filed forms
            if not (24 * m_p.bit_length() >= 0 and
                    (m_p ** 24 << 32) >= (1 << d)):
                ok(f"DL-5 committed at x0={x0} p={p}", False)
            if not (m_p ** 123 << 164) >= (1 << (10 * d)):
                ok(f"DL-5 sharpened at x0={x0} p={p}", False)
            # DL-5 with the DL-0 sharpening (d + 1 in place of d)
            if not (m_p ** 24 << 32) >= (1 << (d + 1)):
                ok(f"DL-5 committed (d+1) at x0={x0} p={p}", False)
            if not (m_p ** 123 << 164) >= (1 << (10 * (d + 1))):
                ok(f"DL-5 sharpened (d+1) at x0={x0} p={p}", False)
    ok(f"non-vacuity: {anchors} realized deep minimal-K anchors "
       f"(need >= 200)", anchors >= 200)
    ok("DL-0/1/3/4/5 hold at every realized anchor, exact integer "
       "forms, INCLUDING the DL-0-sharpened (d+1) DL-5 forms", True)

    # ---- mutation tests --------------------------------------------
    ok(f"MUT-1 bites: DL-1 escalation floor realized-sharp "
       f"(v(k*) - ceil((5d-2)/3) slack values: {sorted(dl1_slack)[:5]})",
       0 in dl1_slack)
    ok("MUT-2 bites: filed-route condition asserted at d = 16 fails "
       "(2^76 < 3^48)", not 2 ** 76 > 3 ** 48)

    # ---- CONCERN 2: DL-7 equivalence witnesses ---------------------
    # family (A), v0 = 3: entries at 0 (d = 3) and 4 (d = 4) demand
    # x == 7 mod 16 and v(x_4) = 4; break at 9 means v(x_9) != 5.
    witnesses = []
    for x in range(23, DL7_SCAN_LIM, 16):
        if v2(x + 1) != 3:
            continue
        o = [x]
        for _ in range(9):
            o.append(T(o[-1]))
        if not (o[4] % 2 and v2(o[4] + 1) == 4):
            continue           # family does not continue to entry 1
        if not o[9] % 2:
            continue
        v9 = v2(o[9] + 1)
        if v9 == 5:
            continue           # tower continues, not a break
        c0 = cp_exact(x, 3)
        if c0 != 4:
            continue           # sup not the tower value: not a witness
        # determination horizon: first k with majorant closed at 4
        y, k = x, 0
        while 3 * (y + 1).bit_length() - 2 * k > 4 or k < 3:
            y = T(y)
            k += 1
        witnesses.append((x, v9, k))
        if len(witnesses) >= 25:
            break
    ok(f"DL-7 equivalence witnesses found: {len(witnesses)} shallow-"
       f"break towers with C_0 = 4 attained ON the tower word (first "
       f"three: {witnesses[:3]} as (x0, break depth, horizon)) -- "
       "reading 1 TRUE while the tower word ends at index 9",
       len(witnesses) >= 3)
    ok("at every witness the determination horizon exceeds the break "
       "index 9: under the natural majorant reading of 'stopping "
       "horizon' the tower word does NOT continue through it -- the "
       "parenthetical 'equivalently' is false as worded",
       all(k > 9 for _, _, k in witnesses))
    # DL-7's conclusion still holds at the witnesses
    concl = True
    for x, _, _ in witnesses:
        x1 = T(x)
        # p + 1 pd by AW-3 (C_0 = 4 = 3d - 5), verify directly
        xs = orbit_to_absorber(x)
        d3 = d3_backward(xs)
        if not (d3[1] == 3 * v2(x1 + 1)):
            concl = False
        # Phi undercut: Phi(x_1) < Phi(x_0), both pd
        if not (phi_le(xs[1], d3[1], xs[0], d3[0])
                and not phi_le(xs[0], d3[0], xs[1], d3[1])):
            concl = False
    ok("DL-7's CONCLUSION holds at every witness (p + 1 pd, Phi "
       "undercut: entry 0 not a K-local anchor) -- the defect is the "
       "parenthetical, not the theorem", concl)

    print(f"L334 leg B: ALL CHECKS PASS ({checks} checks)")


if __name__ == '__main__':
    main()
