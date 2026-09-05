"""Independent re-derivation of the undercut/clearance dictionary's claims.

Written from the STATED RULES of the claims alone, importing nothing from
the drivers that produced them.  Exact integer / Fraction arithmetic only; no
floats anywhere in a verdict-bearing comparison.

Checks, in the order the lead page states them:

  C0  the standing integer certificates (L3 brackets, beta > 0, delta_13 > 0)
  C1  Candidate Lemma A -- the exact last-pd dictionary, on a fresh battery
  C2  Candidate Lemma B -- the exponentiated pre/post-repay identities (exact)
  C3  Candidate Lemma C -- the undercut sign  Phi(p') < Phi(k*)  and the
      per-event Lambda wash bound  Lambda(p') - Lambda(k*) < b(p') - b(k*)
  C4  Candidate Lemma D -- z_t is the last pd point of the repay block,
      the exact y-ledger toll, and the delta_13 actual-Phi toll
  C5  the five L336-window zero-internal-toll witnesses
  C6  the sec 7.2 unbounded-clearance family, rebuilt by my own parity-word CRT
  C7  the sec 7.3 near-neutral schedule at q = 3601 and the realized q = 17
  C8  mutation controls on MY OWN implementation (floor for ceil, no exit
      rebasing, reversed carry) -- a check that cannot pass vacuously
"""

from __future__ import annotations

import sys
from fractions import Fraction

# ---------------------------------------------------------------- primitives


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(seed: int, cap: int = 2_000_000) -> list[int]:
    """Orbit up to and including the first 1 (the tail 1,2,1,... has strictly
    smaller scores, so truncating there cannot change any suffix maximum)."""
    xs = [seed]
    x = seed
    while x != 1:
        x = T(x)
        xs.append(x)
        if len(xs) > cap:
            raise RuntimeError(f"seed {seed} exceeded cap")
    return xs


class Orbit:
    """The L577 anchor stream plus the L332/L336 Phi-anchor structure."""

    def __init__(self, xs: list[int]) -> None:
        self.xs = xs
        n = len(xs)
        self.a = [v2(x + 1) for x in xs]
        self.B = [3 * self.a[k] - 2 * k for k in range(n)]
        self.suffmax = [0] * n
        best = None
        for k in range(n - 1, -1, -1):
            best = self.B[k] if best is None else max(best, self.B[k])
            self.suffmax[k] = best
        self.pd = [self.B[k] == self.suffmax[k] for k in range(n)]
        # run anchors: a_r >= 1 and (r == 0 or a_{r-1} == 0)
        self.runs = [
            k for k in range(n) if self.a[k] >= 1 and (k == 0 or self.a[k - 1] == 0)
        ]
        self.run_of: dict[int, int] = {}
        for i, r in enumerate(self.runs):
            for k in range(r, min(r + self.a[r], n)):
                self.run_of[k] = i

    def d3(self, k: int) -> int:
        return self.suffmax[k] + 2 * k

    def anchor(self, i: int) -> tuple[int, int, int, int]:
        """(r, D, e, m) for run index i."""
        r = self.runs[i]
        D = self.a[r]
        return r, D, r + D, (self.xs[r] + 1) >> D

    def clearance(self, i: int) -> int:
        r, D, e, _ = self.anchor(i)
        if e >= len(self.xs):
            raise IndexError("terminal block incomplete")
        return self.d3(e)

    def gap(self, i: int) -> int:
        _, _, e, _ = self.anchor(i)
        return self.runs[i + 1] - e

    # ---- L332/L336 Phi-anchor structure (L332's convention: odd pd points)

    def phi(self, k: int) -> int:
        """Phi at a pd point = x^24 * 2^{15 a}  (equals x^24 2^{5 D3} there)."""
        return self.xs[k] ** 24 << (15 * self.a[k])

    def phi_y(self, k: int) -> Fraction:
        return Fraction((self.xs[k] + 1) ** 24 << (15 * self.a[k]))

    def analysis_window(self) -> tuple[int, list[int]]:
        """L336's convention: K = first global Phi peak over odd pd points
        (x > 1); anchors = the suffix minima of Phi on [0, K]."""
        cand = [k for k, x in enumerate(self.xs) if x > 1 and (x & 1) and self.pd[k]]
        if not cand:
            return -1, []
        vals = {k: self.phi(k) for k in cand}
        peak = max(vals.values())
        K = next(k for k in cand if vals[k] == peak)
        best = None
        anchors = []
        for k in reversed([k for k in cand if k <= K]):
            if best is None or vals[k] <= best:
                best = vals[k]
                anchors.append(k)
        anchors.reverse()
        return K, anchors

    def c_p(self, p: int, h: int) -> tuple[int, int]:
        """L332's beyond-climb discounted depth and its FIRST attainer:
        C_p = max{3 a_k - 2(k - p) : k >= p + h, x_k odd}."""
        best = None
        kstar = -1
        for k in range(p + h, len(self.xs)):
            if self.xs[k] & 1:
                val = 3 * self.a[k] - 2 * (k - p)
                if best is None or val > best:
                    best, kstar = val, k
        return best, kstar


# ---------------------------------------------------------------- C0 certs


def log2_3_bounds(terms: int = 400) -> tuple[Fraction, Fraction]:
    """Exact rational bracket for log2(3) via atanh: ln3 = 2 atanh(1/2),
    ln2 = 2 atanh(1/3).  Truncated series are strict lower bounds (all terms
    positive); the next term bounds the tail geometrically."""

    def atanh_bounds(z: Fraction, terms: int) -> tuple[Fraction, Fraction]:
        s = Fraction(0)
        for i in range(terms):
            k = 2 * i + 1
            s += z**k / k
        nxt = z ** (2 * terms + 1) / (2 * terms + 1)
        tail_hi = nxt / (1 - z * z)  # geometric majorant of the remaining tail
        return s, s + tail_hi

    l3_lo, l3_hi = atanh_bounds(Fraction(1, 2), terms)
    l2_lo, l2_hi = atanh_bounds(Fraction(1, 3), terms)
    return (l3_lo / l2_hi, l3_hi / l2_lo)


def check_c0() -> list[str]:
    out = []
    lo, hi = log2_3_bounds()
    out.append(f"C0 log2(3) bracket width = {float(hi - lo):.3e}")
    assert lo < hi
    # sanity against the committed integer certificates
    assert 3**8 < 2**13, "3^8 < 2^13 (L3 < 13/8)"
    assert 3**12 > 2**19, "3^12 > 2^19 (L3 > 19/12)"
    assert lo > Fraction(19, 12) and hi < Fraction(13, 8)
    out.append("C0 L3 in (19/12, 13/8): certificates 3^12 > 2^19 and 3^8 < 2^13 hold")
    # beta = 39 - 24 L3 > 0  <=>  2^39 > 3^24
    assert 2**39 > 3**24, "beta > 0 certificate"
    beta_lo, beta_hi = 39 - 24 * hi, 39 - 24 * lo
    out.append(f"C0 beta = 39-24L3 in ({float(beta_lo):.9f}, {float(beta_hi):.9f}) > 0")
    assert beta_lo > 0
    # delta_13 = 39 - 24 log2(40/13) > 0  <=>  13^24 * 2^39 > 40^24
    assert 13**24 * 2**39 > 40**24, "delta_13 > 0 certificate 40^24 < 13^24 2^39"
    out.append("C0 delta_13 > 0 certificate 40^24 < 13^24*2^39 holds "
               f"({40**24} < {13**24 * 2**39})")
    # 42 - 24 L3 > 0 and 96 L3 - 84 > 0 (sec 7.2's F-order certificates)
    assert 42 - 24 * hi > 0, "42 - 24 L3 > 0"
    assert 96 * lo - 84 > 0, "96 L3 - 84 > 0"
    out.append("C0 sec7.2 order certificates 42-24L3>0 and 96L3-84>0 hold")
    return out


# ---------------------------------------------------------------- battery


def battery() -> list[int]:
    seeds = list(range(1, 3000, 2))
    for n in (20, 40, 60, 100, 160, 200):
        seeds += [2**n - 1, 2**n - 3, 2**n - 5]
    seeds += [27, 703, 9663, 77031, 106239, 837799, 8400511]
    return sorted(set(seeds))


# ------------------------------------------------------- C1..C4 dictionary


def scan(seeds: list[int], mutate: str | None = None) -> dict[str, int]:
    """Walk every qualifying dictionary source on every battery orbit and
    check Lemmas A-D.  `mutate` plants a deliberate error; every mutation must
    make some assertion fail (C8)."""
    cnt = {
        "orbits": 0,
        "sources": 0,
        "cascade": 0,
        "undercut": 0,
        "early": 0,
        "lemA": 0,
        "lemB_pre": 0,
        "lemB_post": 0,
        "lemC": 0,
        "lemD_pos": 0,
        "lemD_zero": 0,
    }
    for seed in seeds:
        ob = Orbit(orbit(seed))
        K, anchors = ob.analysis_window()
        if K < 0:
            continue
        cnt["orbits"] += 1
        for idx, p in enumerate(anchors):
            h = ob.a[p]
            if h < 2 or ob.xs[p] < 13 or K < p + h - 1:
                continue
            if p not in ob.run_of:
                continue
            s = ob.run_of[p]
            r_s, D_s, e_s, m_s = ob.anchor(s)
            if e_s >= len(ob.xs) or s + 1 >= len(ob.runs):
                continue
            try:
                Q_s = ob.clearance(s)
            except IndexError:
                continue
            if Q_s <= 0:
                continue
            C_p, kstar = ob.c_p(p, h)
            if kstar >= len(ob.xs) - 1:
                continue
            cnt["sources"] += 1

            # ---- Lemma A (2.1)-(2.5)
            assert p == e_s - h, (seed, p, "p = e_s - h")
            hh = (Q_s + 4) // 5 if mutate != "floor_for_ceil" else Q_s // 5
            assert h == hh, (seed, p, h, hh, "h = ceil(Q_s/5)")
            assert ob.xs[p] + 1 == (3 ** (D_s - h)) * m_s << h, (seed, "in-run form")
            shift = 2 * h if mutate != "no_exit_rebase" else 0
            assert C_p == Q_s - shift, (seed, p, C_p, Q_s, h, "C_p = Q_s - 2h")
            # k* = first later run anchor attaining Q_s, and first pd time after p
            att = None
            for j in range(s + 1, len(ob.runs)):
                r_j, D_j, _, _ = ob.anchor(j)
                if 3 * D_j - 2 * (r_j - e_s) == Q_s:
                    att = j
                    break
            assert att is not None, (seed, "attainer missing")
            r_t, D_t, e_t, m_t = ob.anchor(att)
            assert kstar == r_t, (seed, p, kstar, r_t, "k* = r_t")
            first_pd = next(k for k in range(p + 1, len(ob.xs)) if ob.pd[k])
            assert first_pd == kstar, (seed, p, first_pd, kstar, "k* first pd after p")
            cnt["lemA"] += 1

            nxt = anchors[idx + 1] if idx + 1 < len(anchors) else None
            if nxt is None:
                continue
            assert nxt >= kstar, (seed, p, nxt, kstar, "no early branch")
            if nxt == kstar:
                cnt["cascade"] += 1
            else:
                cnt["undercut"] += 1

            # ---- Lemma B, pre-repay leg, exponentiated exactly
            # Phi_y(r_t)/Phi_y(p) = (3/2)^{24 S_D} 2^{-24 S_g} (prod f)^24
            #                       2^{15 D_t} 2^{-39 h} 3^{24 h}
            S_D = sum(ob.a[ob.runs[u]] for u in range(s + 1, att))
            S_g = sum(ob.gap(u) for u in range(s, att))
            prod_f = Fraction(1)
            for u in range(s, att):
                r_u, D_u, _, m_u = ob.anchor(u)
                g_u = ob.gap(u)
                if mutate == "reverse_carry":
                    prod_f *= 1 - Fraction(2**g_u - 1, 3**D_u * m_u)
                else:
                    prod_f *= 1 + Fraction(2**g_u - 1, 3**D_u * m_u)
            lhs = ob.phi_y(r_t) / ob.phi_y(p)
            rhs = (
                Fraction(3, 2) ** (24 * S_D)
                * Fraction(1, 2 ** (24 * S_g))
                * prod_f**24
                * Fraction(2 ** (15 * D_t))
                * Fraction(3 ** (24 * h), 2 ** (39 * h))
            )
            assert lhs == rhs, (seed, p, "pre-repay identity")
            cnt["lemB_pre"] += 1

            # ---- Lemma B, post-repay leg (only when the target is a source-
            # shaped anchor of its own block)
            if nxt != kstar and nxt in ob.run_of:
                j = ob.run_of[nxt]
                r_j, D_j, e_j, m_j = ob.anchor(j)
                h_j = ob.a[nxt]
                if e_j < len(ob.xs) and nxt == e_j - h_j and j >= att:
                    S_D2 = sum(ob.a[ob.runs[u]] for u in range(att + 1, j + 1))
                    S_g2 = sum(ob.gap(u) for u in range(att, j))
                    prod_f2 = Fraction(1)
                    for u in range(att, j):
                        r_u, D_u, _, m_u = ob.anchor(u)
                        g_u = ob.gap(u)
                        prod_f2 *= 1 + Fraction(2**g_u - 1, 3**D_u * m_u)
                    lhs2 = ob.phi_y(nxt) / ob.phi_y(r_t)
                    rhs2 = (
                        Fraction(3, 2) ** (24 * S_D2)
                        * Fraction(1, 2 ** (24 * S_g2))
                        * prod_f2**24
                        * Fraction(2) ** (39 * (h_j - D_t))
                        / Fraction(3) ** (24 * (h_j - D_t))
                    )
                    assert lhs2 == rhs2, (seed, p, "post-repay identity")
                    cnt["lemB_post"] += 1

            # ---- Lemma C: undercut sign and the wash bound
            if nxt != kstar:
                assert ob.phi(nxt) < ob.phi(kstar), (seed, p, "strict undercut")
                # Lambda(p') - Lambda(k*) < b(p') - b(k*), exact rational form:
                #   Phi_y(p')/Phi_y(k*) < (1+1/x_p')^24 / (1+1/x_k*)^24
                lhsC = ob.phi_y(nxt) / ob.phi_y(kstar)
                rhsC = Fraction(ob.xs[nxt] + 1, ob.xs[nxt]) ** 24 / (
                    Fraction(ob.xs[kstar] + 1, ob.xs[kstar]) ** 24
                )
                assert lhsC < rhsC, (seed, p, "FLOOR wash bound")
                cnt["lemC"] += 1

            # ---- Lemma D at the repay anchor
            try:
                Q_t = ob.clearance(att)
            except IndexError:
                continue
            if Q_t <= 0:
                continue
            h_t = (Q_t + 4) // 5
            J_t = D_t - h_t
            assert J_t >= 0, (seed, "J_t >= 0")
            z_t = e_t - h_t
            # z_t is the LAST pd point of the repay block
            blk = [k for k in range(r_t, e_t) if ob.pd[k]]
            assert blk and max(blk) == z_t, (seed, p, "z_t last pd in block")
            if J_t > 0:
                # exact y-ledger toll: Phi_y(z_t) 2^{39 J} = Phi_y(r_t) 3^{24 J}
                assert ob.phi_y(z_t) * 2 ** (39 * J_t) == ob.phi_y(r_t) * 3 ** (
                    24 * J_t
                ), (seed, p, "y-ledger toll")
                # actual-Phi toll >= delta_13 J  <=>
                #   Phi(r_t)^24 * 13^{24 J} > ... use the exact power compare
                #   Phi(r_t)/Phi(p') >= (2^39/40^24 * 13^24)^{J} in exact ints
                if nxt != kstar and ob.xs[r_t] >= 13:
                    lhsD = ob.phi(r_t) * (40**24) ** J_t
                    rhsD = ob.phi(nxt) * (13**24 * 2**39) ** J_t
                    assert lhsD >= rhsD, (seed, p, J_t, "delta_13 toll")
                cnt["lemD_pos"] += 1
            else:
                cnt["lemD_zero"] += 1
                assert 5 * D_t - 4 <= Q_t <= 5 * D_t, (seed, "saturation window")
    return cnt


# --------------------------------------------------- parity-word machinery


def word_residue(word: str) -> tuple[int, int, int]:
    """Residue rho mod 2^n realizing the parity word ('1' odd, '0' even),
    plus A = T^n(rho-representative) and q = #odd letters, so that
    T^n(rho + k 2^n) = A + 3^q k  for every k >= 0."""
    rho = 0
    A = 0  # X_j evaluated at the current representative
    q = 0
    for j, w in enumerate(word):
        want = 1 if w == "1" else 0
        t0 = (want - A) % 2
        rho += t0 << j
        A = A + (3**q) * t0
        if want:
            A = (3 * A + 1) // 2
            q += 1
        else:
            A //= 2
    return rho, A, q


def family_word(d: int) -> tuple[str, dict[str, int]]:
    """sec 7.2's schedule 1^d 0 1^D 0^{2D} 1^E 0 1^F with D=floor(5d/3),
    E=3D, F=5D."""
    D = (5 * d) // 3
    E, F = 3 * D, 5 * D
    word = "1" * d + "0" + "1" * D + "0" * (2 * D) + "1" * E + "0" + "1" * F
    meta = {
        "d": d,
        "D": D,
        "E": E,
        "F": F,
        "r0": 0,
        "r1": d + 1,
        "r2": d + 1 + 3 * D,
        "r3": d + 2 + 6 * D,
        "n": d + 2 + 11 * D,
    }
    return word, meta


def neutral_word(q: int) -> tuple[str, dict[str, int]]:
    """sec 7.3's schedule 1^d 0 1^D 0^G 1^E 0 1^F with d=3q, D=5q,
    k = -floor(gamma D), G = 2D + 3k, E = (5D+2G)/3, F = floor(5E/3).
    gamma = 1 - (4/7) log2 3 is bracketed exactly, and the bracket must pin
    floor(gamma D) to a single integer or the schedule is undefined."""
    d, D = 3 * q, 5 * q
    lo, hi = log2_3_bounds()
    g_lo, g_hi = 1 - Fraction(4, 7) * hi, 1 - Fraction(4, 7) * lo
    f_lo, f_hi = g_lo * D, g_hi * D
    assert f_lo.__floor__() == f_hi.__floor__(), "gamma*D floor not pinned"
    k = -(f_lo.__floor__())
    G = 2 * D + 3 * k
    assert (5 * D + 2 * G) % 3 == 0, "E not integral"
    E = (5 * D + 2 * G) // 3
    F = (5 * E) // 3
    word = "1" * d + "0" + "1" * D + "0" * G + "1" * E + "0" + "1" * F
    meta = {
        "q": q, "d": d, "D": D, "G": G, "E": E, "F": F, "k": k,
        "frac_lo": f_lo - f_lo.__floor__(), "frac_hi": f_hi - f_hi.__floor__(),
    }
    return word, meta


def check_family(d: int, lifts: int = 40) -> dict[str, object] | None:
    word, meta = family_word(d)
    rho, A, q = word_residue(word)
    n = meta["n"]
    assert len(word) == n, (d, len(word), n, "word length")
    for lift in range(lifts):
        seed = rho + (lift << n)
        if seed <= 1:
            continue
        try:
            ob = Orbit(orbit(seed))
        except RuntimeError:
            continue
        r0, r1, r2, r3 = meta["r0"], meta["r1"], meta["r2"], meta["r3"]
        if len(ob.xs) <= r3 + meta["F"]:
            continue
        # the word must actually be realized
        if [ob.a[r0], ob.a[r1], ob.a[r2], ob.a[r3]] != [
            meta["d"], meta["D"], meta["E"], meta["F"]
        ]:
            continue
        if ob.runs[:4] != [r0, r1, r2, r3]:
            continue
        if not all(ob.pd[k] for k in (r0, r1, r2, r3)):
            continue
        K, anchors = ob.analysis_window()
        if anchors != [r0, r2, r3]:
            continue
        Q0, Q1 = ob.clearance(0), ob.clearance(1)
        if Q0 != 3 * meta["D"] - 2 or Q1 != 5 * meta["D"]:
            continue
        J1 = meta["D"] - (Q1 + 4) // 5
        _, kstar = ob.c_p(r0, meta["d"])
        return {
            "d": d, "D": meta["D"], "lift": lift, "seed_bits": seed.bit_length(),
            "Q0": Q0, "Q1": Q1, "J1": J1, "kstar": kstar, "target": r2,
            "K": K, "anchors": anchors, "steps": len(ob.xs) - 1,
        }
    return None


def check_neutral_limits(q: int) -> dict[str, object]:
    """The sec 7.3 schedule's exact algebra and its LIMITING cost bracket."""
    _, m = neutral_word(q)
    D, G, E, F, d = m["D"], m["G"], m["E"], m["F"], m["d"]
    lo, hi = log2_3_bounds()
    beta_lo, beta_hi = 39 - 24 * hi, 39 - 24 * lo
    # the tie 3E - 5D - 2G = 0 and Q_1 = 3E - 2G = 5D  =>  J_1 = 0
    assert 3 * E - 5 * D - 2 * G == 0, "score tie"
    Q1 = 3 * E - 2 * G
    assert Q1 == 5 * D, "Q_1 = 5D"
    J1 = D - (Q1 + 4) // 5
    Q0 = 3 * D - 2
    assert (Q0 + 4) // 5 == d, "ceil(Q0/5) = d"
    # C_q = beta D - 15E + 24G = 42 {gamma D}
    c_lo = beta_lo * D - 15 * E + 24 * G
    c_hi = beta_hi * D - 15 * E + 24 * G
    # source-to-repay leading gain -beta d + 15 D - 24 > 0
    gain_lo = -beta_hi * d + 15 * D - 24
    # fourth-block gain over target  -beta E + 15 F - 24 > 0
    gain4_lo = -beta_hi * E + 15 * F - 24
    return {
        "q": q, "d": d, "D": D, "G": G, "E": E, "F": F, "Q0": Q0, "Q1": Q1,
        "J1": J1, "C_lo": c_lo, "C_hi": c_hi, "gain_src_repay_lo": gain_lo,
        "gain_block4_lo": gain4_lo,
    }


def check_neutral_realized(q: int, lifts: int = 40) -> dict[str, object] | None:
    word, m = neutral_word(q)
    rho, A, qq = word_residue(word)
    n = len(word)
    r0 = 0
    r1 = m["d"] + 1
    r2 = m["d"] + 1 + m["D"] + m["G"]
    r3 = r2 + m["E"] + 1
    for lift in range(lifts):
        seed = rho + (lift << n)
        if seed <= 1:
            continue
        try:
            ob = Orbit(orbit(seed))
        except RuntimeError:
            continue
        if len(ob.xs) <= r3 + m["F"]:
            continue
        if ob.runs[:4] != [r0, r1, r2, r3]:
            continue
        if [ob.a[r0], ob.a[r1], ob.a[r2], ob.a[r3]] != [
            m["d"], m["D"], m["E"], m["F"]
        ]:
            continue
        K, anchors = ob.analysis_window()
        if anchors != [r0, r2, r3]:
            continue
        Q0, Q1 = ob.clearance(0), ob.clearance(1)
        J1 = m["D"] - (Q1 + 4) // 5
        # actual repay-to-target cost strictly in (0, 1) bit:
        #   Phi(r2) < Phi(r1) < 2 Phi(r2)
        pr1, pr2 = ob.phi(r1), ob.phi(r2)
        return {
            "q": q, "lift": lift, "seed_bits": seed.bit_length(), "K": K,
            "anchors": anchors, "Q0": Q0, "Q1": Q1, "J1": J1,
            "steps": len(ob.xs) - 1,
            "cost_in_0_1_bit": bool(pr2 < pr1 < 2 * pr2),
        }
    return None


# ---------------------------------------------------------------- driver


def main() -> int:
    lines: list[str] = []
    lines += check_c0()

    seeds = battery()
    cnt = scan(seeds)
    lines.append(f"C1-C4 battery seeds={len(seeds)} counts={cnt}")
    assert cnt["early"] == 0
    assert cnt["lemA"] == cnt["sources"]
    assert cnt["lemB_pre"] == cnt["sources"]
    assert cnt["undercut"] > 0 and cnt["cascade"] > 0

    # C8 mutation controls on MY implementation
    fired = {}
    for mut in ("floor_for_ceil", "no_exit_rebase", "reverse_carry"):
        try:
            scan(seeds[:400], mutate=mut)
            fired[mut] = False
        except AssertionError:
            fired[mut] = True
    lines.append(f"C8 own-implementation mutations fired={fired}")
    assert all(fired.values()), "a mutation control failed to fire"

    # C5 the five documented zero-internal-toll witnesses
    zero = []
    for seed in (119451, 232431, 333759, 348647, 462831):
        ob = Orbit(orbit(seed))
        K, anchors = ob.analysis_window()
        rec = None
        for i, p in enumerate(anchors[:-1]):
            h = ob.a[p]
            if h < 2 or ob.xs[p] < 13 or K < p + h - 1 or p not in ob.run_of:
                continue
            s = ob.run_of[p]
            Q_s = ob.clearance(s)
            if Q_s <= 0:
                continue
            _, kstar = ob.c_p(p, h)
            nxt = anchors[i + 1]
            if nxt == kstar or kstar not in ob.run_of:
                continue
            t = ob.run_of[kstar]
            r_t, D_t, _, _ = ob.anchor(t)
            Q_t = ob.clearance(t)
            J_t = D_t - ((Q_t + 4) // 5)
            if J_t == 0:
                rec = {"seed": seed, "p": p, "kstar": kstar, "target": nxt,
                       "Qs": Q_s, "Qt": Q_t, "Dt": D_t, "J": 0}
                break
        assert rec is not None, (seed, "no zero-J undercut found")
        zero.append(rec)
    lines.append("C5 zero-internal-toll witnesses:")
    for r in zero:
        lines.append(f"    {r}")

    # C6 the sec 7.2 unbounded-clearance family, my own CRT
    lines.append("C6 sec7.2 family (own parity-word residue + small lifts):")
    fam_ok = 0
    for d in list(range(2, 13)) + [16, 20, 25, 30, 40]:
        rec = check_family(d)
        if rec is None:
            lines.append(f"    d={d}: NO member in first 40 lifts")
        else:
            fam_ok += 1
            lines.append(
                f"    d={d} D={rec['D']} lift={rec['lift']} Q0={rec['Q0']} "
                f"Q1={rec['Q1']} J1={rec['J1']} kstar={rec['kstar']} "
                f"target={rec['target']} anchors={rec['anchors']} "
                f"steps={rec['steps']} seedbits={rec['seed_bits']}"
            )
            assert rec["J1"] == 0 and rec["kstar"] < rec["target"]
    lines.append(f"C6 members realized = {fam_ok}")

    # C7 sec 7.3
    for q in (17, 3601):
        r = check_neutral_limits(q)
        lines.append(
            f"C7 sec7.3 limits q={q} d={r['d']} D={r['D']} G={r['G']} E={r['E']} "
            f"F={r['F']} Q0={r['Q0']} Q1={r['Q1']} J1={r['J1']} "
            f"C_q in ({float(r['C_lo']):.10f}, {float(r['C_hi']):.10f}) "
            f"src_repay_gain_lo={float(r['gain_src_repay_lo']):.3f} "
            f"blk4_gain_lo={float(r['gain_block4_lo']):.3f}"
        )
        assert r["J1"] == 0
        assert r["C_lo"] > 0, "limiting cost must be strictly positive"
        assert r["gain_src_repay_lo"] > 0 and r["gain_block4_lo"] > 0
        if q == 3601:
            assert r["Q0"] == 54013, "documented source clearance"
            assert r["C_hi"] < Fraction(1, 200), "documented < 1/200 bit"
    rz = check_neutral_realized(17)
    lines.append(f"C7 sec7.3 realized q=17: {rz}")
    assert rz is not None and rz["J1"] == 0 and rz["cost_in_0_1_bit"]
    assert rz["Q0"] == 253, "documented realized source clearance 253"

    print("INDEPENDENT CONVERGE CHECK PASS")
    for line in lines:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
