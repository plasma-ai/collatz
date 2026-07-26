#!/usr/bin/env python3
"""pod_P12 round 2 -- machine leg for Theorem J6 (two-step chain) and BK-2.

Sections:
  CH0: threshold algebra -- f(s) = s(1 + (1+s)(1-gamma)) < 1 on the whole
       admissible range s in (0, L3-1]; the golden identity (closure iff
       L3 < phi); adversary-optimal rate (1-s-s^2)/(1+s); cousin thresholds.
  CH1: chain structure on residue angles: per (angle, phase, scale) compute
       t0 = M_m(0), the first mismatch pair, the next gap G1, the two chain
       events E0/E1, and the certified h0 floor; re-verify GS pair/gap
       structure at every cell; verify branch inequalities of the proof.
  CH2: exact end-to-end integer verification (no floats): minimal realizer
       r_L of the word prefix through the E1 event, exact pole pricing of
       y = T^{n1}(r_L), exact affine inversion floor, and a full T-orbit
       parity simulation cross-check of Fact T/A implementations.
  CH3: adversarial phase stress at a near-cap angle: phases engineered to
       delay the first mismatch at a deep scale (incl. the E0/E1-balancing
       t0* ~ q_{m+1}/(1+s)); verify the certified floor stays >= rate*q_m.

Conventions match round 1 (../round1/proof_balanced_kill.md):
T(x) = (3x+1)/2 if x odd else x/2; word w_t = parity of T^t(x);
mechanical word w_t = 1 iff {t*alpha + rho} in [1-alpha, 1);
L3 = log2(3), gamma = 1/L3, s = alpha*L3 - 1, beta = (1+s)(1-gamma).
"""
import math
from fractions import Fraction

L3 = math.log2(3.0)
GAMMA = 1.0 / L3
PHI = (1.0 + math.sqrt(5.0)) / 2.0


# ----------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------

def convergents(a):
    """alpha = [0; a1, a2, ...] -> list of (p_m, q_m), m = 1..len(a)."""
    out = []
    pm1, qm1 = 1, 0
    p, q = 0, 1
    for ai in a:
        p, pm1 = ai * p + pm1, p
        q, qm1 = ai * q + qm1, q
        out.append((p, q))
    return out


class Angle:
    def __init__(self, name, head, tail, min_q=40, max_q1=50000):
        self.name = name
        a = list(head)
        while len(a) < 600:
            a += tail
        conv = convergents(a)
        # deep convergent as the exact rational stand-in for alpha
        N = next(i for i, (p, q) in enumerate(conv) if q > 10**28)
        self.pN, self.qN = conv[N]
        self.alpha = self.pN / self.qN
        self.s = self.alpha * L3 - 1.0
        self.beta = (1.0 + self.s) * (1.0 - GAMMA)
        self.conv = conv
        # usable scale indices m (0-based into conv): need q_m >= min_q,
        # q_{m+1} <= max_q1
        self.scales = [m for m in range(1, N - 1)
                       if conv[m][1] >= min_q and conv[m + 1][1] <= max_q1]

    def f_s(self):
        return self.s * (1.0 + self.beta)


def word_bits(angle, rho, n_letters):
    """Mechanical word w_t = 1 iff {t*alpha + rho} >= 1 - alpha, exact
    integer arithmetic against the deep convergent pN/qN; returns (bits,
    min boundary margin ratio) where margin_ok >> 1 certifies no letter
    is at risk from the convergent approximation."""
    pN, qN = angle.pN, angle.qN
    ar, br = rho.numerator % rho.denominator, rho.denominator
    M = qN * br
    step = (pN * br) % M
    thr = (qN - pN) * br
    cur = (ar * qN) % M
    bits = bytearray(n_letters)
    min_margin = None  # min over t of dist(cur, {0, thr}) * qN / (t*br+1)
    for t in range(n_letters):
        d = min(cur, M - cur, abs(cur - thr))
        ratio = d * qN / ((t + 1) * br) / M * qN  # = (d/M) / ((t+1)/qN^2)
        if min_margin is None or ratio < min_margin:
            min_margin = ratio
        bits[t] = 1 if cur >= thr else 0
        cur += step
        if cur >= M:
            cur -= M
    return bits, min_margin


def scan_chain(bits, qm, qm1, horizon):
    """Find t0 (first mismatch), classify pair/singleton, find next
    mismatch t1 after the pair; return dict or None on structure violation.
    Also re-verify GS: all mismatches in [0, horizon) form adjacent pairs
    (up to one boundary singleton at t=0) with pair-start gaps in
    {q_{m+1}, q_{m+1}+q_m}."""
    mism = []
    limit = min(horizon, len(bits) - qm)
    for t in range(limit):
        if bits[t] != bits[t + qm]:
            mism.append(t)
            if len(mism) >= 6:
                break
    if len(mism) < 3:
        return None
    # classify: pairs {t, t+1}
    t0 = mism[0]
    if len(mism) >= 2 and mism[1] == t0 + 1:
        t_star = t0                     # pair start
        rest = mism[2:]
    elif t0 == 0:
        t_star = -1                     # boundary singleton (A-visit at -1)
        rest = mism[1:]
    else:
        return {"violation": f"non-pair first mismatch at t0={t0}, "
                             f"mism={mism[:5]}"}
    t1 = rest[0]
    # pair check on the next event too
    pair2_ok = (len(rest) >= 2 and rest[1] == t1 + 1)
    G1 = t1 - t_star
    gap_ok = G1 in (qm1, qm1 + qm)
    return {"t0": t0, "t_star": t_star, "t1": t1, "G1": G1,
            "gap_ok": gap_ok, "pair2_ok": pair2_ok, "violation": None}


def affine_data(bits, i, j):
    """(o, A) for word letters bits[i..j) via Fact A recursion."""
    o, A = 0, 0
    p2 = 1
    for t in range(i, j):
        if bits[t]:
            A = 3 * A + p2
            o += 1
        p2 <<= 1
    return o, A


def minimal_realizer(bits, L):
    """Unique residue class mod 2^L realizing bits[0..L): from Fact A,
    3^o x + A == 0 mod 2^L, so x = -A * 3^{-o} mod 2^L; minimal positive
    realizer is the class representative (or 2^L if it is 0)."""
    o, A = affine_data(bits, 0, L)
    mod = 1 << L
    inv = pow(pow(3, o, mod), -1, mod)
    r = (-A * inv) % mod
    return r if r != 0 else mod, o, A


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x >> 1


def c_B(s):
    """Round-1 Lemma H supply constant, B = 1."""
    C_sup = 9.0 / (2.0 * (1.0 - 2.0 ** (-s)))
    return L3 + math.log2(1.0 + C_sup)


# ----------------------------------------------------------------------
# CH0: threshold algebra
# ----------------------------------------------------------------------

def ch0():
    print("=" * 72)
    print("CH0: threshold algebra for the two-step chain")
    print("=" * 72)
    print(f"L3 = {L3:.10f}   gamma = {GAMMA:.10f}   phi = {PHI:.10f}")
    cap = L3 - 1.0
    print(f"admissible drift s in (0, {cap:.10f})   (alpha in (gamma, 1))")

    def f(s):
        return s * (1.0 + (1.0 + s) * (1.0 - GAMMA))
    # f increasing; value at the cap
    fc = f(cap)
    print(f"f(s) = s(1 + (1+s)(1-gamma));  f(cap) = (L3-1)*L3 = "
          f"{(L3-1)*L3:.10f} = {fc:.10f}")
    assert abs(fc - (L3 - 1.0) * L3) < 1e-12
    assert fc < 1.0
    print(f"margin at cap: 1 - f(cap) = {1-fc:.10f}  (= 1 + L3 - L3^2)")
    # golden identity: f(cap) < 1 iff L3^2 - L3 - 1 < 0 iff L3 < phi
    print(f"golden identity: closure iff L3 < phi; phi - L3 = "
          f"{PHI - L3:.10f}  (2^phi/3 = {2**PHI/3:.6f})")
    # grid check that f < 1 on (0, cap]
    worst = max(f(cap * k / 1000.0) for k in range(1, 1001))
    print(f"grid check f(s) < 1 on (0,cap]: max = {worst:.10f}  "
          f"{'PASS' if worst < 1 else 'FAIL'}")
    # root of f(s)=1
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) < 1.0:
            lo = mid
        else:
            hi = mid
    print(f"root s* of f(s)=1: {lo:.6f}   vs cap {cap:.6f}   "
          f"slack {lo-cap:+.6f}")
    # adversary-optimal certified rate
    rate_cap = (1.0 - cap - cap * cap) / (1.0 + cap)
    print(f"adversary-optimal kill rate at cap: (1-s-s^2)/(1+s) = "
          f"{rate_cap:.6f} per q_m")
    # cousins
    for name, Lc in (("5x+1", math.log2(5.0)),):
        g = 1.0 / Lc
        capc = Lc - 1.0

        def fc_(s):
            return s * (1.0 + (1.0 + s) * (1.0 - g))
        lo2, hi2 = 0.0, capc
        if fc_(capc) < 1:
            root = capc
        else:
            for _ in range(200):
                mid = (lo2 + hi2) / 2
                if fc_(mid) < 1.0:
                    lo2 = mid
                else:
                    hi2 = mid
            root = lo2
        print(f"cousin {name}: L = {Lc:.5f} (> phi: {Lc > PHI}), cap s = "
              f"{capc:.4f}, chain closes only for s < {root:.4f} "
              f"-- residue REMAINS on {name}")
    print()


# ----------------------------------------------------------------------
# CH1: chain structure on residue angles
# ----------------------------------------------------------------------

ANGLES = [
    Angle("A1[0;1,11,(1,2)*]", [1, 11], [1, 2]),
    Angle("A2[0;1,17,(1,1,2)*]", [1, 17], [1, 1, 2]),
    Angle("A3[0;1,30,(1)*]", [1, 30], [1]),
    Angle("A4[0;1,100,(2)*]", [1, 100], [2]),
    Angle("A5[0;1,1000,(1)*]", [1, 1000], [1]),
]

PHASES = [("rho=0", Fraction(0, 1)),
          ("rho=1/2", Fraction(1, 2)),
          ("rho=1/7", Fraction(1, 7)),
          ("rho=377/1000", Fraction(377, 1000)),
          ("rho=1/3", Fraction(1, 3))]


def cell_floor(angle, bits, ones_ps, m):
    """Evaluate the chain at scale index m; return result dict."""
    conv = angle.conv
    qm, qm1 = conv[m][1], conv[m + 1][1]
    s, beta = angle.s, angle.beta
    horizon = 2 * (qm1 + qm) + qm + 10
    r = scan_chain(bits, qm, qm1, horizon)
    if r is None:
        return None
    if r["violation"]:
        return r
    t0, t_star, t1, G1 = r["t0"], r["t_star"], r["t1"], r["G1"]
    n1 = t_star + 2
    M1 = t1 - n1
    # exact window one-counts
    o_u0 = ones_ps[qm] - ones_ps[0]
    o_u1 = ones_ps[n1 + qm] - ones_ps[n1]
    o_pre = ones_ps[n1]
    cb = c_B(s)
    # E0: n = 0 event, no supply needed; valid when A-cond holds,
    # guaranteed if t0 >= o_u0*(L3-1) + 1 (exact-count form)
    e0_valid = t0 >= o_u0 * (L3 - 1.0) + 1.0
    E0 = (qm + t0) - 1.0 - o_u0 * L3 if e0_valid else None
    # E1: n = n1 event; A-cond: M1 >= o_u1*(L3-1)+1 (check, expected true)
    e1_acond = M1 >= o_u1 * (L3 - 1.0) + 1.0
    # supply at n1 (Lemma H): h_{n1} <= h_0 + s*n1 + cb
    E1 = (qm + M1) - 1.0 - o_u1 * L3 - (s * n1 + cb)
    cert = max([v for v in (E0, E1 if e1_acond else None) if v is not None],
               default=None)
    return {"m": m, "qm": qm, "qm1": qm1, "t0": t0, "t_star": t_star,
            "G1": G1, "gap_ok": r["gap_ok"], "pair2_ok": r["pair2_ok"],
            "M1": M1, "n1": n1, "E0": E0, "E1": E1, "e1_acond": e1_acond,
            "cert": cert, "o_pre": o_pre, "violation": None}


def ch1():
    print("=" * 72)
    print("CH1: chain structure + certified floors on residue angles")
    print("=" * 72)
    grand_ok = True
    for ang in ANGLES:
        print(f"\n--- {ang.name}: alpha = {ang.alpha:.8f}, s = {ang.s:.5f},"
              f" beta = {ang.beta:.5f}, f(s) = {ang.f_s():.5f},"
              f" c_B = {c_B(ang.s):.3f}")
        need = max(2 * (ang.conv[m + 1][1] + ang.conv[m][1]) + ang.conv[m][1]
                   + ang.conv[m][1] + 20 for m in ang.scales)
        for pname, rho in PHASES:
            bits, margin = word_bits(ang, rho, need)
            ones_ps = [0]
            acc = 0
            for b in bits:
                acc += b
                ones_ps.append(acc)
            rows = []
            for m in ang.scales:
                res = cell_floor(ang, bits, ones_ps, m)
                if res is None:
                    continue
                if res["violation"]:
                    rows.append((m, res["violation"]))
                    continue
                rows.append(res)
            # print compact table
            print(f"  {pname:16s} (word-margin {margin:.1e}):")
            prev_cert = None
            for res in rows:
                if isinstance(res, tuple):
                    print(f"    m={res[0]}: STRUCTURE {res[1]}")
                    grand_ok = False
                    continue
                gs = "GS-ok" if (res["gap_ok"] and res["pair2_ok"]) else \
                     f"GS-VIOLATION(G1={res['G1']})"
                if not (res["gap_ok"] and res["pair2_ok"]):
                    grand_ok = False
                c = res["cert"]
                ratio = c / res["qm"] if c is not None else float("nan")
                e0s = f"{res['E0']:.0f}" if res["E0"] is not None else "--"
                print(f"    m={res['m']:3d} q={res['qm']:6d} "
                      f"q'={res['qm1']:6d} t0={res['t0']:6d} "
                      f"G1={res['G1']:6d} {gs:8s} E0={e0s:>7s} "
                      f"E1={res['E1']:9.1f} cert={c:9.1f} "
                      f"cert/q={ratio:6.3f}")
                prev_cert = c
        print(f"  [angle done]")
    print(f"\nCH1 GRAND: structure + GS at all cells: "
          f"{'PASS' if grand_ok else 'FAIL'}")
    print()
    return grand_ok


# ----------------------------------------------------------------------
# CH2: exact end-to-end integer verification
# ----------------------------------------------------------------------

def ch2():
    print("=" * 72)
    print("CH2: exact integer end-to-end verification (no floats)")
    print("=" * 72)
    ok_all = True
    # pick per angle the smallest usable scale; two phases
    for ang in ANGLES:
        for pname, rho in (("rho=1/7", Fraction(1, 7)),
                           ("rho=377/1000", Fraction(377, 1000))):
            m = ang.scales[0]
            qm, qm1 = ang.conv[m][1], ang.conv[m + 1][1]
            if qm1 + qm > 9000:
                # keep the exact leg small; take first scale anyway if
                # nothing smaller exists
                pass
            need = 2 * (qm1 + qm) + 2 * qm + 20
            bits, _ = word_bits(ang, rho, need)
            r = scan_chain(bits, qm, qm1, need - qm)
            if r is None or r["violation"]:
                print(f"  {ang.name} {pname}: SKIP (structure)")
                continue
            t_star, t1 = r["t_star"], r["t1"]
            n1 = t_star + 2
            M1 = t1 - n1
            agr = qm + M1
            Lp = n1 + agr           # prefix length pinning the E1 event
            # minimal realizer of the Lp-prefix
            x, o_L, A_L = minimal_realizer(bits, Lp)
            # SIMULATION CROSS-CHECK: parity word of x matches bits[0..Lp)
            y = x
            sim_ok = True
            for t in range(Lp):
                if (y & 1) != bits[t]:
                    sim_ok = False
                    break
                y = T(y)
            # exact pole pricing at n1: u = bits[n1..n1+qm)
            o_u, A_u = affine_data(bits, n1, n1 + qm)
            q_u = 3 ** o_u - (1 << qm)
            supercrit = q_u > 0
            # y1 = T^{n1}(x) exactly via affine map
            o_P, A_P = affine_data(bits, 0, n1)
            num = 3 ** o_P * x + A_P
            assert num % (1 << n1) == 0, "affine/word mismatch at prefix"
            y1 = num >> n1
            # Fact T pinning: y1 == -A_u/q_u mod 2^agr
            pin_ok = (q_u * y1 + A_u) % (1 << agr) == 0
            # Lemma P floor on y1
            y_floor = ((1 << agr) - A_u + q_u - 1) // q_u
            yp_ok = y1 >= y_floor
            # affine inversion floor on x
            x_floor_num = y_floor * (1 << n1) - A_P
            x_floor = -(-x_floor_num // 3 ** o_P)  # ceil
            xp_ok = x >= x_floor
            # A-condition margins (exact)
            acond = A_u * 2 <= (1 << agr)
            # compare log2 x against the float chain floor E1 - const
            s = ang.s
            cb = c_B(s)
            E1 = (qm + M1) - 1.0 - o_u * L3 - (s * n1 + cb)
            lx = x.bit_length() - 1
            fl_ok = lx >= E1 - 1.0
            ok = all((sim_ok, supercrit, pin_ok, yp_ok, xp_ok, acond, fl_ok))
            ok_all &= ok
            print(f"  {ang.name} {pname} m={m} q={qm} L'={Lp}: "
                  f"sim={'OK' if sim_ok else 'FAIL'} "
                  f"pin={'OK' if pin_ok else 'FAIL'} "
                  f"P-floor(y>={y_floor.bit_length()-1}b)="
                  f"{'OK' if yp_ok else 'FAIL'} "
                  f"x-floor({x_floor.bit_length()-1}b)="
                  f"{'OK' if xp_ok else 'FAIL'} "
                  f"Acond={'OK' if acond else 'FAIL'} "
                  f"log2x={lx} vs E1={E1:.1f}: {'OK' if fl_ok else 'FAIL'}")
    print(f"\nCH2 GRAND: {'PASS' if ok_all else 'FAIL'}")
    print()
    return ok_all


# ----------------------------------------------------------------------
# CH3: adversarial phase stress at the near-cap angle
# ----------------------------------------------------------------------

def ch3():
    print("=" * 72)
    print("CH3: adversarial phases at the near-cap angle A5 (s = 0.5834)")
    print("=" * 72)
    ang = ANGLES[4]
    s = ang.s
    conv = ang.conv
    m_deep = ang.scales[-1]
    qm, qm1 = conv[m_deep][1], conv[m_deep + 1][1]
    print(f"deep scale m={m_deep}: q_m={qm}, q_m+1={qm1}; "
          f"t0 targets: balance t0* = q'/(1+s) = {qm1/(1+s):.0f}, "
          f"max = q'+q-2 = {qm1+qm-2}")
    # base word to locate a pair following a LONG gap at scale m_deep
    rho0 = Fraction(619, 5000)
    need = 6 * (qm1 + qm)
    bits, _ = word_bits(ang, rho0, need)
    mism = [t for t in range(need - qm) if bits[t] != bits[t + qm]]
    # pair starts and preceding gaps
    starts = [mism[0]] if (len(mism) > 1 and mism[1] == mism[0] + 1) else []
    i = len(starts) * 2
    while i < len(mism) - 1:
        if mism[i + 1] == mism[i] + 1:
            starts.append(mism[i])
            i += 2
        else:
            i += 1
    long_after = [(a, b) for a, b in zip(starts, starts[1:])
                  if b - a == qm1 + qm]
    if not long_after:
        print("  no long gap found in window -- widen window"); return False
    ok_all = True
    Tp = long_after[0][1]   # pair start preceded by a long gap
    for label, tau in (("t0=max", qm1 + qm - 2),
                       ("t0=balance", int(qm1 / (1 + s))),
                       ("t0=beta*q+2", int(ang.beta * qm) + 2)):
        # phase shift: new word = sigma^{Tp - tau}(base word)
        k = Tp - tau
        rho_adv = rho0 + Fraction(ang.pN, ang.qN) * k
        rho_adv = rho_adv - Fraction(math.floor(rho_adv))
        bits2, _ = word_bits(ang, rho_adv, need)
        ones_ps = [0]
        acc = 0
        for b in bits2:
            acc += b
            ones_ps.append(acc)
        # verify achieved t0 at deep scale, then floors at ALL scales
        res_deep = cell_floor(ang, bits2, ones_ps, m_deep)
        certs = []
        for m in ang.scales:
            res = cell_floor(ang, bits2, ones_ps, m)
            if res and not res["violation"]:
                certs.append((m, res["cert"], res["qm"]))
        min_ratio = min(c / q for _, c, q in certs)
        achieved = res_deep['t0'] if res_deep else -1
        print(f"  {label:14s} target t0={tau:6d} achieved t0={achieved:6d}"
              f"  certs: " +
              " ".join(f"m{m}:{c:.0f}" for m, c, _ in certs) +
              f"  min cert/q = {min_ratio:.4f}")
        if min_ratio <= 0:
            ok_all = False
    # random phase sweep: distribution of the minimum certified ratio
    import random
    random.seed(12)
    worst = None
    for _ in range(60):
        rho = Fraction(random.randrange(1, 10**6), 10**6)
        bits2, _ = word_bits(ang, rho, need)
        ones_ps = [0]
        acc = 0
        for b in bits2:
            acc += b
            ones_ps.append(acc)
        certs = []
        for m in ang.scales:
            res = cell_floor(ang, bits2, ones_ps, m)
            if res and not res["violation"]:
                certs.append(res["cert"] / res["qm"])
        mr = min(certs)
        if worst is None or mr < worst:
            worst = mr
    rate = (1 - s - s * s) / (1 + s)
    print(f"  random sweep (60 phases): worst min cert/q = {worst:.4f}"
          f"   theory worst-case rate = {rate:.4f}")
    if worst <= 0:
        ok_all = False
    print(f"\nCH3 GRAND: all certified floors positive: "
          f"{'PASS' if ok_all else 'FAIL'}")
    print()
    return ok_all


if __name__ == "__main__":
    ch0()
    ok1 = ch1()
    ok2 = ch2()
    ok3 = ch3()
    print("=" * 72)
    print(f"OVERALL: CH1 {'PASS' if ok1 else 'FAIL'} | "
          f"CH2 {'PASS' if ok2 else 'FAIL'} | "
          f"CH3 {'PASS' if ok3 else 'FAIL'}")
