"""Grader spot-checks for the L411 review (subject frozen on 2026-09-18T14:25:53Z).

Independent of the reviewer's code.  Primitives used here:
  * periodic points come from composing the affine branch maps with exact
    Fractions and solving the fixed-point equation (not from the rho sum);
  * Christoffel membership uses the balanced-Lyndon characterization, cross
    checked against the statement's floor formula on small slopes.
Standard library only.
"""
from fractions import Fraction
from itertools import product
from math import gcd


# --- conventions of the statement -------------------------------------------

def T(x, c):
    return (3 * x + c) / 2 if x % 2 else x / 2


def word_of_cycle(x0, c):
    """Parity word of the T_c orbit of the integer x0, which must be periodic."""
    word, x = [], x0
    while True:
        word.append(int(x % 2))
        x = T(Fraction(x), c)
        if x == x0:
            return tuple(word)


def rho_D_statement(w, c):
    """rho_c(w) and D(w) exactly as the statement defines them."""
    b = sum(w)
    D = 2 ** len(w) - 3 ** b
    rho = 0
    for k, letter in enumerate(w):
        if letter:
            rho += c * 3 ** sum(w[k + 1:]) * 2 ** k
    return rho, D


def fixed_point_affine(w, c):
    """Periodic point of T_c with word w by composing affine maps a x + b."""
    a, b = Fraction(1), Fraction(0)
    for letter in w:
        if letter:
            a, b = Fraction(3, 2) * a, Fraction(3, 2) * b + Fraction(c, 2)
        else:
            a, b = a / 2, b / 2
    return b / (1 - a)


def christoffel_formula(p, q):
    n = p + q
    return tuple((i + 1) * p // n - i * p // n for i in range(n))


def is_balanced_cyclic(w):
    ww = w + w
    for L in range(1, len(w)):
        counts = {sum(ww[i:i + L]) for i in range(len(w))}
        if max(counts) - min(counts) > 1:
            return False
    return True


def is_primitive(w):
    n = len(w)
    return all(w[:d] * (n // d) != w for d in range(1, n) if n % d == 0)


def is_lower_christoffel(w):
    """Balanced-Lyndon characterization: primitive, cyclically balanced, and
    the lexicographically smallest rotation (0 < 1).  Trivial words admitted."""
    if len(w) == 1:
        return True
    if not is_primitive(w) or not is_balanced_cyclic(w):
        return False
    return all(w <= w[r:] + w[:r] for r in range(1, len(w)))


def christoffel_power(s):
    """(root, exponent, (p, q)) if s is a power of a lower Christoffel word."""
    n = len(s)
    for d in range(1, n + 1):
        if n % d == 0 and s[:d] * (n // d) == s:
            r = s[:d]
            if is_lower_christoffel(r):
                return r, n // d, (sum(r), d - sum(r))
            return None
    return None


def in_family(pu, pv):
    """TP's hypotheses on the pair of slopes (p, q)."""
    if pu == pv:
        return False, "same word"
    farey = abs(pu[0] * pv[1] - pv[0] * pu[1]) == 1
    Du = 2 ** sum(pu) - 3 ** pu[0]
    Dv = 2 ** sum(pv) - 3 ** pv[0]
    reasons = []
    if not farey:
        reasons.append("not Farey-adjacent")
    if Du * Dv < 0:
        reasons.append("opposite-sign D")
    if Du * Dv > 0 and abs(Du * Dv) < 2:
        reasons.append("|D(u)D(v)| = 1 (fence)")
    return not reasons, reasons or ["IN FAMILY"]


def S(w):
    return "".join(map(str, w))


# --- 0. self-check of the Christoffel characterization -----------------------

bad = 0
for p in range(0, 25):
    for q in range(0, 25):
        if (p, q) == (0, 0) or gcd(p, q) != 1:
            continue
        w = christoffel_formula(p, q)
        if not is_lower_christoffel(w):
            bad += 1
# and the converse on all words up to length 12
for n in range(1, 13):
    for w in product((0, 1), repeat=n):
        if is_lower_christoffel(w):
            p, q = sum(w), n - sum(w)
            if gcd(p, q) != 1 or christoffel_formula(p, q) != w:
                bad += 1
print(f"[0] balanced-Lyndon characterization vs floor formula: mismatches = {bad}")

# --- 1. the witness: the eleven-element T_{-1} cycle through 17 ---------------

w17 = word_of_cycle(17, -1)
rho, D = rho_D_statement(w17, -1)
print(f"[1] T_-1 orbit of 17 has word {S(w17)} (length {len(w17)}, {sum(w17)} ones), "
      f"D = {D}, rho_-1 = {rho}, rho/D = {Fraction(rho, D)}, "
      f"affine fixed point = {fixed_point_affine(w17, -1)}")
assert Fraction(rho, D) == 17 and fixed_point_affine(w17, -1) == 17
print(f"    |D| = 1?  {abs(D) == 1}   (so this known cycle is NOT at the |D| = 1 fence)")

known = {
    "T+1 {1,2}": word_of_cycle(1, +1),
    "T-1 {1}": word_of_cycle(1, -1),
    "T-1 {5,7,10}": word_of_cycle(5, -1),
    "T-1 17-cycle": w17,
}
for name, W in known.items():
    hits = []
    for k in (1, 2, 3):
        w = W * k
        for r in range(len(w)):
            wr = w[r:] + w[:r]
            for cut in range(1, len(wr)):
                a, b = christoffel_power(wr[:cut]), christoffel_power(wr[cut:])
                if a and b:
                    ok, why = in_family(a[2], b[2])
                    hits.append((k, S(wr), S(a[0]), a[1], S(b[0]), b[1], why))
    fam = [h for h in hits if h[6] == ["IN FAMILY"]]
    clauses = sorted({c for h in hits for c in h[6]})
    print(f"    {name}: word {S(W)}, D = {rho_D_statement(W, 1)[1]}; "
          f"two-Christoffel-block factorizations of W^k (k<=3): {len(hits)}; "
          f"in TP's family: {len(fam)}; excluding clauses seen: {clauses}")
rots = [w17[r:] + w17[:r] for r in range(len(w17))]
print(f"    rotations of the 17-cycle word that are balanced: {sum(map(is_balanced_cyclic, rots))} of 11")

# --- 2. Catalan fence: which pairs does |D(u)D(v)| >= 2 remove? --------------

sols = [(n, b) for n in range(1, 80) for b in range(0, 60) if abs(2 ** n - 3 ** b) == 1]
print(f"[2] solutions of 2^n - 3^b = +-1 with n < 80: {sols}")
fence_words = [(p, q) for p in range(0, 40) for q in range(0, 40)
               if (p, q) != (0, 0) and gcd(p, q) == 1 and abs(2 ** (p + q) - 3 ** p) == 1]
fence_pairs = [(a, b) for a in fence_words for b in fence_words if a < b
               and abs(a[0] * b[1] - b[0] * a[1]) == 1
               and (2 ** sum(a) - 3 ** a[0]) * (2 ** sum(b) - 3 ** b[0]) > 0]
print(f"    Christoffel words with |D| = 1: {[S(christoffel_formula(*s)) for s in fence_words]}; "
      f"same-sign Farey-adjacent pairs among them: "
      f"{[(S(christoffel_formula(*a)), S(christoffel_formula(*b))) for a, b in fence_pairs]}")
for a, b in fence_pairs:
    u, v = christoffel_formula(*a), christoffel_formula(*b)
    ints = sum(1 for m in range(1, 31) for n in range(1, 31)
               if fixed_point_affine(u * m + v * n, 1).denominator == 1)
    print(f"    pair ({S(u)}, {S(v)}): integer periodic points among u^m v^n, m,n<=30: {ints}")

# --- 3. mediant / interval lemma and the trapping of -17 -----------------------

viol_formula = viol_sign = viol_between = 0
tested = 0
slopes = [(0, 1), (1, 0)] + [(p, q) for p in range(1, 25) for q in range(1, 17) if gcd(p, q) == 1]
for pu in slopes:
    for pv in slopes:
        if pu >= pv or not in_family(pu, pv)[0]:
            continue
        u, v = christoffel_formula(*pu), christoffel_formula(*pv)
        xu, xv = fixed_point_affine(u, 1), fixed_point_affine(v, 1)
        bv = sum(v)
        for m in range(1, 6):
            for n in range(1, 6):
                tested += 1
                Dum = 2 ** (m * len(u)) - 3 ** (m * sum(u))
                Dvn = 2 ** (n * len(v)) - 3 ** (n * bv)
                P = 2 ** (m * len(u)) * Dvn
                Q = 3 ** (n * bv) * Dum
                x = fixed_point_affine(u * m + v * n, 1)
                if x != (xu * Q + xv * P) / (P + Q):
                    viol_formula += 1
                if P * Q <= 0:
                    viol_sign += 1
                if not (min(xu, xv) < x < max(xu, xv)):
                    viol_between += 1
                Dw = 2 ** len(u * m + v * n) - 3 ** sum(u * m + v * n)
                if Dw != P + Q:
                    viol_formula += 1
print(f"[3] mediant lemma on {tested} cases (p<=24, q<=16, m,n<=5): formula violations = {viol_formula}, "
      f"sign violations = {viol_sign}, not-strictly-between = {viol_between}")
u, v = christoffel_formula(2, 1), christoffel_formula(7, 4)
xu, xv = fixed_point_affine(u, 1), fixed_point_affine(v, 1)
print(f"    u = {S(u)} (2/1), v = {S(v)} (7/4): family? {in_family((2, 1), (7, 4))}; "
      f"D(u) = {rho_D_statement(u, 1)[1]}, D(v) = {rho_D_statement(v, 1)[1]}; "
      f"x_u = {xu}, x_v = {float(xv):.4f}; -17 strictly inside? {min(xu, xv) < -17 < max(xu, xv)}")
print(f"    mirrored 17-cycle points inside that interval: "
      f"{[y for y in (-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34) if min(xu, xv) < y < max(xu, xv)]}")
print(f"    T_+1 orbit of -17: {S(word_of_cycle(-17, +1))} (word), a genuine T_+1 cycle: "
      f"{fixed_point_affine(word_of_cycle(-17, +1), 1) == -17}")

# --- 4. rotation invariance and the |D|/2 bound as non-integrality -----------

viol_rot = viol_equiv = 0
for n in range(1, 13):
    for w in product((0, 1), repeat=n):
        rho, D = rho_D_statement(w, 1)
        g = gcd(abs(rho), abs(D))
        for r in range(1, n):
            wr = w[r:] + w[:r]
            rr, Dr = rho_D_statement(wr, 1)
            if gcd(abs(rr), abs(Dr)) != g:
                viol_rot += 1
        if (g <= abs(D) // 2) == (rho % D == 0):
            viol_equiv += 1
        rm, Dm = rho_D_statement(w, -1)
        if rm != -rho or Dm != D:
            viol_equiv += 1
print(f"[4] all words n<=12: gcd rotation-invariance violations = {viol_rot}; "
      f"cases where 'gcd <= |D|/2' is not the exact negation of 'D | rho' (or rho_-1 != -rho_+1) = {viol_equiv}")

# --- 5. independent counterexample search, affine primitive -------------------

slopes = [(0, 1), (1, 0)] + [(p, q) for p in range(1, 31) for q in range(1, 21) if gcd(p, q) == 1]
pairs = cases = integers = 0
for pu in slopes:
    for pv in slopes:
        if pu >= pv or not in_family(pu, pv)[0]:
            continue
        pairs += 1
        u, v = christoffel_formula(*pu), christoffel_formula(*pv)
        for m in range(1, 6):
            for n in range(1, 6):
                cases += 1
                for c in (1, -1):
                    if fixed_point_affine(u * m + v * n, c).denominator == 1:
                        integers += 1
                        print("    COUNTEREXAMPLE", pu, pv, m, n, c)
print(f"[5] independent search p<=30, q<=20, m,n<=5, both signs, trivial words admitted: "
      f"pairs = {pairs}, concatenations = {cases}, integer periodic points = {integers}")

# --- 6. trivial-word pairs (omitted by the evidence) -------------------------

integers = 0
for q in range(2, 13):
    u, v = (0,), christoffel_formula(1, q)
    assert in_family((0, 1), (1, q))[0]
    for m in range(1, 11):
        for n in range(1, 11):
            integers += fixed_point_affine(u * m + v * n, 1).denominator == 1
for p in range(3, 13):
    u, v = (1,), christoffel_formula(p, 1)
    assert in_family((1, 0), (p, 1))[0]
    for m in range(1, 11):
        for n in range(1, 11):
            integers += fixed_point_affine(u * m + v * n, 1).denominator == 1
print(f"[6] trivial-word pairs (0, 0^q 1) q=2..12 and (1, 01^p) p=3..12, m,n<=10: integer periodic points = {integers}")
