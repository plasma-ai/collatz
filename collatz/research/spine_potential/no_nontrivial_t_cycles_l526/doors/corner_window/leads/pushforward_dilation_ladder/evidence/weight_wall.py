#!/usr/bin/env python3
"""CONVERGE attack leg: evidence for the WEIGHT-AGNOSTIC WALL (Theorem W).

ATTACK walled the *bare block-dilation / cyclic-covariance* class and dismissed
the carry bit-recursions as an escape by prose ("they are the parity-vector
recursion, priced by padic_depth_wall").  This engine supports the strictly
stronger statement that closes that gap by proof instead:

  Theorem W.  Enlarge the class by the FULL carry bit-recursion algebra (both
  the top-bit and bottom-bit splits, hence L59's unipotent transfer identity and
  the 2-3 shuffle relation they generate).  Every relation in the enlarged class
  still holds when the character weight w_eta(3^i 2^j) = e_N(eta 3^i 2^j) is
  replaced by an ARBITRARY weight w : N^2 -> R, with frequency dilation by 2
  and 3 implemented as the shift operators D2, D3.  Hence no relation in the
  enlarged class implies emptiness of the corner demand.

and names the exact currency an escape must pay:

  Corollary.  The only property of w_eta not shared by an arbitrary weight is
  character additivity, w(m)w(m') = "w(m+m')" -- equivalently, that the carry
  value rho(q) is a single integer.  A separating instrument must therefore
  consume the literal base 3, not merely "an odd base": it must distinguish
  2^A - 3^K from 2^A - m^K.  The witness is a real arithmetic system, not an
  artificial function replacement: the m=5 rig at cell (A,K)=(5,2), where
  Delta = 2^5 - 5^2 = 7 and the demand is INHABITED by the genuine 5n+1 cycle
  1 -> 3 -> 8 -> 4 -> 2 -> 1.

Standard library only, exact integer / exact rational arithmetic, no floats in
any verdict path.  Exits 0 only if every check passes AND every control fires.
"""

from __future__ import annotations

import random
from collections import Counter
from fractions import Fraction
from itertools import combinations, product

FAIL: list[str] = []
FIRED: dict[str, bool] = {}


def check(label: str, ok: bool, detail: str = "") -> None:
    if not ok:
        FAIL.append(label)
    print(f"[{'PASS' if ok else 'FAIL'}] {label}" + (f" :: {detail}" if detail else ""))


# ------------------------------------------------------------------ weights --
# A weight is a dict-backed function on formal monomials (i,j) <-> 3^i 2^j.
# D2 w (i,j) = w(i, j+1)   [monomial times 2]
# D3 w (i,j) = w(i+1, j)   [monomial times 3]


def D2(w):
    return lambda i, j: w(i, j + 1)


def D3(w):
    return lambda i, j: w(i + 1, j)


def F(a: int, k: int, w) -> object:
    """F_{a,k}[w] = sum over 0<=q_1<...<q_k<a of prod_i w(k-i, q_i)."""
    if k < 0 or k > a:
        return 0
    if k == 0:
        return 1
    total = 0
    for q in combinations(range(a), k):
        term = 1
        for i, qi in enumerate(q, start=1):
            term = term * w(k - i, qi)
        total = total + term
    return total


def random_weight(rng, ring="Z"):
    """An ARBITRARY weight: unrelated values on each monomial, memoized."""
    table: dict[tuple[int, int], object] = {}

    def w(i, j):
        if (i, j) not in table:
            table[(i, j)] = (rng.randrange(-40, 41) if ring == "Z"
                             else Fraction(rng.randrange(-40, 41), rng.randrange(1, 12)))
        return table[(i, j)]

    return w


# ------------------------------- 1. the two bit-splits hold for ANY weight ---
print("=== 1. both carry bit-splits are WEIGHT-AGNOSTIC (Lemma A) ===")

rng = random.Random(20260731)
r3_ok = r2_ok = shuffle_ok = True
cases = 0
for trial in range(60):
    w = random_weight(rng, "Q" if trial % 2 else "Z")
    for a in range(1, 8):
        for k in range(0, a + 1):
            cases += 1
            # (R3) top-bit split:  F_{a,k}[w] = F_{a-1,k}[w] + w(0,a-1) F_{a-1,k-1}[D3 w]
            r3_ok &= F(a, k, w) == F(a - 1, k, w) + (
                w(0, a - 1) * F(a - 1, k - 1, D3(w)) if k >= 1 else 0)
            # (R2) bottom-bit split: F_{a,k}[w] = F_{a-1,k}[D2 w] + w(k-1,0) F_{a-1,k-1}[D2 w]
            r2_ok &= F(a, k, w) == F(a - 1, k, D2(w)) + (
                w(k - 1, 0) * F(a - 1, k - 1, D2(w)) if k >= 1 else 0)
    # (S) the 2-3 shuffle relation these two generate
    for a in range(1, 7):
        for k in range(1, a + 1):
            lhs = F(a, k, w) + w(0, a) * F(a, k - 1, D3(w))
            rhs = F(a, k, D2(w)) + w(k - 1, 0) * F(a, k - 1, D2(w))
            shuffle_ok &= lhs == rhs
check("(R3) top-bit split holds for arbitrary weights over Z and Q", r3_ok,
      f"{cases} (a,k,weight) instances")
check("(R2) bottom-bit split holds for arbitrary weights over Z and Q", r2_ok)
check("(S) 2-3 shuffle relation F_{a,k}[w]+w(0,a)F_{a,k-1}[D3 w] "
      "= F_{a,k}[D2 w]+w(k-1,0)F_{a,k-1}[D2 w] holds for arbitrary weights",
      shuffle_ok)

# CONTROL: the relations are FALSIFIABLE -- perturbing a shift must break them.
w = random_weight(rng)
mut1 = any(F(a, k, w) != F(a - 1, k, D3(w)) + w(0, a - 1) * F(a - 1, k - 1, D3(w))
           for a in range(2, 7) for k in range(1, a + 1))
mut2 = any(F(a, k, w) != F(a - 1, k, D2(w)) + w(k, 0) * F(a - 1, k - 1, D2(w))
           for a in range(2, 7) for k in range(1, a + 1))
mut3 = any(F(a, k, w) + w(0, a) * F(a, k - 1, D2(w))
           != F(a, k, D2(w)) + w(k - 1, 0) * F(a, k - 1, D2(w))
           for a in range(2, 7) for k in range(1, a + 1))
FIRED["mutated_D2_for_D3_in_R3"] = mut1
FIRED["mutated_phase_index_in_R2"] = mut2
FIRED["mutated_dilation_in_shuffle"] = mut3
check("CONTROL mutations FIRE: swapping D3->D2 in (R3), the phase index in (R2), "
      "and the 3-dilation in (S) each break the identity",
      mut1 and mut2 and mut3, f"{mut1},{mut2},{mut3}")

# ----------------------------- 2. character specialisation is the carry set --
print("\n=== 2. character specialisation reproduces the literal carry sums ===")


def carry(q: tuple[int, ...], base: int = 3) -> int:
    k = len(q)
    return sum(base ** (k - 1 - i) * 2 ** qi for i, qi in enumerate(q))


def carry_set(a: int, k: int, base: int = 3) -> tuple[int, ...]:
    return tuple(carry(q, base) for q in combinations(range(a), k))


def char_weight(eta: int, N: int, base: int = 3):
    """w_eta as an exact element of the group ring Z[Z/N]: track exponents."""
    return lambda i, j: Counter({(eta * base ** i * 2 ** j) % N: 1})


def cmul(x: Counter, y: Counter, N: int) -> Counter:
    out: Counter = Counter()
    for u, cu in x.items():
        for v, cv in y.items():
            out[(u + v) % N] += cu * cv
    return out


def Fchar(a: int, k: int, eta: int, N: int, base: int = 3) -> Counter:
    """F_{a,k}[w_eta] as an exact Z[Z/N] element (no floating point)."""
    if k == 0:
        return Counter({0: 1})
    out: Counter = Counter()
    for q in combinations(range(a), k):
        out[(eta * carry(q, base)) % N] += 1
    return out


spec_ok = True
for a, k, N in ((7, 3, 101), (9, 4, 431), (11, 4, 1967), (5, 2, 7)):
    for eta in range(N):
        got = Fchar(a, k, eta, N)
        want = Counter((eta * c) % N for c in carry_set(a, k))
        spec_ok &= got == want
check("w_eta specialisation of F_{a,k} is exactly the carry character sum, "
      "at every frequency of four moduli", spec_ok)

# (S) at the character specialisation, exactly in Z[Z/N] (verifies the corpus
# form: f_{a,k}(eta) + e(2^a eta) f_{a,k-1}(3eta)
#     = f_{a,k}(2eta) + e(3^{k-1} eta) f_{a,k-1}(2eta) ).
s_char_ok = True
for a, k, N in ((7, 3, 101), (9, 4, 431), (11, 4, 1967), (6, 3, 37)):
    for eta in range(N):
        lhs = Fchar(a, k, eta, N) + cmul(Counter({(eta * 2 ** a) % N: 1}),
                                         Fchar(a, k - 1, (3 * eta) % N, N), N)
        rhs = Fchar(a, k, (2 * eta) % N, N) + cmul(
            Counter({(eta * 3 ** (k - 1)) % N: 1}),
            Fchar(a, k - 1, (2 * eta) % N, N), N)
        s_char_ok &= lhs == rhs
check("(S) holds exactly in Z[Z/N] at every frequency, four moduli", s_char_ok)

# --------------------------------- 3. the m-rig counter-model (the witness) --
print("\n=== 3. m-rig counter-model: every generator holds, demand INHABITED ===")


def shortcut_cycle_exists(x: int, a: int, k: int, m: int) -> bool:
    cur, odd = x, 0
    for _ in range(a):
        if cur & 1:
            odd += 1
            cur = (m * cur + 1) // 2
        else:
            cur //= 2
    return cur == x and odd == k


M5_A, M5_K, M5_M = 5, 2, 5
d5 = 2 ** M5_A - M5_M ** M5_K
check("m=5 rig cell (A,K)=(5,2) has Delta = 2^5-5^2 = 7", d5 == 7, f"Delta={d5}")
hits5 = [q for q in combinations(range(M5_A), M5_K) if carry(q, M5_M) % d5 == 0]
check("m=5 rig demand at t=0 is INHABITED (the wall's counter-model witness)",
      len(hits5) >= 1,
      f"hits={hits5} rho={[carry(q, M5_M) for q in hits5]} (x=rho/Delta="
      f"{[carry(q, M5_M) // d5 for q in hits5]})")
check("that hit is a genuine 5n+1 shortcut cycle 1->3->8->4->2->1",
      shortcut_cycle_exists(1, M5_A, M5_K, M5_M))

# every structural generator of the enlarged class holds verbatim in the m-rig
def rig_generators_hold(a: int, k: int, m: int, nblocks: int) -> dict[str, bool]:
    N = abs(2 ** a - m ** k)
    if N == 1:
        return {"skipped": True}
    qa, ra = divmod(a, nblocks)
    qk, rk = divmod(k, nblocks)
    bl = [(qa + (i < ra), qk + (i < rk)) for i in range(nblocks)]
    pe = [sum(x for x, _ in bl[:i]) for i in range(nblocks)]
    qe = [sum(y for _, y in bl[i + 1:]) for i in range(nblocks)]
    u = [pow(2, pe[i], N) * pow(m, qe[i], N) % N for i in range(nblocks)]
    # F1 ladder + monodromy with m in place of 3
    ladder = all(u[(i + 1) % nblocks]
                 == u[i] * pow(2, bl[i][0], N)
                 * pow(pow(m, bl[(i + 1) % nblocks][1], N), -1, N) % N
                 for i in range(nblocks))
    mono = pow(2, a, N) == pow(m, k, N) % N
    # concatenation / product factorization
    Cs = [carry_set(x, y, m) for x, y in bl]
    off, run = [], 0
    for x, _ in bl:
        off.append(run)
        run += x
    concat = True
    for rows in product(*[tuple(combinations(range(x), y)) for x, y in bl]):
        g = tuple(o + q for o, r in zip(off, rows) for q in r)
        concat &= (sum(uu * carry(r, m) for uu, r in zip(u, rows)) % N
                   == carry(g, m) % N)
    # F3a pivot covariance of the complete oriented integrand
    direct: Counter = Counter()
    for vals in product(*Cs):
        direct[sum(uu * v for uu, v in zip(u, vals)) % N] += 1
    piv = nblocks - 1
    base = Counter({(-pow(u[piv], -1, N) * v) % N: c for v, c in direct.items()})
    cov = True
    for j in range(nblocks):
        obs = Counter({(-pow(u[j], -1, N) * v) % N: c for v, c in direct.items()})
        mu = u[piv] * pow(u[j], -1, N) % N
        cov &= obs == Counter({(mu * v) % N: c for v, c in base.items()})
    # (R2)/(R3)/(S) in the m-rig
    rec = True
    for aa in range(1, a + 1):
        for kk in range(1, min(k, aa) + 1):
            for eta in range(N):
                l3 = Fchar(aa, kk, eta, N, m)
                r3 = Fchar(aa - 1, kk, eta, N, m) + cmul(
                    Counter({(eta * 2 ** (aa - 1)) % N: 1}),
                    Fchar(aa - 1, kk - 1, (m * eta) % N, N, m), N)
                r2 = Fchar(aa - 1, kk, (2 * eta) % N, N, m) + cmul(
                    Counter({(eta * m ** (kk - 1)) % N: 1}),
                    Fchar(aa - 1, kk - 1, (2 * eta) % N, N, m), N)
                rec &= l3 == r3 and l3 == r2
    return {"ladder": ladder, "monodromy": mono, "concatenation": concat,
            "pivot_covariance": cov, "bit_recursions": rec,
            "demand_zero_count": direct[0], "modulus": N}


res5 = rig_generators_hold(5, 2, 5, 2)
check("m=5 rig at (5,2): ladder, monodromy, concatenation, pivot covariance and "
      "BOTH bit recursions all hold verbatim",
      all(res5[key] for key in ("ladder", "monodromy", "concatenation",
                                "pivot_covariance", "bit_recursions")),
      str({key: res5[key] for key in res5 if key != "demand_zero_count"}))
check("m=5 rig at (5,2): the two-block oriented demand is NONZERO at t=0, so a "
      "class derivation of emptiness would contradict a real cycle",
      res5["demand_zero_count"] > 0, f"N(0)={res5['demand_zero_count']}")
FIRED["m_rig_counter_model"] = res5["demand_zero_count"] > 0

# CONTROL: the same battery must DISCRIMINATE -- an m-rig cell that is EMPTY.
# The cell is SELECTED BY COMPUTATION, never assumed: the first attempt asserted
# emptiness of the 5-rig cell (7,3), which the scan below shows is inhabited.
empty5 = next((a, k) for a in range(3, 12) for k in range(1, a)
              if 2 ** a - 5 ** k > 1
              and not any(carry(q, 5) % (2 ** a - 5 ** k) == 0
                          for q in combinations(range(a), k)))
res5b = rig_generators_hold(empty5[0], empty5[1], 5, 2)
check(f"CONTROL m-rig discrimination: at the EMPTY 5-rig cell {empty5} every "
      "generator still holds but the demand is 0 (so the generators carry no "
      "emptiness content in either direction)",
      all(res5b[key] for key in ("ladder", "monodromy", "concatenation",
                                 "pivot_covariance", "bit_recursions"))
      and res5b["demand_zero_count"] == 0,
      f"cell={empty5} modulus={res5b['modulus']} N(0)={res5b['demand_zero_count']}")
FIRED["m_rig_empty_cell_discriminates"] = res5b["demand_zero_count"] == 0

# The SHARP counter-model: the 5-rig cell (7,3) carries a genuinely NONTRIVIAL
# cycle, not merely a repetition of the trivial one.  A class derivation of the
# L526 statement would therefore deny a cycle that demonstrably exists.
M7_A, M7_K = 7, 3
d7 = 2 ** M7_A - 5 ** M7_K
cyc7 = [x for x in range(1, 5 ** M7_K // d7 + 1, 2)
        if shortcut_cycle_exists(x, M7_A, M7_K, 5)]
check("SHARP counter-model: 5-rig cell (7,3), Delta = 2^7-5^3 = 3, carries "
      "genuinely NONTRIVIAL cycles (none is the trivial x=1 orbit)",
      d7 == 3 and len(cyc7) > 0 and 1 not in cyc7,
      f"Delta={d7} cycles={cyc7}")
res7 = rig_generators_hold(M7_A, M7_K, 5, 2)
gens7 = {key: res7[key] for key in ("ladder", "monodromy", "concatenation",
                                    "pivot_covariance", "bit_recursions")}
check("5-rig (7,3): every generator of the enlarged class holds verbatim while "
      "a NONTRIVIAL cycle exists -- the wall's strongest witness",
      all(gens7.values()) and res7["demand_zero_count"] > 0,
      f"generators={gens7} N(0)={res7['demand_zero_count']}")
FIRED["m_rig_nontrivial_cycle_witness"] = bool(cyc7) and 1 not in cyc7

# A wider m-rig scan: inhabited cells exist for several bases, so "reachable and
# empty" is a fact about the base 3, not about the structure.
scan = []
for m in (5, 7, 181):
    for a in range(2, 15):
        for k in range(1, a):
            n = 2 ** a - m ** k
            if n <= 0:
                continue
            if any(carry(q, m) % n == 0 for q in combinations(range(a), k)):
                scan.append((m, a, k, n))
check("m-rig scan: inhabited cells exist for bases other than 3 under the same "
      "cell relation", len(scan) >= 2, f"{scan[:8]}")

# ---------------------------------- 4. the currency: character additivity ----
print("\n=== 4. the currency an escape must pay ===")

# An arbitrary weight is NOT a character: the product of two weight values is
# unrelated to the weight of the monomial sum.  Exhibit the failure explicitly,
# and confirm that the character weight is exactly the additive one.
w = random_weight(rng)
addit_fails = any(w(0, 0) * w(0, 1) != w(0, 2) for _ in range(1))
N = 101
wc = char_weight(7, N)
addit_holds = cmul(wc(0, 0), wc(0, 1), N) == Counter({(7 * (1 + 2)) % N: 1})
check("arbitrary weights are NOT additive, character weights ARE: this single "
      "property is the entire gap between the enlarged class and a separating "
      "instrument", addit_fails and addit_holds)

# The separating consequence, if any, must therefore be FALSE in the 5-rig.
# Demonstrate the shape: emptiness of the 3-rig reachable cells vs the 5-rig.
three_hits = [(a, k) for a in range(2, 25) for k in range(1, a)
              if 2 ** a - 3 ** k > 0
              and 3 ** k // (2 ** a - 3 ** k) >= 1
              and any(carry(q, 3) % (2 ** a - 3 ** k) == 0
                      for q in combinations(range(a), k))]
check("base 3: the only reachable inhabited cells are the true-cycle cells "
      "(2,1),(4,2) -- base 5 has (5,2); the two rigs are separated by the "
      "literal base, nothing else in the class sees it",
      three_hits == [(2, 1), (4, 2)] and (5, 2) in [(a, k) for _, a, k, _ in scan],
      f"base3={three_hits}  base5_inhabited={[(a, k) for m, a, k, _ in scan if m == 5][:5]}")

# ------------------- 5. the unstated hypothesis, and how far it can be closed -
print("\n=== 5. size-blindness: the hypothesis both walls need, made explicit ===")

# Both this wall and ATTACK's F3b transport a derivation to a witness.  That is
# only valid if the derivation uses nothing the witness fails.  Every witness
# here is a SMALL cell, so a derivation that also consumes a SIZE input is not
# refuted by it.  Measure exactly how far the transport can be pushed.
from math import comb as _comb


def demand_zero(a: int, k: int, m: int) -> int:
    n = abs(2 ** a - m ** k)
    if n == 1:
        return _comb(a, k)
    return sum(1 for q in combinations(range(a), k) if carry(q, m) % n == 0)


# (a) QUALITATIVE scarcity C(A,K) < Delta is NOT enough to escape: witnesses
#     exist that satisfy it and are still inhabited -- including in base 3.
scarce_hits = []
for m in (3, 5, 7):
    for a in range(2, 17):
        for k in range(1, a):
            n = 2 ** a - m ** k
            if n <= 1 or m ** k // n < 1:
                continue
            if _comb(a, k) < n and demand_zero(a, k, m) > 0:
                scarce_hits.append((m, a, k, n, _comb(a, k), demand_zero(a, k, m)))
check("the wall SURVIVES a derivation that also consumes qualitative scarcity "
      "C(A,K) < Delta: inhabited witnesses satisfying it exist, base 3 included",
      any(r[0] == 3 for r in scarce_hits) and len(scarce_hits) >= 2,
      f"witnesses (m,A,K,Delta,C,N(0))={scarce_hits[:5]}")
res_scarce = rig_generators_hold(9, 3, 7, 2)
check("and every generator still holds at one of them (7-rig (9,3), C=84<169)",
      all(res_scarce[key] for key in ("ladder", "monodromy", "concatenation",
                                      "pivot_covariance", "bit_recursions"))
      and res_scarce["demand_zero_count"] > 0,
      f"modulus={res_scarce['modulus']} N(0)={res_scarce['demand_zero_count']}")
FIRED["qualitative_scarcity_does_not_escape"] = bool(scarce_hits)

# (b) The QUANTITATIVE corner margin C(A,K) < 2^(A-74) < Delta is NOT
#     transportable: no small cell can satisfy an inequality whose right side is
#     below 1.  This is the escape the wall does NOT cover, stated exactly.
check("the wall does NOT cover a derivation consuming the corner's QUANTITATIVE "
      "margin C(A,K) < 2^(A-74) < Delta -- no witness below A=74 can satisfy it",
      all(2 ** (a - 74) < 1 for a in range(2, 74)),
      "2^(A-74) < 1 for every A < 74, so the corner margin is vacuous at every "
      "witness cell used above; this is the surviving escape route")

print("\ncontrols_fired=" + str(FIRED))
print(f"checks_failed={len(FAIL)}")
for x in FAIL:
    print("  FAILED:", x)
print("status=" + ("pass" if not FAIL and all(FIRED.values()) else "fail"))
raise SystemExit(0 if not FAIL and all(FIRED.values()) else 1)
