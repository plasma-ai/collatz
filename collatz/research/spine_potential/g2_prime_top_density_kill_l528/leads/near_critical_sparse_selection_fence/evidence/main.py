"""Family N: near-critical AND selection-sparse.

The ladder's two sibling fence pages leave two halves of one fence:

  * even_bank_ledger_cap exhibits a word in the NEAR-CRITICAL corner
    -- R_j -> infinity with sum 2^{-R_j} = infinity, the face of L393's
    kill(FD) cell -- but its H2-selected set is EVERY anchor (density one).
  * cofinal_clearance_inventory_fence exhibits words whose selected
    set has density ZERO, but they sit on the CARRY face with R growing
    LINEARLY, where sum 2^{-R_j} converges geometrically fast.

So the one repair the linear-slope fence does not close is: restrict the forced-law hunt to
the near-critical corner -- the only corner where L528 can live, by L393's
kill(FD) cell and the even-bank equivalence.  If near-criticality forced
positive selected density, the forced-law hunt would be rescued exactly
where it matters.

FAMILY N settles that question by construction.  It has, at once:

  (i)   R_i -> infinity at EVERY anchor        (slope runaway / CARRY face)
  (ii)  sum_i 2^{-R_i} = infinity              (near-critical, kill(FD) face)
  (iii) the pd-anchor set -- hence the H2-selected set at EVERY level V --
        has anchor-density zero while remaining cofinal (H2 holds at V = 1)
  (iv)  skipped clearances unbounded, mass quadratic per macro-block

Construction.  Macro-block n is one DEEP anchor of depth Delta_n with gap 1,
then SHALLOW anchors, all gaps 1, in the order

    one depth-one,  then G_n depth-two,  then (L_n - 1) depth-one.

The order is forced by two separate requirements and is the only one meeting
both.  Depth-two anchors must not sit at the block's front, because pd-ness of
a depth-`d` anchor is `Q <= 5d`, so a depth-two shallow anchor close behind the
deep exit can slip into the pd set (`Q = 11 - sigma <= 10`); pushing them past
one depth-one anchor puts them at distance `delta' >= 5`, where
`Q >= 15 - sigma > 10`.  And the depth-two anchors must not sit at the block's
END, because they raise R: with them last, R's minimum inside the block falls
`G_n * alpha` BELOW the block's exit value and the runaway fails pointwise.
With the order above R rises to its block maximum, descends once, rises over
the depth-twos, then descends monotonically to the block exit -- so the
in-block minimum is the exit value rho_{n+1} >= rho_n.  With
  a = log_2 3 - 1,  alpha = log_2(9/8) = 2a - 1,  beta = log_2(4/3) = 1 - a,
the deep anchor contributes one jump  J_n = a*Delta_n - 1  and each shallow
anchor contributes +alpha (depth two) or -beta (depth one) -- the SAME
two-letter alphabet the even-bank adaptive word steers with.  That is the bridge
between the two halves of the fence.  The next deep depth is pinned CONE-TIGHT,

    len_n = 3 G_n + 2 L_n + 1        (deep exit e_n -> next deep p_{n+1})
    Delta_{n+1} = floor((2 len_n + 5)/3),   slack sigma_n = 2 len_n + 5 - 3 Delta_{n+1}

which is the largest depth keeping the deep anchor's clearance at most
5 = 5V at V = 1.  Cone-tightness is what makes every shallow anchor NON-pd:
relative to a shallow exit at distance delta' past e_n, the next deep anchor
scores  5 - sigma_n + 2 delta' >= 9 - sigma_n > 5 >= 5 d_shallow, so no
shallow anchor is a suffix record.  Slack instead of tightness would readmit
the early shallow anchors as pd -- the sparsity really is bought by the cone.

All ledger decisions are exact integers.  R at an anchor is carried as the
integer pair (D, p) meaning R = (log_2 3) D - p, so the band is decidable by
integer power comparison (done exactly for the first blocks, where 3^D is of
workable size) and by a certified rational enclosure of log_2 3 thereafter.
"""

from fractions import Fraction
import sys

# ------------------------------------------------- certified log_2 3 enclosure
# Two independent power-certified brackets (continued-fraction convergents).
BRACKET_LO = (1054, 665)     # log_2 3 > 1054/665, certified by 3^665 > 2^1054
BRACKET_HI = (485, 306)      # log_2 3 < 485/306,  certified by 3^306 < 2^485


def certified_log2_3(bits: int = 160) -> tuple[Fraction, Fraction]:
    """Enclose log_2 3 by interval bit-extraction on exact scaled integers.

    log_2 3 = 1 + log_2(3/2).  For y in [1,2), log_2 y is read off bit by bit:
    square y; if y >= 2 emit 1 and halve, else emit 0.  Carrying y as an
    OUTWARD-ROUNDED integer interval at scale 2^S makes every emitted bit
    certain, and the extraction stops the moment a bit becomes ambiguous.
    """
    S = 2 * bits + 64
    one, two = 1 << S, 2 << S
    lo = hi = 3 << (S - 1)                    # y = 3/2, exactly representable
    frac_num, emitted = 0, 0
    for _ in range(bits):
        lo = (lo * lo) >> S                   # round down
        hi = (hi * hi + one - 1) >> S         # round up
        if lo >= two:
            bit = 1
            lo, hi = lo >> 1, (hi + 1) >> 1
        elif hi < two:
            bit = 0
        else:
            break                             # precision exhausted: stop
        frac_num = 2 * frac_num + bit
        emitted += 1
    den = 1 << emitted
    flo = Fraction(1) + Fraction(frac_num, den)
    fhi = flo + Fraction(1, den)
    return flo, fhi


LOG2_3_LO, LOG2_3_HI = certified_log2_3()
A_LO, A_HI = LOG2_3_LO - 1, LOG2_3_HI - 1            # a     = log_2 3 - 1
AL_LO, AL_HI = 2 * LOG2_3_LO - 3, 2 * LOG2_3_HI - 3  # alpha = 2 log_2 3 - 3
BE_LO, BE_HI = 2 - LOG2_3_HI, 2 - LOG2_3_LO          # beta  = 2 - log_2 3
A_MID = (A_LO + A_HI) / 2
AL_MID = (AL_LO + AL_HI) / 2
BE_MID = (BE_LO + BE_HI) / 2


def log2_enclose(k: int, bits: int = 120) -> tuple[Fraction, Fraction]:
    """Enclose log_2 k for a small positive integer k, same method."""
    e = k.bit_length() - 1
    if k == 1 << e:
        return Fraction(e), Fraction(e)
    S = 2 * bits + 64
    one, two = 1 << S, 2 << S
    lo = hi = (k << S) >> e                   # y = k / 2^e in [1,2)
    if lo << e != k << S:                     # not exact: widen by one ulp
        hi += 1
    frac_num, emitted = 0, 0
    for _ in range(bits):
        lo = (lo * lo) >> S
        hi = (hi * hi + one - 1) >> S
        if lo >= two:
            bit = 1
            lo, hi = lo >> 1, (hi + 1) >> 1
        elif hi < two:
            bit = 0
        else:
            break
        frac_num = 2 * frac_num + bit
        emitted += 1
    den = 1 << emitted
    flo = Fraction(e) + Fraction(frac_num, den)
    return flo, flo + Fraction(1, den)


# ---------------------------------------------------------- ledger primitives
# Transcribed from the corpus ledger definitions (fence page, "The exact
# ledger"):  p_{i+1} = p_i + d_i + g_i,  e_i = p_i + d_i,  S_i = 3 d_i - 2 p_i,
# Q_i = max(0, max_{k>i}(3 d_k - 2(p_k - e_i))),  pd iff S_i >= S_k for k > i.
# Since 3 d_k - 2(p_k - e_i) = S_k + 2 e_i, one backward pass gives both.
def ledger(depths, gaps):
    n = len(depths)
    pos, p = [0] * n, 0
    for i in range(n):
        pos[i] = p
        p += depths[i] + gaps[i]
    exits = [pos[i] + depths[i] for i in range(n)]
    score = [3 * depths[i] - 2 * pos[i] for i in range(n)]
    suffix = [-(1 << 62)] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix[i] = max(score[i], suffix[i + 1])
    clear = [max(0, 2 * exits[i] + suffix[i + 1]) for i in range(n)]
    pd = [score[i] >= suffix[i + 1] for i in range(n)]
    return pos, exits, score, clear, pd


def cone_next_depth(block_len: int) -> tuple[int, int]:
    d = (2 * block_len + 5) // 3
    return d, (2 * block_len + 5) - 3 * d


# ---------------------------------------------------------------- construction
def build(n_blocks: int, delta0: int = 20, anchor_cap: int | None = None,
          g_max: int = 240, materialize: bool = True, verbose: bool = False):
    """Steer rho_n (R at the deep anchor of block n) onto tau_n = log_2(n+2).

    Per block  Delta R_n = a Delta_n - 1 + G_n alpha - L_n beta  with G_n, L_n
    free non-negative integers and Delta_n pinned by the previous cone.  The
    greedy picks the (G, L) whose Delta R_n is >= 0 and closest to
    tau_{n+1} - rho_n.  Dirichlet's theorem is what makes arbitrarily fine
    positive steps available (see THEOREM N's steering lemma); the search
    window g_max only has to cover the precision the band actually needs.
    """
    depths: list[int] = []
    gaps: list[int] = []
    blocks = []
    delta, D, p, cursor = delta0, 0, 0, 0
    for n in range(n_blocks):
        rho = A_MID * 0 + (LOG2_3_LO + LOG2_3_HI) / 2 * D - p
        tlo, thi = log2_enclose(n + 3)
        want = (tlo + thi) / 2 - rho                 # target for Delta R_n
        base = A_MID * delta - 1
        best = None
        for G in range(0, g_max + 1):
            b = base + AL_MID * G
            Lc = int((b - want) / BE_MID)
            for L in (Lc - 1, Lc, Lc + 1, Lc + 2):
                if L < 1:
                    continue
                dR = b - BE_MID * L
                # exact-sign guard: require the enclosure's lower end >= 0
                dR_lo = A_LO * delta - 1 + AL_LO * G - BE_HI * L
                if dR_lo < 0:
                    continue
                err = abs(dR - want)
                if best is None or err < best[0]:
                    best = (err, G, L, dR)
        if best is None:
            for G in range(0, 4 * g_max + 1):
                for L in range(1, 8):
                    if A_LO * delta - 1 + AL_LO * G - BE_HI * L >= 0:
                        best = (Fraction(0), G, L, Fraction(0))
                        break
                if best:
                    break
        err, G, L, dR = best
        blen = 3 * G + 2 * L + 1
        nxt, sigma = cone_next_depth(blen)
        blocks.append(dict(n=n, delta=delta, G=G, L=L, D=D, p=p,
                           anchors=1 + G + L, start=cursor, block_len=blen,
                           next_delta=nxt, cone_slack=sigma,
                           steer_err=err, dR=dR))
        if materialize and (anchor_cap is None or cursor + 1 + G + L <= anchor_cap):
            depths.append(delta)                 # the deep anchor
            gaps.append(1)
            depths.append(1)                     # one depth-one, then the
            gaps.append(1)                       # depth-twos, then the rest
            depths.extend([2] * G)
            gaps.extend([1] * G)
            depths.extend([1] * (L - 1))
            gaps.extend([1] * (L - 1))
            blocks[-1]["materialized"] = True
        else:
            blocks[-1]["materialized"] = False
        cursor += 1 + G + L
        D += delta + 2 * G + L
        p += delta + 1 + 3 * G + 2 * L
        delta = nxt
        if verbose and n < 12:
            print(f"    n={n:>3} Delta={blocks[-1]['delta']:>9} G={G:>4} "
                  f"L={L:>9} anchors={1+G+L:>9} sigma={sigma} "
                  f"next_Delta={nxt:>9}")
    return depths, gaps, blocks


# ----------------------------------------------------------------- certificates
def band_exact(blocks, max_D: int = 3_000_000):
    """|rho_n - log_2(n+2)| < 1 by EXACT integer power comparison.

    rho_n = (log_2 3) D_n - p_n, so
        rho_n < log_2(n+2) + 1  <=>  3^{D_n} < 2^{p_n + 1} (n + 2)
        rho_n > log_2(n+2) - 1  <=>  2 * 3^{D_n} > 2^{p_n} (n + 2)
    Only run where 3^{D_n} is of workable size; D_n grows geometrically.

    The lower side is asserted from n = 1 on.  At n = 0 it is an exact tie
    (rho_0 = 0, tau_0 = log_2 2 = 1), so the strict form fails there and the
    non-strict form holds -- the same base-case shape the even-bank adaptive
word's induction has,
    and immaterial to both conclusions: divergence uses only the upper side,
    and rho_n -> infinity is a statement about the tail.
    """
    fails, done = [], 0
    for b in blocks:
        n, D, p = b["n"], b["D"], b["p"]
        if D > max_D:
            break
        three = 3 ** D
        if not three < (1 << (p + 1)) * (n + 2):
            fails.append(f"EXACT band upper broken at n={n}")
        if n >= 1 and not 2 * three > (1 << p) * (n + 2):
            fails.append(f"EXACT band lower broken at n={n}")
        if n == 0 and not 2 * three >= (1 << p) * (n + 2):
            fails.append("EXACT band lower (non-strict) broken at n=0")
        done += 1
    return fails, done


def band_enclosed(blocks):
    """Same band, via the certified rational enclosure of log_2 3."""
    fails, trace = [], []
    for b in blocks:
        n, D, p = b["n"], b["D"], b["p"]
        rlo = LOG2_3_LO * D - p
        rhi = LOG2_3_HI * D - p
        tlo, thi = log2_enclose(n + 2)
        if not rhi < thi + 1:
            fails.append(f"band upper broken at n={n}")
        if n >= 1 and not rlo > tlo - 1:
            fails.append(f"band lower broken at n={n}")
        if n < 6 or n in (10, 20, 30, 40, 50, len(blocks) - 1):
            trace.append((n, float(rlo), float(tlo), float(rlo - tlo)))
    return fails, trace


def monotone(blocks):
    """Delta R_n >= 0 exactly where feasible, by enclosure elsewhere."""
    fails = []
    for i in range(len(blocks) - 1):
        dD = blocks[i + 1]["D"] - blocks[i]["D"]
        dp = blocks[i + 1]["p"] - blocks[i]["p"]
        if dD <= 3_000_000:
            ok = 3 ** dD >= (1 << dp)
        else:
            ok = LOG2_3_LO * dD - dp >= 0
        if not ok:
            fails.append(f"Delta R_n < 0 at n={blocks[i]['n']}")
    return fails


def structure(depths, gaps, blocks, drop_tail: int = 2):
    """Brute-force ledger check of the materialized prefix."""
    pos, exits, score, clear, pd = ledger(depths, gaps)
    mat = [b for b in blocks if b.get("materialized")]
    usable = mat[:-drop_tail] if len(mat) > drop_tail else []
    fails = []
    pd_count = max_skipped = 0
    mass_ok = True
    mass_ratios: list[tuple[int, Fraction]] = []
    for b in usable:
        s, G, L, sig = b["start"], b["G"], b["L"], b["cone_slack"]
        if not pd[s]:
            fails.append(f"deep anchor of block {b['n']} is not pd")
        if clear[s] > 5:
            fails.append(f"deep clearance {clear[s]} > 5 at block {b['n']}")
        if clear[s] != 5 - sig:
            fails.append(f"deep clearance {clear[s]} != {5 - sig} "
                         f"at block {b['n']} (sigma={sig})")
        block_mass = 0
        for j in range(1, 1 + G + L):
            i = s + j
            want = (5 - sig) + 2 * (exits[i] - exits[s])
            if clear[i] != want:
                fails.append(f"shallow Q {clear[i]} != {want} at block "
                             f"{b['n']} j={j}")
            if pd[i]:
                fails.append(f"shallow anchor {j} of block {b['n']} is pd")
            block_mass += clear[i]
            max_skipped = max(max_skipped, clear[i])
        # Quadratic mass.  Q_j = (5 - sigma) + 2 delta'_j with delta'_j spread
        # over [2, len_n] across ~len_n/2 shallow anchors, so the mass is
        # ~len_n^2 / 2 up to the depth-two anchors' 3-step stride; the measured
        # ratio settles near 0.42.  Assert the quadratic ORDER, not a constant.
        if G + L > 20:
            ratio = Fraction(block_mass, b["block_len"] ** 2)
            mass_ratios.append((b["n"], ratio))
            if not Fraction(1, 4) <= ratio <= Fraction(1):
                mass_ok = False
        pd_count += sum(1 for j in range(1 + G + L) if pd[s + j])
        if 3 * b["next_delta"] > 2 * b["block_len"] + 5:
            fails.append(f"cone violated at block {b['n']}")
    anchors = sum(b["anchors"] for b in usable)
    if not mass_ok:
        fails.append("skipped mass not quadratic in the block length")
    return fails, dict(anchors=anchors, pd_count=pd_count,
                       blocks=len(usable), max_skipped=max_skipped,
                       mass_ratios=mass_ratios)


def intra_block_floor(depths, gaps, blocks, drop_tail: int = 2):
    """R_i >= rho_n at every anchor i of block n (so runaway holds pointwise).

    Exact: 3^{D_i} * 2^{p_n} >= 3^{D_n} * 2^{p_i}, run on the prefix where the
    integers stay workable.
    """
    fails = []
    mat = [b for b in blocks if b.get("materialized")]
    usable = mat[:-drop_tail] if len(mat) > drop_tail else []
    for b in usable:
        Dn, pn = b["D"], b["p"]
        if Dn > 400_000:
            break
        D, p = Dn, pn
        for j in range(b["anchors"]):
            i = b["start"] + j
            if not 3 ** D * (1 << pn) >= 3 ** Dn * (1 << p):
                fails.append(f"R dipped below rho_n at block {b['n']} j={j}")
                break
            D += depths[i]
            p += depths[i] + gaps[i]
    return fails


def alpha_beta_independent(bound: int = 60):
    """alpha/beta irrational: (9/8)^t = (4/3)^s forces 3^{2t+s} = 2^{3t+2s}."""
    bad = []
    for t in range(1, bound):
        for s in range(1, bound):
            if 3 ** (2 * t + s) == 2 ** (3 * t + 2 * s):
                bad.append((s, t))
    return not bad, bad


# ------------------------------------------------------------------------ main
def main() -> int:
    print("FAMILY N -- near-critical AND selection-sparse")
    print(f"python={sys.version.split()[0]} arithmetic=exact int/Fraction")
    print()
    bad = 0

    print("[0] certified log_2 3 enclosure")
    plo, qlo = BRACKET_LO
    phi, qhi = BRACKET_HI
    c1 = 3 ** qlo > 2 ** plo
    c2 = 3 ** qhi < 2 ** phi
    print(f"  {'OK ' if c1 else 'BAD'} 3^{qlo} > 2^{plo}  =>  "
          f"log_2 3 > {plo}/{qlo}")
    print(f"  {'OK ' if c2 else 'BAD'} 3^{qhi} < 2^{phi}  =>  "
          f"log_2 3 < {phi}/{qhi}")
    inside = (Fraction(plo, qlo) < LOG2_3_LO
              and LOG2_3_HI < Fraction(phi, qhi))
    print(f"  {'OK ' if inside else 'BAD'} interval-extracted enclosure lies "
          f"inside both power-certified brackets")
    print(f"      width = {float(LOG2_3_HI - LOG2_3_LO):.3e}, "
          f"lo ~ {float(LOG2_3_LO):.15f}")
    bad += (not c1) + (not c2) + (not inside)
    ok_irr, wit = alpha_beta_independent()
    print(f"  {'OK ' if ok_irr else 'BAD'} alpha/beta irrational: no (s,t) "
          f"with 3^(2t+s) = 2^(3t+2s) {wit[:2]}")
    bad += (not ok_irr)
    print()

    print("[1] construction")
    depths, gaps, blocks = build(55, anchor_cap=400_000, verbose=True)
    tot = sum(b["anchors"] for b in blocks)
    print(f"  blocks = {len(blocks)}, anchors in the word (symbolic) = {tot}")
    print(f"  materialized anchors = {len(depths)}")
    worst = max(float(b["steer_err"]) for b in blocks)
    print(f"  worst steering error over all blocks = {worst:.3e} "
          f"(target increments are ~1/n)")
    print()

    print("[2] the band  |rho_n - log_2(n+2)| < 1")
    ef, edone = band_exact(blocks)
    print(f"  EXACT integer power comparison: verified on the first {edone} "
          f"blocks (3^D workable), {'no failure' if not ef else 'FAILURES'}")
    if ef:
        bad += len(ef)
        for f in ef[:4]:
            print("   FAIL", f)
    nf, trace = band_enclosed(blocks)
    for n, rlo, tlo, err in trace:
        print(f"    n={n:>3} rho_n ~ {rlo:>10.6f}  tau_n ~ {tlo:>10.6f}  "
              f"rho-tau ~ {err:>+9.6f}")
    if nf:
        bad += len(nf)
        for f in nf[:4]:
            print("   FAIL", f)
    else:
        print(f"  enclosed band held at every one of {len(blocks)} blocks")
    mf = monotone(blocks)
    if mf:
        bad += len(mf)
        for f in mf[:4]:
            print("   FAIL", f)
    else:
        print("  Delta R_n >= 0 at every block: rho_n is nondecreasing")
    harm = sum(Fraction(1, 2 * (b["n"] + 2)) for b in blocks)
    print(f"  divergence minorant from the band's upper side: "
          f"sum_i 2^(-R_i) > sum_n (1/2)(n+2)^(-1) = {float(harm):.6f} "
          f"over {len(blocks)} blocks -- harmonic, so infinite")
    print()

    print("[3] structure: pd set, clearances, cone (brute force)")
    sf, st = structure(depths, gaps, blocks)
    print(f"  blocks asserted = {st['blocks']}, anchors asserted = "
          f"{st['anchors']}")
    print(f"  pd anchors found = {st['pd_count']} "
          f"(one per block: the deep anchor)")
    if st["anchors"]:
        d = Fraction(st["pd_count"], st["anchors"])
        print(f"  pd density over the asserted prefix = {d} = {float(d):.3e}")
    print(f"  largest skipped clearance = {st['max_skipped']} (unbounded in n)")
    for n, r in st["mass_ratios"][:6]:
        print(f"    block {n:>3}: skipped mass / len^2 = {float(r):.6f} "
              f"(quadratic order)")
    if sf:
        bad += len(sf)
        for f in sf[:6]:
            print("   FAIL", f)
    else:
        print("  every deep anchor pd with Q <= 5; NO shallow anchor pd; "
              "every closed form exact; cone tight; mass quadratic")
    inf = intra_block_floor(depths, gaps, blocks)
    if inf:
        bad += len(inf)
        for f in inf[:4]:
            print("   FAIL", f)
    else:
        print("  R_i >= rho_n at every anchor of every checked block "
              "(runaway is pointwise, not just along the boundary)")
    print()

    print("[4] density decay along the word")
    ra = rp = 0
    for b in blocks:
        ra += b["anchors"]
        rp += 1
        if b["n"] in (0, 4, 9, 19, 29, 39, 49, len(blocks) - 1):
            print(f"    through block {b['n']:>3}: anchors={ra:<22} "
                  f"pd={rp:<4} density={float(Fraction(rp, ra)):.3e}")
    print()

    print("[5] mutations that must fire")
    # (a) cone slack: give a deep anchor one less depth than the cone allows
    #     and the PREVIOUS block's early shallow anchors become pd.
    d2, g2, b2 = build(9, anchor_cap=200_000)
    fired_a = None
    for target in range(1, 4):
        dm = list(d2)
        bb = [b for b in b2 if b.get("materialized")]
        if target >= len(bb):
            break
        want_slack = 6
        dm[bb[target]["start"]] = bb[target]["delta"] - 2   # slack sigma+6
        _, _, _, _, pdm = ledger(dm, g2)
        prev = bb[target - 1]
        n_pd = sum(1 for j in range(prev["anchors"]) if pdm[prev["start"] + j])
        if n_pd > 1:
            fired_a = (target, n_pd, want_slack)
            break
    print(f"  {'OK ' if fired_a else 'BAD'} cone-slack mutation readmits pd "
          f"shallow anchors in the previous block: {fired_a}")
    bad += (fired_a is None)
    # (b) halve every depth-one shallow count: R climbs past the band's ceiling
    delta, D, p, broke, where = 20, 0, 0, False, None
    for b in blocks:
        G, L = b["G"], max(1, b["L"] // 2)
        D += delta + 2 * G + L
        p += delta + 1 + 3 * G + 2 * L
        n = b["n"]
        if not LOG2_3_HI * D - p < log2_enclose(n + 3)[1] + 1:
            broke, where = True, n
            break
        delta, _ = cone_next_depth(3 * G + 2 * L + 1)
    print(f"  {'OK ' if broke else 'BAD'} halving the depth-one shallow count "
          f"breaks the band's upper side at n={where}")
    bad += (not broke)
    # (c) drop the deep anchors entirely: density returns to one
    d3 = [2 if x > 2 else x for x in depths[:200_000]]
    _, _, _, _, pd3 = ledger(d3, gaps[:200_000])
    dens3 = Fraction(sum(pd3), len(pd3))
    fired_c = dens3 > Fraction(1, 2)
    print(f"  {'OK ' if fired_c else 'BAD'} flattening every deep anchor to "
          f"depth 2 returns pd density to {float(dens3):.4f} (> 1/2)")
    bad += (not fired_c)
    print()

    print("OVERALL", "PASS -- Family N certified on every checked leg"
          if bad == 0 else f"FAIL -- {bad} checks broke")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
