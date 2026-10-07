---
name: research/g0_cycles/necklace_gcd_package_l337/routes/critical_hecke_mahler_cocycle/phase_law_and_asymptotic
title: 'The standard-word phase law and the critical-boundary asymptotic'
desc: |
  Proofs for the dead route's exact content: the adjacent-fraction
  factorization of mechanical words along the CF of log2 3, the
  resulting all-level phase law t_j = p_j - q_j - [j odd] for the
  standard word, the boundary asymptotic rho_j/(q_j 3^(q_j-1)) ->
  3/(4 log 2) with effective exponent B_j, the signed core
  corollary, and the area identity A = 2 rho + D. Lead-language
  support at tier 0; the route obstruction lives on the entry card.
tags: []
sources: []
created: 2026-07-26T09:23:52Z
updated: 2026-10-07T22:28:50Z
---

# The standard-word phase law and the critical-boundary asymptotic

***

Notation as on [[theory/g0_cycles/L337_necklace_gcd_package/_index|L337]]:
words are finite sequences of positive integers (2-adic step
exponents of x -> (3x + 1)/2^e), |w| the length, E(w) the letter
sum, E_i the prefix sums, rho(w) = sum_i 3^{|w|-1-i} 2^{E_i},
D(w) = 2^{E(w)} - 3^{|w|}; s_j the standard words along
CF(log2 3) = [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, ...], with |s_j| = q_j
and E(s_j) = p_j at the convergents p_j/q_j. Every displayed
identity is re-checked in exact arithmetic by evidence/main.py.

## 1. Generating-function coordinates and the area identity

For a word w put H_w(X, Y) = sum_{i=0}^{|w|-1} X^i Y^{E_i}.
Splitting prefix points at a concatenation gives

    H_{uv} = H_u + X^{|u|} Y^{E(u)} H_v,

and rho(w) = 3^{|w|-1} H_w(1/3, 2). Multiplying the concatenation
law by 3^{|uv|-1} and evaluating at (1/3, 2) returns L337 (N1),
rho(uv) = 3^{|v|} rho(u) + 2^{E(u)} rho(v), verbatim: these
coordinates repackage N1, they do not add structure.

The area form: with

    A(w) = sum_{i=0}^{|w|-1} sum_{k=E_i}^{E_{i+1}-1} 2^k 3^{|w|-1-i}

(the 2^a 3^b-weighted count of lattice cells under the phased
boundary), summing the inner geometric series and shifting the index
gives A = sum_i 3^{|w|-1-i} (2^{E_{i+1}} - 2^{E_i}) =
(3 rho - 3^{|w|} + 2^{E(w)}) - rho = 2 rho + D. So rho = (A - D)/2
is literally a weighted lattice-area sum.

## 2. The adjacent-fraction factorization and the phase law

For coprime 0 <= A <= Q and an integer 0 <= t < Q, let W(A, Q, t) be
the length-Q binary mechanical word whose count of ones among the
first n letters is

    F_{A,Q,t}(n) = floor((n A + t)/Q),    0 <= n <= Q

(the endpoint case A = Q, t = 0 reads as the all-ones word).

**Lemma (adjacent-fraction factorization).** Let c >= 1 be an
integer, 0 <= A_i <= Q_i with Q_1 >= Q_2 >= 1, suppose every
displayed phase lies in its defining range, and suppose

    A = c A_1 + A_2,  Q = c Q_1 + Q_2,
    sigma = A_1 Q_2 - A_2 Q_1 in {+1, -1}.

Then

    sigma = +1:  W(A, Q, A)     = W(A_1, Q_1, A_1 - 1)^c W(A_2, Q_2, A_2),
    sigma = -1:  W(A, Q, A - 1) = W(A_1, Q_1, A_1)^c     W(A_2, Q_2, A_2 - 1).

Proof by direct floor comparison of real prefix arguments. In the
first c blocks write n = l Q_1 + r with 0 <= l < c, 0 <= r < Q_1,
and subtract the completed l A_1 ones; the target argument minus the
block argument is

    (Q - 1 - n)/(Q Q_1)          for sigma = +1,
    (r + 1 + (l - 1) Q_1)/(Q Q_1)  for sigma = -1,

each smaller in absolute value than the 1/Q_1 grid spacing. For
sigma = +1 the displacement is nonnegative, so no integer is
crossed. For sigma = -1 it is negative only at l = 0, and the block
argument is itself integral only when Q_1 divides r + 1, i.e.
r = Q_1 - 1, where the displacement is l/Q >= 0; so again no
crossing. In the final block write n = c Q_1 + r, 0 <= r < Q_2, and
subtract c A_1; the displacements are

    c (r + 1 - Q_2)/(Q Q_2)          for sigma = +1,
    c (Q_1 + Q_2 - 1 - r)/(Q Q_2)    for sigma = -1.

For sigma = +1 the displacement is nonpositive, smaller than one
1/Q_2 spacing (using Q_1 >= Q_2 and c Q_1 <= Q), and it vanishes at
the single point where a downward crossing could occur. For
sigma = -1, let d = Q_2 - ((r + 1) A_2 - 1 mod Q_2) in {1, ..., Q_2}
be the distance, in 1/Q_2 units, from the block argument to the next
integer. Since A_2 Q_1 = 1 mod Q_2 (from sigma = -1), one has
d Q_1 = Q_1 - r - 1 + k Q_2 with k >= 1 (because d Q_1 >= Q_1 >
Q_1 - r - 1). Hence Q_1 + Q_2 - 1 - r = d Q_1 + (1 - k) Q_2 <=
d Q_1, and c (Q_1 + Q_2 - 1 - r) <= c d Q_1 < d (c Q_1 + Q_2) =
d Q: the positive displacement is strictly smaller than the distance
to the next integer. Endpoints: F(Q) = A on both sides. QED.

**Phase law.** Binary-encode the standard word s_j as
u_j = (e - 1 : e in s_j), a length-q_j word with A_j = p_j - q_j
ones. The pairs (A_j, q_j) obey the CF recursion with
A_{j-1} q_{j-2} - A_{j-2} q_{j-1} = (-1)^j alternating in sign, and
q_{j-1} >= q_{j-2}. Starting from u_0 = (0) = W(0, 1, 0) and
u_1 = (1) = W(1, 1, 0), the lemma and induction along the ladder
give

    u_j = W(A_j, q_j, A_j)       for even j,
    u_j = W(A_j, q_j, A_j - 1)   for odd j,

i.e. the exact phase t_j = p_j - q_j - [j odd] at every level. The
exponent word's prefix sums are E_i = i + F_{A_j,q_j,t_j}(i) =
floor((i p_j + t_j)/q_j) (add i inside the floor, using
A_j + q_j = p_j), giving

    rho_j = sum_{i=0}^{q_j-1} 3^{q_j-1-i}
            2^{i + floor((i A_j + t_j)/q_j)}.

## 3. The boundary asymptotic, effective form

Let theta = log2 3, eps_j = p_j - q_j theta (so |eps_j| < 1/q_{j+1}
and sign(eps_j) = (-1)^{j+1} alternates by the convergent straddle,
starting from eps_0 = 1 - theta < 0).
With r_{j,i} = (i p_j + t_j) mod q_j a permutation of 0..q_j - 1
(gcd(p_j, q_j) = 1), the exact rewriting

    rho_j/(q_j 3^{q_j-1}) = 2^{t_j/q_j} (1/q_j)
        sum_i 2^{(i/q_j) eps_j} 2^{-r_{j,i}/q_j}

holds because 3^{-i} 2^{i p_j/q_j} = 2^{(i/q_j) eps_j}. The three
factors converge separately: 2^{(i/q_j) eps_j} -> 1 uniformly in i;
the permuted average is the exact geometric sum
(1/q) sum_{r<q} 2^{-r/q} = 1/(2 q (1 - 2^{-1/q})) -> 1/(2 log 2)
(with 1 <= x/(1 - e^{-x}) <= e^x at x = (log 2)/q); and
2^{t_j/q_j} -> 2^{theta-1} = 3/2 by the phase law. Hence

    rho_j/(q_j 3^{q_j-1}) -> 3/(4 log 2) = 1.08202128...

Collecting the three base-2 logarithmic errors -- |eps_j| <
1/q_{j+1} for the first factor, 1/q_j for the geometric-sum
correction, and |t_j/q_j - (theta - 1)| = |eps_j - [j odd]|/q_j for
the phase factor -- gives the two-sided effective bracket

    2^{-B_j} 3/(4 log 2) < rho_j/(q_j 3^{q_j-1}) < 2^{B_j} 3/(4 log 2),
    B_j = (1 + 1/q_j)/q_{j+1} + (1 + [j odd])/q_j,

valid at every rung with a next convergent. Since
D_j = 2^{p_j} - 3^{q_j} = 3^{q_j} (2^{eps_j} - 1) and
(2^{eps_j} - 1)/eps_j -> log 2, the signed core corollary follows:

    eps_j rho_j/(q_j D_j) -> 1/(4 (log 2)^2),

equivalently |rho_j/D_j| ~ q_j/(4 (log 2)^2 |eps_j|). D_j and eps_j
share a sign while rho_j > 0, so the supercritical alternation stays
visible throughout.

## 4. The L363 identification

Regard the same word as the length-p_j binary parity profile whose
one-positions are the prefix exponents E_i =
floor((i p_j + t_j)/q_j). The deviations q_j E_i - i p_j then form
exactly the consecutive block {t_j - q_j + 1, ..., t_j}.
[[theory/g2_divergence/z/L363_rotation_constant_budget/_index|L363]]'s
Lemma B writes the deviation block of its rotation m as
{p_j - m - q_j + 1, ..., p_j - m}; matching endpoints gives that the
standard word is exactly the L363 rotation

    m_j = p_j - t_j = q_j + [j odd].

Lemma B needs only gcd(h, q) = 1 and q <= h -- no convergent or
supercriticality hypothesis -- so it covers the subcritical (odd)
rungs too, and the limit above for this rotation family follows from
its closed form by the same Riemann-sum step L363 already runs at
its extremal rotations. The residually new content of this page is
therefore the rotation identification itself, the limit constant
with its effective B_j, the signed core corollary, and the area
identity; no literature-novelty claim is made for the machinery.

## 5. What fails, exactly

Replacing the rational phase by the unphased irrational boundary
e(n) = max{j : 3^j <= 2^n} first breaks the identity at rung j = 3;
a single fixed autonomous substitution (forced by the first
transitions to the Fibonacci matrix) also fails at j = 3, where the
partial quotient becomes 2. Both failures are kept checked by
evidence/main.py. The surviving system is non-autonomous and
evaluated at block multipliers 2^{p_j}/3^{q_j} -> 1; a phase-uniform
critical-boundary estimate describes this one coefficient, and the
route obstruction on the entry card records why that interface
cannot serve L261's leg G2'-Z: its (R-a) rung availability and (R-b)
intercept timing were never coefficient-size questions, and
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]
dissolves both in the values form with L363's crude budget.
