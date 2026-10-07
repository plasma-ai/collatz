---
name: theory/g0_cycles/L337_necklace_gcd_package/_proof
title: 'L337: proofs'
desc: |
  Proofs of L337: the shared bilinear concatenation law of rho and D
  and the three-term (2,3)-deformed continuant recursion (N1), the
  ladder Wronskian closed form (N2), the residue closed form N5 and
  the self-similar renormalization N5-general with the tail
  recursion, and the ladder reading of the cross-level divisor law
  N6, whose general form is proved on L375.
tags: []
sources: []
created: 2026-07-24T11:50:04Z
updated: 2026-10-07T20:23:11Z
---

# L337: proofs

***

Notation as on [[theory/g0_cycles/L375_c1_kernel/_index|L375]]: words are
finite sequences of positive integers (the 2-adic step exponents of
the exact dynamics x -> (3x+1)/2^e), E(w) the letter sum, |w| the
length, E_i the letter prefix sums,

    rho(w) = sum_{i<|w|} 3^{|w|-1-i} 2^{E_i},
    D(w)   = 2^{E(w)} - 3^{|w|}.

**The ladder.** theta = log2 3 has continued fraction
[1; 1, 1, 2, 2, 3, 1, 5, 2, 23, ...] with convergents p_j/q_j
(p_0/q_0 = 1/1, p_1/q_1 = 2/1). The **standard words** are

    s_0 = (1),  s_1 = (2),  s_j = s_{j-1}^{a_j} s_{j-2}   (j >= 2),

so |s_j| = q_j and E(s_j) = p_j by induction (the recursion matches
the convergent recursion coordinate-wise). Write rho_j = rho(s_j),
D_j = D(s_j). The level-43 denominator q_43 is the corner cell
integer of this area. Each s_j is a rotation of the lower Christoffel
word mech(p_j, q_j) of the same slope (standard and Christoffel words
are conjugates; the evidence checks |s_j|, E(s_j) directly and the
convention-sensitivity of N2 below).

## 1. N1: mediant covariance and the continuant recursion

**Lemma (shared bilinear law).** For all words u, v:

    rho(uv) = 3^{|v|} rho(u) + 2^{E_u} rho(v),
    D(uv)   = 3^{|v|} D(u)   + 2^{E_u} D(v).

*Proof.* The rho law is the translation component of a monoid
morphism: the affine going-around map of w is
M_w(x) = (3^{|w|} x + rho(w))/2^{E_w}, and M_{uv} = M_v o M_u gives
the rho law by expanding the composition. For D, expand directly:
3^{|v|}(2^{E_u} - 3^{|u|}) + 2^{E_u}(2^{E_v} - 3^{|v|})
= 2^{E_u + E_v} - 3^{|u|+|v|}. QED.

**Corollary (three-term continuant recursion).** Unrolling the law
over s_j = s_{j-1}^{a_j} s_{j-2} (induction on the power):

    rho(u^a v) = sum_{t=0}^{a-1} 3^{|u|(a-1-t)+|v|} 2^{t E_u} rho(u) + 2^{a E_u} rho(v),

and identically for D. Hence both G = rho and G = D satisfy the same
three-term (2,3)-deformed continuant recursion along the ladder,

    G_j = c_j G_{j-1} + d_j G_{j-2},
    c_j = sum_{t=0}^{a_j - 1} 3^{(a_j-1-t) q_{j-1} + q_{j-2}} 2^{t p_{j-1}},
    d_j = 2^{a_j p_{j-1}},

the (2,3)-deformation of the classical continuant recursion of the
convergents themselves. QED.

## 2. N2: the ladder Wronskian closed form

**Theorem.** X_j := rho_j D_{j-1} - rho_{j-1} D_j
= (-1)^j 2^{p_j + p_{j-1} - 2} for every j >= 1.

*Proof.* Both sequences satisfy the same recursion, so the Wronskian
telescopes: X_j = (c_j rho_{j-1} + d_j rho_{j-2}) D_{j-1} minus
rho_{j-1} (c_j D_{j-1} + d_j D_{j-2}), which collapses to
-d_j X_{j-1} = -2^{a_j p_{j-1}} X_{j-1}. The exponent matches the closed
form because p_j + p_{j-1} - 2 - (p_{j-1} + p_{j-2} - 2)
= p_j - p_{j-2} = a_j p_{j-1}, and the base case is
X_1 = rho_1 D_0 - rho_0 D_1 = 1·(-1) - 1·1 = -2
= (-1)^1 2^{p_1 + p_0 - 2}. QED.

**Convention rider (binding).** The closed form is bound to the
standard words s_j: the lower Christoffel words at the same slopes
give a different Wronskian — still of the form +-2^a 3^b by the tree
rigidity proved on [[theory/g0_cycles/L375_c1_kernel/_index|L375]] (Lemma
3), but not this closed form, and a mixed pairing (Christoffel
against standard) is not a tree pair and need not be 2-3-smooth at
all. The evidence checks the first two behaviors at j = 2..7; the
mixed pairing is not among its legs.

## 3. N5 and N5-general: residue closed forms

**Proposition N5.** For every j >= 2, gcd(D_j, D_{j-1}) = 1 and

    rho_j == (-1)^j 2^{p_j + p_{j-1} - 2} · D_{j-1}^{-1}   (mod D_j).

*Proof.* Coprimality: a common divisor of D_j and D_{j-1} divides
X_j = +-2^{p_j + p_{j-1} - 2}; every D is odd (E(w) >= 1 makes
2^E even, 3^{|w|} odd), so the gcd is odd and hence 1. (This is also
the consecutive case of N6 below, d = 1.) Reducing the N2 closed form
mod D_j kills the rho_{j-1} D_j term and leaves
rho_j D_{j-1} == (-1)^j 2^{p_j + p_{j-1} - 2}; multiply by
D_{j-1}^{-1}. QED.

**Proposition N5-general (self-similar renormalization).** For
1 <= i < j, s_i is a prefix of s_j; write s_j = s_i t_{i,j}. The
tails satisfy the self-similar recursion

    t_{i,i+1} = s_i^{a_{i+1} - 1} s_{i-1},
    t_{i,j}   = t_{i,j-1} s_{j-1}^{a_j - 1} s_{j-2}   (j > i + 1),

and mod D_i the going-around of the s_i prefix renormalizes to a pure
3-power (scalar) times rho_i plus a shifted tail term (unipotent):

    rho_j == 3^{q_j - q_i} rho_i + 3^{q_i} rho(t_{i,j})   (mod D_i),

exactly linear in rho_i.

*Proof.* Prefix property: s_j = s_{j-1}^{a_j} s_{j-2} begins with
s_{j-1}, which begins with s_i by downward induction; peeling one
s_{j-1} gives the tail recursion (for j = i + 1 the definition
unrolls directly). The concatenation law gives, exactly,
rho_j = 3^{|t|} rho_i + 2^{p_i} rho(t) with |t| = q_j - q_i; mod D_i
the defining relation 2^{p_i} == 3^{q_i} substitutes the 2-power for
a 3-power. QED.

This is the (U7)-facing content: it turns "rho at a deep ladder
level, reduced at a shallow-level conductor" into a closed form in
the shallow level's own data — the residue arithmetic that
[[theory/g0_cycles/L367_rc0_statement/_index|RC-0]]'s conductor-sieve
clause names.

## 4. N6: the cross-level divisor law (ladder reading)

The general law — m | D(w_1), D(w_2) implies
m | gcd(2^d - 1, 3^d - 1) at the slope determinant
d = |p_1 q_2 - p_2 q_1| — is proved in-corpus on
[[theory/g0_cycles/L375_c1_kernel/_index|L375]] (appendix, Lemma 11) and is
not re-proved here. The ladder reading: gcd(D_i, D_j) divides
gcd(2^d - 1, 3^d - 1) with d = |p_i q_j - p_j q_i|; consecutive
levels have d = 1 (unimodularity of the convergent matrix), hence
are exactly coprime — the invertibility that N5 consumes. The first
nontrivial ladder instance is gcd(D_4, D_11) = 23 (with
ord_23(2) = 11 | d); the unique prime below 2·10^6 dividing D_7 is
929, and off the Christoffel/standard class the coprimality law
fails exactly as the lattice predicts — the evidence exhibits a
shuffled (non-Christoffel) word at the (306, 485) cell with
929 | rho. The coprimality law itself (C1: gcd(rho, D) = 1 at every
rotation of every Christoffel word, hence maximal reduced conductor
for every balanced necklace) is
[[theory/g0_cycles/L375_c1_kernel/_index|L375]] (i), kernel-checked there;
this page only instantiates it along the ladder.

## 5. How to verify

`evidence/main.py` re-derives the ladder from an exact enclosure of
log2 3 and checks: the bilinear laws on random pairs; the continuant
recursion against direct word evaluation; the N2 closed form exactly
through j = 13 and mod primes through the corner level j = 43; the
convention rider; N5 and its coprimality input; the prefix/tail
recursion and the N5-general renormalization at all 78 pairs
i < j <= 13; the N6 ladder instances (including gcd(D_4, D_11) = 23
and the 929 sharpness leg); and exhaustive-rotation conductor
maximality at small levels. ~30 s in either mode.
