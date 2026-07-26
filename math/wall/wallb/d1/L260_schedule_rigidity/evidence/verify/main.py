#!/usr/bin/env python3
"""L260 attack leg A: blind census reproduction (verifier_pool_5).

Reimplemented from the filed STATEMENT alone (not from evidence/main.py):
exact integers/Fractions, two independent evaluators. Exit 0 iff every
pinned numeric reproduces. --quick trims the window exhibit and l=180
witness. Any FAIL prints an explicit integer witness and exits 1.
"""
import sys
from fractions import Fraction

QUICK = "--quick" in sys.argv
fails = []


def check(name, ok, witness: object = ""):
    witness = str(witness)
    print(("[ok] " if ok else "[FAIL] ") + name + ("" if ok else f"  witness: {witness}"))
    if not ok:
        fails.append(name)


def v2(n):
    n = abs(n)
    assert n != 0
    return (n & -n).bit_length() - 1


# --- word algebra, evaluator 1: letter recursion -----------------------------
def affine_rec(w, q=3):
    k, c = 0, 0
    for p, b in enumerate(w):
        if b == 1:
            c = q * c + 2 ** p
            k += 1
    return k, c  # A_w(x) = (q^k x + c) / 2^len(w)


# --- evaluator 2: closed form ------------------------------------------------
def affine_closed(w, q=3):
    k = sum(w)
    c = 0
    for i, b in enumerate(w):
        if b == 1:
            k_i = sum(1 for j in range(i + 1, len(w)) if w[j] == 1)
            c += q ** k_i * 2 ** i
    return k, c


# --- evaluator 3: per-letter application at a rational point -----------------
def apply_word(w, x, q=3, c_sign=1):
    for b in w:
        x = (q * x + c_sign) / 2 if b == 1 else x / 2
    return x


def x_w(w, q=3, c_sign=1):
    k, c = affine_rec(w, q)
    den = 2 ** len(w) - q ** k
    return Fraction(c_sign * c, den)


# --- residue stepper (independent): parity word of residue r mod 2^depth ----
def word_of_residue(r, l, depth_extra=2, q=3):
    # steps a residue mod 2^(l+depth_extra); parity BEFORE each step
    mod = 2 ** (l + depth_extra)
    w = []
    for _ in range(l):
        b = r % 2
        w.append(b)
        r = (q * r + 1) // 2 % mod if b else r // 2 % mod
        # note: (q*r+1)//2 valid since q*r+1 even when r odd
    return tuple(w)


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


# ============ 1. composite identity on all words p <= 7 ======================
pts = [Fraction(1, 7), Fraction(3, 11)]
bad = None
for p in range(1, 8):
    for m in range(2 ** p):
        w = tuple((m >> i) & 1 for i in range(p))
        k1, c1 = affine_rec(w)
        k2, c2 = affine_closed(w)
        if (k1, c1) != (k2, c2):
            bad = (w, k1, c1, k2, c2)
            break
        for x in pts:
            if apply_word(w, x) != Fraction(3 ** k1 * x.numerator + c1 * x.denominator, x.denominator * 2 ** p):
                bad = (w, x)
                break
    if bad:
        break
check("composite identity (recursion = closed form = per-letter) on all p <= 7", bad is None, str(bad))

# ============ 2. full p <= 12 census =========================================
census = {}  # word -> x_w
n_words = 0
sup_neg_ok = True
eq_never = True
odd_den_ok = True
for p in range(1, 13):
    for m in range(2 ** p):
        w = tuple((m >> i) & 1 for i in range(p))
        n_words += 1
        k, c = affine_rec(w)
        den = 2 ** p - 3 ** k
        if den == 0:
            eq_never = False
        if den % 2 == 0:
            odd_den_ok = False
        xw = Fraction(c, den)
        census[w] = xw
        if k >= 1 and 3 ** k > 2 ** p and not xw < 0:
            sup_neg_ok = False
check("census size 8190 = 2^13 - 2", n_words == 8190, n_words)
check("3^k = 2^p never; denominator always odd", eq_never and odd_den_ok)
check("every supercritical word has x_w < 0", sup_neg_ok)

# integer realizers
pos = sorted({int(x) for x in census.values() if x.denominator == 1 and x > 0})
neg = sorted({int(x) for x in census.values() if x.denominator == 1 and x < 0})
check("positive integer realizers exactly {1, 2}", pos == [1, 2], pos)

# expected negatives: -1, {-5,-7,-10}, negated 17-cycle members
cyc17 = [17]
y = 17
for _ in range(11):
    y = (3 * y - 1) // 2 if y % 2 else y // 2
    if y != 17:
        cyc17.append(y)
check("17-cycle closes in 11 steps with 7 odd members",
      len(cyc17) == 11 and y == 17 and sum(1 for z in cyc17 if z % 2) == 7, (len(cyc17), y))
check("3^7 = 2187 > 2048 = 2^11", 3 ** 7 == 2187 and 2 ** 11 == 2048 and 3 ** 7 > 2 ** 11)
expected_neg = sorted({-1, -5, -7, -10} | {-z for z in cyc17})
check("negative integer realizers exactly the 15 expected", neg == expected_neg,
      f"got {neg} expected {expected_neg}")

# each member realizes its own rotation and closes in p steps
own_rot_ok = True
for w, xw in census.items():
    if xw.denominator == 1 and xw < 0:
        xv = int(xw)
        # fixed point: A_w(x_w) = x_w
        if apply_word(w, Fraction(xv)) != xw:
            own_rot_ok = False
        # own rotation: T-orbit of xv reads w (first p letters)
        z, wrd = xv, []
        for _ in range(len(w)):
            wrd.append(z % 2)
            z = T(z)
        if tuple(wrd) != w or z != xv:
            own_rot_ok = False
check("each negative realizer is A_w-fixed, reads its own word, closes in p steps", own_rot_ok)

# worked core
check("worked core: x_(1,1,0) = 5/(8-9) = -5", census[(1, 1, 0)] == Fraction(5, -1))
c5 = [5, 7, 10]
check("3n-1 cycle 5 -> 7 -> 10 -> 5 under (3y-1)/2",
      all(((3 * a - 1) // 2 if a % 2 else a // 2) == b for a, b in zip(c5, c5[1:] + c5[:1])))

# ============ 3. tight witnesses ==============================================
Ls = list(range(3, 61)) + ([] if QUICK else [180])
tight_ok = True
for l in Ls:
    x = 2 ** l - 5
    # 2-adic leg: v_2(x - (-5)) = l exactly
    if v2(x + 5) != l:
        tight_ok = False
    if x + 5 != 2 ** l:
        tight_ok = False
    # letterwise leg (cap at l+1 letters): agreement with (1,1,0)^inf exactly l
    z, agree = x, 0
    for j in range(l + 1):
        if z % 2 == (1, 1, 0)[j % 3]:
            agree += 1
            z = T(z)
        else:
            break
    if agree != l:
        tight_ok = False
    # phase floor 2^l <= x + 10 against all of {-5, -7, -10}
    for r in (-5, -7, -10):
        al = v2(x - r) if (x - r) % 2 == 0 else 0
        if al >= 1 and not 2 ** al <= x - r:
            tight_ok = False
    if not 2 ** l <= x + 10:
        tight_ok = False
check(f"tight witnesses x = 2^l - 5, l in {{3..60}}{'' if QUICK else ' u {180}'}: agreement EXACTLY l (2-adic + letterwise), x+5 = 2^l, phase floor", tight_ok)

# ============ 4. window exhibit (full mode) ===================================
if not QUICK:
    x0 = 2 ** 60 - 5
    N = 3000
    orbit = [x0]
    for _ in range(N):
        orbit.append(T(orbit[-1]))
    # growth ledger: 2^o (x_j + 1) <= 3^o (x_0 + 1), o = odd steps among first j
    o = 0
    ledger_ok = True
    for j in range(N):
        if 2 ** o * (orbit[j] + 1) > 3 ** o * (x0 + 1):
            ledger_ok = False
            break
        if orbit[j] % 2:
            o += 1
    check("growth ledger 2^o (x_j + 1) <= 3^o (x_0 + 1) at every step", ledger_ok)

    def agr(x):
        best = 0
        for r in (-5, -7, -10):
            d = x - r
            best = max(best, v2(d) if d % 2 == 0 else 0)
        return best

    # greedy segmentation: block at j has length agr(x_j) (>= 1 for this family)
    blocks = []
    j = 0
    floor_ok = True
    while j < N:
        l = agr(orbit[j])
        if l == 0:
            j += 1  # bare position (should not occur for both-parity family)
            continue
        # per-block floor at block start: 2^l <= x_j + a for the matching phase
        for r in (-5, -7, -10):
            d = orbit[j] - r
            if d % 2 == 0 and v2(d) == l and not 2 ** l <= d:
                floor_ok = False
        blocks.append(l)
        j += l
    check("per-block floor 2^l <= |d x + a| at every block start", floor_ok)
    check("window exhibit: EXACTLY 1447 agreement blocks", len(blocks) == 1447, len(blocks))
    check("maximal block 60, occurring once, as the first block",
          max(blocks) == 60 and blocks.count(60) == 1 and blocks[0] == 60,
          (max(blocks), blocks.count(60), blocks[0]))

# ============ 5. q-censuses at p <= 8 =========================================
for q, exp_neg, cyc in ((5, [-2, -1], [1, 2]), (9, [-4, -2, -1], [1, 4, 2])):
    negs = set()
    for p in range(1, 9):
        for m in range(2 ** p):
            w = tuple((m >> i) & 1 for i in range(p))
            k, c = affine_rec(w, q)
            den = 2 ** p - q ** k
            if den != 0 and c % den == 0:
                val = c // den
                if val < 0:
                    negs.add(val)
    check(f"q = {q} census p <= 8: negatives exactly {exp_neg}", sorted(negs) == exp_neg, sorted(negs))
    # cycle check under (qy-1)/2 full map
    ok = all((((q * a - 1) // 2 if a % 2 else a // 2)) == b for a, b in zip(cyc, cyc[1:] + cyc[:1]))
    check(f"{q}n-1 cycle {cyc} closes", ok)

# ============ 6. sigma block ==================================================
sig_ok = True
for w, xw in list(census.items())[:2000]:
    k, c = affine_rec(w)
    den = 2 ** len(w) - 3 ** k
    for cs in (1, -1):
        xc = Fraction(cs * c, den)
        # involution
        if xc != -Fraction(-cs * c, den):
            sig_ok = False
        # fixed point of A^c_w
        if apply_word(w, xc, c_sign=cs) != xc:
            sig_ok = False
        # sign law
        if k >= 1 and c > 0:
            sgn = 1 if den > 0 else -1
            if (xc > 0) != (cs * sgn > 0):
                sig_ok = False
check("sigma block: involution, A^c_w fixed point, sign law (sample 2000 words x both signs)", sig_ok)

# 17-cycle cell at c = -1
w17 = None
for w, xw in census.items():
    if xw == -17 and len(w) == 11:
        w17 = w
        break
k17, c17 = affine_rec(w17)
check("17-cycle cell: denominator 2^11 - 3^7 = -139 and x_w(-1) = 17",
      2 ** 11 - 3 ** 7 == -139 and Fraction(-1 * c17, 2 ** 11 - 3 ** 7) == 17, (c17,))
check("(1, 0, 0) core x_w = 1/5, no integer core", census[(1, 0, 0)] == Fraction(1, 5))

# ============ 7. parity consistency depth 26 + bijection leg ==================
dep = 12 if QUICK else 26
pc_ok = True
for w, xw in census.items():
    if xw.denominator == 1:
        xv = int(xw)
        # integer stepper
        z = xv
        # residue stepper mod 2^(dep+2) as independent leg
        r = xv % 2 ** (dep + 2)
        wr = word_of_residue(r, dep)
        wi = []
        for _ in range(dep):
            wi.append(z % 2)
            z = T(z)
        if tuple(wi) != wr or wr != tuple(w[i % len(w)] for i in range(dep)):
            pc_ok = False
check(f"parity consistency of every census integer realizer to depth {dep} (integer + residue steppers agree)", pc_ok)

bij_ok = True
for l in range(1, (10 if QUICK else 15)):
    seen = {word_of_residue(r, l) for r in range(2 ** l)}
    if len(seen) != 2 ** l:
        bij_ok = False
check(f"bijection words of length l <-> residues mod 2^l, l <= {9 if QUICK else 14}", bij_ok)

# ============ verdict =========================================================
print()
if fails:
    print(f"REFUTATION CANDIDATES: {len(fails)} failed: {fails}")
    sys.exit(1)
print(f"ALL REPRODUCED ({'quick' if QUICK else 'full'} mode) — attack leg A fails to refute")
