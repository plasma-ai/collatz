#!/usr/bin/env python3
"""Middle-row extension of the band-to-digit transfer: theta = 1/4 word.

The theta-bracket word: d_j = 2 for j < 3, and for j >= 3
    d_j = 1 + (ceil F(j) - ceil F(j-1)),
    F(x) = (x^(1/4) + beta*x) / lambda,
beta = log2(4/3), lambda = log2(3/2).  Its two-count satisfies
a_j = ceil F(j-1) - 1 (j >= 3), giving the exact drift strip
    rho_j - (j-1)^(1/4) = lambda*delta_j - 1 in (-1, -beta),
rho_j = lambda*D_j - j.  This driver generates the word EXACTLY (rigorous
interval arithmetic on mu = log2(3), refined by Stern-Brocot mediants with
integer power comparisons; no float decides anything), then checks the
whole downstream tower: strip, cylinders, collisions, congruences, seed
floors, complexity census, and the effective q_R table.

Termination of every decision is guaranteed: A*mu - B = j^(1/4) is
impossible (if j^(1/4) is irrational, 2^(j^(1/4)) is transcendental by
Gelfond-Schneider while 3^A/2^B is rational; if j^(1/4) = n is an integer,
3^A = 2^(B+n) contradicts unique factorization for A >= 1).

Exact int / Fraction only, stdlib only.  Usage:
    python3 middle_row_checks.py <outdir> [--depth N] [--factor-starts M]
"""

import json
import math
import os
import sys
from fractions import Fraction

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append({"name": name, "ok": bool(ok), "detail": str(detail)})
    tag = "ok  " if ok else "FAIL"
    extra = f"  [{detail}]" if detail else ""
    print(f"  {tag} {name}{extra}")
    return ok


# ---------------------------------------------------------------------------
# rigorous mu = log2(3) oracle
# ---------------------------------------------------------------------------

class MuOracle:
    """Stern-Brocot interval for mu = log2(3): pl/ql < mu < pu/qu, refined
    by mediants, each side settled by the exact comparison 3^q vs 2^p."""

    def __init__(self):
        self.pl, self.ql = 1, 1
        self.pu, self.qu = 2, 1
        self.steps = 0

    QCAP = 2_000_000  # denominator cap: keeps every 3^q comparison cheap

    def refine(self, steps=40):
        for _ in range(steps):
            pm, qm = self.pl + self.pu, self.ql + self.qu
            if qm > self.QCAP:
                return
            if 3 ** qm >= 2 ** pm:  # mu > pm/qm (equality impossible)
                self.pl, self.ql = pm, qm
            else:
                self.pu, self.qu = pm, qm
            self.steps += 1

    def lo(self):
        return Fraction(self.pl, self.ql)

    def hi(self):
        return Fraction(self.pu, self.qu)


MU = MuOracle()
MU.refine(80)
MAX_ESCALATE = 30
LOG23_F = math.log2(3.0)  # float HINT only; decides nothing


def decide_ge_quartic(A, B, j):
    """Exactly decide  A*mu - B >= j^(1/4)  for integers A >= 1, B, j >= 0."""
    if j == 0:
        return 3 ** A >= 2 ** B
    for _ in range(MAX_ESCALATE):
        tlo = A * MU.lo() - B
        thi = A * MU.hi() - B
        if thi < 0:
            return False
        if tlo < 0:
            # sign of t settled exactly by one power comparison
            if 3 ** A < 2 ** B:
                return False
            tlo = Fraction(0)
        if tlo ** 4 > j:
            return True
        if thi ** 4 < j:
            return False
        MU.refine(40)
    raise RuntimeError(f"mu precision exhausted at A={A} B={B} j={j}")


def ceil_F(j):
    """ceil F(j) = min{a : (a+j)*mu - (a+2j) >= j^(1/4)} (increasing in a)."""
    if j == 0:
        return 0
    a = max(0, int((j ** 0.25 + j * (2.0 - LOG23_F)) / (LOG23_F - 1.0)) - 2)
    if decide_ge_quartic(a + j, a + 2 * j, j):
        while a > 0 and decide_ge_quartic(a - 1 + j, a - 1 + 2 * j, j):
            a -= 1
        return a
    while not decide_ge_quartic(a + 1 + j, a + 1 + 2 * j, j):
        a += 1
    return a + 1


def iroot4_up(n):
    """ceil(n^(1/4)) for n >= 0, exact."""
    if n <= 0:
        return 0
    r = math.isqrt(math.isqrt(n))
    while r ** 4 < n:
        r += 1
    return r


def v2(n):
    return (n & -n).bit_length() - 1 if n else -1


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "middle_row_output"
    depth = 2400
    starts = 2100
    args = sys.argv[2:]
    for i, a in enumerate(args):
        if a == "--depth":
            depth = int(args[i + 1])
        if a == "--factor-starts":
            starts = int(args[i + 1])
    os.makedirs(outdir, exist_ok=True)
    report = {"theta": "1/4", "depth": depth, "factor_starts": starts}

    J0 = 3

    # ---- leg 1: the word ---------------------------------------------------
    print("leg 1: exact word generation (theta = 1/4)")
    ceils = [0] * (depth + 1)
    for j in range(2, depth + 1):
        ceils[j] = ceil_F(j)
    check("ceil F(2) = 4 (so Delta0 = J0 - ceilF(2) = -1)", ceils[2] == 4,
          f"ceilF(2)={ceils[2]}")
    d = [2] * depth
    bad_inc = 0
    for j in range(J0, depth):
        b = ceils[j] - ceils[j - 1]
        if b not in (0, 1):
            bad_inc += 1
        d[j] = 1 + b
    check("bracket increments in {0,1} for j >= 3", bad_inc == 0,
          f"{bad_inc} bad")
    n1 = d.count(1)
    n2 = d.count(2)
    check("both letters occur, in quantity", n1 > depth // 10 and n2 > depth // 10,
          f"ones={n1} twos={n2}")
    report["ones"] = n1
    report["twos"] = n2

    # two-count identity a_j = ceilF(j-1) - 1 for j >= 3
    a_count = 0
    ok_ident = True
    for j in range(depth):
        if j >= J0 and a_count != ceils[j - 1] - 1:
            ok_ident = False
            break
        if d[j] == 2:
            a_count += 1
    check("two-count identity a_j = ceilF(j-1) - 1 (j >= 3)", ok_ident)

    # ---- leg 2: drift strip ------------------------------------------------
    print("leg 2: drift strip rho_j - (j-1)^(1/4) in (-1, -beta), exact")
    D = [0] * (depth + 1)
    for j in range(depth):
        D[j + 1] = D[j] + d[j]
    strip_bad = 0
    for j in range(J0, depth):
        Dj = D[j]
        # lower: rho_j - (j-1)^(1/4) >= -1  <=>  mu*Dj - (Dj+j-1) >= (j-1)^(1/4)
        low = decide_ge_quartic(Dj, Dj + j - 1, j - 1)
        # upper: rho_j - (j-1)^(1/4) < mu - 2  <=>  NOT mu*(Dj-1) - (Dj+j-2) >= (j-1)^(1/4)
        up = not decide_ge_quartic(Dj - 1, Dj + j - 2, j - 1)
        if not (low and up):
            strip_bad += 1
    check("strip holds at every j in [3, depth)", strip_bad == 0,
          f"{strip_bad} bad of {depth - J0}")

    # eventual periodicity would force linear drift; in-range witness:
    per_ok = True
    wtail = d[J0:]
    pmax = min(400, len(wtail) // 2)
    for p in range(1, pmax + 1):
        if all(wtail[i] == wtail[i + p] for i in range(len(wtail) - p)):
            per_ok = False
            break
    check(f"no period p <= {pmax} in range (aperiodicity witness)", per_ok)

    # ---- leg 3: exponent identities and cylinders ---------------------------
    print("leg 3: anchor algebra, cylinders, residues")
    H = [0] * (depth + 1)
    for j in range(depth):
        H[j + 1] = H[j] + 1 + (d[j + 1] if j + 1 < depth else d[depth - 1])
    # identity H_j = D_j + j + d_j - d_0 for j < depth
    ident_bad = sum(1 for j in range(depth)
                    if H[j] != D[j] + j + d[j] - d[0])
    check("H_j = D_j + j + d_j - d_0 for all j", ident_bad == 0,
          f"{ident_bad} bad")

    NC = min(depth - 1, 2200)  # cylinder depth
    r_prev = None
    r_list = {}
    nest_bad = mono_bad = odd_bad = 0
    # C_N by its recurrence (C_1 = 2^{H_0} = 1), r_N at checkpoints
    Cs = [0] * (NC + 1)
    for N in range(NC):
        Cs[N + 1] = 3 ** d[N] * Cs[N] + 2 ** H[N]
    ckpts = sorted(set([N for N in list(range(1, 41)) +
                        [80, 160, 320, 640, 1000, 1400, 1800, NC]
                        if 1 <= N <= NC]))
    for N in ckpts:
        P = 3 ** D[N]
        Q = 2 ** H[N]
        rN = ((Q - Cs[N]) * pow(P, -1, 2 * Q)) % (2 * Q)
        if rN % 2 == 0:
            odd_bad += 1
        if r_prev is not None:
            _, rp, Qp = r_prev
            if (rN - rp) % (2 * Qp) != 0:
                nest_bad += 1
            if rN < rp:
                mono_bad += 1
        r_prev = (N, rN, Q)
        r_list[N] = rN
    check("r_N odd at all checkpoints", odd_bad == 0)
    check("nestedness r_N' = r_N mod 2Q_N along checkpoints", nest_bad == 0)
    check("monotone nondecreasing r_N", mono_bad == 0)
    growth = [(N, r_list[N].bit_length()) for N in ckpts]
    report["r_bits"] = growth[-6:]
    check("r_N grows in range (computational evidence of escape)",
          r_list[ckpts[-1]].bit_length() > 64,
          f"bits at N={ckpts[-1]}: {r_list[ckpts[-1]].bit_length()}")

    # direct hop verification of r_N for a mid checkpoint
    Nver = 320
    m = r_list[Nver]
    hop_ok = True
    for j in range(Nver - 1):
        t = 3 ** d[j] * m + 1
        if v2(t) != 1 + d[j + 1]:
            hop_ok = False
            break
        m = t >> (1 + d[j + 1])
    check(f"r_N realizes first N-1 hops with exact valuations (N={Nver})",
          hop_ok)

    # ---- leg 4: collisions, congruences, floors ------------------------------
    print("leg 4: collision certificates")
    certs = []
    for q in (16, 64, 128, 256):
        limit = min(starts, depth - q - 2)
        seen = {}
        pair = None
        for s in range(J0, limit):
            f = tuple(d[s:s + q])
            if f in seen:
                pair = (seen[f], s)
                break
            seen[f] = s
        if pair is None:
            check(f"q={q}: repeated factor found", False, "none in range")
            continue
        s, t = pair
        ell = sum(d[i] + 1 for i in range(s, s + q))
        N = t + q + 2
        if N > NC:
            check(f"q={q}: cylinder depth available", False, f"N={N}>{NC}")
            continue
        P = 3 ** D[N]
        Q = 2 ** H[N]
        rN = ((Q - Cs[N]) * pow(P, -1, 2 * Q)) % (2 * Q)
        # walk T from X0 = 4 rN - 1, collecting anchor values
        X = 4 * rN - 1
        anchors = []
        okwalk = True
        for j in range(N - 1):
            anchors.append(X)
            if v2(X + 1) != d[j]:
                okwalk = False
                break
            for _ in range(d[j]):
                if X % 2 == 0:
                    okwalk = False
                    break
                X = (3 * X + 1) // 2
            if X % 2:
                okwalk = False
                break
            X //= 2
        checkname = f"q={q}: T-walk realizes blocks 1^d 0 to depth {N-1}"
        check(checkname, okwalk)
        if not okwalk:
            continue
        Xs, Xt = anchors[s], anchors[t]
        c1 = (Xt - Xs) % (2 ** ell) == 0
        c2 = Xs != Xt
        vv = v2(Xt - Xs) if c2 else -1
        check(f"q={q}: X_s = X_t mod 2^ell and distinct", c1 and c2,
              f"(s,t)=({s},{t}) ell={ell} v2={vv}")
        # anchor identity m_j = (P_j m0 + C_j)/Q_j exact, at j = s and t
        okm = True
        for j in (s, t):
            Pj, Qj, Cj = 3 ** D[j], 2 ** H[j], Cs[j]
            num = Pj * rN + Cj
            if num % Qj:
                okm = False
                continue
            mj = num // Qj
            if mj % 2 == 0 or 2 ** d[j] * mj - 1 != anchors[j]:
                okm = False
        check(f"q={q}: closed form Q_j m_j = P_j m_0 + C_j matches walk", okm)
        # certified floor: 2^ell <= |Xt - Xs| < max+1 <= 4(P/Q)(m0+Sbar),
        # Sbar = 64 (leg 5), P_j/Q_j <= 2^{(j-1)^{1/4}+1}:
        # m0 + 64 > 2^{ell - 3 - iroot4up(t+q)}
        fl_bits = ell - 3 - iroot4_up(t + q)
        okfl = rN + 64 > 2 ** max(fl_bits, 0)
        check(f"q={q}: certified floor consistent with actual seed", okfl,
              f"floor~2^{fl_bits}, actual {rN.bit_length()} bits")
        certs.append({"q": q, "s": s, "t": t, "ell": ell, "N": N,
                      "v2": vv, "floor_bits": fl_bits,
                      "seed_bits": rN.bit_length()})
    report["certificates"] = certs

    # ---- leg 5: carry sum ----------------------------------------------------
    print("leg 5: carry sum S (exact closed-form partial + certified tail)")
    k0 = NC
    S_part = Fraction(Cs[k0], 3 ** D[k0])  # S_{k0} = C_{k0}/P_{k0} exactly
    # tail: term_k = 2^{H_k}/3^{D_{k+1}} has -log2 = rho_k + lambda*d_k + 2
    #   >= (k-1)^{1/4} - 1 + lambda + 2 > (k-1)^{1/4} + 1.5, so
    # term_k < 2^{-(k-1)^{1/4} - 1};  group k by v = floor((k-1)^{1/4}):
    # count per v <= (v+1)^4 - v^4 <= 4(v+1)^3, each term < 2^{-v-1}.
    v0 = math.isqrt(math.isqrt(k0 - 1))
    tail = Fraction(0)
    for v in range(v0, 400):
        tail += Fraction(4 * (v + 1) ** 3, 2 ** (v + 1))
    S_bound = S_part + tail
    check("carry S_infty <= certified bound < 64 (Sbar = 64)", S_bound < 64,
          f"S_{k0}={float(S_part):.4f} tail<{float(tail):.4f}")
    report["S_partial"] = float(S_part)
    report["S_bound"] = float(S_bound)

    # ---- leg 6: complexity census against the proved bound --------------------
    print("leg 6: factor-complexity census vs C_q = (q+2)(binom(q+1,2)(ceil(2 q^(1/4)) + 2) + 1)")
    census = []
    for q in (8, 16, 32, 64, 128, 256):
        limit = min(starts, depth - q - 2)
        fs = {tuple(d[s:s + q]) for s in range(J0, limit)}
        Kq = (q * (q + 1) // 2) * (iroot4_up(16 * q) + 2)
        Cq = (q + 2) * (Kq + 1)
        census.append({"q": q, "count": len(fs), "bound": Cq})
        check(f"q={q}: measured factors within proved bound", len(fs) <= Cq,
              f"{len(fs)} <= {Cq}")
    report["census"] = census

    # ---- leg 7: firing condition on real orbit data ---------------------------
    print("leg 7: firing condition on the realizer prefix (consistency)")
    q = 64
    cert = next((c for c in certs if c["q"] == 64), None)
    if cert:
        N = cert["N"]
        P = 3 ** D[N]
        Q = 2 ** H[N]
        rN = ((Q - Cs[N]) * pow(P, -1, 2 * Q)) % (2 * Q)
        X = 4 * rN - 1
        w = []
        steps_limit = sum(d[j] + 1 for j in range(N - 1))
        heights = []
        for _ in range(steps_limit):
            w.append(X & 1)
            heights.append(X + 1)
            X = (3 * X + 1) // 2 if X & 1 else X // 2
        okfire = True
        slopes = []
        for K in range(2, 36):
            subs = {tuple(w[i:i + K]) for i in range(len(w) - K)}
            pw = len(subs)
            Phi = max(heights[:min(pw + 1, len(heights))])
            if 2 ** K + 2 > Phi:
                okfire = False
            slopes.append((K, pw))
        check("2^K + 2 <= Phi(p_w(K)) for K in [2,36) on realizer prefix",
              okfire)
        report["parity_complexity"] = slopes[-5:]

    # ---- leg 8: the effective q_R table ---------------------------------------
    print("leg 8: effective q_R for the theta=1/4 word (theorem-side calibration)")
    qr = {}
    for name, Rbits in (("2^64", 64), ("2^1024", 1024), ("2^16297", 16297)):
        qq = 1
        while True:
            Kq = (qq * (qq + 1) // 2) * (iroot4_up(16 * qq) + 2)
            Cq = (qq + 2) * (Kq + 1)
            # fire when 2q >= (C_q + q + 3)^{1/4} + 4 + log2(R + 32)
            if 2 * qq >= iroot4_up(Cq + qq + 3) + 4 + (Rbits + 6):
                break
            qq += 1
        qr[name] = qq
    check("q_R computed for all three calibration inputs", len(qr) == 3,
          str(qr))
    report["q_R"] = qr

    # ---- leg 9: corner-conjunction membership ---------------------------------
    print("leg 9: corner conjunction (NT, H2, ledger series)")
    # H2 at V=1: anchor scores strictly decrease and the depth-one point in
    # each block stays above the next (hence every later) anchor score.
    h2 = all(5 * a + 2 - 3 * b >= 1 for a in (1, 2) for b in (1, 2))
    check("H2 inequality 5d+2-3d' >= 1 on the whole alphabet", h2)
    depth_one_pd = all(7 - 3 * b >= 1 for b in (1, 2))
    check("H2 depth-one pd margin 7-3d' >= 1 on the whole alphabet",
          depth_one_pd)
    # NT: rho_j -> infinity: strip gives rho_j >= (j-1)^{1/4} - 1; witness growth
    ok_nt = decide_ge_quartic(D[depth - 1], D[depth - 1] + depth - 2, depth - 2)
    check("NT witness: rho at top of range >= (j-1)^{1/4} - 1 > 0", ok_nt)
    # ledger series: rho_j > (j-1)^{1/4} - 1 gives
    # 2^{-rho_j} < 2^{1-(j-1)^{1/4}} <= 2^{2 - iroot4up(j-1)};
    # tail (j > 800) grouped by v = floor((j-1)^{1/4}): count <= 4(v+1)^3,
    # each < 2^{1-v}
    led = Fraction(0)
    for j in range(J0, 801):
        led += Fraction(4, 2 ** iroot4_up(j - 1))
    v0 = math.isqrt(math.isqrt(799))
    ltail = Fraction(0)
    for v in range(v0, 400):
        ltail += Fraction(8 * (v + 1) ** 3, 2 ** v)
    check("ledger series certified convergent", led + ltail < 4000,
          f"partial<{float(led):.1f} tail<{float(ltail):.3f}")

    # ---- summary ---------------------------------------------------------------
    nfail = sum(1 for c in CHECKS if not c["ok"])
    report["checks"] = CHECKS
    report["n_checks"] = len(CHECKS)
    report["n_fail"] = nfail
    report["mu_interval_denominator"] = MU.ql
    with open(os.path.join(outdir, "report.json"), "w") as f:
        json.dump(report, f, indent=1, sort_keys=True)
    status = "PASS" if nfail == 0 else "FAIL"
    print(f"MIDDLE_ROW_CHECKS {status} depth={depth} starts={starts} "
          f"checks={len(CHECKS)} fails={nfail} certificates={len(certs)} "
          f"report={outdir}/report.json")
    return 0 if nfail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
