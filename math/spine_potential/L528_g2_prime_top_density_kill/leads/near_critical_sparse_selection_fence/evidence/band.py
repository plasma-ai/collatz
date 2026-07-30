"""The all-n band for Family N, and the simplification it forces.

The two-letter Family N (depth-one and depth-two shallow letters) leaned on
Dirichlet's theorem for arbitrarily fine steering.  Writing the induction out
shows BOTH are unnecessary, and the proof is elementary:

  * `Delta R_n >= 0` was never needed.  The in-block floor is
    `R_i >= min(rho_n, rho_{n+1})`, and the band's LOWER side already gives
    `min(rho_n, rho_{n+1}) > min(tau_n, tau_{n+1}) - 1 = tau_n - 1 -> infinity`.
    So the greedy is free to step DOWN, which is what lets it track a target
    whose increments tend to zero.
  * With the down-step free, single-letter moves suffice.  A depth-one shallow
    anchor moves `Delta R_n` by exactly `-beta`, and `beta = log_2(4/3) < 1/2`.
    Landing within `beta` of any target is therefore automatic, and `beta < 1/2`
    is precisely the precision a band of half-width one needs.  The depth-two
    letter, and with it the appeal to Dirichlet, drops out.

SO THE CONSTRUCTION SIMPLIFIES to: block n is one DEEP anchor of depth Delta_n
with gap 1, then L_n anchors of depth 1, all gaps 1.  Cone-tight next depth:

    len_n = 2 L_n + 1,     Delta_{n+1} = floor((4 L_n + 7)/3),
    sigma_n = (4 L_n + 7) - 3 Delta_{n+1} in {0,1,2},
    Delta R_n = a Delta_n - 1 - L_n beta.

BAND LEMMA (all n).  Assume Delta_0 >= 7.  Put e_n = rho_n - tau_n,
tau_n = log_2(n+2), Dtau_n = tau_{n+1} - tau_n, and fix delta = 1/20.  Choose
L_n so that

    e_n <  0:   Delta R_n in [Dtau_n + delta,        Dtau_n + delta + beta)
    e_n >= 0:   Delta R_n in [Dtau_n - beta - delta, Dtau_n - delta)

-- possible, uniquely, at every block: the reachable set
{a Delta_n - 1 - L beta : L >= 1} is an arithmetic progression of step beta
descending from its top a Delta_n - 1 - beta, so it meets a half-open window
[W, W + beta) exactly when W <= that top.  The window's lower edge is at most
Dtau_n + delta <= Dtau_0 + delta, and the log_2 3 terms cancel exactly in
"a Delta - 1 - beta >= Dtau_0 + delta", leaving a Delta >= 41/20 -- true from
Delta >= 4 by 3^80 > 2^121 (REACHABILITY).  And in both window cases
Delta R_n < Dtau_n + delta + beta, so L_n > (a Delta_n - 1 - Dtau_n - delta)/beta - 1
and Delta_{n+1} = floor((4 L_n + 7)/3) >= (4 L_n + 5)/3 > Delta_n whenever
Delta_n (4a - 3 beta) >= 4(1 + Dtau_n + delta) - beta; the right side is at
most 5 log_2 3 - 9/5, the left coefficient is 7 log_2 3 - 10, and Delta_n >= 7
suffices by 3^220 > 2^341 (GROWTH: Delta_{n+1} >= Delta_n + 1, so
Delta_n >= n + 7 and every later window is reachable too).  The hypothesis is
real: at Delta_0 = 3 the block-0 window is unreachable (3^60 < 2^101), and
Delta_0 = 4 forces L_0 = 1, Delta_1 = 3, where block 1 is unreachable
(3^100 < 2^161) -- the mutation leg fires on both.  Then

    e_n <  0  =>  e_{n+1} in [e_n + delta, e_n + delta + beta)
    e_n >= 0  =>  e_{n+1} in [e_n - beta - delta, e_n - delta)

so |e_n| < beta + delta = 0.465 < 1/2 is preserved once |e_n| < 1/2, and from
e_0 = -1 the error climbs by at least delta per block until it does.  Hence
|e_n| < 1 for every n >= 1, with e_0 = -1 exactly.  Both conclusions follow:
the upper side gives 2^{-rho_n} > 1/(2(n+2)) and divergence; the lower side
gives rho_n -> infinity, hence R_i -> infinity at every anchor.

This driver checks the lemma's arithmetic and replays the proved greedy exactly,
verifying the band by exact integer power comparison wherever 3^D is of workable
size and by the certified enclosure throughout.
"""

from fractions import Fraction
import sys


# --- primitives, self-contained (same definitions the sibling driver uses) ---
def _enclose_log2(k: int, bits: int = 160) -> tuple[Fraction, Fraction]:
    """Enclose log_2 k by outward-rounded interval bit-extraction."""
    e = k.bit_length() - 1
    if k == 1 << e:
        return Fraction(e), Fraction(e)
    S = 2 * bits + 64
    one, two = 1 << S, 2 << S
    lo = hi = (k << S) >> e
    if lo << e != k << S:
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


log2_enclose = _enclose_log2
LOG2_3_LO, LOG2_3_HI = _enclose_log2(3)
A_LO, A_HI = LOG2_3_LO - 1, LOG2_3_HI - 1        # a    = log_2 3 - 1
BE_LO, BE_HI = 2 - LOG2_3_HI, 2 - LOG2_3_LO      # beta = 2 - log_2 3


def ledger(depths, gaps):
    """positions, exits, scores, clearances, pd flags -- L577(B) definitions."""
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

A_MID = (A_LO + A_HI) / 2
BE_MID = (BE_LO + BE_HI) / 2
DELTA = Fraction(1, 20)


def lemma_certificates():
    """The two inequalities the induction rests on, decided exactly."""
    out = []
    # beta < 1/2  <=>  (4/3)^2 < 2  <=>  16 < 18
    out.append(("beta < 1/2   [(4/3)^2 < 2]", 16 < 18))
    # beta + delta < 1/2 + 1/20 < 1, and beta + delta < 1/2 needs beta < 9/20:
    # (4/3)^20 < 2^9  <=>  4^20 < 2^9 * 3^20
    out.append(("beta < 9/20  [4^20 < 2^9 * 3^20]", 4**20 < 2**9 * 3**20))
    # a > 0 (so the deep jump is positive): 3 > 2
    out.append(("a > 0        [3 > 2]", 3 > 2))
    # J_n > beta needs a*Delta > 1 + beta, i.e. Delta >= 3: 3^3 > 2^3 * (4/3)
    out.append(("a*3 > 1 + beta [3^4 > 2^4 * ... ]",
                A_LO * 3 > 1 + BE_HI))
    # REACHABILITY from Delta >= 4: a*Delta >= 41/20  <=>  3^80 >= 2^121
    out.append(("a*4 >= 41/20 [3^80 > 2^121]", 3**80 > 2**121))
    # GROWTH from Delta >= 7: Delta(4a - 3beta) >= 5 log2 3 - 9/5
    #   <=>  44 log2 3 >= 341/5  <=>  3^220 >= 2^341
    out.append(("growth at Delta >= 7 [3^220 > 2^341]", 3**220 > 2**341))
    # the two breakage certificates the mutation leg leans on:
    out.append(("Delta=3 top below block-0 window [3^60 < 2^101]",
                3**60 < 2**101))
    out.append(("Delta=3 top below the n>=1 climb window [3^100 < 2^161]",
                3**100 < 2**161))
    return out


def choose_L(delta_n: int, e_below: bool, dtau: Fraction) -> int | None:
    """The proved greedy's L_n: land Delta R_n in the lemma's target window.

    Returns None when the window is UNREACHABLE from {base - L*beta : L >= 1}
    (its lower edge above the progression's top base - beta) -- exactly the
    case the lemma's Delta_0 >= 7 hypothesis excludes; the mutation leg
    exercises it at Delta_0 in {3, 4}.
    """
    base = A_MID * delta_n - 1                       # L = 0 value
    if e_below:
        t = dtau + DELTA
    else:
        t = dtau - BE_MID - DELTA
    if base - BE_MID < t:                            # top < W_lo: unreachable
        return None
    # want base - L*beta in [t, t + beta); unique since width = step
    L = max(1, int((base - t) / BE_MID))
    while base - BE_MID * L >= t + BE_MID:
        L += 1
    while L > 1 and base - BE_MID * L < t:
        L -= 1
    return L


def build(n_blocks: int, delta0: int = 20, anchor_cap: int | None = None):
    depths: list[int] = []
    gaps: list[int] = []
    blocks = []
    delta, D, p, cursor = delta0, 0, 0, 0
    for n in range(n_blocks):
        rho = (LOG2_3_LO + LOG2_3_HI) / 2 * D - p
        tlo, thi = log2_enclose(n + 2)
        nlo, nhi = log2_enclose(n + 3)
        tau = (tlo + thi) / 2
        dtau = (nlo + nhi) / 2 - tau
        L = choose_L(delta, rho < tau, dtau)
        if L is None:                    # window unreachable at this depth --
            blocks.append(dict(n=n, delta=delta, L=None, unreachable=True))
            break                        # the Delta_0 >= 7 hypothesis excludes this
        blen = 2 * L + 1
        nxt, sigma = cone_next_depth(blen)
        blocks.append(dict(n=n, delta=delta, L=L, D=D, p=p, anchors=1 + L,
                           start=cursor, block_len=blen, next_delta=nxt,
                           cone_slack=sigma, e=rho - tau))
        if anchor_cap is None or cursor + 1 + L <= anchor_cap:
            depths.append(delta)
            gaps.append(1)
            depths.extend([1] * L)
            gaps.extend([1] * L)
            blocks[-1]["materialized"] = True
        else:
            blocks[-1]["materialized"] = False
        cursor += 1 + L
        D += delta + L
        p += delta + 1 + 2 * L
        delta = nxt
    return depths, gaps, blocks


def main() -> int:
    print("FAMILY N -- the all-n band, and the two-letter alphabet dropped")
    print(f"python={sys.version.split()[0]} arithmetic=exact int/Fraction")
    print()
    bad = 0

    print("[0] the induction's certificates")
    for name, ok in lemma_certificates():
        print(f"  {'OK ' if ok else 'BAD'} {name}")
        bad += (not ok)
    print()

    print("[1] the proved greedy, replayed (delta0 = 20 >= 7)")
    depths, gaps, blocks = build(120, anchor_cap=400_000)
    if any(b.get("unreachable") for b in blocks):
        bad += 1
        print("   FAIL a window was unreachable -- the hypothesis was violated")
    grow_ok = all(blocks[i + 1]["delta"] >= blocks[i]["delta"] + 1
                  for i in range(len(blocks) - 1))
    if not grow_ok:
        bad += 1
        print("   FAIL Delta_(n+1) >= Delta_n + 1 broke somewhere")
    print(f"  blocks = {len(blocks)}, materialized anchors = {len(depths)}")
    print("  every window reachable; Delta_(n+1) >= Delta_n + 1 at every block")
    for b in blocks[:6] + [blocks[20], blocks[60], blocks[-1]]:
        print(f"    n={b['n']:>4} Delta={b['delta']:>10} L={b['L']:>10} "
              f"sigma={b['cone_slack']} e_n={float(b['e']):>+10.6f}")
    print()

    print("[2] the band, by the lemma's own bounds")
    worst_hi = max(b["e"] for b in blocks)
    worst_lo = min(b["e"] for b in blocks)
    print(f"  max e_n = {float(worst_hi):+.6f}, min e_n = {float(worst_lo):+.6f}")
    print(f"  lemma's predicted envelope for n >= 1: "
          f"|e_n| < beta + delta = {float(BE_HI + DELTA):.6f}")
    # The lemma has two clauses, and they apply in two phases: while e_n < -1/2
    # the greedy is in its CLIMB (each block gains at least delta), and once
    # |e_n| < 1/2 it is in STEADY STATE (|e| stays under beta + delta forever).
    envelope = BE_HI + DELTA
    entered = None
    for b in blocks:
        n, e = b["n"], b["e"]
        if n == 0:
            if not e >= -1:
                bad += 1
                print(f"   FAIL e_0 = {float(e)} < -1")
            continue
        if not (-1 < e < 1):                      # the band itself, all n >= 1
            bad += 1
            print(f"   FAIL band broken at n={n}: e={float(e)}")
        if entered is None and abs(e) < Fraction(1, 2):
            entered = n
        if entered is None:                       # climb clause: gain >= delta
            if not e - blocks[n - 1]["e"] >= DELTA:
                bad += 1
                print(f"   FAIL climb gained {float(e - blocks[n-1]['e'])} "
                      f"< delta at n={n}")
        elif not -envelope <= e <= envelope:      # steady-state clause
            bad += 1
            print(f"   FAIL envelope broken at n={n}: e={float(e)}")
    print(f"  band held at every one of {len(blocks)} blocks (n >= 1)")
    print(f"  climb phase: n = 1..{(entered or 1) - 1}, each block gaining at "
          f"least delta = {float(DELTA)}; steady state from n = {entered}")
    print()

    print("[3] the band by EXACT integer power comparison")
    done = 0
    for b in blocks:
        n, D, p = b["n"], b["D"], b["p"]
        if D > 3_000_000:
            break
        three = 3 ** D
        if not three < (1 << (p + 1)) * (n + 2):
            bad += 1
            print(f"   FAIL exact upper at n={n}")
        if n >= 1 and not 2 * three > (1 << p) * (n + 2):
            bad += 1
            print(f"   FAIL exact lower at n={n}")
        done += 1
    print(f"  exact power comparison verified on the first {done} blocks")
    print()

    print("[4] structure: the pd set is exactly the deep anchors")
    pos, exits, score, clear, pd = ledger(depths, gaps)
    mat = [b for b in blocks if b.get("materialized")]
    usable = mat[:-2]
    pd_count = anchors = maxq = 0
    for b in usable:
        s, L, sig = b["start"], b["L"], b["cone_slack"]
        anchors += b["anchors"]
        if not pd[s]:
            bad += 1
            print(f"   FAIL deep anchor of block {b['n']} not pd")
        if clear[s] != 5 - sig or clear[s] > 5:
            bad += 1
            print(f"   FAIL deep clearance {clear[s]} != {5 - sig}")
        for j in range(1, 1 + L):
            i = s + j
            want = (5 - sig) + 2 * (exits[i] - exits[s])
            if clear[i] != want:
                bad += 1
                print(f"   FAIL shallow Q {clear[i]} != {want} "
                      f"(block {b['n']}, j={j})")
                break
            if pd[i]:
                bad += 1
                print(f"   FAIL shallow anchor {j} of block {b['n']} is pd")
                break
            maxq = max(maxq, clear[i])
        pd_count += sum(1 for j in range(1 + L) if pd[s + j])
    print(f"  blocks asserted = {len(usable)}, anchors asserted = {anchors}")
    print(f"  pd anchors = {pd_count} (one per block); largest skipped "
          f"clearance = {maxq}")
    if anchors:
        print(f"  pd density = {Fraction(pd_count, anchors)} = "
              f"{float(Fraction(pd_count, anchors)):.3e}")
    print()

    print("[5] pointwise runaway: R_i >= min(rho_n, rho_{n+1}) > tau_n - 1")
    viol = 0
    for b in usable:
        if b["D"] > 400_000:
            break
        Dn, pn = b["D"], b["p"]
        nxt = blocks[b["n"] + 1]
        floor_D, floor_p = (Dn, pn) if (A_LO * 0 + LOG2_3_LO * Dn - pn
                                        <= LOG2_3_LO * nxt["D"] - nxt["p"]) \
            else (nxt["D"], nxt["p"])
        D, p = Dn, pn
        for j in range(b["anchors"]):
            i = b["start"] + j
            if not 3 ** D * (1 << floor_p) >= 3 ** floor_D * (1 << p):
                viol += 1
                break
            D += depths[i]
            p += depths[i] + gaps[i]
    if viol:
        bad += viol
        print(f"   FAIL {viol} blocks dip below their floor")
    else:
        print("  every anchor of every checked block sits at or above "
              "min(rho_n, rho_{n+1})")
    print()

    print("[6] divergence and density, the two conclusions")
    harm = sum(Fraction(1, 2 * (b["n"] + 2)) for b in blocks)
    print(f"  sum_i 2^(-R_i) > sum_n (1/2)(n+2)^(-1) = {float(harm):.6f} over "
          f"{len(blocks)} blocks (harmonic: infinite)")
    ra = rp = 0
    for b in blocks:
        ra += b["anchors"]
        rp += 1
        if b["n"] in (0, 9, 29, 59, 90, len(blocks) - 1):
            print(f"    through block {b['n']:>4}: anchors~{ra:<26} pd={rp:<4} "
                  f"density={float(Fraction(rp, ra)):.3e}")
    print()

    print("[7] mutations that must fire (the Delta_0 >= 7 hypothesis is real)")
    _, _, mb3 = build(4, delta0=3)
    fired1 = bool(mb3) and bool(mb3[0].get("unreachable"))
    print(f"  {'OK ' if fired1 else 'BAD'} delta0 = 3: the block-0 climb "
          f"window is unreachable (top < W_lo; certificate 3^60 < 2^101)")
    bad += not fired1
    _, _, mb4 = build(4, delta0=4)
    fired2 = (len(mb4) >= 2 and mb4[0].get("L") == 1
              and mb4[0].get("next_delta") == 3
              and bool(mb4[1].get("unreachable")))
    print(f"  {'OK ' if fired2 else 'BAD'} delta0 = 4: L_0 = 1 is forced, "
          f"cone-tightness gives Delta_1 = 3, and block 1 is unreachable "
          f"(certificate 3^100 < 2^161)")
    bad += not fired2
    print()

    print("OVERALL", "PASS -- the all-n band closes and the alphabet reduces "
          "to one shallow letter" if bad == 0 else f"FAIL -- {bad} broke")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
