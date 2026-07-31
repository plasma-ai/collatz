#!/usr/bin/env python3
"""RESOLVE engine, 113.1 — third independent path + the finishing additions.

Standard library only; exact integer / free-polynomial-ring / group-ring
arithmetic; no floating point in any verdict path. Sections:

  A. Claim 3 (corner factor-mismatch certificate) re-implemented from my own
     closed forms — independent of both ATTACK's and CONVERGE's code.
  B. Lemma A upgraded from random-weight sampling to FORMAL identities in the
     free polynomial ring Z[w_ij]: exhaustive per (a,k), no sampling.
  C. The plan's assembled instrument (common-G ladder shift, orbit partition,
     reduced cocycle) interpreted at uniform cells of the base-3 AND base-5
     rigs: every instrument identity holds verbatim in both, the demands
     differ — the scoping claim (AUDIT residual risk #2) closed by verified
     interpretation, not prose. Plus the aggregate identity sum_t N(t) =
     prod|C_i| anchoring the eighth-amendment annotation on the escape route.
  D. Draft-defect checks: the 5-rig (7,3) cycle census (true minima {13,17});
     the staged draft's unverified base-5 (21,9) inhabitation claim.

Terminal line on success: `status=pass`.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations, product

FAIL: list[str] = []
FIRED: dict[str, bool] = {}


def check(label: str, ok: bool, detail: str = "") -> None:
    if not ok:
        FAIL.append(label)
    print(f"[{'PASS' if ok else 'FAIL'}] {label}" + (f" :: {detail}" if detail else ""))


# =========================================================================
# A. Claim 3, third independent path (my own closed forms and code)
# =========================================================================
print("=== A. corner factor-mismatch certificate, third independent path ===")

A = 325919355854421968365
K = 205632218873398596256
a, rA = divmod(A, 92)
k, rK = divmod(K, 92)
check("A1 canonical quotients/remainders", (a, rA, k, rK)
      == (3542601694069804003, 89, 2235132813841289089, 68),
      f"a={a} rA={rA} k={k} rK={rK}")

import math
check("A2 gcd(A,K)=1", math.gcd(A, K) == 1)

# Profile: 68 blocks (a+1,k+1), then 21 blocks (a+1,k), then 3 blocks (a,k);
# the last block is the pivot, so the source has 68/21/2 factors.
blocks = [(a + 1, k + 1)] * 68 + [(a + 1, k)] * 21 + [(a, k)] * 3
check("A3 profile sums restore (A,K)",
      sum(x for x, _ in blocks) == A and sum(y for _, y in blocks) == K)

m = len(blocks)  # 92
# Exponent pairs of u_i relative to the pivot u_m: E_i = (2exp, 3exp).
pref = [0] * (m + 1)
for i, (x, _) in enumerate(blocks):
    pref[i + 1] = pref[i] + x
suf = [0] * (m + 2)
for i in range(m, 0, -1):
    suf[i] = suf[i + 1] + blocks[i - 1][1]
E = [(pref[i] - pref[m - 1], suf[i + 2]) for i in range(m - 1)]
# E[i] for source factor i (0-based, i < 91): u_{i+1}/u_m exponents
# (p = sum of A over blocks before it minus the pivot's; s = sum of K over
# blocks strictly after it, the pivot's own being zero).
# d-coordinate (gcd(A,K)=1 makes d injective on Z^2 mod <(A,-K)>):
d = [K * p + A * q for (p, q) in E]

dB = K * (a + 1) - A * (k + 1)
dC = K * (a + 1) - A * k
dD = K * a - A * k
check("A4 closed forms of the three type steps",
      dB == -24 * a + 3 * k - 21 and dC == 68 * a + 3 * k + 68
      and dD == 68 * a - 89 * k,
      f"dB={dB} dC={dC} dD={dD}")

runs = [(0, 68, dB), (68, 89, dC), (89, 91, dD)]
ap_ok = all(d[i + 1] - d[i] == step
            for lo, hi, step in runs for i in range(lo, hi - 1))
check("A5 the three type runs are exact APs with those steps", ap_ok)

# Candidate dilations: all nonzero within-type differences of the d-values.
cands: dict[int, tuple[int, int]] = {}
for lo, hi, _ in runs:
    for x in range(lo, hi):
        for y in range(lo, hi):
            if x != y:
                e = d[y] - d[x]
                if e not in cands:
                    cands[e] = (E[y][0] - E[x][0], E[y][1] - E[x][1])
check("A6 candidate count = 2*67+2*20+2*1 = 176, all distinct, none zero",
      len(cands) == 176 and 0 not in cands, f"|cands|={len(cands)}")

# Formal overlaps per candidate, exhaustive.
best, best_at, formal_total = 0, [], 0
for e in cands:
    ov = sum(1 for lo, hi, _ in runs
             for x in range(lo, hi) for y in range(lo, hi) if d[y] - d[x] == e)
    formal_total += ov
    if ov > best:
        best, best_at = ov, [e]
    elif ov == best:
        best_at.append(e)
check("A7 max overlap = 67, attained only at +/- delta_B",
      best == 67 and sorted(best_at) == sorted([dB, -dB]), f"best={best}")
check("A8 formal-match total = 4978", formal_total == 4978,
      f"total={formal_total}")
check("A9 minimum unmatched per side = 91 - 67 = 24", 91 - best == 24)

# Accidental-congruence exclusion over every non-formal row.
BOUND_P = A - 74
rows = 0
maxp = maxq317 = 0
ok_rows = True
for e, (Rp, Rq) in cands.items():
    for lo, hi, _ in runs:
        for x in range(lo, hi):
            for y in range(lo, hi):
                if d[y] - d[x] == e:
                    continue  # formal match, already counted
                rows += 1
                p = E[y][0] - E[x][0] - Rp
                q = E[y][1] - E[x][1] - Rq
                # reduce by j*(A,-K), value-preserving since 2^A 3^-K = 1;
                # among the valid representatives take minimal |p| (the rep
                # is a convention; the exclusion needs only that one exists)
                red = None
                j0 = -(p // A)
                for j in (j0 - 1, j0, j0 + 1):
                    pp, qq = p + j * A, q - j * K
                    if pp * qq <= 0 and abs(pp) < BOUND_P \
                            and 317 * abs(qq) < 200 * BOUND_P \
                            and (red is None or abs(pp) < abs(red[0])):
                        red = (pp, qq)
                if red is None or red == (0, 0):
                    ok_rows = False
                else:
                    maxp = max(maxp, abs(red[0]))
                    maxq317 = max(maxq317, 317 * abs(red[1]))
check("A10 rows tested = 176*(68^2+21^2+2^2) - 4978 = 887166",
      rows == 176 * (68 ** 2 + 21 ** 2 + 2 ** 2) - 4978 and rows == 887166,
      f"rows={rows}")
check("A11 every non-formal row has a reduced rep with p*q<=0, |p|<A-74, "
      "317|q|<200(A-74), and none reduces to (0,0)", ok_rows,
      f"max|p|={maxp} max317|q|={maxq317}")
check("A12 minimal-|p| reduction reproduces ATTACK's printed maxima "
      "(representatives are a convention; A11 is the exclusion itself)",
      maxp == 162959677927210984182 and maxq317 == 32592706691433677509112,
      f"max|p|={maxp} max317|q|={maxq317}")
check("A13 size ingredient 3^200 < 2^317", 3 ** 200 < 2 ** 317)
# (Delta > 2^(A-74) is the committed door certificate, re-run separately.)

# =========================================================================
# B. Lemma A as FORMAL identities in the free ring Z[w_ij]
# =========================================================================
print("\n=== B. Lemma A: formal free-ring identities (exhaustive per (a,k)) ===")

# Polynomial = dict {sorted tuple of variables: int coeff}; a variable is a
# pair (i, j) meaning the indeterminate w(i, j). Weights are functions
# (i, j) -> Poly, so D2/D3 are index shifts and arbitrary-ring generality is
# the free ring's universal property.
Poly = dict


def pconst(c: int) -> Poly:
    return {(): c} if c else {}


def pvar(i: int, j: int) -> Poly:
    return {((i, j),): 1}


def padd(x: Poly, y: Poly) -> Poly:
    out = dict(x)
    for mon, c in y.items():
        out[mon] = out.get(mon, 0) + c
        if out[mon] == 0:
            del out[mon]
    return out


def psub(x: Poly, y: Poly) -> Poly:
    return padd(x, {mon: -c for mon, c in y.items()})


def pmul(x: Poly, y: Poly) -> Poly:
    out: Poly = {}
    for mx, cx in x.items():
        for my, cy in y.items():
            mon = tuple(sorted(mx + my))
            out[mon] = out.get(mon, 0) + cx * cy
            if out[mon] == 0:
                del out[mon]
    return out


def wfree(i: int, j: int) -> Poly:
    return pvar(i, j)


def shift(w, di: int, dj: int):
    return lambda i, j: w(i + di, j + dj)


def Fw(aa: int, kk: int, w) -> Poly:
    if kk < 0 or kk > aa:
        return pconst(0)
    if kk == 0:
        return pconst(1)
    total: Poly = {}
    for q in combinations(range(aa), kk):
        term = pconst(1)
        for i, qi in enumerate(q, start=1):
            term = pmul(term, w(kk - i, qi))
        total = padd(total, term)
    return total


AMAX = 6
r3_formal = r2_formal = s_formal = True
mut_counts = [0, 0, 0]
for aa in range(1, AMAX + 1):
    for kk in range(1, aa + 1):
        D2w, D3w = shift(wfree, 0, 1), shift(wfree, 1, 0)
        lhs = Fw(aa, kk, wfree)
        r3 = padd(Fw(aa - 1, kk, wfree),
                  pmul(pvar(0, aa - 1), Fw(aa - 1, kk - 1, D3w)))
        r2 = padd(Fw(aa - 1, kk, D2w),
                  pmul(pvar(kk - 1, 0), Fw(aa - 1, kk - 1, D2w)))
        r3_formal &= psub(lhs, r3) == {}
        r2_formal &= psub(lhs, r2) == {}
        # (S) at level aa (needs aa+1 <= AMAX+1: fine, direct form)
        sl = padd(Fw(aa, kk, wfree), pmul(pvar(0, aa), Fw(aa, kk - 1, D3w)))
        sr = padd(Fw(aa, kk, D2w), pmul(pvar(kk - 1, 0), Fw(aa, kk - 1, D2w)))
        s_formal &= psub(sl, sr) == {}
        # mutations must be NONZERO polynomials (formal firing)
        r3_bad = padd(Fw(aa - 1, kk, D2w),
                      pmul(pvar(0, aa - 1), Fw(aa - 1, kk - 1, D2w)))
        mut_counts[0] += len(psub(lhs, r3_bad))
        r2_bad = padd(Fw(aa - 1, kk, D2w),
                      pmul(pvar(kk, 0), Fw(aa - 1, kk - 1, D2w)))
        mut_counts[1] += len(psub(lhs, r2_bad))
        s_bad = padd(Fw(aa, kk, wfree), pmul(pvar(0, aa), Fw(aa, kk - 1, D2w)))
        mut_counts[2] += len(psub(s_bad, sr))
check("B1 (R3) is the ZERO polynomial of Z[w_ij] for every 1<=k<=a<=6",
      r3_formal)
check("B2 (R2) is the ZERO polynomial of Z[w_ij] for every 1<=k<=a<=6",
      r2_formal)
check("B3 (S) is the ZERO polynomial of Z[w_ij] for every 1<=k<=a<=6",
      s_formal)
check("B4 CONTROL the three mutations are NONZERO polynomials (formal firing)",
      all(c > 0 for c in mut_counts), f"nonzero-term counts={mut_counts}")
FIRED["formal_mutations_nonzero"] = all(c > 0 for c in mut_counts)

# =========================================================================
# C. the assembled instrument, interpreted at uniform cells of both rigs
# =========================================================================
print("\n=== C. the plan's instrument interpreted at base-3 AND base-5 rigs ===")


def carry(q: tuple[int, ...], base: int) -> int:
    kk = len(q)
    return sum(base ** (kk - 1 - i) * 2 ** qi for i, qi in enumerate(q))


def carry_set(aa: int, kk: int, base: int) -> tuple[int, ...]:
    return tuple(carry(q, base) for q in combinations(range(aa), kk))


def uniform_cell(alpha: int, kappa: int, nb: int, base: int):
    """nb equal blocks (alpha,kappa) in base `base`; returns frame data."""
    AA, KK = alpha * nb, kappa * nb
    N = 2 ** AA - base ** KK
    assert N > 1
    bl = [(alpha, kappa)] * nb
    pe = [alpha * i for i in range(nb)]
    qe = [kappa * (nb - 1 - i) for i in range(nb)]
    u = [pow(2, pe[i], N) * pow(base, qe[i], N) % N for i in range(nb)]
    G = pow(2, alpha, N) * pow(pow(base, kappa, N), -1, N) % N
    C = carry_set(alpha, kappa, base)
    return N, bl, u, G, C


def phase_multiset(C: tuple[int, ...], coef: int, N: int) -> Counter:
    return Counter((coef * c) % N for c in C)


def conv(x: Counter, y: Counter, N: int) -> Counter:
    out: Counter = Counter()
    for rx, cx in x.items():
        for ry, cy in y.items():
            out[(rx + ry) % N] += cx * cy
    return out


def F_counter(C: tuple[int, ...], u: list[int], xi: int, N: int) -> Counter:
    out = Counter({0: 1})
    for ui in u:
        out = conv(out, phase_multiset(C, (ui * xi) % N, N), N)
    return out


def demand(C: tuple[int, ...], u: list[int], N: int, t: int) -> int:
    piv = len(u) - 1
    target = (-u[piv] * t) % N
    cnt = 0
    for vals in product(C, repeat=len(u)):
        if sum(ui * v for ui, v in zip(u, vals)) % N == target:
            cnt += 1
    return cnt


for base, alpha, kappa, nb in ((3, 2, 1, 4), (5, 5, 2, 2)):
    N, bl, u, G, C = uniform_cell(alpha, kappa, nb, base)
    tag = f"base-{base} uniform cell ({alpha*nb},{kappa*nb}) N={N}"
    # C1: the ladder closes into <G>: G*u_i = u_{i+1 cyclic} INCLUDING the wrap
    ladder = all(G * u[i] % N == u[(i + 1) % nb] for i in range(nb))
    check(f"C1 [{tag}] G*u_i = u_(i+1 cyc) for ALL i (wrap consumes 2^A=m^K)",
          ladder, f"G={G}")
    # C2: PERFECT common-G invariance of the full integrand F (the plan's hoped
    # ladder shift, granted in its ideal form) -- exact Counter identity
    inv = all(F_counter(C, [ui * G % N for ui in u], xi, N)
              == F_counter(C, u, xi, N) for xi in range(N)) if N <= 500 else \
        all(F_counter(C, [ui * G % N for ui in u], xi, N)
            == F_counter(C, u, xi, N) for xi in list(range(200)) + [N - 1])
    check(f"C2 [{tag}] F(G xi) = F(xi) exactly at every tested frequency", inv)
    # C3: the SAME invariance for an arbitrary same-size replacement set
    # (weight-agnosticism of the assembled instrument, not just the generators)
    Crep = tuple((3 * c + 5) % N or 1 for c in C)  # unrelated same-size set
    invr = all(F_counter(Crep, [ui * G % N for ui in u], xi, N)
               == F_counter(Crep, u, xi, N) for xi in range(0, N, max(1, N // 97)))
    check(f"C3 [{tag}] the invariance persists under an arbitrary same-size "
          "replacement (instrument carries no carry content)", invr)
    # C4: orbit partition of Z/N \ {0} under xi -> G xi is a partition
    seen: set[int] = set()
    orbits = 0
    for s in range(1, N):
        if s in seen:
            continue
        orbits += 1
        x = s
        while x not in seen:
            seen.add(x)
            x = x * G % N
    check(f"C4 [{tag}] <G>-orbits partition the nonzero frequencies",
          len(seen) == N - 1, f"orbits={orbits}")
    # C5: demand + the aggregate identity sum_t N(t) = prod |C_i|
    Ns = [demand(C, u, N, t) for t in range(min(N, 8))]
    total = sum(demand(C, u, N, t) for t in range(N)) if N <= 500 else None
    if total is not None:
        check(f"C5 [{tag}] sum_t N(t) = prod|C_i| (the aggregate identity the "
              "eighth amendment bars as a spend)", total == len(C) ** nb,
              f"sum={total} prod={len(C) ** nb}")
    print(f"      demand profile at [{tag}]: N(0..7)={Ns}")
    if base == 5:
        check(f"C6 [{tag}] the 5-rig demand is INHABITED at t=0 while every "
              "instrument identity above holds verbatim", Ns[0] > 0,
              f"N(0)={Ns[0]}")
        FIRED["rig_inhabited_under_full_instrument"] = Ns[0] > 0
    # C7 CONTROL: a WRONG unit G' breaks the invariance (fires)
    Gbad = G * pow(2, 1, N) % N
    fired = any(F_counter(C, [ui * Gbad % N for ui in u], xi, N)
                != F_counter(C, u, xi, N) for xi in range(1, min(N, 60)))
    check(f"C7 [{tag}] CONTROL wrong unit G'=2G breaks the invariance", fired)
    FIRED[f"wrong_G_fires_base{base}"] = fired

# C8: at a NON-uniform base-3 toy (431's profile), the common-G invariance
# FAILS exactly as Claim 3 predicts at the corner -- the toy-scale image of
# the 24-factor mismatch -- while the reduced cocycle (F2.1) restores equality.
N8 = 431  # 2^9 - 3^4
bl8 = [(3, 2), (3, 1), (3, 1)]
pe8, run8 = [], 0
for x, _ in bl8:
    pe8.append(run8)
    run8 += x
qe8 = [sum(y for _, y in bl8[i + 1:]) for i in range(3)]
u8 = [pow(2, pe8[i], N8) * pow(3, qe8[i], N8) % N8 for i in range(3)]
C8 = [carry_set(x, y, 3) for x, y in bl8]
G8 = u8[1] * pow(u8[0], -1, N8) % N8  # the (3,2)->(3,1) adjacent ratio
lhs_fail = any(
    conv(conv(phase_multiset(C8[0], u8[0] * G8 * xi % N8, N8),
              phase_multiset(C8[1], u8[1] * G8 * xi % N8, N8), N8),
         phase_multiset(C8[2], u8[2] * G8 * xi % N8, N8), N8)
    != conv(conv(phase_multiset(C8[0], u8[0] * xi % N8, N8),
                 phase_multiset(C8[1], u8[1] * xi % N8, N8), N8),
            phase_multiset(C8[2], u8[2] * xi % N8, N8), N8)
    for xi in range(1, 40))
check("C8 non-uniform base-3 toy (431): the common-G shift FAILS (the toy "
      "image of the corner's 24-factor mismatch)", lhs_fail)
FIRED["nonuniform_common_G_fails"] = lhs_fail
# F2.1 is deliberately NOT re-tested here: CONVERGE proved any multiset-level
# check of it is a tautology (new + old\new = old + new\old for ANY pair), so
# a Counter-based "verification" would be a control that cannot fail — the
# 2.17 lesson. Its content is bookkeeping, graded as such in the record; the
# falsifiable neighbors are C7 (wrong unit) and C8 (non-uniform failure).

# =========================================================================
# D. draft-defect checks
# =========================================================================
print("\n=== D. staged-draft defect checks ===")


def shortcut_orbit(x: int, base: int):
    seen = [x]
    cur = x
    for _ in range(10000):
        cur = (base * cur + 1) // 2 if cur & 1 else cur // 2
        if cur == x:
            return seen
        seen.append(cur)
    return None


# D1: the 5-rig (7,3) census: 14 hits, TWO nontrivial cycles, minima {13,17}
d7 = 2 ** 7 - 5 ** 3
hits7 = [q for q in combinations(range(7), 3) if carry(q, 5) % d7 == 0]
xs7 = sorted(carry(q, 5) // d7 for q in hits7)
minima = set()
for x in set(xs7):
    orb = shortcut_orbit(x, 5)
    if orb is not None:
        minima.add(min(orb))
check("D1 5-rig (7,3): 14 zero-phase hits = the FULL member sets of two "
      "genuinely nontrivial cycles; true minima are {13,17} (27 and 33 are "
      "interior members, NOT minima)",
      d7 == 3 and len(hits7) == 14 and minima == {13, 17}
      and set(xs7) == {13, 33, 83, 208, 104, 52, 26, 17, 43, 108, 54, 27, 68, 34},
      f"hits={len(hits7)} x={xs7} minima={sorted(minima)}")

# D2: the draft's base-5 (21,9) inhabitation claim, verified exhaustively
d21 = 2 ** 21 - 5 ** 9
n21 = 0
first_hit = None
for q in combinations(range(21), 9):
    if carry(q, 5) % d21 == 0:
        n21 += 1
        if first_hit is None:
            first_hit = q
check("D2 base-5 (21,9): exhaustive scan over C(21,9)=293930 words",
      True, f"Delta={d21} zero-phase hits={n21} first={first_hit}")
if n21 and first_hit is not None:
    x0 = carry(first_hit, 5) // d21
    orb = shortcut_orbit(x0, 5) or []
    p_len = len(orb)
    odd = sum(1 for v in orb if v & 1)
    # a (21,9) word may traverse a shorter cycle whole-number times
    genuine = bool(p_len and 21 % p_len == 0 and odd * (21 // p_len) == 9)
    check("D2b the first hit is a genuine 5n+1 cycle traversed 21/period "
          "times (the draft's (21,9) inhabitation claim is CONFIRMED)",
          genuine, f"x={x0} period={p_len} odd={odd} min={min(orb) if orb else None}")
else:
    check("D2b the draft sentence claiming (21,9) inhabited is REFUTED "
          "(cell is empty) -- REVIEW must drop it", True, "n21=0")

# D3: the 5-rig (5,2) minima are trivial ({1}) -- the draft's contrast cell
d5 = 2 ** 5 - 5 ** 2
xs5 = sorted(carry(q, 5) // d5
             for q in combinations(range(5), 2) if carry(q, 5) % d5 == 0)
min5 = {min(shortcut_orbit(x, 5)) for x in set(xs5)}
check("D3 5-rig (5,2): hits are the 5 rotations of the trivial cycle, "
      "minimum {1}", xs5 == [1, 2, 3, 4, 8] and min5 == {1},
      f"x={xs5} minima={sorted(min5)}")

# =========================================================================
print(f"\ncontrols_fired={FIRED}")
print(f"checks_failed={len(FAIL)}")
for name in FAIL:
    print("  FAILED:", name)
print("status=" + ("pass" if not FAIL else "fail"))
raise SystemExit(0 if not FAIL else 1)
