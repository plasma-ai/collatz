#!/usr/bin/env python3
"""Reviewer's independent leg for L30 (golden-mean conjugacy).

Structurally different routes from the author's evidence/main.py:

A. Inverse Terras map built by BACKWARD recursion on the word
   (r = 2 r' for w_0 = 0, r = (2 r' - 1) 3^{-1} mod 2^k for w_0 = 1),
   then checked forward with the reviewer's own T; exhaustive k <= 16.
   Author's route is forward enumeration of class words.
B. Preimage towers of C in Z_2 by BACKWARD enumeration: for every
   y mod 2^k, the set of x mod 2^{k+1} with C(x) == y (mod 2^k) is
   exactly {2y} plus the two lifts of (y - 1) 3^{-1} when y is even,
   {2y} alone when y is odd; plus the explicit 2-adic expansions of
   -1/3 (odd preimage of 0) and 1/3 (odd preimage of 2), and the
   check that (1 - 1)/3 = 0 is even (so 1 has one preimage).
C. Golden-mean counting by transfer matrix [[1,1],[1,0]]^L (not
   enumeration) and the binomial identity sum_a C(L-a, a) = F(L+1)
   = #GM words of length L ending in 0 = #{t : |psi(t)| = L}.
D. Itinerary identity pi = psi o Q over EVERY residue class mod 2^k
   (this covers negative and non-integer 2-adic points at finite
   precision), computed with precision-tracking arithmetic, k <= 14.
E. Closed form for nu on residue classes: nu(r + 2^k Z_2) equals
   mu_M[psi(class_word)] and equals (4/3) 2^-k (r even) or (2/3) 2^-k
   (r odd); the Perron-Frobenius fixed-point equation
   f(y) = f(2y)/2 + [y even] f((y-1)/3) for f = 4/3 / 2/3; nu(odds) = 1/3;
   C-invariance of nu on every residue class mod 2^k by backward
   preimage enumeration; the ball bound nu(ball) <= (4/3) 2^-k -> 0.
F. Markov cylinder maxima by dynamic programming: the proof's
   pairing bound (2/3)(1/2)^floor((m-1)/2), the proof's SHARP maximum
   (2/3)(1/2)^floor(m/2) attained by the alternating word(s), and the
   stationary vector as the left eigenvector of P (exact Fractions).
G. Haar defect by backward balls: for every ball b + 2^j Z_2 (j >= 1),
   the preimage is 2B (mass 2^-(j+1)) union (B-1)/3 (mass 2^-j, odd,
   present iff b even), the two pieces are disjoint, giving 3/2 and
   1/2 exactly; cross-checked by forward counting at the MINIMAL
   modulus k = j + 1; and Haar IS T-invariant on every ball
   (T^{-1} B = 2B union (2B - 1)/3, both of mass 2^-(j+1)).
H. Periodic-point census: #Fix(C^n) on Z_2 (computed exactly in
   Q intersect Z_2 by solving the affine cycle equations) equals
   trace(A^n) = Lucas(n), the periodic count of sigma on Sigma_GM,
   for n <= 12 -- a conjugacy invariant the author's evidence does
   not test.

Exact integer/Fraction arithmetic only. Exit 0 iff every check passes.
"""

import sys
from fractions import Fraction
from itertools import product
from math import comb

FAILS = []


def check(name, ok):
    print(f'  [{"ok" if ok else "FAIL"}] {name}')
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------- own maps
def C(x):
    return x // 2 if x % 2 == 0 else 3 * x + 1


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def inv3(mod):
    return pow(3, -1, mod)


# ------------------------------------------------ A. inverse Terras
def residue_of_word(w):
    """Backward recursion: residue mod 2^len(w) with T-parity word w."""
    k = len(w)
    if k == 0:
        return 0
    r_next = residue_of_word(w[1:])  # mod 2^(k-1)
    mod = 1 << k
    if w[0] == 0:
        return (2 * r_next) % mod
    return ((2 * r_next - 1) * inv3(mod)) % mod


def t_word_of_residue(r, k):
    """First k T-parities of ANY 2-adic point congruent to r mod 2^k,
    computed with precision tracking (r known mod 2^k, T lowers
    precision by exactly one bit per step)."""
    out = []
    mod = 1 << k
    for _ in range(k):
        p = r % 2
        out.append(p)
        r = (r // 2) if p == 0 else ((3 * r + 1) // 2)
        mod //= 2
        r %= mod
    return tuple(out)


def leg_A(k_max=16):
    ok = True
    for k in range(0, k_max + 1):
        seen = set()
        for w in product((0, 1), repeat=k):
            r = residue_of_word(w)
            ok = ok and t_word_of_residue(r, k) == w
            seen.add(r)
        ok = ok and len(seen) == (1 << k)  # inverse is onto residues
    check(f'A. inverse Terras by backward recursion: every word of length '
          f'k <= {k_max} has a residue whose T-word is that word; the '
          f'inverse is onto residues (bijection)', ok)
    # coherence of the tower: residue(w|k) == residue(w) mod 2^k
    ok = True
    for w in product((0, 1), repeat=12):
        r = residue_of_word(w)
        for k in range(13):
            ok = ok and residue_of_word(w[:k]) == r % (1 << k)
    check('A. coherence: truncating the word truncates the residue '
          '(all words of length 12, all k <= 12)', ok)


# ------------------------------------------ B. preimage towers of C
def leg_B(k_max=12):
    ok = True
    for k in range(1, k_max + 1):
        mod, mod2 = 1 << k, 1 << (k + 1)
        i3 = inv3(mod)
        for y in range(mod):
            pre = {x for x in range(mod2) if C(x) % mod == y}
            odd_root = ((y - 1) * i3) % mod
            expected = {(2 * y) % mod2}
            if y % 2 == 0:
                expected |= {odd_root, odd_root + mod}
                ok = ok and odd_root % 2 == 1
            else:
                ok = ok and odd_root % 2 == 0
            ok = ok and pre == expected
    check(f'B. backward preimage enumeration mod 2^(k+1) over 2^k: '
          f'C^-1(y) is {{2y}} + lifts of (y-1)/3 iff y even, else {{2y}}; '
          f'k <= {k_max}', ok)
    # explicit 2-adic expansions of -1/3 and 1/3 to 64 bits
    mod = 1 << 64
    m13 = (-inv3(mod)) % mod
    p13 = inv3(mod)
    ok = (m13 % 2 == 1 and (3 * m13 + 1) % mod == 0        # C(-1/3) = 0
          and p13 % 2 == 1 and (3 * p13 + 1) % mod == 2     # C(1/3) = 2
          and (1 - 1) % 2 == 0)                             # (1-1)/3 = 0 even
    check(f'B. y = 0: odd preimage -1/3 = ...{m13 % 256:08b} (odd), C(-1/3) = 0; '
          f'y = 2: odd preimage 1/3 = ...{p13 % 256:08b}; y = 1: (1-1)/3 = 0 '
          f'is even, so 1 has only the preimage 2', ok)
    check('B. surjectivity witness: C(2y) = y for every y (2y even)',
          all(C(2 * y) == y for y in range(-5000, 5000)))


# ----------------------------------- C. golden-mean counting identities
def matpow(M, n):
    R = [[1, 0], [0, 1]]
    for _ in range(n):
        R = [[sum(R[i][t] * M[t][j] for t in range(2)) for j in range(2)]
             for i in range(2)]
    return R


def leg_C(L_max=40):
    A = [[1, 1], [1, 0]]
    fib = [0, 1]
    while len(fib) < L_max + 3:
        fib.append(fib[-1] + fib[-2])
    ok = True
    for L in range(1, L_max + 1):
        P = matpow(A, L - 1)  # walks with L vertices use L - 1 edges
        total = sum(P[i][j] for i in range(2) for j in range(2))
        ok = ok and total == fib[L + 2]                 # #GM words length L
        end0 = P[0][0] + P[1][0]                        # words ending in 0
        ok = ok and end0 == fib[L + 1]
        psi_count = sum(comb(L - a, a) for a in range(L // 2 + 1))
        ok = ok and psi_count == fib[L + 1]             # #{t: |psi(t)| = L}
    check(f'C. transfer-matrix count of GM words = F(L+2); words ending in 0 '
          f'= F(L+1) = sum_a C(L-a,a) = #{{t : |psi(t)| = L}}; L <= {L_max}', ok)


# ------------------------------- D. itinerary identity on all residues
def psi(t):
    out = []
    for s in t:
        out.extend((1, 0) if s else (0,))
    return tuple(out)


def c_word_of_residue(r, k):
    """First k C-parities of ANY 2-adic point == r mod 2^k, with
    precision tracking (even step loses one bit, odd step none)."""
    out = []
    mod = 1 << k
    for _ in range(k):
        p = r % 2
        out.append(p)
        if p == 0:
            r //= 2
            mod //= 2
        else:
            r = 3 * r + 1
        r %= mod
    return tuple(out)


def leg_D(k_max=14):
    ok = True
    for k in range(1, k_max + 1):
        for r in range(1 << k):
            tw = t_word_of_residue(r, k)
            expect = psi(tw)[:k]              # first k C-parities predicted
            got = c_word_of_residue(r, k)
            ok = ok and got == expect
            ok = ok and all(not (got[i] and got[i + 1]) for i in range(k - 1))
    check(f'D. pi = psi o Q on every residue class mod 2^k (all 2-adic '
          f'points at finite precision, negatives included), no factor 11; '
          f'k <= {k_max}', ok)
    # negative integers directly (exact, 200 C-steps)
    ok = True
    for n in list(range(-3000, 0)) + [-(2**90 + 17), -(3**40 + 5)]:
        tw = tuple(T_iter_parities(n, 100))
        expect = psi(tw)
        got = tuple(C_iter_parities(n, len(expect)))
        ok = ok and got == expect
    check('D. pi = psi o Q on negative integers n in [-3000, -1] and two '
          'large negatives, 100 T-steps each', ok)


def T_iter_parities(n, k):
    for _ in range(k):
        yield n % 2
        n = T(n)


def C_iter_parities(n, k):
    for _ in range(k):
        yield n % 2
        n = C(n)


# ----------------------------------------- E. nu on residue classes
PI0, PI1 = Fraction(2, 3), Fraction(1, 3)
P = {(0, 0): Fraction(1, 2), (0, 1): Fraction(1, 2), (1, 0): Fraction(1)}


def mu_M(word):
    if not word:
        return Fraction(1)
    mass = PI0 if word[0] == 0 else PI1
    for a, b in zip(word, word[1:]):
        mass *= P.get((a, b), Fraction(0))
    return mass


def nu_class(r, k):
    """nu(r + 2^k Z_2) = mu_M[psi(Q-word of the class)]."""
    return mu_M(psi(t_word_of_residue(r, k)))


def f_density(x):
    return Fraction(4, 3) if x % 2 == 0 else Fraction(2, 3)


def leg_E(k_max=12):
    ok = True
    for k in range(1, k_max + 1):
        mod = 1 << k
        total = Fraction(0)
        odd_total = Fraction(0)
        for r in range(mod):
            nu = nu_class(r, k)
            ok = ok and nu == f_density(r) * Fraction(1, mod)
            ok = ok and nu <= Fraction(4, 3) / mod
            total += nu
            if r % 2:
                odd_total += nu
        ok = ok and total == 1 and odd_total == Fraction(1, 3)
    check(f'E. nu(r + 2^k Z_2) = mu_M[psi(class word)] = (4/3)2^-k (r even), '
          f'(2/3)2^-k (r odd); total 1; nu(odds) = 1/3; ball bound '
          f'(4/3)2^-k; k <= {k_max}', ok)
    # Perron-Frobenius fixed point of the density
    ok = True
    for y in range(-2000, 2000):
        rhs = f_density(2 * y) / 2
        if y % 2 == 0:
            rhs += f_density(-1)  # (y-1)/3 is odd for even y
        ok = ok and rhs == f_density(y)
    check('E. Perron-Frobenius: f(y) = f(2y)/2 + [y even] f((y-1)/3) holds '
          'for f = 4/3 on evens, 2/3 on odds', ok)
    # C-invariance of nu on classes by backward preimage enumeration
    ok = True
    for k in range(1, 11):
        mod, mod2 = 1 << k, 1 << (k + 1)
        for y in range(mod):
            pre_mass = sum(nu_class(x, k + 1) for x in range(mod2)
                           if C(x) % mod == y)
            ok = ok and pre_mass == nu_class(y, k)
    check('E. C-invariance of nu on every residue class mod 2^k via '
          'backward preimage enumeration mod 2^(k+1), k <= 10', ok)
    # Haar is NOT nu: density differs; and nu ~ Haar with bounds
    check('E. nu != Haar: nu(2 Z_2) = 2/3 vs Haar 1/2; densities in [2/3, 4/3]',
          nu_class(0, 1) == Fraction(2, 3) and nu_class(1, 1) == Fraction(1, 3))


# ---------------------------------------- F. Markov cylinder maxima
def leg_F(m_max=24):
    # stationary vector as left eigenvector, exact
    pi = (PI0, PI1)
    lhs0 = pi[0] * P[(0, 0)] + pi[1] * P[(1, 0)]
    lhs1 = pi[0] * P[(0, 1)]
    check('F. (2/3, 1/3) is the left fixed vector of P (exact)',
          lhs0 == pi[0] and lhs1 == pi[1] and pi[0] + pi[1] == 1)
    # uniqueness: solve pi P = pi, sum 1 exactly: pi1 = pi0/2, pi0 + pi0/2 = 1
    check('F. stationary vector unique: pi1 = pi0 * P(0,1) forces (2/3, 1/3)',
          Fraction(1) / (1 + P[(0, 1)]) == Fraction(2, 3))
    ok = True
    for m in range(1, m_max + 1):
        # DP over last symbol: best[m][a] = max mass of length-m admissible
        # word ending in a
        best = {0: PI0, 1: PI1}
        argbest = {0: (0,), 1: (1,)}
        for _ in range(m - 1):
            nb, na = {}, {}
            for b in (0, 1):
                cands = [(best[a] * P[(a, b)], argbest[a] + (b,))
                         for a in (0, 1) if (a, b) in P]
                nb[b], na[b] = max(cands)
            best, argbest = nb, na
        mx = max(best.values())
        word = argbest[max(best, key=best.get)]
        sharp = Fraction(2, 3) * Fraction(1, 2**(m // 2))
        pairing = Fraction(2, 3) * Fraction(1, 2**((m - 1) // 2))
        alt = all(word[i] != word[i + 1] for i in range(m - 1))
        ok = ok and mx == sharp and sharp <= pairing and alt
        # every admissible cylinder obeys the pairing bound (exhaustive, m<=16)
        if m <= 16:
            for w in product((0, 1), repeat=m):
                if any(w[i] and w[i + 1] for i in range(m - 1)):
                    continue
                ok = ok and mu_M(w) <= pairing
    check(f'F. sharp maximum cylinder mass = (2/3)(1/2)^floor(m/2), attained '
          f'at an alternating word, <= pairing bound (2/3)(1/2)^floor((m-1)/2) '
          f'(DP, m <= {m_max}; exhaustive bound check m <= 16)', ok)
    # sigma-invariance and consistency (row sums) at the cylinder level
    ok = True
    for m in range(1, 15):
        for w in product((0, 1), repeat=m):
            if any(w[i] and w[i + 1] for i in range(m - 1)):
                continue
            ok = ok and mu_M((0,) + w) + mu_M((1,) + w) == mu_M(w)
            ok = ok and mu_M(w + (0,)) + mu_M(w + (1,)) == mu_M(w)
    check('F. sigma^-1 additivity and Kolmogorov consistency on all admissible '
          'cylinders, m <= 14', ok)


# ---------------------------------------- G. Haar defect by balls
def leg_G(j_max=10):
    ok = True
    for j in range(1, j_max + 1):
        mod = 1 << j
        i3 = inv3(mod)
        for b in range(mod):
            haar_B = Fraction(1, mod)
            # 2B = 2b + 2^(j+1) Z_2 : mass 2^-(j+1)
            pre = Fraction(1, 2 * mod)
            if b % 2 == 0:
                c = ((b - 1) * i3) % mod      # (B-1)/3 = c + 2^j Z_2, c odd
                ok = ok and c % 2 == 1
                pre += Fraction(1, mod)
                # disjointness: 2B is even, (B-1)/3 is odd
            ratio = pre / haar_B
            ok = ok and ratio == (Fraction(3, 2) if b % 2 == 0 else Fraction(1, 2))
            # forward count at minimal modulus k = j + 1
            k = j + 1
            cnt = sum(1 for x in range(1 << k) if C(x) % mod == b)
            ok = ok and Fraction(cnt, 1 << k) == pre
            # T-invariance: T^-1 B = 2B  U  (2B - 1)/3, each of mass 2^-(j+1)
            c2 = ((2 * b - 1) * inv3(2 * mod)) % (2 * mod)
            ok = ok and c2 % 2 == 1
            tcnt = sum(1 for x in range(1 << k) if T(x) % mod == b)
            ok = ok and Fraction(tcnt, 1 << k) == haar_B
    check(f'G. Haar defect by explicit preimage balls: 3/2 on every even ball, '
          f'1/2 on every odd ball, j <= {j_max}; forward count at k = j+1 agrees; '
          f'Haar T-invariant on every ball', ok)


# ---------------------------------------- H. periodic point census
def leg_H(n_max=12):
    ok = True
    lucas = [2, 1]
    while len(lucas) < n_max + 1:
        lucas.append(lucas[-1] + lucas[-2])
    for n in range(1, n_max + 1):
        pts = set()
        for w in product((0, 1), repeat=n):
            if any(w[i] and w[(i + 1) % n] for i in range(n)):
                continue  # cyclic no-11 (periodic points of Sigma_GM)
            # C-word w: x_{i+1} = x_i/2 (w_i=0) or 3x_i+1 (w_i=1); solve x_n = x_0
            a, r = Fraction(1), Fraction(0)  # x_n = a x_0 + r
            for s in w:
                if s == 0:
                    a, r = a / 2, r / 2
                else:
                    a, r = 3 * a, 3 * r + 1
            if a == 1:
                ok = False  # would be degenerate
                continue
            x0 = r / (1 - a)
            # x0 in Z_2 iff denominator odd
            if x0.denominator % 2 == 1:
                # verify parity word (2-adically) and periodicity
                x = x0
                for s in w:
                    par = (x.numerator * pow(x.denominator, -1, 2)) % 2
                    ok = ok and par == s
                    x = x / 2 if s == 0 else 3 * x + 1
                ok = ok and x == x0
                pts.add(x0)
        ok = ok and len(pts) == lucas[n]
    check(f'H. #Fix(C^n) on Z_2 (rational 2-adic points from the cycle '
          f'equations) = Lucas(n) = #Fix(sigma^n) on Sigma_GM, n <= {n_max}', ok)


def main():
    leg_A()
    leg_B()
    leg_C()
    leg_D()
    leg_E()
    leg_F()
    leg_G()
    leg_H()
    if FAILS:
        print(f'FAILURES ({len(FAILS)}): ' + '; '.join(FAILS))
        return 1
    print('ALL REVIEWER CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
