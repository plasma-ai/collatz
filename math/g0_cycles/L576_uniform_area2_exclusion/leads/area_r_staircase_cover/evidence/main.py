"""2.4 CONVERGE — new work: does the staircase cover generalize from area 2 to area r?

The repaired L576 bridge is the r = 2 instance of a pattern whose r = 1 instance
is L372's area-1 shell.  The three shifts T2=(0,0), X2=(1,0), H2=(1,1) are the
DECREASING 0/1 VECTORS of length 2; for r defects there are r+1 of them,
u^(k) = (1^k 0^{r-k}).  This script tests the generalization derived in
`area_r_staircase.md`:

  * cover conditions: some gap g_k = s_{k+1} - s_k (g_0 := s_1) is >= q' + Q + C,
    or the top shift k = r fires (spread s_r - s_1 <= q - q' - Q - C when
    V_1 <= p'-2, else s_r <= q - Q - C);
  * Cond_r(j) : q_j - r q_{j-1} >= (r+1) log3 q_{j+1} + (r+1) log3 49;
  * size constants UNCHANGED from r = 2: max excess 1 + (4/15)ell (shift k=0 and
    the intermediate shifts) against slack C - L, and (R) for the rest;
  * witnesses: W3 fires unconditionally for every shift k >= 1; the k = 0 frame
    uses W2 (odd tie count) or W4.

Checks performed:
  1. the balanced-word fact the W4 generalization needs: no "1,1" factor in any
     standard word (so V-ties are at most 2-fold and the e=1 count is 0);
  2. Cond_r exactly, at every level, for r = 2,3,4,5;
  3. r = 3 at j = 7: EXHAUSTIVE cover check over all interior seam triples and
     both signs of d_1;
  4. r = 3 certificate + witness + collapse identity + no-hit check on
     adversarial families and samples at j = 7 and j = 9;
  5. r = 3 EXHAUSTIVE hit search at j = 4,5,6 (levels where Cond_3 fails) --
     the control that says whether area 3 has hits at all.
"""

from __future__ import annotations

import itertools
import random
from decimal import Decimal, getcontext

getcontext().prec = 200

x = Decimal(3).ln() / Decimal(2).ln()
CF: list[int] = []
for _ in range(18):
    a = int(x)
    CF.append(a)
    x = 1 / (x - a)
Q_ = [1, 1]
P_ = [1, 2]
for k in range(2, 18):
    Q_.append(CF[k] * Q_[k - 1] + Q_[k - 2])
    P_.append(CF[k] * P_[k - 1] + P_[k - 2])


def standard_word(j: int) -> list[int]:
    w = {0: [1], 1: [2]}
    for k in range(2, j + 1):
        w[k] = w[k - 1] * CF[k] + w[k - 2]
    return w[j]


def heights_of(letters: list[int]) -> list[int]:
    h = [0]
    for e in letters:
        h.append(h[-1] + e)
    return h


print("2.4")
print("# Area-r staircase cover: derivation checks")
print()

# ---------------------------------------------------------------- (1) no "11"
print("## 1. Balanced-word fact: the letter 1 is never doubled")
bad = []
for j in range(2, 14):
    w = standard_word(j)
    ones = sum(1 for e in w if e == 1)
    doubled = any(w[i] == 1 and w[i + 1] == 1 for i in range(len(w) - 1))
    cyclic = w[-1] == 1 and w[0] == 1
    print(
        f"  j={j:2d} q={len(w):7d} #1s={ones:7d} freq={ones/len(w):.4f} "
        f"has '11' factor={doubled} cyclic '11'={cyclic}"
    )
    if doubled or cyclic:
        bad.append(j)
print(f"  -> no doubled 1 anywhere: {not bad}   (frequency of 1s is 2q-p over q < 1/2,")
print("     and a balanced word with minority frequency < 1/2 cannot double it)")
print()

# ------------------------------------------------------------------- (2) Cond_r
print("## 2. Cond_r(j): q_j - r q_{j-1} >= (r+1) log3 q_{j+1} + (r+1) log3 49")
print("   exact form: 3^(q_j - r q_{j-1}) >= 49^(r+1) * q_{j+1}^(r+1)")
for r in (2, 3, 4, 5):
    holds = []
    for j in range(4, 15):
        lhs_exp = Q_[j] - r * Q_[j - 1]
        ok = lhs_exp >= 0 and 3**lhs_exp >= 49 ** (r + 1) * Q_[j + 1] ** (r + 1)
        if ok:
            holds.append(j)
    print(f"  r={r}: holds at j = {holds}   (a_j = "
          f"{[CF[j] for j in holds]})")
print()

# ------------------------------------------------- the generalized certificate
def area_r_certificate(j: int, seams: tuple[int, ...], signs: tuple[int, ...],
                       ctx: dict, full: bool = True) -> dict:
    """Independent implementation of the generalized staircase certificate."""
    q, p, D = ctx["q"], ctx["p"], ctx["D"]
    qp, pp, qn = ctx["qp"], ctx["pp"], ctx["q_next"]
    hs = ctx["heights"]
    r = len(seams)
    V = [hs[s] - (1 if d == -1 else 0) for s, d in zip(seams, signs)]
    out: dict = {"seams": seams, "signs": signs}

    # Lemma AC system, generalized: k=0 Wronskian + r defect monomials
    U = ctx["Dp"]
    sgnU = 1 if U > 0 else -1
    system = [((-1) ** j, 1, p + pp - 2, 1)]
    for m in range(r):
        system.append((signs[m] * sgnU, abs(U), V[m], q - seams[m]))

    # cover: which shifts fire
    def pred(e: int) -> bool:
        return e >= 0 and 3**e >= 49 * qn

    gaps = [seams[0]] + [seams[m + 1] - seams[m] for m in range(r - 1)]
    fired: list[int] = []
    for k in range(r):                     # shifts k = 0 .. r-1 : gap condition
        if pred(gaps[k] - (qp if k > 0 else 0) - (0 if k > 0 else 0)):
            pass
    # k = 0 : s_1 >= q' + Q + C   (base q+q'-s_1)
    if pred(seams[0] - qp):
        fired.append(0)
    # k = 1..r-1 : gap g_k >= q' + Q + C  (base q+q'-g_k)
    for k in range(1, r):
        if pred(gaps[k] - qp):
            fired.append(k)
    # k = r : spread / top conditions
    if V[0] <= pp - 2 and pred(q - qp - (seams[-1] - seams[0])):
        fired.append(r)
    if V[0] >= pp - 1 and pred(q - seams[-1]):
        fired.append(r)
    out["fired"] = sorted(set(fired))
    out["cover_nonempty"] = bool(fired)
    if not full or not fired:
        return out

    k = out["fired"][-1] if r in out["fired"] else out["fired"][0]
    u = [0] + [1] * k + [0] * (r - k)
    lam = min(al + u[i] * p for i, (_, _, al, _) in enumerate(system))
    mu = min(be - u[i] * q for i, (_, _, _, be) in enumerate(system))
    Cp = 0
    mons = []
    ez = fz = []
    es, fs = [], []
    for i, (s, N, al, be) in enumerate(system):
        e = al + u[i] * p - lam
        f = be - u[i] * q - mu
        es.append(e)
        fs.append(f)
        mons.append(N * 2**e * 3**f)
        Cp += s * N * 2**e * 3**f
    out["shift"] = k
    out["e_f_nonneg"] = all(e >= 0 for e in es) and all(f >= 0 for f in fs)
    out["size_ok"] = all(4 * m <= D for m in mons)
    out["Cp_nonzero"] = Cp != 0
    out["Cp_small"] = abs(Cp) < D
    # witness bookkeeping
    n_fzero = sum(1 for f in fs if f == 0)
    n_ezero = sum(1 for e in es if e == 0)
    n_eone = sum(1 for e in es if e == 1)
    out["witness"] = (
        "W3" if n_fzero == 1 else
        "W2" if n_ezero % 2 == 1 else
        "W4" if (n_eone % 2 == 0 and n_ezero == 2) else
        "NONE"
    )
    out["n_fzero"], out["n_ezero"], out["n_eone"] = n_fzero, n_ezero, n_eone
    # rho and the collapse identity
    rho_w = ctx["rho_j"] + sum(
        signs[m] * 2 ** V[m] * 3 ** (q - 1 - seams[m]) for m in range(r)
    )
    C_AC = sum(s * N * 2**al * 3**be for (s, N, al, be) in system)
    out["collapse_ok"] = (3 * U * rho_w - C_AC) % D == 0
    out["divides"] = rho_w % D == 0
    lhs = Cp * (2**lam if lam >= 0 else 1) * (3**mu if mu >= 0 else 1)
    rhs = 3 * U * rho_w * (1 if lam >= 0 else 2 ** (-lam)) * (1 if mu >= 0 else 3 ** (-mu))
    out["unit_chain_ok"] = (lhs - rhs) % D == 0
    return out


def rho_recursive(j: int) -> int:
    r = {0: 1, 1: 1}
    for k in range(2, j + 1):
        a, qpp, pp = CF[k], Q_[k - 2], P_[k - 1]
        S = sum(3 ** ((a - 1 - t) * Q_[k - 1]) * 2 ** (t * pp) for t in range(a))
        r[k] = 3**qpp * S * r[k - 1] + 2 ** (a * pp) * r[k - 2]
    return r[j]


def ctx_for(j: int) -> dict:
    letters = standard_word(j)
    return {
        "q": Q_[j], "p": P_[j], "qp": Q_[j - 1], "pp": P_[j - 1],
        "q_next": Q_[j + 1], "a_j": CF[j],
        "D": abs(2 ** P_[j] - 3 ** Q_[j]),
        "Dp": 2 ** P_[j - 1] - 3 ** Q_[j - 1],
        "letters": letters, "heights": heights_of(letters),
        "rho_j": rho_recursive(j),
    }


# ------------------------------------- (3) exhaustive r=3 cover check at j = 7
print("## 3. r = 3 at j = 7: exhaustive cover over interior seam triples")
ctx7 = ctx_for(7)
q7, qp7, pp7 = ctx7["q"], ctx7["qp"], ctx7["pp"]
hs7 = ctx7["heights"]
qn7 = ctx7["q_next"]
thr = 0
while 3**thr < 49 * qn7:
    thr += 1
print(f"  q=%d q'=%d p'=%d q_next=%d ; ceil(Q+C) threshold exponent = %d"
      % (q7, qp7, pp7, qn7, thr))
uncovered = 0
total = 0
for s1, s2, s3 in itertools.combinations(range(1, q7), 3):
    total += 1
    g0, g1, g2 = s1, s2 - s1, s3 - s2
    hit = (g0 - qp7 >= thr) or (g1 - qp7 >= thr) or (g2 - qp7 >= thr)
    if not hit:
        for d1 in (1, -1):
            V1 = hs7[s1] - (1 if d1 == -1 else 0)
            if V1 <= pp7 - 2:
                ok = (q7 - qp7 - (s3 - s1)) >= thr
            else:
                ok = (q7 - s3) >= thr
            if not ok:
                uncovered += 1
print(f"  interior triples = {total}; uncovered (over both d_1) = {uncovered}")
print()

# ------------------- (4) r=3 certificate + witness + no-hit at j = 7 and j = 9
print("## 4. r = 3 certificate/witness/collapse on adversarial families + samples")
for j in (7, 9):
    ctx = ctx_for(j)
    q, qp = ctx["q"], ctx["qp"]
    rng = random.Random(4000 + j)
    picks = []
    # consecutive triples (the W4 tie family), all sign patterns
    for base in sorted({1, 2, qp // 2, qp, qp + 1, q // 2, q - 5, q - 4}):
        if 1 <= base and base + 2 <= q - 1:
            for sg in itertools.product((1, -1), repeat=3):
                picks.append(((base, base + 1, base + 2), sg))
    # top-heavy triples
    for base in sorted({q - 6, q - 5, q - 4}):
        for sg in itertools.product((1, -1), repeat=3):
            picks.append(((base, base + 1, q - 1), sg))
    # wide straddles and random triples
    for _ in range(120):
        s = tuple(sorted(rng.sample(range(1, q), 3)))
        if len(set(s)) == 3:
            picks.append((s, tuple(rng.choice((1, -1)) for _ in range(3))))
    agg = {"cover_nonempty": 0, "size_ok": 0, "Cp_nonzero": 0, "Cp_small": 0,
           "unit_chain_ok": 0, "collapse_ok": 0, "e_f_nonneg": 0, "divides": 0}
    wit: dict[str, int] = {}
    fails = []
    for seams, signs in picks:
        r = area_r_certificate(j, seams, signs, ctx)
        for k in agg:
            if r.get(k):
                agg[k] += 1
        wit[r.get("witness", "-")] = wit.get(r.get("witness", "-"), 0) + 1
        for k in ("cover_nonempty", "size_ok", "Cp_nonzero", "Cp_small",
                  "unit_chain_ok", "collapse_ok", "e_f_nonneg"):
            if not r.get(k):
                fails.append((k, seams, signs, r.get("fired"), r.get("witness")))
        if r.get("divides"):
            fails.append(("DIVIDES", seams, signs, r.get("fired"), None))
    n = len(picks)
    print(f"  j={j} a_j={ctx['a_j']} configs={n}: " +
          ", ".join(f"{k}={v}/{n}" for k, v in agg.items()))
    print(f"     witnesses: {wit}")
    print(f"     failures: {len(fails)}" + (f"  first={fails[:4]}" if fails else ""))
print()

# --------------------- (5) exhaustive r=3 hit search where Cond_3 fails
print("## 5. r = 3 exhaustive hit search at j = 4,5,6 (Cond_3 false there)")
for j in (4, 5, 6):
    ctx = ctx_for(j)
    q, D = ctx["q"], ctx["D"]
    letters, hs = ctx["letters"], ctx["heights"]
    rho0 = ctx["rho_j"] % D
    pow3 = [pow(3, q - 1 - m, D) for m in range(q)]
    pow2 = [pow(2, hs[m], D) for m in range(q)]
    inv2 = pow(2, -1, D)
    hits = []
    total = 0
    for combo in itertools.combinations(range(1, q + 1), 3):
        for signs in itertools.product((1, -1), repeat=3):
            total += 1
            delta = 0
            wrap_d = None
            for s, d in zip(combo, signs):
                if s == q:
                    wrap_d = d
                else:
                    delta = (delta + pow3[s] * pow2[s] * (1 if d == 1 else -inv2)) % D
            if wrap_d is None:
                val = (rho0 + delta) % D
            else:
                shift = inv2 if wrap_d == 1 else 2
                val = (pow3[0] + shift * ((rho0 - pow3[0] + delta) % D)) % D
            if val == 0:
                w = list(letters)
                for s, d in zip(combo, signs):
                    w[(s - 1) % q] += d
                    w[s % q] -= d
                hits.append((combo, signs, min(w), all(e >= 1 for e in w)))
    lv = [h for h in hits if h[3]]
    print(f"  j={j} q={q} configs={total} hits={len(hits)} letter_valid_hits={len(lv)}")
    for h in hits[:6]:
        print(f"      hit seams={h[0]} signs={h[1]} min_letter={h[2]} valid={h[3]}")
print()
print("DONE")
