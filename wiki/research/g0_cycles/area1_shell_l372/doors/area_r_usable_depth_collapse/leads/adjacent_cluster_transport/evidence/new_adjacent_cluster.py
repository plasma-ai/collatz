"""The adjacent-cluster transport lemma.

Observation the candidate mixed rung (Theorem M21-X) makes visible: the
mixed 2+1 rung's decisive step -- adjacent defect terms coalesce into ONE
carry monomial before the Wronskian is applied -- is not special to the 2+1
pair.  Any defect cluster supported on CONSECUTIVE heights E_r..E_{r+k}
coalesces, because the k+1 increments share a common 2-power and a common
3-power:

    rho(w') - rho(s_j) = eta * c * 2^V 3^B,
    c an explicit integer determined by the sign pattern and the local letters,
    V = min 2-exponent, B = q - r - k - 1 = min 3-exponent.

At width three (k = 2) the T/H transport of Theorem M21-X then closes the
site verbatim provided
    (i)  c is stripped of 2s and 3s (c odd, 3 nmid c) -- always possible if c!=0,
    (ii) |c| * |D_{j-1}| < 3^{q_{j-1}}   (the proof's (3) with 13 -> |c|),
and the A-V >= 1 / (V) / frame legs hold exactly as before.

Since |D_{j-1}| < (4/5) 3^{q_{j-1}}/q_j by L372(S), (ii) is implied by
|c| < (5/4) q_j.  Wider clusters (k >= 3) break the transport's constants
(q - B = r + 3 and V <= E_r + 2 fail on exact letter-valid witnesses), so
no closure is claimed beyond k = 2; arbitrary width is unproved, not
refuted.

This script proves the coalescence and the budget for the area-3
three-consecutive-unit stratum -- the door's remaining three-distinct-unit
component, restricted to adjacent support -- at every sign pattern and every
local letter pattern, and checks the exclusion by direct perturbed-word rho
and by the coalesced formula at the levels its loops actually enter
(j = 3..8; levels j >= 9 are covered by the envelope program only).
"""

CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]
CONV, hm1, km1, h, k = [], 1, 0, CF[0], 1
CONV.append((h, k))
for a in CF[1:]:
    h, hm1 = a * h + hm1, h
    k, km1 = a * k + km1, k
    CONV.append((h, k))
WD = {0: [1], 1: [2]}
for j in range(2, 15):
    WD[j] = WD[j - 1] * CF[j] + WD[j - 2]


def rho(w):
    acc, t = 0, 1
    for e in w:
        acc = 3 * acc + t
        t <<= e
    return acc


def strip(c):
    """Return (c_odd_prime_to_3, v2, v3)."""
    v2 = v3 = 0
    while c % 2 == 0:
        c //= 2
        v2 += 1
    while c % 3 == 0:
        c //= 3
        v3 += 1
    return c, v2, v3


print("--- coalesced coefficients: 3 consecutive unit moves, by (signs, e_r, e_{r+1}) ---")
seen = {}
for s0 in (1, -1):
    for s1 in (1, -1):
        for s2 in (1, -1):
            for er in (1, 2):
                for er1 in (1, 2):
                    # increments in units of 2^{E_r-1} 3^{q-r-3}:
                    #   seam r+i moves height E_{r+i} = E_r + (partial letters)
                    #   sigma=+1: +2^{E}   sigma=-1: -2^{E-1}
                    h0, h1, h2 = 0, er, er + er1          # E_{r+i} - E_r
                    t0 = (2 ** (h0 + 1) if s0 > 0 else -2 ** h0) * 9
                    t1 = (2 ** (h1 + 1) if s1 > 0 else -2 ** h1) * 3
                    t2 = (2 ** (h2 + 1) if s2 > 0 else -2 ** h2)
                    c = t0 + t1 + t2
                    key = (s0, s1, s2, er, er1)
                    seen[key] = c
                    cs, v2, v3 = strip(c) if c else (0, 0, 0)
                    print(f"  signs={s0:+d}{s1:+d}{s2:+d} (e_r,e_r1)=({er},{er1})"
                          f"  c={c:6d} -> stripped {cs:+5d} * 2^{v2} 3^{v3}")
mx = max(abs(v) for v in seen.values())
print(f"\n  max |c| over all 32 (sign, letter) cases = {mx}; "
      f"budget |c| < (5/4)q_j is met for q_j > {4*mx//5}")
print(f"  every c is nonzero: {all(v != 0 for v in seen.values())}")

print("\n--- exclusion for letter-valid adjacent unit triples, per level ---")
tot = totT = totH = bad_direct = bad_budget = bad_size = 0
fail_levels = set()
for j in range(3, 14):
    if j >= 9:
        # the direct perturbed-word rho leg is O(q^2) big-int work per level;
        # j >= 9 is certified by the per-level envelope closure
        # (new_cluster_envelope.py), never by this per-site leg
        break
    lvl_snapshot = (bad_direct, bad_budget, bad_size)
    p, q = CONV[j]
    pp, qp = CONV[j - 1]
    qn = CONV[j + 1][1]
    word = WD[j]
    hts = [0] * q
    for i in range(1, q):
        hts[i] = hts[i - 1] + word[i - 1]
    D = (1 << p) - 3 ** q
    M = abs(D)
    U = (1 << pp) - 3 ** qp
    A = p + pp - 2
    acc, e = 1, 0
    while acc < qn:
        acc *= 3
        e += 1
    thr = qp + 4 + e
    rho_j = rho(word)
    n = nT = nH = 0
    for r in range(1, q - 2):                    # interior support only
        for s0 in (1, -1):
            for s1 in (1, -1):
                for s2 in (1, -1):
                    z = list(word)
                    z[r - 1] += s0
                    z[r] += s1 - s0
                    z[r + 1] += s2 - s1
                    z[r + 2] -= s2
                    if min(z) < 1:
                        continue
                    n += 1
                    c = seen[(s0, s1, s2, word[r], word[r + 1])]
                    cs, v2, v3 = strip(c)
                    V = hts[r] - 1 + v2
                    B = q - r - 3 + v3
                    eta = 1 if cs > 0 else -1
                    # 1. the coalescence identity, literally
                    if rho(z) - rho_j != eta * abs(cs) * (1 << V) * 3 ** B:
                        bad_direct += 1
                    # 2. the coefficient budget (proof's (3) with 13 -> |cs|)
                    if not abs(cs) * abs(U) < 3 ** qp:
                        bad_budget += 1
                    # 3. the T/H certificate, exact
                    if r >= thr:
                        nT += 1
                        C = ((-1) ** j) * (1 << (A - V)) + eta * abs(cs) * U * 3 ** B
                        bound = (1 << (A - V)) + abs(cs) * abs(U) * 3 ** B
                    else:
                        nH += 1
                        lam = min(A, V + p)
                        C = (((-1) ** j) * (1 << (A - lam)) * 3 ** (q - B)
                             + eta * abs(cs) * U * (1 << (V + p - lam)))
                        bound = ((1 << (A - lam)) * 3 ** (q - B)
                                 + abs(cs) * abs(U) * (1 << (V + p - lam)))
                    if not (A - V >= 1 and C != 0 and bound < M and rho(z) % M != 0):
                        bad_size += 1
    tot += n
    totT += nT
    totH += nH
    if (bad_direct, bad_budget, bad_size) != lvl_snapshot:
        fail_levels.add(j)
    print(f"  j={j:2d} q={q:6d} letter-valid adjacent triples={n:6d} "
          f"(T={nT:6d} H={nH:6d})  identity_fail={bad_direct} "
          f"budget_fail={bad_budget} certificate_fail={bad_size}")
    if j == 8:
        print("      (direct perturbed-word rho used at every site through j=8)")

print(f"\nTOTAL adjacent unit triples certified: {tot} (T={totT}, H={totH})")
print(f"identity failures={bad_direct}  budget failures={bad_budget}  "
      f"certificate failures={bad_size}")
print(f"failure levels: {sorted(fail_levels)} "
      f"(the lemma claims j >= 7 analytic + j = 5; j in {{3,4,6}} is the "
      f"exact-table base it does not claim)")
scoped_ok = bad_direct == 0 and fail_levels <= {3, 4, 6}
print("VERDICT:", "ALL CLOSED IN CLAIMED SCOPE" if scoped_ok
      else "FAILURES IN CLAIMED SCOPE")
raise SystemExit(0 if scoped_ok else 1)
