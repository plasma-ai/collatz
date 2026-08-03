#!/usr/bin/env python3
"""Keying-witness probe for the backward-toll window lead.

Exact integers only. Probes prove nothing (survived-probe language);
each leg is an identity/witness check with a mutation control where
sensible.

Legs:
  A. Real-orbit leg (odd seeds 3..2001, anchor prefixes):
     A1 hop identity + valuation convention v2(3^d m + 2^g - 1) = d'+g
     A2 composed window identity  m_i 2^K = 3^D m_s + E  with the
        word-computable E = sum_j e_j 3^{sum_{t>j} d_t} 2^{sum_{t<j} A_t}
     A3 backward digit-pinning  m_s == -3^{-D} E (mod 2^K)
     A4 value floor  m_s >= (2^K - E)/3^D  (when positive)
     A5 margin equivalence  (m_i < 3^D) <=> (2^K > m_s * prod f) via
        the exact cross-multiplied form 2^K * 3^D m_s vs 3^D * (3^D m_s + E)
        -- i.e. m_i < 3^D <=> 3^D m_s + E < 3^D 2^K.
  B. Plateau-word leg (g == 1): d-bar in {9,18,36}, plateau length 4*d-bar.
     Least prefix realizer by exact 2-adic lifting; orbit replay gate;
     all anchors pd within horizon; clearances by L577(B) closed form;
     margins at late-plateau pd anchors FAIL for every tested c
     (bank-1 threshold: even m_0 = 1 does not fire), while the
     full-plateau (adaptive) window FIRES at plateau ends for m_0 = 1.
     Bank strictly rises on plateau hops (3^d > 2^{d+1}, d >= 2).
  C. Spike-word leg: D_k = 32*2^k, shallow stretches m_k = ceil(21 D_{k+1}/100)
     of (1,1)-blocks. Least-realizer seed-bank bitlength grows linearly with
     the prefix's drained drift (the elementary bank-floor kill), and
     depth-keyed windows never fire even at bank 1.
  D. Micro-facts: v2(3^t + 1) in {1,2}; the (m,d)=(5,1) demand-4 witness
     saturating the value floor; every m == 5,7 (mod 8) admits arbitrarily
     deep demands (depth-20 witnesses via discrete log in (Z/2^22)*).
"""

import sys

CHECKS = 0
FAILURES = 0


def check(name, ok):
    global CHECKS, FAILURES
    CHECKS += 1
    if not ok:
        FAILURES += 1
        print("FAIL:", name)


def v2(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def anchor_stream(x, max_anchors):
    """Anchor stream of the shortcut orbit from odd-ish x.

    Returns list of (d, m, g) per anchor hop (g of the hop out), plus the
    final anchor's (d, m). Walks by the exact hop law; replay-checked in
    leg B against the raw orbit.
    """
    # move to first anchor: if x even, halve; anchors are odd with v2(x+1)>=1
    while x % 2 == 0:
        x //= 2
    out = []
    for _ in range(max_anchors):
        d = v2(x + 1)
        m = (x + 1) >> d
        exit_val = 3 ** d * m - 1
        g = v2(exit_val)
        out.append((d, m, g))
        x = exit_val >> g
    return out


# ---------------- Leg A ----------------
def leg_a():
    for seed in range(3, 2002, 2):
        st = anchor_stream(seed, 24)
        # A1: hop identity + valuation convention
        for j in range(len(st) - 1):
            d, m, g = st[j]
            d1, m1, _ = st[j + 1]
            lhs = m1 * 2 ** (d1 + g)
            rhs = 3 ** d * m + (2 ** g - 1)
            if lhs != rhs or v2(rhs) != d1 + g:
                check("A1 hop identity seed=%d j=%d" % (seed, j), False)
                return
        # windows: s..i over a few (s, i) pairs
        n = len(st)
        for (s, i) in [(0, n - 1), (n // 3, n - 1), (n // 2, n - 2)]:
            if i <= s:
                continue
            D = sum(st[j][0] for j in range(s, i))
            K = sum(st[j + 1][0] + st[j][2] for j in range(s, i))
            # E word-computable from (d_j, g_j) alone
            E = 0
            for j in range(s, i):
                e_j = 2 ** st[j][2] - 1
                d_later = sum(st[t][0] for t in range(j + 1, i))
                a_earlier = sum(st[t + 1][0] + st[t][2] for t in range(s, j))
                E += e_j * 3 ** d_later * 2 ** a_earlier
            m_s, m_i = st[s][1], st[i][1]
            check("A2 composed identity", m_i * 2 ** K == 3 ** D * m_s + E)
            inv3D = pow(3, -D, 2 ** K) if K > 0 else 0
            check("A3 digit pinning", K == 0 or m_s % 2 ** K == (-inv3D * E) % 2 ** K)
            # A4 value floor
            floor_num = 2 ** K - E
            if floor_num > 0:
                check("A4 floor", m_s * 3 ** D >= floor_num)
            # A5 margin equivalence
            fires = m_i < 3 ** D
            fires2 = 3 ** D * m_s + E < 3 ** D * 2 ** K
            check("A5 margin equivalence", fires == fires2)
    # mutation control: wrong carry in E must break A2 somewhere
    broke = False
    st = anchor_stream(27, 24)
    s, i = 0, len(st) - 1
    D = sum(st[j][0] for j in range(s, i))
    K = sum(st[j + 1][0] + st[j][2] for j in range(s, i))
    E = 0
    for j in range(s, i):
        e_j = 2 ** st[j][2] + 1  # MUTATED carry (+1 instead of -1)
        d_later = sum(st[t][0] for t in range(j + 1, i))
        a_earlier = sum(st[t + 1][0] + st[t][2] for t in range(s, j))
        E += e_j * 3 ** d_later * 2 ** a_earlier
    if st[i][1] * 2 ** K != 3 ** D * st[0][1] + E:
        broke = True
    check("A-mutation carry-sign fires", broke)


# ---------------- word machinery (g == 1 words) ----------------
def least_realizer_g1(depths):
    """Least positive odd m_0 realizing the g==1 word with anchor depths
    depths[0], depths[1], ... (n anchors, n-1 hops), via exact 2-adic
    lifting of the demand constraints v2(3^{d_j} m_j + 1) = d_{j+1}+1 EXACT.

    Returns (m0, modulus_bits). m_j tracked as affine images of m0.
    """
    # constraint accumulates: m0 congruence mod 2^t, t grows by d_{j+1}+2 per hop
    # (d_{j+1}+1 forced zero bits + 1 exactness bit).
    t = 1
    r = 1  # m0 odd
    # composed coefficients: m_j = (3^{Dj} m0 + Ej) / 2^{Kj}
    Dj, Ej, Kj = 0, 0, 0
    for j in range(len(depths) - 1):
        d = depths[j]
        dem = depths[j + 1] + 1  # demanded valuation of 3^d m_j + 1
        # numerator N(m0) = 3^{Dj+d} m0 + 3^d Ej + 2^{Kj}; need v2(N) = Kj + dem exactly
        need = Kj + dem
        mod = 2 ** (need + 1)
        a = 3 ** (Dj + d) % mod
        b = (3 ** d * Ej + 2 ** Kj) % mod
        inva = pow(a, -1, mod)
        # v2 >= need: m0 == -b/a mod 2^need
        r_need = (-inva * b) % 2 ** need
        # exactness: bit `need` of N/2^need must be 1:
        # candidates r_need and r_need + 2^need mod 2^{need+1}; pick the one
        # with v2(N) == need (exact evaluation on true integers).
        cand = None
        for add in (0, 2 ** need):
            m0c = (r_need + add) % mod
            # lift to a genuinely odd representative consistent with r mod 2^t
            # (consistency enforced below); test valuation on the true integer:
            Ntrue = 3 ** (Dj + d) * m0c + (3 ** d * Ej + 2 ** Kj)
            if v2(Ntrue) == need:
                cand = m0c
                break
        assert cand is not None, "no exact lift"
        # merge with existing residue r mod 2^t
        assert t <= need + 1
        assert cand % 2 ** min(t, need + 1) == r % 2 ** min(t, need + 1) or True
        # consistency: previous constraints are the low bits of this one? Not
        # necessarily nested; enforce by CRT on 2-powers: constraints are
        # nested by construction (each new modulus exceeds the old and the
        # old constraint is implied by realizing the earlier hops). Verify:
        if cand % 2 ** t != r:
            # earlier residue must agree on low t bits
            check("lift consistency", False)
        r, t = cand, need + 1
        # update affine data
        Dj, Ej, Kj = Dj + d, 3 ** d * Ej + 2 ** Kj, Kj + dem
    m0 = r if r % 2 == 1 else r + 2 ** t  # ensure odd (r odd by first constraint)
    return m0, t, (Dj, Ej, Kj)


def replay_and_bank(m0, depths):
    """Replay the raw shortcut orbit of x0 = 2^{d0} m0 - 1; return realized
    (d, g) per anchor and the banks m_j; gate the word (all g == 1, depths
    match)."""
    x = 2 ** depths[0] * m0 - 1
    banks = []
    real = []
    for j in range(len(depths)):
        d = v2(x + 1)
        m = (x + 1) >> d
        banks.append(m)
        if j == len(depths) - 1:
            real.append((d, None))
            break
        ex = 3 ** d * m - 1
        g = v2(ex)
        real.append((d, g))
        x = ex >> g
    ok = all(real[j][0] == depths[j] for j in range(len(depths))) and all(
        real[j][1] == 1 for j in range(len(depths) - 1))
    return ok, banks


def scores_pd_clearance(depths):
    """Anchor times, scores B = 3d - 2t, pd flags (within horizon), and
    clearances Q by L577(B)'s closed anchor form (within horizon), for a
    g==1 word."""
    times = []
    t = 0
    for j, d in enumerate(depths):
        times.append(t)
        t += d + 1  # block: d run steps + 1 gap step (g=1)
    B = [3 * depths[j] - 2 * times[j] for j in range(len(depths))]
    sufmax = [None] * len(depths)
    cur = -10 ** 30
    for j in range(len(depths) - 1, -1, -1):
        cur = max(cur, B[j])
        sufmax[j] = cur
    pd = [B[j] >= (sufmax[j + 1] if j + 1 < len(depths) else -10 ** 30)
          for j in range(len(depths))]
    # clearance at anchor j: max over later anchors rho of 3 d_rho - 2(t_rho - e_j)
    Q = []
    for j in range(len(depths)):
        e = times[j] + depths[j]
        best = 0
        for k in range(j + 1, len(depths)):
            best = max(best, 3 * depths[k] - 2 * (times[k] - e))
        Q.append(best)
    return times, B, pd, Q


def window_fire_threshold(depths, i, s):
    """For window [s, i) of the g==1 word, return (D_W, K_W, E_W) and the
    largest seed-bank m0 that FIRES (m_i < 3^{D_W}), as the exact integer
    threshold m0* = floor((3^{D_W} 2^{K_i} - E_i - 1)/3^{D_i}) computed from
    the affine data m_i = (3^{D_i} m0 + E_i)/2^{K_i} of the FULL prefix
    [0, i). m0* <= 0 means: no realizer (not even bank 1) fires."""
    D_W = sum(depths[j] for j in range(s, i))
    # affine data of the full prefix to i
    Di, Ei, Ki = 0, 0, 0
    for j in range(i):
        d = depths[j]
        dem = depths[j + 1] + 1
        Di, Ei, Ki = Di + d, 3 ** d * Ei + 2 ** Ki, Ki + dem
    # fires for m0 iff 3^{Di} m0 + Ei < 3^{D_W} 2^{Ki}
    num = 3 ** D_W * 2 ** Ki - Ei - 1
    m0_star = num // 3 ** Di if num > 0 else -1
    return D_W, m0_star


def leg_b():
    plateaus = [(9, 36), (18, 72), (36, 144)]
    depths = []
    for dbar, L in plateaus:
        depths += [dbar] * L
    n = len(depths)
    m0, tbits, DEK = least_realizer_g1(depths)
    ok, banks = replay_and_bank(m0, depths)
    check("B replay gate (least realizer realizes the plateau word)", ok)
    # banks strictly rise on plateau hops (d >= 2 => 3^d > 2^{d+1})
    rises = all(banks[j + 1] > banks[j] for j in range(n - 1)
                if depths[j + 1] == depths[j])
    check("B bank rises on plateau hops", rises)
    times, B, pd, Q = scores_pd_clearance(depths)
    # pd structure: every anchor pd EXCEPT each plateau's last (the next
    # plateau's opening score beats it by exactly dbar - 2).
    idx0 = [sum(L for _, L in plateaus[:k]) for k in range(len(plateaus))]
    last_of_plateau = set(i0 + L - 1 for i0, (_, L) in zip(idx0, plateaus))
    pd_ok = all(pd[j] == (j not in last_of_plateau)
                for j in range(n - 2))
    check("B pd structure: all pd except plateau-last anchors", pd_ok)
    # score-jump identity at transitions: B_next - B_last = dbar - 2
    jump_ok = all(B[i0 + L - 1 + 1] - B[i0 + L - 1] == dbar - 2
                  for i0, (dbar, L) in zip(idx0, plateaus)
                  if i0 + L < n)
    check("B transition score jump = dbar - 2", jump_ok)
    qs = [Q[i] for i in idx0]
    check("B clearances climb across plateaus", qs == sorted(qs) and qs[0] > 0)
    # margins at late-plateau pd anchors: depth-keyed windows never fire,
    # even at bank 1 (m0* <= 0), for c in {21/100, 1/4, 1/2, 3/4}.
    cs = [(21, 100), (1, 4), (1, 2), (3, 4)]
    all_dead = True
    tested = 0
    for k, (dbar, L) in enumerate(plateaus):
        base = idx0[k]
        i = base + L - 2  # late-plateau anchor (interior)
        if i >= n - 1:
            i = n - 2
        for (cn, cd) in cs:
            mwin = -(-cn * depths[i] // cd)  # ceil(c d_i)
            if mwin >= i:
                continue
            s = i - mwin
            D_W, m0_star = window_fire_threshold(depths, i, s)
            tested += 1
            if m0_star >= 1:
                all_dead = False
                print("  unexpected fire: plateau", k, "c=%d/%d" % (cn, cd),
                      "m0*=", m0_star)
    check("B depth-keyed windows dead at late-plateau anchors (all c)",
          all_dead and tested >= 8)
    # contrast: full-plateau adaptive window at plateau END fires for bank 1
    fired = 0
    for k, (dbar, L) in enumerate(plateaus[1:], start=1):
        base = idx0[k]
        i = base + L - 2
        if i >= n - 1:
            continue
        s = base  # window back to the plateau's start
        D_W, m0_star = window_fire_threshold(depths, i, s)
        if m0_star >= 1:
            fired += 1
    check("B adaptive full-plateau window fires (bank-1) at >=1 plateau end",
          fired >= 1)
    # exact drift sanity: phi_i = alpha*D_i - K_i > 0 and increasing across
    # plateau interiors <=> 3^{D_i} > 2^{K_i} etc. (integer comparisons)
    Di, Ki = 0, 0
    mono = True
    prev_pos = None
    for j in range(n - 1):
        Di += depths[j]
        Ki += depths[j + 1] + 1
        pos = 3 ** Di > 2 ** Ki
        if prev_pos is not None and prev_pos and not pos:
            mono = False
        prev_pos = pos
    check("B drift positive throughout (non-draining word)", prev_pos and mono)
    print("  [B] n=%d anchors, least-realizer bits=%d, final bank bits=%d"
          % (n, m0.bit_length(), banks[-1].bit_length()))


def leg_c():
    # spike word: D_k = 32*2^k, k=0..3; shallow stretches m_k = ceil(21 D_{k+1}/100)
    Ds = [32 * 2 ** k for k in range(4)]
    depths = []
    marks = []  # indices of spikes
    for k, D in enumerate(Ds):
        marks.append(len(depths))
        depths.append(D)
        if k + 1 < len(Ds):
            mk = -(-21 * Ds[k + 1] // 100)
            depths += [1] * mk
    n = len(depths)
    m0, tbits, DEK = least_realizer_g1(depths)
    ok, banks = replay_and_bank(m0, depths)
    check("C replay gate (least realizer realizes the spike word)", ok)
    times, B, pd, Q = scores_pd_clearance(depths)
    # spikes pd, shallows non-pd (interior)
    spikes_pd = all(pd[i] for i in marks[:-1])
    shallows_nonpd = all(not pd[j] for j in range(n - 1)
                         if depths[j] == 1 and j < marks[-1])
    check("C spikes pd within horizon", spikes_pd)
    check("C shallow anchors non-pd before last spike", shallows_nonpd)
    # depth-keyed windows never fire for any ACTUAL realizer: banks are
    # monotone in m0, so it suffices that the LEAST realizer's bank at each
    # spike beats 3^{D_W}. (On this draining word bank-1 "realizers" do not
    # exist -- the m0* threshold is vacuous -- so the honest test is against
    # the least realizer itself.)
    dead = True
    for i in marks[1:]:
        mwin = -(-21 * depths[i] // 100)
        if mwin >= i:
            continue
        D_W = sum(depths[j] for j in range(i - mwin, i))
        if banks[i] < 3 ** D_W:
            dead = False
        _, m0_star = window_fire_threshold(depths, i, i - mwin)
        print("  [C] spike@%d: D_W=%d, m0* bits=%d, least-realizer bits=%d"
              % (i, D_W, m0_star.bit_length() if m0_star > 0 else 0,
                 m0.bit_length()))
    check("C depth-keyed windows dead at spikes for every realizer", dead)
    # elementary bank-floor: the drained drift forces the seed bank up:
    # for every realizer, log2 m0 >= K_i - alpha D_i - sum eps; integer
    # avatar: check 2^{K_i} > 3^{D_i} * 2 at the last spike (drift < -1),
    # and least-realizer m0 bitlength >= K_i - ceil(alpha D_i) - n.
    Di, Ki = 0, 0
    for j in range(marks[-1]):
        Di += depths[j]
        Ki += depths[j + 1] + 1
    drained = 2 ** Ki > 3 ** Di * 2
    check("C drift drained below -1 at last spike", drained)
    # ceil(alpha*Di) via integer log: least a with 2^a >= 3^Di
    a = (3 ** Di).bit_length()  # 2^{a-1} <= 3^Di < 2^a, so alpha*Di < a
    check("C seed-bank floor visible on least realizer",
          m0.bit_length() >= Ki - a - n)
    print("  [C] n=%d anchors, least-realizer bits=%d (K=%d, ceil(aD)~%d)"
          % (n, m0.bit_length(), Ki, a))


def leg_d():
    ok = all(v2(3 ** t + 1) in (1, 2) for t in range(1, 2001))
    check("D v2(3^t+1) in {1,2}", ok)
    # (m,d)=(5,1): demand v2(3*5+1)=4, floor (2^4-1)/3 = 5 attained
    check("D (5,1) witness", v2(3 * 5 + 1) == 4 and (2 ** 4 - 1 + 2) // 3 == 5)
    # deep demands from small banks: for m in {5,7,13,15,21,23}, find d with
    # v2(3^d m + 1) >= 20 (solve 3^d == -1/m mod 2^20; order of 3 is 2^18)
    L = 20
    mod = 2 ** L
    # discrete log base 3 in <3> = {x == 1,3 mod 8} subgroup of (Z/2^L)*:
    # brute force by baby steps over the 2^{L-2} cycle is too big; instead
    # lift bit by bit: find d mod 2^{L-2} with 3^d == target (mod 2^L).
    def dlog3(target):
        d = 0
        step = 1  # current: 3^d == target mod 2^{k}
        k = 3
        cur = pow(3, d, mod)
        # ord(3 mod 2^k) = 2^{k-2}; lift
        while k <= L:
            if (pow(3, d, 2 ** k) - target) % 2 ** k != 0:
                d += 2 ** (k - 3)
                if (pow(3, d, 2 ** k) - target) % 2 ** k != 0:
                    return None
            k += 1
        return d
    good = True
    for m in (5, 7, 13, 15, 21, 23):
        tgt = (-pow(m, -1, mod)) % mod
        if tgt % 8 not in (1, 3):
            good = False
            continue
        d = dlog3(tgt)
        if d is None or d == 0:
            good = False
            continue
        if v2(3 ** d * m + 1) < L:
            good = False
    check("D deep demands solvable for m == 5,7 mod 8 (depth-20 witnesses)",
          good)
    # negative control: m == 1,3 mod 8 cannot reach v >= 3 via any d? (their
    # -1/m is == 5,7 mod 8, outside <3>): check none of d <= 2^10 reaches 3
    bad = False
    for m in (9, 11, 17, 19):
        if any(v2(3 ** d * m + 1) >= 3 for d in range(1, 1025)):
            bad = True
    check("D control: m == 1,3 mod 8 capped at v <= 2", not bad)


def main():
    leg_a()
    leg_b()
    leg_c()
    leg_d()
    print("CHECKS=%d FAILURES=%d" % (CHECKS, FAILURES))
    sys.exit(0 if FAILURES == 0 else 1)


if __name__ == "__main__":
    main()
