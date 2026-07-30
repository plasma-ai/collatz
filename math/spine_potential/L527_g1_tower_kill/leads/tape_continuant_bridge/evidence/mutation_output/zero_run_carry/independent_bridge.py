"""CONVERGE 5.10 -- independent re-derivation of the TAPE bridge claims.

Written from the raw definitions on the live rows (L601's cylinder carry and
2-adic seed, L600's inverse-cylinder residue, L568's zero-run currency), NOT
from the attack's drivers.  Nothing in this file imports attack code.

Every check is exit-determining: a failure raises and the process exits 1.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import gcd


FAILURES: list[str] = []
CHECKS = 0


def check(ok: bool, label: str, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    line = ("PASS " if ok else "FAIL ") + label + (f" :: {detail}" if detail else "")
    print(line)
    if not ok:
        FAILURES.append(label)


# --------------------------------------------------------------------------
# Raw definitions (L601's card, verbatim reading)
#
#   O_N = sum_{n<N} omega_n
#   C_0 = 0,  C_{N+1} = 3^{omega_N} C_N + omega_N 2^N
#   R_N === -C_N 3^{-O_N}  (mod 2^N)          [the inverse-cylinder residue]
#   nu(w) = lim_N R_N in Z_2
# --------------------------------------------------------------------------


def cylinder(word_bit, length: int, modulus: int | None = None) -> tuple[int, int]:
    """(O_length, C_length) from the raw recursion; C reduced if modulus given."""
    c = 0
    o = 0
    for n in range(length):
        w = word_bit(n)
        if w:
            c = 3 * c + (1 << n)
            o += 1
        else:
            c = c if modulus is None else c % modulus
        if modulus is not None:
            c %= modulus
    return o, c


def residue(word_bit, n_bits: int) -> int:
    """R_{n_bits} = -C 3^{-O} mod 2^{n_bits}, straight from the definition."""
    mod = 1 << n_bits
    o, c = cylinder(word_bit, n_bits, mod)
    return (-c * pow(pow(3, o, mod), -1, mod)) % mod


def parity_word_of_seed(seed: int, n_bits: int) -> list[int]:
    """First n_bits shortcut-map parities of an integer seed (T(x)=(3x+1)/2)."""
    out = []
    x = seed
    for _ in range(n_bits):
        out.append(x & 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return out


# --------------------------------------------------------------------------
# Word families (mine, chosen independently of the attack's family)
# --------------------------------------------------------------------------


def finite_support(mask: int):
    """omega_n = bit n of mask for n < 12, else 0."""
    return lambda n: (mask >> n) & 1 if n < 12 else 0


def periodic11(mask: int):
    """period-11 word with block mask `mask`."""
    return lambda n: (mask >> (n % 11)) & 1


# --------------------------------------------------------------------------
# The standard convergent ladder of log2(3) (re-derived, not transcribed)
# --------------------------------------------------------------------------


def cf_terms_of_log2_3(n_terms: int) -> list[int]:
    """Exact CF terms of log2(3) by the rational Gauss map on log_P(Q).

    log_P(Q) = a + 1/log_{Q/P^a}(P) with a = floor(log_P Q); start (P,Q)=(2,3).
    All arithmetic is exact rational -- no floating point anywhere.
    """
    P, Q = Fraction(2), Fraction(3)
    terms: list[int] = []
    for _ in range(n_terms):
        a = 0
        while P ** (a + 1) <= Q:
            a += 1
        terms.append(a)
        P, Q = Q / P**a, P
    return terms


def convergents_of_log2_3(n_terms: int) -> list[tuple[int, int]]:
    """(p_j, q_j) for j = 0 .. n_terms-1 from the exact CF terms."""
    terms = cf_terms_of_log2_3(n_terms)
    ps = [terms[0], terms[0] * terms[1] + 1]
    qs = [1, terms[1]]
    for a_j in terms[2:]:
        ps.append(a_j * ps[-1] + ps[-2])
        qs.append(a_j * qs[-1] + qs[-2])
    return list(zip(ps, qs))


LADDER = convergents_of_log2_3(14)


# --------------------------------------------------------------------------
# CHECK 1 -- the ladder itself
# --------------------------------------------------------------------------

want_rungs = [(8, 5), (19, 12), (65, 41), (84, 53), (485, 306), (1054, 665),
              (24727, 15601), (50508, 31867)]
got_rungs = LADDER[3:11]
check(got_rungs == want_rungs, "convergent rungs j=3..10 re-derived exactly",
      f"{got_rungs}")

# --------------------------------------------------------------------------
# CHECK 2 -- the parity-vector bijection (the load-bearing external input)
#   L600's card asserts uniqueness of R_N.  Surjectivity + injectivity of
#   prefix -> R_N is what my new theorem needs; verify it exhaustively.
# --------------------------------------------------------------------------

for n_bits in (6, 10, 12):
    seen = {}
    ok = True
    for mask in range(1 << n_bits):
        bits = tuple((mask >> n) & 1 for n in range(n_bits))
        r = residue(lambda n, b=bits: b[n], n_bits)
        if r in seen:
            ok = False
            break
        seen[r] = bits
        # and the residue really does realize the word
        if tuple(parity_word_of_seed(r, n_bits)) != bits:
            ok = False
            break
    check(ok and len(seen) == (1 << n_bits),
          f"prefix -> R_A is a bijection {{0,1}}^{n_bits} -> Z/2^{n_bits}",
          f"{len(seen)} distinct residues, each realizing its own word")


# --------------------------------------------------------------------------
# The bridge (TB), re-derived
#   e = 2^A - 3^K, eps = sgn(e), D = |e|
#   X = eps * 3^{K-O_A} * C_A  (mod 2^A)   [negative power = unit inverse]
#   claim: X * D^{-1} === R_A  (mod 2^A)
# --------------------------------------------------------------------------


def bridge_data(word_bit, A: int, K: int) -> dict:
    mod = 1 << A
    e = mod - 3**K
    eps = 1 if e > 0 else -1
    D = abs(e)
    o, c = cylinder(word_bit, A, mod)
    inv3 = pow(pow(3, o, mod), -1, mod)          # 3^{-O_A} mod 2^A
    X = (eps * pow(3, K, mod) * inv3 % mod) * c % mod
    Xhat = X % mod
    q = Xhat * pow(D % mod, -1, mod) % mod
    return {"A": A, "K": K, "D": D, "eps": eps, "O": o, "C": c,
            "Xhat": Xhat, "q": q, "R": residue(word_bit, A)}


# CHECK 3 -- (TB) over my own family, all eight rungs on the cheap ones
fams = ([("fs", m, finite_support(m)) for m in range(1 << 12)]
        + [("p11", m, periodic11(m)) for m in range(1 << 11)])
small_rungs = want_rungs[:4]                      # A = 8, 19, 65, 84
cells = 0
bad = None
for kind, m, wb in fams:
    for (A, K) in small_rungs:
        d = bridge_data(wb, A, K)
        cells += 1
        if d["q"] != d["R"]:
            bad = (kind, m, A, K, d)
            break
    if bad:
        break
check(bad is None,
      "(TB) bridge congruence, my own family, rungs j=3..6",
      f"{cells} cells = {len(fams)} words x 4 rungs" if bad is None else str(bad))

# CHECK 4 -- (TB) at the four deep rungs on a deterministic sample
deep_rungs = want_rungs[4:]                       # A = 485, 1054, 24727, 50508
sample = ([("fs", m, finite_support(m)) for m in (0, 1, 7, 4095, 2730, 1365)]
          + [("p11", m, periodic11(m)) for m in (1, 12, 1023, 2047, 682, 1365)])
cells = 0
bad = None
for kind, m, wb in sample:
    for (A, K) in deep_rungs:
        d = bridge_data(wb, A, K)
        cells += 1
        if d["q"] != d["R"]:
            bad = (kind, m, A, K)
            break
    if bad:
        break
check(bad is None, "(TB) bridge congruence at the four deep rungs",
      f"{cells} cells (A up to {deep_rungs[-1][0]})" if bad is None
      else str(bad))

# CHECK 5 -- the convention repair is real: O_A > K happens, and then
# 3^{K-O_A} C_A is not an integer, so the residue reading is mandatory.
hits = 0
for kind, m, wb in fams[:4096]:
    for (A, K) in small_rungs:
        o, _ = cylinder(wb, A)
        if o > K:
            hits += 1
check(hits > 0, "O_A > K occurs, so the residue reading of X is mandatory",
      f"{hits} (word, rung) cells with O_A > K")


# --------------------------------------------------------------------------
# (ZR) -- the zero-run/divisibility dictionary
#   r_t = q mod 2^t,  B_t = (D r_t - Xhat)/2^t
#   next tape bit = B_t mod 2 ;  B_{t+1} = (B_t + (B_t mod 2) D)/2
#   zero-run from t (clipped) = min(v2(B_t), A-t)
# --------------------------------------------------------------------------


def v2(n: int) -> int | None:
    if n == 0:
        return None
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def zr_walk(d: dict) -> tuple[bool, str]:
    A, D, Xhat, q = d["A"], d["D"], d["Xhat"], d["q"]
    B = (D * 0 - Xhat) // 1                       # B_0 = (D*0 - Xhat)/2^0
    if (D * 0 - Xhat) % 1 != 0:
        return False, "B_0 not integral"
    for t in range(A):
        r_t = q % (1 << t)
        num = D * r_t - Xhat
        if num % (1 << t) != 0:
            return False, f"B_{t} not integral"
        B_t = num // (1 << t)
        if B_t != B:
            return False, f"recursion state mismatch at t={t}"
        bit = (q >> t) & 1
        if B_t % 2 != bit:
            return False, f"tape bit mismatch at t={t}"
        # zero-run claim, clipped to the known prefix
        run = 0
        while t + run < A and ((q >> (t + run)) & 1) == 0:
            run += 1
        val = v2(B_t)
        want = A - t if val is None else min(val, A - t)
        if run != want:
            return False, f"zero-run mismatch at t={t}: {run} vs {want}"
        B = (B_t + (B_t % 2) * (D + 2)) // 2
    return True, ""


# CHECK 6 -- (ZR) full-offset sweep on rungs j=3,4 over the whole family
bad = None
probes = 0
for kind, m, wb in fams:
    for (A, K) in want_rungs[:2]:
        d = bridge_data(wb, A, K)
        ok, why = zr_walk(d)
        probes += A
        if not ok:
            bad = (kind, m, A, K, why)
            break
    if bad:
        break
check(bad is None, "(ZR) recursion, tape bits and zero-runs, rungs j=3,4",
      f"{probes} offset probes over {len(fams)} words" if bad is None
      else str(bad))

# CHECK 7 -- (ZR) at rungs j=5,6 on a subsample
bad = None
probes = 0
for kind, m, wb in fams[::97]:
    for (A, K) in want_rungs[2:4]:
        d = bridge_data(wb, A, K)
        ok, why = zr_walk(d)
        probes += A
        if not ok:
            bad = (kind, m, A, K, why)
            break
    if bad:
        break
check(bad is None, "(ZR) recursion at rungs j=5,6", f"{probes} offset probes"
      if bad is None else str(bad))


# --------------------------------------------------------------------------
# (BAND) -- prefix compatibility and the band characterisation
# --------------------------------------------------------------------------

bad = None
bands = 0
for kind, m, wb in fams[::37]:
    prev_A = 0
    for (A, K) in want_rungs[:4]:
        d = bridge_data(wb, A, K)
        # prefix compatibility: q agrees with the previous rung's q on the
        # overlap [0, prev_A) -- both equal nu(w) there
        if prev_A:
            if (d["q"] % (1 << prev_A)) != residue(wb, prev_A):
                bad = (kind, m, A, "prefix incompatible")
                break
        # E_j: some aligned state in [prev_A, A) is odd  <=>  a 1-bit there
        odd_state = False
        Xhat, D, q = d["Xhat"], d["D"], d["q"]
        for t in range(prev_A, A):
            B_t = (D * (q % (1 << t)) - Xhat) // (1 << t)
            if B_t % 2:
                odd_state = True
                break
        one_bit = any((q >> t) & 1 for t in range(prev_A, A))
        if odd_state != one_bit:
            bad = (kind, m, A, "band event mismatch")
            break
        bands += 1
        prev_A = A
    if bad:
        break
check(bad is None, "(BAND) prefix compatibility and band-event equivalence",
      f"{bands} band checks" if bad is None else str(bad))

# CHECK 9 -- the nested-prefix reading really is false (the attack's warning).
# The parity word of the SEED 1 is w = (1,0,1,0,...) and nu(w) = 1: exactly one
# nonzero tape bit, yet [0,A_j) contains a nonzero event for every j.  So the
# nested reading is satisfied for infinitely many j while nu(w) terminates.
W1 = lambda n: 1 - (n % 2)                        # parities of 1,2,1,2,...
check(all(residue(W1, A) == 1 for A in (6, 8, 12, 19, 65)),
      "nested-prefix reading is FALSE: the seed-1 word has nu(w) = 1",
      "R_A = 1 at A = 6,8,12,19,65, i.e. one nonzero bit but a nonzero "
      "event in [0,A_j) for every j")


# --------------------------------------------------------------------------
# The gcd-23 canonical-weld witness, re-derived from the definitions
# --------------------------------------------------------------------------

wb = periodic11(12)                               # ones at block positions 2,3
d = bridge_data(wb, 19, 12)
o_exact, c_exact = cylinder(wb, 19)               # unreduced, to read C_A
check((o_exact, c_exact, d["D"], d["Xhat"], gcd(d["Xhat"], d["D"]))
      == (4, 41140, 7153, 88780, 23),
      "canonical-weld witness re-derived: period-11 mask 12 at (19,12)",
      f"O_A={o_exact} C_A={c_exact} D={d['D']} Xhat={d['Xhat']} "
      f"gcd={gcd(d['Xhat'], d['D'])}")

check(7153 == 23 * 311 and d["Xhat"] % 23 == 0 and d["Xhat"] % 311 != 0,
      "the witness's gcd is exactly 23 (D = 23 * 311)",
      f"88780 = 23*3860; 88780 mod 311 = {88780 % 311}")


# --------------------------------------------------------------------------
# NEW (CONVERGE's own result) -- THE WELD DICHOTOMY
#
#   (a) FREENESS.  2^A is a unit mod D, so the lift class Xhat + 2^A Z hits
#       every residue mod D.  Hence for EVERY word there is a lift in ANY
#       nonempty F <= Z/D.  "Some lift lies in L568's family" is vacuous.
#   (b) EQUIDISTRIBUTION.  prefix -> Xhat is a bijection {0,1}^A -> [0,2^A)
#       (CHECK 2 + multiplication by the odd D).  So for the canonical lift
#       the count of prefixes landing in F is EXACTLY #{x in [0,2^A):
#       x mod D in F} -- the "random" count, with no word structure.
#   (c) NONUNIT COUNT, exact, at every rung.
#   (d) Hence any informative weld needs a lift rule NOT determined by the
#       first A letters -- i.e. it must consume the tape tail.
# --------------------------------------------------------------------------

# (a) freeness, verified concretely: for the witness word, exhibit a lift in
# the unit part of any prescribed <2>-coset.
D = 7153
A = 19
Xhat = d["Xhat"]
target_coset = {pow(2, i, D) * 3 % D for i in range(10)}   # a sample <2>-coset
inv2A = pow(pow(2, A, D), -1, D)
found: tuple[int, int, int] = (0, 0, 0)
for tgt in sorted(target_coset):
    mm = (tgt - Xhat) % D * inv2A % D
    lift = Xhat + mm * (1 << A)
    if lift % D == tgt:
        found = (tgt, mm, lift)
        break
check(found != (0, 0, 0) and gcd(found[2], D) == 1,
      "(a) FREENESS: the gcd-23 word has a lift that IS an L568-shape unit",
      f"target={found[0]} m={found[1]} lift%D={found[2] % D} "
      f"gcd(lift,D)={gcd(found[2], D)}")

# the same lift has the identical A-bit tape prefix -- so membership is free
q_lift = (found[2] % (1 << A)) * pow(D % (1 << A), -1, 1 << A) % (1 << A)
check(q_lift == d["q"],
      "(a) FREENESS: that lift's A-bit tape prefix is unchanged",
      f"q={d['q']} == q_lift={q_lift}")


# (b) bijection -> exact counts.  Verified exhaustively at A=8 (rung j=3).
def exact_count_in(A: int, D: int, pred) -> int:
    """#{x in [0,2^A) : pred(x mod D)} exactly, by period-D blocks."""
    total = 1 << A
    full, rem = divmod(total, D)
    good_period = sum(1 for r in range(D) if pred(r))
    good_rem = sum(1 for r in range(rem) if pred(r))
    return full * good_period + good_rem


A8, K5, D8 = 8, 5, abs((1 << 8) - 3**5)
brute_unit = 0
brute_all = 0
for mask in range(1 << A8):
    bits = tuple((mask >> n) & 1 for n in range(A8))
    dd = bridge_data(lambda n, b=bits: b[n], A8, K5)
    brute_all += 1
    if gcd(dd["Xhat"], D8) == 1:
        brute_unit += 1
pred_unit = exact_count_in(A8, D8, lambda r: gcd(r, D8) == 1)
check(brute_all == (1 << A8) and brute_unit == pred_unit,
      "(b) EQUIDISTRIBUTION exact at rung j=3: brute force == period count",
      f"D={D8}: {brute_unit} unit prefixes of {1 << A8}; predicted {pred_unit}")

# also: Xhat really is a bijection onto [0,2^A) at A=8
xs = set()
for mask in range(1 << A8):
    bits = tuple((mask >> n) & 1 for n in range(A8))
    xs.add(bridge_data(lambda n, b=bits: b[n], A8, K5)["Xhat"])
check(len(xs) == (1 << A8), "(b) prefix -> Xhat is a bijection onto [0,2^A)",
      f"{len(xs)} distinct canonical numerators at A=8")


# (c0) THE UNIVERSAL KILL, factorisation-free.
#   R_A = 1 for the parity word of the seed 1 (w = 1,0,1,0,...), so
#   Xhat = (1 * D mod 2^A) = D whenever 0 < D < 2^A, whence
#   gcd(Xhat, D) = D > 1.  This refutes the universal canonical-lift unit
#   weld at EVERY rung with 1 < D < 2^A -- no census, no factorisation, and
#   the witness word is the trivial orbit's own word.
rows_c0 = []
bad = None
for (A, K) in want_rungs:
    Dj = abs((1 << A) - 3**K)
    dd = bridge_data(W1, A, K)
    ok = (dd["R"] == 1 and 1 < Dj < (1 << A) and dd["Xhat"] == Dj
          and gcd(dd["Xhat"], Dj) == Dj)
    rows_c0.append(((A, K), Dj, dd["Xhat"] == Dj, ok))
    if not ok:
        bad = ((A, K), Dj, dd["Xhat"])
        break
check(bad is None,
      "(c0) UNIVERSAL KILL: the seed-1 word gives Xhat = D at every rung",
      f"all 8 rungs: R_A=1, Xhat=D, gcd(Xhat,D)=D>1" if bad is None
      else str(bad))

# (c) exact nonunit counts at all eight rungs
def factorize(n: int) -> dict[int, int]:
    f = {}
    m, p = n, 2
    while p * p <= m:
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
        p += 1 if p == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


print()
print("(c) exact canonical-lift nonunit counts, all eight rungs")
print("     rung        D                     factors            "
      "nonunit prefixes / 2^A          ord_D(2)  index of <2>")
rows = []
for (A, K) in want_rungs:
    Dj = abs((1 << A) - 3**K)
    if Dj <= 1:
        continue
    fac = factorize(Dj) if Dj < 10**14 else None
    if fac is None:
        rows.append((A, K, Dj, None, None, None, None))
        continue
    phi = Dj
    for p in fac:
        phi = phi // p * (p - 1)
    nonunit = (1 << A) - exact_count_in(A, Dj, lambda r: gcd(r, Dj) == 1)
    order = None
    if Dj % 2:
        order = 1
        v = 2 % Dj
        while v != 1:
            v = v * 2 % Dj
            order += 1
            if order > 4 * 10**7:
                order = None
                break
    idx = phi // order if order else None
    rows.append((A, K, Dj, fac, nonunit, order, idx))
    print(f"  ({A:5d},{K:5d}) D={Dj:<22d} {str(sorted(fac.items())):<28s} "
          f"nonunit={nonunit} / 2^{A}   ord={order}  idx={idx}")

check(all(r[4] is None or r[4] > 0 for r in rows)
      and all(r[3] for r in rows_c0),
      "(c) every rung with D>1 has a POSITIVE nonunit prefix count",
      f"{sum(1 for r in rows if r[4] and r[4] > 0)} rungs with an exact "
      f"nonunit count; all {len(rows_c0)} rungs killed by (c0) unconditionally")

# (c') the count is exactly the "random" one, so the nonunit density is
# 1 - phi(D)/D up to the boundary term -- print it for the small rungs
for (A, K, Dj, fac, nonunit, order, idx) in rows:
    if fac is None or A > 100:
        continue
    phi = Dj
    for p in fac:
        phi = phi // p * (p - 1)
    dens = nonunit / (1 << A)
    print(f"    ({A},{K}): nonunit density {dens:.10f} vs "
          f"1 - phi(D)/D = {1 - phi / Dj:.10f}")


print()
print(f"CHECKS={CHECKS} FAILURES={len(FAILURES)}")
if FAILURES:
    print("FAILED: " + "; ".join(FAILURES))
    sys.exit(1)
print("RESULT PASS")
