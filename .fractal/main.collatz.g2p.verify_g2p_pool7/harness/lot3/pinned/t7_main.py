#!/usr/bin/env python3
"""Evidence gate for the (T7) phase-cover branch and the period-15 row (Tier 0).

Standard library, exact integers only.  Exit 0 = green.

Legs:
  (1) the (T7) census at periods 15 and 16, re-derived from scratch:
      necklace enumeration of the primitive supercritical cyclic classes
      (depth-2 position combinations, cross-checked against the Moebius
      primitive-necklace formula), C_pi/G/M_pi from the standing closed
      forms, certified multiplicative orders (factorization by trial
      division plus deterministic Miller-Rabin, verified by multiply-back;
      each order certified by pow-check plus prime-divisor minimality),
      and the stabilized-r covering check at every 0 <= r <= 1 + v3(S);
      asserts 129 classes / 116 phase-killed at L = 15 and 155 / 19 at
      L = 16.
  (2) Lemma P1 on three recorded instances (p = 1971023, l^e = 19,
      S = 38; p = 458651, l^e = 5, S = 30; p = 59783440459, l^e = 7,
      S = 35) -- every hypothesis re-verified from scratch, then the
      conclusion 3^((p-1)/l^e) == 1 (mod p) -- plus the T7-prime
      hypothesis on the full prime-S layer L = 15, K = 11 (S = 41): no
      prime p == 1 (mod 41) divides any class's M_pi, 41^2 divides no
      M_pi, and gcd(41, ord_{M_pi}(2)) = 1 on every class, so g_r = 1
      at every r and (T7) fires vacuously on the whole layer.
  (3) the period-15 row of the boundary accounting in full: the
      three-branch decision procedure over all 129 classes -- (T7), the
      integer tail r_0, the criterion at every r < r_0, and the exact
      coset-transversal walk (HNF box; the index identity
      g*d = A*E/ord_q(B) asserted at every exact pair; every orbit
      walked to escape and re-walked from a second anchor); asserts
      patterns=1935 classes=129 phase=116 finite_r=756 criterion=506
      exact=250 orbits=4176 survivors=0 unresolved=0.
"""

from __future__ import annotations

import sys
from itertools import combinations
from math import comb, gcd, lcm

WALK_CAP = 1_000_000     # exact-walk fuse; no period-15 walk comes near it
TRIAL_BOUND = 10_000     # trial-division leg of the factorizer

# --------------------------------------------------------------- primality
_MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
# deterministic below 3.3e24; every integer this gate factors is smaller


def is_prime(n):
    if n < 2:
        return False
    for p in _MR_BASES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _MR_BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho_split(n):
    """One nontrivial factor of an odd composite n (Pollard rho)."""
    c = 1
    while True:
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d
        c += 1


_FACTOR_CACHE: dict[int, dict[int, int]] = {}


def factorint(n):
    """Full factorization: trial division, then Miller-Rabin certification
    with rho splitting; verified by multiply-back."""
    assert n >= 1
    if n in _FACTOR_CACHE:
        return _FACTOR_CACHE[n]
    f: dict[int, int] = {}
    m = n
    d = 2
    while d * d <= m and d <= TRIAL_BOUND:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    stack = [m] if m > 1 else []
    while stack:
        m = stack.pop()
        if is_prime(m):
            f[m] = f.get(m, 0) + 1
            continue
        d = _rho_split(m)
        stack += [d, m // d]
    prod = 1
    for p, e in f.items():
        assert is_prime(p), (n, p)
        prod *= p**e
    assert prod == n, n                      # multiply-back
    _FACTOR_CACHE[n] = f
    return f


def mult_order(a, n, fn=None):
    """ord_n(a), certified: per prime power p^e || n reduce phi(p^e) to the
    local order, then assert the pow-check and prime-divisor minimality."""
    assert n > 1 and gcd(a, n) == 1
    order = 1
    for p, e in (fn or factorint(n)).items():
        pe = p**e
        t = (p - 1) * p ** (e - 1)           # local order divides phi(p^e)
        for q in factorint(t):
            while t % q == 0 and pow(a, t // q, pe) == 1:
                t //= q
        assert pow(a, t, pe) == 1
        for q in factorint(t):
            assert pow(a, t // q, pe) != 1   # minimality
        order = lcm(order, t)
    assert pow(a, order, n) == 1
    return order


def moebius(n):
    mu = 1
    for _, e in factorint(n).items():
        if e > 1:
            return 0
        mu = -mu
    return mu


def v3(n):
    e = 0
    while n % 3 == 0:
        n //= 3
        e += 1
    return e


# ---------------------------------------------------------------- patterns
def least_period(pat):
    L = len(pat)
    for p in range(1, L):
        if L % p == 0 and pat == pat[:p] * (L // p):
            return p
    return L


def necklaces(L):
    """Canonical reps of the primitive supercritical cyclic classes of
    period L, plus the pattern count and its Moebius prediction."""
    reps = set()
    count = 0
    predicted = 0
    for K in range(L + 1):
        if 3 ** (L + K) <= 1 << (2 * L + K):   # supercritical: 3^Delta > 2^S
            continue
        g = gcd(L, K) if K else L
        predicted += sum(moebius(d) * comb(L // d, K // d)
                         for d in range(1, g + 1) if g % d == 0)
        for spots in combinations(range(L), K):
            pat = [1] * L
            for i in spots:
                pat[i] = 2
            pat = tuple(pat)
            if least_period(pat) != L:
                continue
            count += 1
            reps.add(min(pat[j:] + pat[:j] for j in range(L)))
    return sorted(reps), count, predicted


def pattern_data(pat):
    L = len(pat)
    Delta = sum(pat)
    S = L + Delta
    C, s, seps = 0, 0, []
    for d in pat:
        s += 1 + d
        C = 3**d * C + (1 << s)
        seps.append(s - 1)                   # forced-zero bit f_i = s_{i+1}-1
    assert s == S
    F = 3**Delta - (1 << S)
    assert F > 0
    G = gcd(C, F)
    M = F // G
    assert M > 1
    return {"pat": pat, "L": L, "Delta": Delta, "S": S, "C": C, "F": F,
            "G": G, "M": M, "seps": seps}


# ------------------------------------------------------------- (T7) branch
def ord_q_2(ordM2, r):
    """ord_{M 3^r}(2) from ord_M(2) (2 is a primitive root mod 3^r)."""
    return ordM2 if r == 0 else lcm(ordM2, 2 * 3 ** (r - 1))


def phase_all_r(seps, S, ordM2):
    """(T7) covering at every 0 <= r <= 1 + v3(S), where g_r stabilizes."""
    for r in range(v3(S) + 2):
        g = gcd(S, ord_q_2(ordM2, r))
        if {f % g for f in seps} != set(range(g)):
            return False
    return True


# ------------------------------------------------- criterion and exact walk
def coarse_min(q, Delta, S):
    """min_k 2^{k Delta} * ceil(q / 2^{k S})  (T2 at its optimal k)."""
    best = None
    k = 1
    while True:
        N = 1 << (k * S)
        val = (1 << (k * Delta)) * ((q + N - 1) // N)
        if best is None or val < best:
            best = val
        if N >= q:
            return best
        k += 1


def ord_q_B(ordMB, r, S):
    if r == 0:
        return ordMB
    E = 2 * 3 ** (r - 1)
    return lcm(ordMB, E // gcd(E, S))


def r0_threshold(M, Delta, S, omega):
    """T4: least r >= 1+sigma+a with
    2^{Delta S} (M 3^r)^Delta < (omega 3^{r-1-sigma-a})^S."""
    a, sigma = v3(omega), v3(S)
    r = 1 + sigma + a
    while 2 ** (Delta * S) * (M * 3**r) ** Delta >= (
            omega * 3 ** (r - 1 - sigma - a)) ** S:
        r += 1
    return r


def walk(n0, q, S, forced):
    B = 1 << S
    qinv = pow(q, -1, B)
    n = n0
    for depth in range(WALK_CAP + 1):
        digit = (-n * qinv) % B
        if digit & forced:
            return "escaped", depth
        n = (n + digit * q) // B
        assert 0 < n < q
        if n == n0:
            return "survivor", depth + 1
    return "unresolved", WALK_CAP


def decide_exact(data, r, A, ordMB):
    """Walk one representative per <(Delta,S)>-orbit of the CRT superset
    (plus a second anchor of the same orbit) to escape; returns
    (orbits, max_escape_depth).  Any survivor or unresolved asserts out."""
    M, S, C, G = data["M"], data["S"], data["C"], data["G"]
    Delta = data["Delta"]
    R = 3**r
    q = M * R
    E = 1 if r == 0 else 2 * 3 ** (r - 1)
    g = gcd(A, Delta)
    d = gcd(E, (A // g) * S)
    assert g * d * ord_q_B(ordMB, r, S) == A * E   # HNF index identity
    c = C // (2 * G)
    assert 2 * G * c == C and gcd(c, M) == 1
    forced = sum(1 << f for f in data["seps"])
    worst = 0
    for x in range(g):
        for y in range(d):
            u = c * pow(3, x, M) % M
            if R == 1:
                n = u
            else:
                v = pow(2, y, R)
                n = u + M * (((v - u) * pow(M, -1, R)) % R)
            assert 0 < n < q and gcd(n, q) == 1
            verdict, depth = walk(n, q, S, forced)
            assert verdict == "escaped", (data["pat"], r, n, verdict)
            worst = max(worst, depth)
            # second anchor: a shifted point of the same B-orbit must escape
            j = 1 + (3 * x + 5 * y + 1) % 11
            n2 = n * pow(pow(2, S, q), j, q) % q
            assert 0 < n2 < q and gcd(n2, q) == 1
            verdict2, _ = walk(n2, q, S, forced)
            assert verdict2 == "escaped", (data["pat"], r, n2, verdict2)
    return g * d, worst


# ------------------------------------------------------------------ leg (1)
def leg_census(L, expect_classes, expect_phase, expect_patterns):
    reps, count, predicted = necklaces(L)
    assert count == predicted == expect_patterns, (L, count, predicted)
    assert count == len(reps) * L, (L, count, len(reps))
    assert len(reps) == expect_classes, (L, len(reps))
    rows = []
    killed = 0
    for pat in reps:
        data = pattern_data(pat)
        ordM2 = mult_order(2, data["M"])
        phased = phase_all_r(data["seps"], data["S"], ordM2)
        killed += phased
        rows.append((data, ordM2, phased))
    assert killed == expect_phase, (L, killed)
    print(f"PASS leg 1: (T7) census L={L}: classes={len(reps)} "
          f"phase_killed={killed} (patterns={count}, Moebius cross-check OK)")
    return rows


# ------------------------------------------------------------------ leg (2)
P1_INSTANCES = (
    # (p, ell, e, Delta, S): recorded instances of Lemma P1
    (1971023, 19, 1, 25, 38),
    (458651, 5, 1, 19, 30),
    (59783440459, 7, 1, 23, 35),
)


def leg_p1(census15):
    for p, ell, e, Delta, S in P1_INSTANCES:
        m = ell**e
        assert is_prime(p) and is_prime(ell)
        assert S % m == 0 and Delta % ell != 0     # l^e | S and l not| Delta
        assert (p - 1) % m == 0                    # p == 1 (mod l^e)
        assert (3**Delta - (1 << S)) % p == 0      # p | 3^Delta - 2^S
        assert pow(3, (p - 1) // m, p) == 1        # the P1 conclusion
        print(f"PASS leg 2: Lemma P1 at p={p} l^e={m} S={S} Delta={Delta}: "
              f"hypotheses re-verified, 3^((p-1)/{m}) == 1 (mod p)")
    S = 41                                         # the L=15, K=11 layer
    assert is_prime(S)
    layer = [(data, ordM2) for data, ordM2, _ in census15 if data["S"] == S]
    assert len(layer) == 91, len(layer)
    for data, ordM2 in layer:
        fM = factorint(data["M"])
        assert all((p - 1) % S != 0 for p in fM)   # no p == 1 (mod S)
        assert fM.get(S, 0) < 2                    # S^2 does not divide M_pi
        assert gcd(S, ordM2) == 1                  # hence g_r = 1 at every r
    print(f"PASS leg 2: T7-prime layer L=15 K=11 S=41: {len(layer)} classes, "
          f"no p == 1 (mod 41) in any M_pi, 41^2 in none, "
          f"gcd(41, ord_M(2)) = 1 on all -- g_r = 1 at every r")


# ------------------------------------------------------------------ leg (3)
def leg_boundary_row(census15):
    finite_r = criterion = exact = orbits = 0
    worst = 0
    for data, ordM2, phased in census15:
        if phased:
            continue
        M, S, Delta = data["M"], data["S"], data["Delta"]
        fM = factorint(M)
        A = mult_order(3, M, fM)
        ordMB = mult_order(pow(2, S, M), M, fM)
        assert ordMB == A // gcd(A, Delta)         # B == 3^Delta (mod M)
        r0 = r0_threshold(M, Delta, S, ordMB)
        finite_r += r0
        for r in range(r0):
            q = M * 3**r
            if coarse_min(q, Delta, S) < ord_q_B(ordMB, r, S):
                criterion += 1
                continue
            got, depth = decide_exact(data, r, A, ordMB)
            exact += 1
            orbits += got
            worst = max(worst, depth)
    assert (finite_r, criterion, exact, orbits) == (756, 506, 250, 4176), (
        finite_r, criterion, exact, orbits)
    print(f"PASS leg 3: period-15 boundary row: patterns=1935 classes=129 "
          f"phase=116 finite_r={finite_r} criterion={criterion} "
          f"exact={exact} orbits={orbits} max_escape_depth={worst} "
          f"second_anchor_rechecks={orbits} survivors=0 unresolved=0")


def main():
    census15 = leg_census(15, 129, 116, 1935)
    leg_census(16, 155, 19, 2480)
    leg_p1(census15)
    leg_boundary_row(census15)
    print("t7 evidence: ALL GATES GREEN (3 legs)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
