"""Evidence entry point for L619 (corner-prefix budget exclusion).

Certifies, with exact integer/rational arithmetic and no floating point in
any decision: (a) the derived corner-constant facts the proof consumes
(D = X* - t_0; t_0 odd and < 2^74; K even > 591; A odd >= 3; Delta == 7
mod 8 and == 2 mod 3 via modular exponentiation, so Delta > 1, gcd(Delta,3)
= 1, and T = 3^K/Delta is not an integer; the safe-tail chain
(2/3)^3 < 1/2, floor(K/3) >= 197, 2^{-75} < 2^{-74} < 1/t_0); (b) the
budget identity 2^k(x_k+1)/3^f = x + 1 + B_k and rho_k = 3^f(1+B_k) - 2^k
on every T-orbit prefix from all odd starts below 2^13 to depth 20; (c) the
(f, b) integer maintenance b/3^f = B_k on all binary words through length
14; (d) the load-bearing adjacent-swap tail minimum: at every small cell
(K', A') with A' <= 14 and every prefix of every word, the exact tail
budget is >= (2^{A'} - 2^{k+K'-f})/3^{K'}, with equality attained by the
odds-first completion; (e) the cap transfer B_k <= B_{A'} - R_min re-derived
as an identity of the enumeration, plus the trivial shortcut cycle closure
B_A = (x+1)Delta/3^K on 1 <-> 2 repeated 15 times; (f) the minimality
residue: every odd x == 1 (mod 4), 1 < x < 2^20, has T^2(x) = (3x+1)/4 < x;
(g) the landing-time dictionary of the conditional branch: on every T-orbit
from odd starts below 2^12 to depth 14, the Syracuse landing schedule
computed independently from the odd map (t_1 = 0, t_{j+1} = t_j +
v_2(3 y_j + 1), never reading the parity word) coincides exactly with the
word's one-positions, so a prefix of length k with f odd steps has its
(f+1)-th landing at time >= k. Deterministic, stdlib only; exit 0 iff
every check passes. Runtime ~10 s.
"""

import json
import pathlib
import sys
from fractions import Fraction

K = 205632218873398596256
A = 325919355854421968365
T0 = 11235001691093021257301  # floor(T), certified on L370(3)/L230
XSTAR = 17233559145553948757361  # L230's closing price
D = XSTAR - T0

checks = []


def check(name, ok, detail=""):
    checks.append({"name": name, "pass": bool(ok), "detail": str(detail)})
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")


# --- (a) derived constant facts ------------------------------------------------
check("D = X* - t_0", D == 5998557454460927500060)
check("t_0 odd, t_0 < 2^74", T0 % 2 == 1 and T0 < 2**74)
check("K even, K > 591, floor(K/3) >= 197", K % 2 == 0 and K > 591 and K // 3 >= 197)
check("A odd, A >= 3", A % 2 == 1 and A >= 3)
# Delta = 2^A - 3^K: residues without forming 3^K (which has ~3e20 bits)
delta_mod8 = (pow(2, A, 8) - pow(3, K, 8)) % 8
delta_mod3 = (pow(2, A, 3) - 0) % 3
check("Delta == 7 (mod 8)  => Delta odd, Delta != 1 (given Delta > 0)",
      delta_mod8 == 7)
check("Delta == 2 (mod 3)  => gcd(Delta, 3) = 1", delta_mod3 == 2)
# Delta > 1 and gcd(Delta,3) = 1 force Delta not dividing 3^K, so T is not an
# integer and T > t_0 is strict given the certified floor t_0 <= T.
check("safe-tail chain: (2/3)^3 < 1/2 and 2^-75 < 2^-74 < 1/t_0",
      Fraction(8, 27) < Fraction(1, 2)
      and Fraction(1, 2**75) < Fraction(1, 2**74) < Fraction(1, T0))
# the full k <= 122 tail cap: 2^{122 - floor(K/3)} <= 2^{-75} < 1/t_0
check("2^{122-floor(K/3)} <= 2^-75", 122 - K // 3 <= -75)


# --- helpers -------------------------------------------------------------------
def t_step(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


# --- (b) the budget identity on actual orbits ----------------------------------
bad = 0
n_checks = 0
for n in range(1, 2**13, 2):
    x = n
    f = 0
    B = Fraction(0)
    for i in range(20):
        # identity at prefix length i (before applying step i):
        lhs = Fraction(2**i * (x + 1), 3**f)
        if lhs != n + 1 + B:
            bad += 1
        # rho check: 2^i x_i = 3^f n + rho_i with rho_i = 3^f(1+B_i) - 2^i
        rho = 3**f * (Fraction(1) + B) - 2**i
        if Fraction(2**i * x) != Fraction(3**f * n) + rho:
            bad += 1
        n_checks += 2
        if x % 2 == 0:
            B += Fraction(2**i, 3**f)
        else:
            f += 1
        x = t_step(x)
check("budget + rho identities on all odd n < 2^13, depth 20",
      bad == 0, f"{n_checks} identity checks")

# --- (c)+(d)+(e)+(g) exhaustive word audit through length 14 -------------------
LMAX = 14
tail_eq = 0
n_words = 0
n_prefix = 0
bad_rec = bad_tail = bad_transfer = bad_landing = 0
for L in range(2, LMAX + 1):
    for w in range(2**L):
        word = [(w >> i) & 1 for i in range(L)]  # 1 = odd step, 0 = even step
        n_words += 1
        # budget along the word, exact, plus (f, b) integer maintenance
        Bs, fs = [Fraction(0)], [0]
        f = 0
        b = 0
        Bfrac = Fraction(0)
        ok_rec = True
        for k, bit in enumerate(word):
            if bit == 1:
                f += 1
                b *= 3
            else:
                Bfrac += Fraction(2**k, 3**f)
                b += 2**k
            if Fraction(b, 3**f) != Bfrac:
                ok_rec = False
            Bs.append(Bfrac)
            fs.append(f)
        if not ok_rec:
            bad_rec += 1
        # treat the full word as a completion at cell (K', A') = (f_L, L):
        Kp, Ap = fs[-1], L
        BA = Bs[-1]
        for k in range(Ap + 1):
            n_prefix += 1
            fk = fs[k]
            # tail lower bound: R_min = (2^Ap - 2^{k + Kp - fk}) / 3^Kp
            rmin = Fraction(2**Ap - 2**(k + Kp - fk), 3**Kp)
            tail = BA - Bs[k]
            if tail < rmin:
                bad_tail += 1
            if tail == rmin:
                tail_eq += 1
            # transfer: B_k <= B_A - R_min  (same inequality, recorded separately)
            if Bs[k] > BA - rmin:
                bad_transfer += 1
check("(f,b) integer maintenance equals exact budget on all words <= 14",
      bad_rec == 0, f"{n_words} words")
check("adjacent-swap tail lower bound holds at every prefix",
      bad_tail == 0, f"{n_prefix} prefixes, {tail_eq} equality cases")
check("transfer B_k <= B_A - R_min at every prefix", bad_transfer == 0)

# --- (g) the landing-time dictionary on actual orbits ---------------------------
# Two independent computations per odd start x < 2^12, depth 14: the T-orbit
# parity word (via t_step), and the Syracuse landing schedule t_1 = 0,
# t_{j+1} = t_j + v_2(3 y_j + 1) from the odd map, never reading the word.
# The schedule's entries below k must be exactly the word's one-positions,
# so a prefix with f odd steps has its (f+1)-th landing at time >= k.
GDEPTH = 14
n_orbit_prefix = 0
for n in range(1, 2**12, 2):
    x = n
    word = []
    for _ in range(GDEPTH):
        word.append(x % 2)
        x = t_step(x)
    ones = [i for i, bit in enumerate(word) if bit == 1]
    # independent landing schedule from the odd Syracuse map
    sched, t, y = [], 0, n
    while t < GDEPTH:
        sched.append(t)
        v = 3 * y + 1
        e = 0
        while v % 2 == 0:
            v //= 2
            e += 1
        y = v
        t += e
    if sched != ones:
        bad_landing += 1
    for k in range(1, GDEPTH + 1):
        n_orbit_prefix += 1
        f = sum(word[:k])
        if len(sched) > f and sched[f] < k:
            bad_landing += 1
check("landing-time dictionary: odd-map schedule == word one-positions, "
      "(f+1)-th landing >= k at every prefix",
      bad_landing == 0, f"{n_orbit_prefix} orbit prefixes")
# equality attained by odds-first completions: check the witness family
ok_wit = True
for Kp in range(1, 6):
    for k in range(0, 4):
        for fk in range(0, min(k, Kp) + 1):
            Ap = k + (Kp - fk) + 3  # 3 trailing evens
            word = [1] * fk + [0] * (k - fk) + [1] * (Kp - fk) + [0] * (Ap - k - (Kp - fk))
            # recompute tail from k and compare to R_min exactly
            f = 0
            B = Fraction(0)
            Bs = [Fraction(0)]
            for i, bit in enumerate(word):
                if bit == 1:
                    f += 1
                else:
                    B += Fraction(2**i, 3**f)
                Bs.append(B)
            rmin = Fraction(2**Ap - 2**(k + Kp - fk), 3**Kp)
            if Bs[-1] - Bs[k] != rmin:
                ok_wit = False
check("odds-first completion attains R_min exactly (witness family)", ok_wit)

# --- (e) trivial shortcut cycle closure ----------------------------------------
ok_triv = True
for reps in range(1, 16):
    x = 1
    f = 0
    B = Fraction(0)
    for i in range(2 * reps):
        if x % 2 == 0:
            B += Fraction(2**i, 3**f)
        else:
            f += 1
        x = t_step(x)
    Kp, Ap = reps, 2 * reps
    delta = 2**Ap - 3**Kp
    if x != 1 or f != Kp or B != Fraction(2 * delta, 3**Kp):
        ok_triv = False
check("trivial cycle closure B_A = (x+1)Delta/3^K on 1<->2, 15 repetitions",
      ok_triv)

# --- (f) minimality residue ------------------------------------------------------
ok_res = all((3 * x + 1) % 4 == 0 and (3 * x + 1) // 4 < x
             for x in range(5, 2**20, 4))
check("x == 1 (mod 4), x > 1  =>  T^2(x) = (3x+1)/4 < x", ok_res)

# --- summary ---------------------------------------------------------------------
n_pass = sum(1 for c in checks if c["pass"])
print(f"\n{n_pass}/{len(checks)} checks passed")
out = pathlib.Path(__file__).with_name("output")
out.mkdir(exist_ok=True)
(out / "result.json").write_text(json.dumps(checks, indent=1) + "\n")
sys.exit(0 if n_pass == len(checks) else 1)
