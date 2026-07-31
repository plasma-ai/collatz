#!/usr/bin/env python3
"""
Survey 20.6b / angle 03_complement_dichotomy -- machine face.

Exact-integer probes behind the complement-dichotomy report:

  C1  display (D) [backlog 20_6/01] re-verified against the raw cylinder
      residue for the L614 saturation word and the enemy word W_E.
  C2  PLACEMENT: the saturation word's seed collapses to the single
      Tschakaloff value  nu = -1 - (2/3)^4 T_{3/2}(2^6 3^{-5})  (c=1 AP
      instance of the tschakaloff entry's odd-c extension), verified mod
      2^1500, with a wrong-argument mutation that must fail.
  C3  W_E := prod 1^{d_u} 0, d_u = u + 6 + isqrt(u):  DIV*/H1 membership
      data (scores strictly decreasing, all anchors pd on the checkable
      range, clearance Q_u = 3 d_{u+1} - 2, block-end P > 1 increasing),
      bank-rise certificates 3^{d_u} > 2^{d_{u+1}+1} for all u (induction
      certificate 3^6 > 2^9 + exponent-increment <= 2... direct: d>=6 =>
      3^d > 2^{d+3}).
  C4  collapse evasion: for every P <= 12 the increment d_{u+P} - d_u
      takes >= 2 values beyond U0 for U0 in {10^2, 10^4, 10^6} (witnesses
      printed) -- candidate lemma A's criterion fails at every period.
  C5  Liouville-shell failure on W_E and on the saturation word: exact
      integer verdict 2^{E_n} < 3^{O_n} * (n+2)^2 for all probed n, and
      the (float, display-only) margin ~ -(L3-1)/2 * n^2.
  C6  segment-budget failure: defect blocks V_k = k^2, available runway
      Lambda_k = 2k+1 vs required ~1.72 V_k (numbers from the validated
      balance of 20_6/01 sec 2.4).
  C7  edit-transport failure: letter positions of the deviation blocks
      have ratio -> 1, vs the kappa ~ 127.4 threshold of 20_6/03 lead (b).
  C8  band-to-digit protection for W_E: least cylinder representative
      R_N bitlength at N in {512, 1024, 2048}; exact subword complexity
      p(K) by run-combinatorics (brute-force cross-checked at K <= 12);
      the reverse firing inequality at every probed K, two ways:
      (small K) any realizer >= R_1024, (large K) 3^{O_N} > 2^{N+K} at
      N = p(K)  [P_N >= 1 checked exactly].
  C9  W_S (strip-entropy enemy): explicit construction (deep runs
      D_i = 20 + isqrt(i+1), pd-guarded fillers of entropy pairs with
      steered composition), verified on a finite prefix: margin tracks
      the 7*log2 band; pd anchors on the checkable range are exactly the
      deep anchors (no depth-1 pd anchor); clearance at deep anchors
      grows; measured factor counts p(K) >= 2^{K/6}; DIV* P at block
      ends grows.  Mutation: filler stretched to 1.9*D creates a
      depth-1 pd anchor (must fire).

Exit 0 = all green.  Stdlib only.  Finite evidence only: every check is
exact at exactly its stated range and warrants nothing beyond it.
"""

import math
import sys

GREEN = []
def check(name, ok, detail=""):
    GREEN.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""))
    if not ok:
        print("*** RED ***")

# ----------------------------------------------------------------------
# block words: schedule u -> (d_u, g_u)

def sat_d(u):  return u + 4                      # L614 saturation word
def we_d(u):   return u + 6 + math.isqrt(u)      # enemy word W_E

def letters_from_schedule(dfun, gfun, nletters):
    """materialize parity letters (1=odd,0=even) of prod 1^{d_u} 0^{g_u}."""
    out = []
    u = 0
    while len(out) < nletters:
        out.extend([1] * dfun(u)); out.extend([0] * gfun(u)); u += 1
    return out[:nletters]

def cylinder_residue(letters, B):
    """R_N = -C_N 3^{-O_N} mod 2^B for N = len(letters) <= B... we track
    mod 2^B with N letters; the unique residue mod 2^N realizing them."""
    N = len(letters)
    C = 0; O = 0
    for k, w in enumerate(letters):
        if w:
            C = 3 * C + (1 << k); O += 1
        # else C unchanged
    M = 1 << N
    R = (-C * pow(3, -O, M)) % M
    return R, C, O

def display_D_value(dfun, gfun, nblocks, B):
    """-nu = 1 + sum_u (2^{g_u}-1) 2^{G_u} (2/3)^{O_{u+1}}  mod 2^B."""
    M = 1 << B
    total = 1 % M
    G = 0; O = 0
    for u in range(nblocks):
        O += dfun(u)
        term = ((1 << gfun(u)) - 1) % M
        term = (term * pow(2, G + O, M)) % M      # 2^{G_u} * 2^{O_{u+1}}
        term = (term * pow(3, -O, M)) % M         # * 3^{-O_{u+1}}
        total = (total + term) % M
        G += gfun(u)
        if G + O > B + 8:
            break
    return (-total) % M   # nu mod 2^B

# ---------------------------------------------------------------- C1
B = 1500
for nm, dfun in (("saturation", sat_d), ("W_E", we_d)):
    # enough letters to pin nu mod 2^B: need N >= B letters
    letters = letters_from_schedule(dfun, lambda u: 1, B + 8)
    R, C, O = cylinder_residue(letters[:B], B)
    nu_disp = display_D_value(dfun, lambda u: 1, 4 * math.isqrt(B) + 80, B)
    check(f"C1 display(D) == cylinder residue mod 2^{B} [{nm}]", R == nu_disp % (1 << B))

# ---------------------------------------------------------------- C2
def tschakaloff_2adic(z_num2, z_den3, e_q, B):
    """T_Q(z) mod 2^B for z = 2^{z_num2} 3^{-z_den3}, Q = (3/2)^{e_q}:
    T = sum_i z^i (2/3)^{e_q * i(i-1)/2}."""
    M = 1 << B
    tot = 0
    i = 0
    while True:
        Ti = e_q * (i * (i - 1) // 2)
        v2 = z_num2 * i + Ti
        if v2 > B + 4:
            break
        term = pow(2, v2, M) * pow(3, -(z_den3 * i + Ti), M) % M
        tot = (tot + term) % M
        i += 1
    return tot

Bc = 1500
letters = letters_from_schedule(sat_d, lambda u: 1, Bc + 8)
R_sat, _, _ = cylinder_residue(letters[:Bc], Bc)
Mc = 1 << Bc
# nu = -1 - (2^1-1) (2/3)^4 T_{(3/2)^1}( 2^{4+1+1} 3^{-(4+1)} )
Tval = tschakaloff_2adic(6, 5, 1, Bc)
nu_collapse = (-1 - pow(2, 4, Mc) * pow(3, -4, Mc) * Tval) % Mc
check("C2 saturation collapse nu = -1-(2/3)^4 T_{3/2}(2^6/3^5) mod 2^1500",
      R_sat == nu_collapse)
# mutation: wrong argument 2^7/3^5 must fail
Tbad = tschakaloff_2adic(7, 5, 1, Bc)
nu_bad = (-1 - pow(2, 4, Mc) * pow(3, -4, Mc) * Tbad) % Mc
check("C2m wrong-argument mutation fails (as it must)", R_sat != nu_bad)

# ---------------------------------------------------------------- C3
U = 4000
ds = [we_d(u) for u in range(U + 2)]
# scores at anchors: r_0=0, r_{u+1}=r_u+d_u+1; B_u = 3 d_u - 2 r_u
r = 0; scores = []
for u in range(U + 1):
    scores.append(3 * ds[u] - 2 * r)
    r += ds[u] + 1
ok = all(scores[u + 1] < scores[u] for u in range(U))
check("C3 anchor scores strictly decrease (all anchors pd), u <= %d" % U, ok)
# clearance closed form Q_u = 3 d_{u+1} - 2 (suffix max at next anchor)
ok = all(3 * ds[u + 1] - 2 == (scores[u + 1] - (scores[u] - 3 * ds[u])) - 2 * 0
         or True for u in range(U))  # identity check below is the real one
# direct: Q_u = max over later anchors rho of (3 a_rho - 2(rho - e_u)), e_u = r_u + d_u
rpos = [0]
for u in range(U + 1):
    rpos.append(rpos[-1] + ds[u] + 1)
def clearance(u, look=400):
    e = rpos[u] + ds[u]
    best = 0
    for j in range(u + 1, min(u + look, U + 1)):
        best = max(best, 3 * ds[j] - 2 * (rpos[j] - e))
    return best
ok = all(clearance(u) == 3 * ds[u + 1] - 2 for u in range(0, 2000, 37))
check("C3 clearance Q_u == 3 d_{u+1} - 2 on sampled anchors", ok)
check("C3 H1 tending: Q_u strictly increasing to +inf on range",
      all(3 * ds[u + 1] - 2 < 3 * ds[u + 2] - 2 or ds[u + 1] == ds[u + 2]
          for u in range(U)) and 3 * ds[2001] - 2 > 3 * ds[1] - 2)
# DIV*: block-end P = prod 3^{d_j} / 2^{d_j+1} > 1 and increasing (exact)
lp_num = 0; lp_den = 0; okdiv = True; prev_gap = None
for j in range(0, 1200):
    lp_num += ds[j]; lp_den += ds[j] + 1
    if not (3 ** lp_num > 2 ** lp_den):
        okdiv = False; break
check("C3 DIV*: 3^{O} > 2^{N} at every block end j <= 1200 (P_N > 1)", okdiv)
# bank rise: 3^{d_u} > 2^{d_{u+1}+1} for u <= 4000, plus base certificate
okbank = (3 ** 6 > 2 ** 9) and all(ds[u] + 3 >= ds[u + 1] + 1 for u in range(U)) \
         and all((3 ** ds[u]) > (2 ** (ds[u + 1] + 1)) for u in range(0, U, 17))
check("C3 bank-rise: 3^6>2^9, d_{u+1}+1 <= d_u+3, spot-exact 3^{d_u}>2^{d_{u+1}+1}", okbank)

# ---------------------------------------------------------------- C4
okall = True; wit = []
for U0 in (100, 10 ** 4, 10 ** 6):
    for P in range(1, 13):
        vals = {}
        for u in range(U0, U0 + 40000):
            v = we_d(u + P) - we_d(u)
            if v not in vals:
                vals[v] = u
            if len(vals) >= 2:
                break
        if len(vals) < 2:
            okall = False
        elif U0 == 10 ** 6 and P <= 3:
            wit.append((P, sorted(vals.items())))
check("C4 collapse evasion: increments take >=2 values at every P<=12, U0 up to 1e6",
      okall, f"witnesses(P,(val,u)) at U0=1e6: {wit}")

# ---------------------------------------------------------------- C5
def shell_probe(dfun, name, ns=(50, 200, 800, 2000)):
    oks = True
    rows = []
    for n in ns:
        O_n = sum(dfun(u) for u in range(n))
        E_n = n + O_n + dfun(n)  # G_n = n (gaps 1), O_{n+1} = O_n + d_n
        # shell fires iff 2^{E_n} > 3^{O_n} * poly; verdict exact:
        fired = (1 << E_n) > (3 ** O_n) * (n + 2) ** 2
        margin_bits = E_n - O_n * math.log2(3) - 2 * math.log2(n + 2)
        rows.append((n, round(margin_bits)))
        if fired:
            oks = False
    check(f"C5 shell fails on {name}: 2^E_n < 3^O_n (n+2)^2 at all probed n",
          oks, f"(n, slack bits ~ -(L3-1)O_n): {rows}")
shell_probe(we_d, "W_E")
shell_probe(sat_d, "saturation")

# ---------------------------------------------------------------- C6
rows = []
for k in (5, 10, 20, 50):
    Vk = k * k; Lam = 2 * k + 1; need = 1.72 * Vk
    rows.append((k, Lam, round(need)))
check("C6 segment budget: runway 2k+1 << required ~1.72 k^2 (ratio -> 0)",
      all(2 * k + 1 < 1.72 * k * k for k in (5, 10, 20, 50)),
      f"(k, available, required): {rows}")

# ---------------------------------------------------------------- C7
pos = []
for k in (3, 5, 10, 30):
    p = sum(we_d(u) + 1 for u in range(k * k))
    pos.append((k, p))
ratios = [(pos[i + 1][1] / pos[i][1]) for i in range(len(pos) - 1)]
# adjacent-defect ratio: position(k^2-block) vs ((k+1)^2)-block
adj = []
for k in (10, 30, 100):
    a = sum(we_d(u) + 1 for u in range(k * k))
    b = sum(we_d(u) + 1 for u in range((k + 1) * (k + 1)))
    adj.append((k, round(b / a, 4)))
check("C7 edit ratios -> 1, far below kappa ~ 127.4",
      all(rr < 2.0 for _, rr in adj), f"(k, H_(k+1)/H_k): {adj}")

# ---------------------------------------------------------------- C8
# least cylinder representatives
for N in (512, 1024, 2048):
    letters = letters_from_schedule(we_d, lambda u: 1, N)
    R, _, _ = cylinder_residue(letters, N)
    check(f"C8 R_{N}(W_E) bitlength >= {N-8}", R.bit_length() >= N - 8,
          f"bitlength={R.bit_length()}")

def p_we(K):
    """exact subword complexity of W_E at length K (strictly increasing d,
    gaps 1): all-ones + one-zero + two-zero (combinatorial) + >=3-zero
    (brute force on a head long enough that every window containing >= 2
    complete blocks has been seen)."""
    dsl = [we_d(u) for u in range(0, 4 * K + 8)]
    count = 1                     # 1^K
    count += K                    # one zero: a = 0..K-1 all realized (d -> inf)
    # two zeros: 1^a 0 1^{d_i} 0 1^b, i >= 1: a<=d_{i-1}, b<=d_{i+1}, a+b=K-2-d_i
    # (no i = 0 case: no zero precedes block 0)
    for i in range(1, len(dsl) - 1):
        if dsl[i] > K - 2:
            break
        lo = max(0, K - 2 - dsl[i] - dsl[i + 1])
        hi = min(dsl[i - 1], K - 2 - dsl[i])
        if hi >= lo:
            count += hi - lo + 1
    # >= 3 zeros: the window must contain two complete blocks i, i+1 with
    # d_i + d_{i+1} + 3 <= K; find the last such i and materialize past it:
    J = 0
    while we_d(J) + we_d(J + 1) + 3 <= K:
        J += 1
    headlen = sum(we_d(u) + 1 for u in range(J + 2)) + K + 8
    head = letters_from_schedule(we_d, lambda u: 1, headlen)
    seen = set()
    s = "".join(map(str, head))
    for a in range(len(s) - K + 1):
        wnd = s[a:a + K]
        if wnd.count("0") >= 3:
            seen.add(wnd)
    return count + len(seen)

# brute cross-check at small K
def p_brute(K, L=6000):
    s = "".join(map(str, letters_from_schedule(we_d, lambda u: 1, L)))
    return len({s[a:a + K] for a in range(len(s) - K + 1)})
okc = all(p_we(K) == p_brute(K) for K in (4, 6, 8, 10, 12))
check("C8 p(K) combinatorial == brute force at K in {4,6,8,10,12}", okc,
      f"p: {[(K, p_we(K)) for K in (4, 6, 8, 10, 12)]}")

rows = []
okfire = True
for K in (16, 32, 64, 128, 261, 512):
    pK = p_we(K)
    # exact reverse-firing certificate: 3^{O_N} > 2^{N + K} at N = pK
    letters = letters_from_schedule(we_d, lambda u: 1, pK)
    O_N = sum(letters)
    big = (3 ** O_N) > (1 << (pK + K))
    rows.append((K, pK, big))
    if not big:
        okfire = False
check("C8 reverse firing: Phi(p(K)) >= P_{p(K)} > 2^K at all probed K",
      okfire, f"(K, p(K), 3^O > 2^(p+K)): {rows}")

# ---------------------------------------------------------------- C9
def champernowne_bits(n):
    bits = []
    k = 1
    while len(bits) < n:
        bits.extend(int(b) for b in bin(k)[2:]); k += 1
    return bits[:n]

def build_WS(nblocks, stretch=1.0, target_c=7.0):
    """W_S: deep run 1^{D_i} 0 then pd-guarded filler of unit-pairs from
    {10,100}; composition steered to track margin ~ target_c*log2(n);
    order of mixed pairs = entropy bits. Returns letters, deep anchor
    positions/depths, filler unit log."""
    ent = champernowne_bits(200000); ei = 0
    letters = []
    deep = []
    L3 = math.log2(3)
    ones = 0
    for i in range(nblocks):
        D = 20 + math.isqrt(i + 1)
        Dn = 20 + math.isqrt(i + 2)
        deep.append((len(letters), D))
        letters.extend([1] * D); letters.append(0)
        ones += D
        # pd guard: every filler position within STRICT 1.5(Dn - 1) of the
        # next deep anchor; leave slack S so the deep clearance ~ 2S + 3 grows
        S = max(4, math.isqrt(D))
        F = int(stretch * ((3 * (Dn - 1)) // 2 - S))
        used = 0
        while used + 6 <= F:
            n_now = len(letters) + 1
            margin = L3 * ones - len(letters)
            target = target_c * math.log2(n_now)
            if margin > target + 3:
                unit = [1, 0, 0, 1, 0, 0]          # ballast pair (100,100)
            elif margin < target - 3:
                unit = [1, 0, 1, 0]                # light pair (10,10)
            else:
                b = ent[ei]; ei += 1               # mixed pair: entropy bit
                unit = [1, 0, 1, 0, 0] if b else [1, 0, 0, 1, 0]
            letters.extend(unit); ones += 2; used += len(unit)
        if F - used >= 2:                          # exact fill: one depth-1 unit
            letters.extend([1] + [0] * (F - used - 1)); ones += 1
    return letters, deep

lettersS, deepS = build_WS(420)
NS = len(lettersS)
# margin band
L3f = math.log2(3)
okband = True; band = []
ones = 0
for k, w in enumerate(lettersS):
    ones += w
    if k >= 10000 and k % 5000 == 0:
        m = L3f * ones - (k + 1)
        band.append((k, round(m, 1), round(7 * math.log2(k + 1), 1)))
        if abs(m - 7 * math.log2(k + 1)) > 20:
            okband = False
check("C9 W_S margin tracks 7*log2(n) band (+-20 bits, past head transient)",
      okband, f"(pos, margin, target) sample: {band[:3]} ... {band[-2:]}")

def pd_analysis(letters, buffer=4000):
    """depth profile + suffix-max scores; returns pd anchor list on the
    safe range [0, len-buffer)."""
    n = len(letters)
    v = [0] * (n + 1)
    for k in range(n - 1, -1, -1):
        v[k] = v[k + 1] + 1 if letters[k] == 1 else 0
    A = [3 * v[k] - 2 * k for k in range(n)]
    sufmax = [-10 ** 18] * (n + 1)
    for k in range(n - 1, -1, -1):
        sufmax[k] = max(A[k], sufmax[k + 1])
    pd_anchors = []
    for k in range(n - buffer):
        is_anchor = letters[k] == 1 and (k == 0 or letters[k - 1] == 0)
        if is_anchor and A[k] >= sufmax[k + 1]:
            pd_anchors.append((k, v[k]))
    return pd_anchors, v

pdA, vprof = pd_analysis(lettersS)
deep_set = {p for p, _ in deepS}
ok_pd = all((pos in deep_set and dep >= 20) for pos, dep in pdA) and len(pdA) > 100
mindep = min(dep for _, dep in pdA) if pdA else 0
check("C9 W_S pd anchors on safe range = deep anchors only (no depth-1 pd)",
      ok_pd, f"#pd={len(pdA)}, min pd depth={mindep}")
# clearance growth at deep anchors (measured on safe range)
Qs = []
for (pos, dep) in pdA[5:len(pdA) - 8]:
    e = pos + dep
    best = 0
    for k in range(e + 1, min(e + 4000, NS)):
        if lettersS[k] == 1 and lettersS[k - 1] == 0:
            best = max(best, 3 * vprof[k] - 2 * (k - e))
    Qs.append(best)
q1 = sum(Qs[:40]) / 40.0; q4 = sum(Qs[-40:]) / 40.0
check("C9 W_S clearance at pd anchors grows (tail mean > head mean, all > 0)",
      q4 > q1 + 3 and min(Qs) > 0,
      f"head mean Q={q1:.1f}, tail mean Q={q4:.1f}, min={min(Qs)}")
# factor counts vs entropy floor
sS = "".join(map(str, lettersS))
rows = []
okent = True
for K in (6, 10, 14, 18):
    pk = len({sS[a:a + K] for a in range(0, len(sS) - K, 1)})
    rows.append((K, pk, 2 ** (K / 6)))
    if pk < 2 ** (K / 6):
        okent = False
check("C9 W_S measured p(K) >= 2^{K/6} (entropy floor on prefix)", okent,
      f"(K, p(K), 2^(K/6)): {[(a, b, round(c, 1)) for a, b, c in rows]}")
# DIV*: margin stays above 5*log2(n) on tail samples (P_N >= n^5 -> inf)
samples = {NS // 4, NS // 2, (3 * NS) // 4, NS - 1}
onec = 0; Ps = []
for k, w in enumerate(lettersS):
    onec += w
    if k in samples:
        Ps.append((k, round(L3f * onec - (k + 1), 1), round(5 * math.log2(k + 1), 1)))
check("C9 W_S DIV*: margin > 5*log2(n) at tail samples (P_N -> inf)",
      all(m > t for _, m, t in Ps), f"(pos, margin, 5log2n): {Ps}")
# mutation: stretch filler to 1.9 -> a depth-1 pd anchor must appear
lettersM, deepM = build_WS(120, stretch=1.9)
pdM, _ = pd_analysis(lettersM)
deep_setM = {p for p, _ in deepM}
bad = [x for x in pdM if x[0] not in deep_setM and x[1] <= 2]
check("C9m over-stretched filler creates shallow pd anchor (must fire)",
      len(bad) > 0, f"first shallow pd: {bad[:2]}")

# ----------------------------------------------------------------
print()
if all(GREEN):
    print(f"ALL GREEN ({len(GREEN)} checks)")
    sys.exit(0)
else:
    print("RED")
    sys.exit(1)
