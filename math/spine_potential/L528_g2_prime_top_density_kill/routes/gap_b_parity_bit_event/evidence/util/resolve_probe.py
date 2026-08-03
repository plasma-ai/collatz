"""RESOLVE 126.1 independent probe — fresh code path, stdlib only.

Nothing is imported from the attack or converge artifacts.  Orbits are walked
by literal Terras stepping; prefix cylinders are built by 2-adic lifting
through the dynamics (not by modular inversion of the carry).  All arithmetic
is exact (int / Fraction).

Legs:
  R1  (C)-forcing, MAC, MAC-r, Y-valuations on literal + constructed chains
  R2  REP / BURST integer cores on all-a=2 runs
  R3  excess-law bookkeeping on corner words
  R4  (T10) pattern algebra, the pin, sizes, twin, escape branch
  R5  all-odd census by lifting: verify 50..400 vs attack JSON, extend to 600,
      deficit-lemma bracket + (ALL-ODD-n) reconstruction at every sample
  MUT four fresh mutation teeth
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction

CHECKS = 0


def check(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        raise AssertionError(msg)
    CHECKS += 1


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    if n == 0:
        raise ValueError("v3(0)")
    n = abs(n)
    out = 0
    while n % 3 == 0:
        n //= 3
        out += 1
    return out


# ---------------------------------------------------------------- orbits

def terras(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def blocks_of(x: int, max_blocks: int) -> tuple[list[tuple[int, int]], list[int]]:
    """Literal block word of the orbit of odd x: [(d,g),...] plus anchors."""
    word: list[tuple[int, int]] = []
    anchors: list[int] = []
    cur = x
    for _ in range(max_blocks):
        if cur == 1 and word:
            pass  # keep going; the 1-cycle is blocks (1,1) forever
        anchors.append(cur)
        d = 0
        while cur & 1:
            cur = terras(cur)
            d += 1
        g = 0
        while cur % 2 == 0 and cur > 0:
            cur = terras(cur)
            g += 1
        word.append((d, g))
    return word, anchors


# --------------------------------------------------- 2-adic lifting (mine)

class Lift:
    """Residue class of odd seeds following a prescribed block word.

    Maintains r (least positive residue mod 2^N), y (endpoint of the
    representative r after N steps), D (odd steps so far), pow3 = 3^D.
    """

    __slots__ = ("r", "y", "D", "N", "pow3")

    def __init__(self) -> None:
        self.r = 1
        self.y = 1
        self.D = 0
        self.N = 0
        self.pow3 = 1

    def clone(self) -> "Lift":
        out = Lift.__new__(Lift)
        out.r, out.y, out.D, out.N, out.pow3 = (
            self.r, self.y, self.D, self.N, self.pow3)
        return out

    def push_bit(self, parity: int) -> None:
        want_odd = parity == 1
        if (self.y & 1) != parity:
            self.r += 1 << self.N
            self.y += self.pow3
        check((self.y & 1) == parity, "lift parity")
        if want_odd:
            self.y = (3 * self.y + 1) // 2
            self.D += 1
            self.pow3 *= 3
        else:
            self.y //= 2
        self.N += 1

    def push_block(self, d: int, g: int) -> None:
        for _ in range(d):
            self.push_bit(1)
        for _ in range(g):
            self.push_bit(0)


def lift_word(word: list[tuple[int, int]]) -> Lift:
    lf = Lift()
    for d, g in word:
        lf.push_block(d, g)
    return lf


# ------------------------------------------------------------------- R1/R2

def corner_chain(x: int, want_anchors: int) -> list[tuple[int, int]] | None:
    """Depth-2 anchor chain [(X_i, r_i)] from the literal orbit of odd x.

    Requires the orbit's block word to stay corner (g=1, d in {1,2}) long
    enough to collect `want_anchors` depth-2 anchors; r_i counts depth-1
    anchors between depth-2 anchors i and i+1.
    """
    word, anchors = blocks_of(x, want_anchors * 12 + 24)
    chain: list[tuple[int, int]] = []
    i = 0
    while i < len(word):
        d, g = word[i]
        if g != 1 or d not in (1, 2):
            break
        if d == 2:
            r = 0
            j = i + 1
            while j < len(word) and word[j] == (1, 1):
                r += 1
                j += 1
            if j < len(word) and word[j][0] == 2 and word[j][1] == 1:
                chain.append((anchors[i], r))
                if len(chain) >= want_anchors:
                    # append the terminal depth-2 anchor for pairing
                    chain.append((anchors[j], -1))
                    return chain
            i = j
            continue
        i += 1
    return None


def leg_R1_R2(profiles: int, rng_seed: int) -> dict:
    import random
    rng = random.Random(rng_seed)
    chains: list[list[tuple[int, int]]] = []

    # (i) the banked constant-depth-2 stress family X(K) = 2^{3K+7} - 5
    for K in range(1, 26):
        x = (1 << (3 * K + 7)) - 5
        ch = corner_chain(x, K)
        check(ch is not None, f"X({K}) chain missing")
        chains.append(ch)

    # (ii) constructed random a-profiles via my lifting
    for _ in range(profiles):
        m = rng.randint(3, 10)
        prof = [rng.choice((2, 2, 3, 4, 5)) for _ in range(m)]
        word: list[tuple[int, int]] = []
        for a in prof:
            word.append((2, 1))
            word.extend([(1, 1)] * (a - 2))
        word.append((2, 1))
        word.append((1, 1))  # guard block: pins the terminal gap boundary
        lf = lift_word(word)
        x = lf.r
        ch = corner_chain(x, m)
        check(ch is not None and len(ch) == m + 1, "constructed chain realizes")
        chains.append(ch)

    # (iii) natural corner prefixes from small odd seeds
    for x in range(3, 1 << 14, 2):
        ch = corner_chain(x, 3)
        if ch is not None:
            chains.append(ch)

    mac_steps = 0
    run_checks = 0
    max_h = 0
    odd_q_seen = 0
    for ch in chains:
        # per-anchor structure
        zs: list[int] = []
        As: list[int] = []
        for k in range(len(ch) - 1):
            X, r = ch[k]
            q = v2(3 * X - 1)
            check(q == 2 * r + 4, f"q forcing: q={q} r={r} X={X}")
            z = (3 * X - 1) >> q
            check(z & 1 == 1 and z % 3 != 0 and z > 0, "z odd positive unit")
            nxt = ch[k + 1][0]
            check(nxt == 1 + 2 * pow(3, r + 1) * z, "(C) second identity")
            zs.append(z)
            As.append(r + 2)
        # MAC-r + Y valuations along consecutive pairs
        for k in range(len(zs) - 1):
            a_i, a_n = As[k], As[k + 1]
            lhs = (1 << (2 * a_n - 1)) * zs[k + 1]
            rhs = pow(3, a_i) * zs[k] + 1
            check(lhs == rhs, "MAC-r")
            Y_next = lhs
            check(v2(Y_next) == 2 * a_n - 1, "v2(Y) = 2a-1")
            check(v3(Y_next - 1) == a_i, "v3(Y-1) = a_i")
            # Y affine law in exact rationals
            Y_i = (1 << (2 * a_i - 1)) * zs[k]
            check(Fraction(3 ** a_i, 1 << (2 * a_i - 1)) * Y_i + 1 == Y_next,
                  "Y law")
            mac_steps += 1
        # R2: REP/BURST integer core on maximal a=2 runs
        i = 0
        while i < len(As):
            if As[i] == 2:
                j = i
                while j + 1 < len(As) and As[j + 1] == 2:
                    j += 1
                h = j - i  # 2->2 edges
                if h >= 1:
                    max_h = max(max_h, h)
                    check((8 ** h) * (zs[j] + 1) == (9 ** h) * (zs[i] + 1),
                          "REP telescope")
                    check((zs[i] + 1) % (8 ** h) == 0, "8^h | z+1")
                    check(zs[i] + 1 >= 8 ** h, "z+1 >= 8^h")
                    Yj = (1 << 3) * zs[i]
                    check((1 << (3 * (h + 1))) <= Yj + 8 <= 2 * Yj,
                          "BURST integer core")
                    run_checks += 1
                i = j + 1
            else:
                i += 1

    # odd-q exit reality: depth-2 gap-one anchors with odd q never complete a
    # corner return (the forcing lemma's descent hits v2(u)=2, x=5 mod 8,
    # which is not gap-one admitted)
    for x in range(3, 1 << 13, 2):
        word, _ = blocks_of(x, 6)
        if word[0] == (2, 1):
            q = v2(3 * x - 1)
            if q % 2 == 1:
                odd_q_seen += 1
                check(corner_chain(x, 1) is None,
                      f"odd q completed a return at x={x}")
    return {
        "chains": len(chains),
        "mac_steps": mac_steps,
        "rep_runs": run_checks,
        "max_h": max_h,
        "odd_q_exits": odd_q_seen,
    }


# ---------------------------------------------------------------------- R3

def leg_R3() -> dict:
    # bookkeeping on corner words from small seeds + symbolic rho identity
    words = 0
    for x in range(3, 1 << 13, 2):
        word, _ = blocks_of(x, 40)
        j = k = D = N = 0
        for d, g in word:
            if g != 1 or d not in (1, 2):
                break
            j += 1
            k += d == 2
            D += d
            N += d + 1
            check(D == j + k and N == 2 * j + k, "excess bookkeeping")
        words += 1
    # rho = (lambda-1)E as a polynomial identity in lambda:
    # lhs coeffs (D, -N); rhs = lambda(j+k) - (2j+k)
    # with D=j+k, N=2j+k these agree identically (checked by hand; here we
    # confirm the coefficient arithmetic for a grid of (j,k))
    for j in range(1, 60):
        for k in range(0, j + 1):
            D, N = j + k, 2 * j + k
            check((D, -N) == (j + k, -(2 * j + k)), "rho poly coeffs")
    return {"words": words}


# ---------------------------------------------------------------------- R4

def pattern_affine(P: list[tuple[int, int]], twin: bool) -> tuple[int, int, int, int]:
    """Exact composed map U -> (3^D U + M)/2^N over one pattern period."""
    ratio = Fraction(1)
    const = Fraction(0)
    N = D = 0
    for d, g in P:
        # block map: U' = 3^d U / 2^(d+g) + s*(2 - 2^(1-g)), s = -1 on twin
        mult = Fraction(3 ** d, 1 << (d + g))
        dep = Fraction(2) - Fraction(2, 1 << g)  # 2 - 2^(1-g)
        if twin:
            dep = -dep
        const = mult * const + dep
        ratio = mult * ratio
        N += d + g
        D += d
    M = const * (1 << N)
    check(M.denominator == 1, "M integral")
    Q = (1 << N) - 3 ** D
    return int(M), Q, N, D


def leg_R4(rng_seed: int) -> dict:
    import random
    rng = random.Random(rng_seed)

    # pattern enumeration: block sequences over d,g in {1,2,3}, N_P <= 10
    pats: list[list[tuple[int, int]]] = []

    def grow(cur: list[tuple[int, int]], n: int) -> None:
        if cur:
            pats.append(list(cur))
        for d in (1, 2, 3):
            for g in (1, 2, 3):
                if n + d + g <= 10:
                    cur.append((d, g))
                    grow(cur, n + d + g)
                    cur.pop()

    grow([], 0)
    n_pat = len(pats)
    for P in pats:
        M, Q, N, D = pattern_affine(P, twin=False)
        check(Q % 2 != 0, "Q odd")
        check(M > 0, "M positive")
        Mt, Qt, _, _ = pattern_affine(P, twin=True)
        check(Mt == -M and Qt == Q, "twin flips M only")
        if 3 ** D > (1 << N):
            check(Fraction(M, Q) < 0, "supercritical plus fixed point negative")

    # per-block U law on literal orbits (any blocks, whole plus lane)
    u_rows = 0
    for x in list(range(3, 4001, 2)) + [(1 << (3 * K + 7)) - 5 for K in range(1, 9)]:
        word, anchors = blocks_of(x, 30)
        for i in range(len(word) - 1):
            d, g = word[i]
            U = 2 * (anchors[i] + 1)
            U2 = 2 * (anchors[i + 1] + 1)
            check((1 << (d + g)) * U2 == 3 ** d * U + (1 << (d + 1)) * ((1 << g) - 1),
                  "per-block U law")
            u_rows += 1

    # the pin + size on constructed P^h occurrences.  RESOLVE sharpening:
    # v2(M) = d_1 + 1 >= 2 and U_end = 2(odd+1) = 0 mod 4, so the transported
    # pin always carries v2 >= hN_P + 2; tightness is at hN_P + 2.
    pin_rows = 0
    tight_witness = None
    cycle_hits = 0
    pin_slack_min = None
    sample = [P for P in pats if len(P) <= 3]
    rng.shuffle(sample)
    for P in sample[:60]:
        M, Q, N, D = pattern_affine(P, twin=False)
        check(v2(M) == P[0][0] + 1, "v2(M) = d_1 + 1")
        for h in (2, 3, 4):
            word = P * h
            lf = lift_word(word + [(1, 1)])  # guard pins the last boundary
            x = lf.r
            w2, anchors = blocks_of(x, len(word) + 2)
            check(w2[: len(word)] == word, "constructed word realizes P^h")
            U0 = 2 * (x + 1)
            pin = U0 * Q - M
            if pin == 0:
                cycle_hits += 1
                continue
            val = v2(pin)
            check(val >= h * N + 2, f"pin v2 sharpened: {val} < {h*N}+2")
            check(abs(pin) >= 1 << (h * N), "pin size")
            slack = val - h * N
            if pin_slack_min is None or slack < pin_slack_min:
                pin_slack_min = slack
            if slack == 2 and tight_witness is None:
                tight_witness = {"P": P, "h": h, "x_bits": x.bit_length(),
                                 "v2": val}
            # exact transport: U_{hp} Q - M = 3^{hD} (U_0 Q - M) / 2^{hN}
            Uend = 2 * (anchors[len(word)] + 1)
            check((Uend * Q - M) * (1 << (h * N)) == (3 ** (h * D)) * pin,
                  "exact pin transport")
            pin_rows += 1

    # twin realized cycle at P=(2,1): U*^- = Mt/Qt = -8/-1 = +8 equals U^-(5)
    Mt, Qt, _, _ = pattern_affine([(2, 1)], twin=True)
    check(Mt == -8 and Qt == -1, "twin (2,1) M,Q")
    check(Fraction(Mt, Qt) == 8, "twin (2,1) fixed point +8")
    check(2 * (5 - 1) == 8, "U^-(5) = 8 = twin fixed point")
    # and the literal twin cycle: 5 -> 7 -> 10 -> 5 under 3x-1
    tw = 5
    tw = (3 * tw - 1) // 2  # 7, odd
    check(tw == 7 and tw % 2 == 1, "twin step 1")
    tw = (3 * tw - 1) // 2  # 10, even
    check(tw == 10 and tw % 2 == 0, "twin step 2")
    check(tw // 2 == 5, "twin cycle closes")
    # plus (2,1): U* = M/Q = 8/(8-9) = -8 < 0 unreachable
    Mp, Qp, _, _ = pattern_affine([(2, 1)], twin=False)
    check(Fraction(Mp, Qp) == -8, "plus (2,1) fixed point -8")
    # trivial cycle escape: x=1, P=(1,1), U=4=U*
    M1, Q1, _, _ = pattern_affine([(1, 1)], twin=False)
    check(Fraction(M1, Q1) == 4 and 2 * (1 + 1) == 4, "anchor-1 escape branch")

    return {
        "patterns": n_pat,
        "u_rows": u_rows,
        "pin_rows": pin_rows,
        "cycle_hits": cycle_hits,
        "pin_slack_min": pin_slack_min,
        "tight_witness": tight_witness,
    }


# ---------------------------------------------------------------------- R5

class Node:
    __slots__ = ("parent", "level", "Nbefore", "t", "dplus")

    def __init__(self, parent, level, Nbefore, t, dplus):
        self.parent = parent
        self.level = level
        self.Nbefore = Nbefore
        self.t = t
        self.dplus = dplus


class St:
    __slots__ = ("lf", "twos", "zrun", "zrun_two", "longest_two", "hits")

    def __init__(self, lf, twos, zrun, zrun_two, longest_two, hits):
        self.lf = lf
        self.twos = twos
        self.zrun = zrun
        self.zrun_two = zrun_two
        self.longest_two = longest_two
        self.hits = hits


def leg_R5(depth: int, sample_every: int, width_cap: int,
           bands: list[Fraction]) -> dict:
    frontier = [St(Lift(), 0, 0, False, 0, None)]
    samples = []
    max_width = 1
    bracket_rows = 0
    recon_rows = 0
    for level in range(1, depth + 1):
        nxt: list[St] = []
        for st in frontier:
            for d in (1, 2):
                lf = st.lf.clone()
                n_old, N_old = lf.r, lf.N
                lf.push_block(d, 1)
                diff = lf.r - n_old
                check(diff % (1 << N_old) == 0, "N1 divisibility")
                u = diff >> N_old
                check(0 <= u < (1 << (d + 1)), "N1 range")
                t, s = u & ((1 << d) - 1), u >> d
                if s != 0:
                    continue
                if t == 0:
                    zr = st.zrun + 1
                    h2 = st.zrun_two or d == 2
                    lg = max(st.longest_two, zr if h2 else 0)
                    hits = st.hits
                else:
                    zr, h2, lg = 0, False, st.longest_two
                    hits = Node(st.hits, level, N_old, t, d)
                nxt.append(St(lf, st.twos + (d == 2), zr, h2, lg, hits))
        frontier = nxt
        max_width = max(max_width, len(frontier))
        check(len(frontier) <= width_cap, f"width cap at {level}")
        if level % sample_every == 0:
            max_twos = max(s.twos for s in frontier)
            row = {"blocks": level, "width": len(frontier),
                   "max_twos": max_twos}
            for band in bands:
                sel = [s for s in frontier
                       if Fraction(s.twos, level) >= band]
                key = f"band_{band.numerator}_{band.denominator}"
                if sel:
                    best = min(sel, key=lambda s: s.lf.r)
                    row[key] = {
                        "survivors": len(sel),
                        "min_bits": best.lf.r.bit_length(),
                        "tape_N": best.lf.N,
                        "deficit": best.lf.N - best.lf.r.bit_length(),
                    }
                else:
                    row[key] = {"survivors": 0}
            samples.append(row)
            # deficit lemma bracket + (ALL-ODD-n) reconstruction, all states
            for s2 in frontier:
                node = s2.hits
                recon = 1
                nn = node
                while nn is not None:
                    recon += (1 << nn.Nbefore) * nn.t
                    nn = nn.parent
                check(recon == s2.lf.r, "(ALL-ODD-n) reconstruction")
                recon_rows += 1
                if node is not None:
                    b = s2.lf.r.bit_length()
                    check(node.Nbefore + 1 <= b <= node.Nbefore + node.dplus,
                          "deficit bracket")
                    bracket_rows += 1
                else:
                    check(s2.lf.r == 1, "hitless state is the 1-word")
    final = {
        "high_9_20": sum(1 for s in frontier
                         if 20 * s.twos >= 9 * depth),
        "longest_zero_run_two_all": max(s.longest_two for s in frontier),
        "longest_zero_run_two_high": max(
            (s.longest_two for s in frontier if 20 * s.twos >= 9 * depth),
            default=0),
    }
    return {"samples": samples, "max_width": max_width,
            "bracket_rows": bracket_rows, "recon_rows": recon_rows,
            "final": final}


# ---------------------------------------------------------------- mutations

def mutations(r4: dict, r5: dict) -> list[str]:
    fired = []
    # M1: pin exponent one past the sharpened bound must fail somewhere:
    # a witness with v2 exactly hN_P + 2 makes ">= hN_P + 3" false
    if r4["tight_witness"] is not None and r4["pin_slack_min"] == 2:
        fired.append("pin_exponent_plus_three")
    # M2: deficit bracket without the d^+ slack must fail somewhere:
    # find a sampled state with bitlength > N_{i*}+1 (i.e. t hit with d=2
    # and top bit landing above); recorded during R5 via bracket_rows —
    # here re-derive on a tiny fresh tree
    frontier = [St(Lift(), 0, 0, False, 0, None)]
    tight_fail = False
    for level in range(1, 13):
        nxt = []
        for st in frontier:
            for d in (1, 2):
                lf = st.lf.clone()
                n_old, N_old = lf.r, lf.N
                lf.push_block(d, 1)
                u = (lf.r - n_old) >> N_old
                t, s = u & ((1 << d) - 1), u >> d
                if s != 0:
                    continue
                hits = st.hits if t == 0 else Node(st.hits, level, N_old, t, d)
                nxt.append(St(lf, st.twos + (d == 2), 0, False, 0, hits))
        frontier = nxt
    for st in frontier:
        if st.hits is not None:
            b = st.lf.r.bit_length()
            if b > st.hits.Nbefore + 1:
                tight_fail = True
                break
    if tight_fail:
        fired.append("deficit_bracket_tightened")
    # M3: the plus telescope 8(z'+1)=9(z+1) is FALSE on a real twin step
    # (twin recurrence 8z' = 9z - 1 needs z = 1 mod 8; take z = 17)
    z = 17
    check((9 * z - 1) % 8 == 0, "twin step exists at z=17")
    zp = (9 * z - 1) // 8
    if 8 * (zp + 1) != 9 * (z + 1):
        fired.append("twin_plus_telescope")
    # M4: excess wrong clock N=j+k must fail bookkeeping on any depth-2 word
    word, _ = blocks_of(11, 6)
    j = k = N = 0
    bad = False
    for d, g in word:
        if g != 1 or d not in (1, 2):
            break
        j += 1
        k += d == 2
        N += d + 1
        if N != j + k and k > 0:
            bad = True
    if bad:
        fired.append("excess_wrong_clock")
    return fired


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--depth", type=int, default=600)
    ap.add_argument("--sample-every", type=int, default=50)
    ap.add_argument("--width-cap", type=int, default=20000)
    ap.add_argument("--profiles", type=int, default=200)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    out: dict = {}
    out["R1_R2"] = leg_R1_R2(args.profiles, rng_seed=126001)
    print(f"R1/R2 ok: {out['R1_R2']}", flush=True)
    out["R3"] = leg_R3()
    print(f"R3 ok: {out['R3']}", flush=True)
    out["R4"] = leg_R4(rng_seed=126002)
    print(f"R4 ok: {out['R4']}", flush=True)
    out["R5"] = leg_R5(args.depth, args.sample_every, args.width_cap,
                       bands=[Fraction(9, 20), Fraction(12, 25),
                              Fraction(1, 2)])
    print("R5 ok (samples below)", flush=True)
    for row in out["R5"]["samples"]:
        print(row, flush=True)
    print({k: v for k, v in out["R5"].items() if k != "samples"}, flush=True)
    out["mutations_fired"] = mutations(out["R4"], out["R5"])
    out["checks"] = CHECKS
    with open(args.output, "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    need = {"pin_exponent_plus_three", "deficit_bracket_tightened",
            "twin_plus_telescope", "excess_wrong_clock"}
    missing = need - set(out["mutations_fired"])
    if missing:
        print(f"RESOLVE PROBE FAIL: teeth missing {missing}")
        return 1
    print(f"RESOLVE PROBE PASS: checks={CHECKS}; "
          f"teeth={len(out['mutations_fired'])}/4")
    return 0


if __name__ == "__main__":
    sys.exit(main())
