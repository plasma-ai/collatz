---
name: theory/models_computation/unit_return_trace/L8128_residue_rational_rigidity/_proof
title: "Residue-rational monotonicity is constant — proof"
desc: "Argument, exact scope and controls for the stated proposition."
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Residue-rational monotonicity is constant — proof

***

Let `T(n) = oddpart(3n+1)` and let `U` be the positive odd integers prime to
three, with 1 removed. Every nonterminal positive cycle lies in `U`: an odd
successor is prime to three. Fix `M = 3^k`, `k >= 1`.

## 1. Every residue-to-residue transition occurs at arbitrarily large integers

For every pair of unit classes `r,q mod M`, there are arbitrarily large
positive odd integers `n` with

    n = r mod M, T(n) = q mod M, v_2(3n+1) = a,

for every positive `a` in one residue class modulo `2*3^(k-1)`.

To prove this, 2 has order `2*3^(k-1)` modulo `3^k`. Indeed 4 has order
`3^(k-1)`: induction in the binomial expansion shows that
`v_3(4^(3^j)-1)=j+1`. The order of 2 is even and is therefore the asserted
order. Its powers exhaust all units. Choose `a` so that

    2^a q = 3r+1 mod M.

The Chinese remainder conditions

    n = r mod M,
    3n+1 = 2^a mod 2^(a+1)

are compatible, with infinitely many positive solutions. The second condition
makes `n` odd and the valuation exactly `a`. On this progression the exact
successor is

    T(n) = alpha*n + beta, alpha = 3/2^a, beta = 1/2^a.

The same pair `r,q` admits arbitrarily large `a`, hence arbitrarily small
positive `alpha`. There is also the expanding self-transition at
`r_0 = -1 mod M`, `a=1`, with `alpha=3/2`. Its explicit examples are

    4Mt-1 -> 6Mt-1, t >= 1.

All these are genuine positive integer edges. No rational or 2-adic orbit is
substituted for them.

## 2. Rational monotonicity theorem

For each unit class `r`, let `R_r(X)` be a real rational function. Suppose

    R_q(T(n)) >= R_r(n)

on every sufficiently large genuine edge with `n=r`, `T(n)=q mod M` (both
endpoints above a fixed cutoff). Then all the `R_r` are the same constant.
Finite poles cause no difficulty because the hypothesis is eventual.

First suppose a positive power occurs at infinity. Let `d>0` be the largest
degree at infinity among the functions and write `a_r` for its coefficient,
allowing zero coefficients. At least one `a_r` is nonzero. For each transition
of section 1, division of the inequality by `n^d` and passage to infinity gives

    alpha^d a_q - a_r >= 0.                         (A)

Sending `a` to infinity for a fixed pair gives `a_r <= 0` for every `r`.
The expanding self-transition at `r_0` gives `a_(r_0) >= 0`, so that coefficient
is zero. Transitions from `r_0` to every `q` in (A) give `a_q >= 0`.
Every coefficient is zero, a contradiction. There is no positive power.

Each function therefore has a finite limit `b_r` at infinity. Transitions
between every pair give `b_q >= b_r`, so all limits are one constant `b`.
Subtract it. If a nonzero rational function remains, choose the least `j>=1`
for which the coefficient `c_r` of `n^(-j)` is nonzero for some class.
Dividing the edge inequality by `n^(-j)` gives

    alpha^(-j) c_q - c_r >= 0.                      (B)

The arbitrarily small `alpha` force every `c_q >= 0`. The expanding
self-transition forces `c_(r_0) <= 0`, hence zero. Transitions from every `r`
into `r_0` then give `c_r <= 0`. Again all coefficients vanish, a contradiction.
A rational function with no nonconstant term at infinity is constant. This
proves the theorem.

Reversing the inequality gives the same conclusion by negating the functions.
Thus the theorem applies to both forward ranking functions and incoming-flow
weights. It does not assume those functions are positive.

## 3. A uniform finite-height consequence, including moving poles

Fix `k` and a degree bound `d`. There is a finite bound `H_*(k,d)` such that,
for all `H >= H_*`, any function on

    U_H = {n: 3 <= n <= H, n odd, 3 does not divide n}

which is rational of numerator and denominator degree at most `d` separately
on each unit class modulo `3^k`, and is nondecreasing on every internal genuine
edge, is a constant function. Coefficients and poles may depend on `H`.
The rational functions must be defined at the integers at which they are used.
No numerical value of `H_*` is supplied by this argument.

Suppose instead that nonconstant examples exist at heights tending to infinity.
For each one, use a common denominator `Q_H` for all classes and write the
numerators as `P_(r,H)`. Their degrees have a bound depending only on `k,d`.
An introduced common-denominator zero is harmless away from the finite root
set. Normalize the coefficient norm of `Q_H` to one. Pass to a subsequence so
`Q_H -> Q_*`, a nonzero polynomial.

The vector of numerators is considered in the finite-dimensional space with
one coefficient vector per class. Subtract the same constant from all the
functions by orthogonally projecting the numerator vector off the diagonal
vector `(Q_H,...,Q_H)`. Because the original function is nonconstant on the
box, the remaining vector is nonzero. Divide that vector by its positive norm.
This subtraction and scaling preserve all edge inequalities. Pass to another
subsequence to get a numerator vector `P_*` of norm one, orthogonal to
`(Q_*,...,Q_*)`.

For each fixed sufficiently large genuine edge, its endpoints eventually lie
in every box and avoid the roots of `Q_*`. The normalized inequalities pass to
the limit. Thus `P_(r,*)/Q_*` is an eventually monotone residue-rational family.
Section 2 makes it one constant. Polynomial identity then gives
`P_(r,*) = c Q_*` for every class. Orthogonality forces `c=0`, contrary to norm
one. This proves the finite-height assertion.

In particular, a moving upper-boundary pole such as `1/(H+1-n)` does not by
itself evade the obstruction when both residue precision and rational degree
stay bounded. A bounded number of such poles and arbitrary height-dependent
coefficients are covered too.

## 4. Application to the attempted boundary construction

Let `F_H e_n = e_(T(n))` for an internal edge and zero on either the terminal
or upper exit. A positive incoming-flow certificate would satisfy

    g(y) - sum_{n in U_H: T(n)=y} g(n) > 0           (C)

at every vertex. It excludes a cycle because (C) makes `g` strictly increase
along each edge of that cycle. Conversely, if the finite graph is acyclic,
`g=(I-F_H)^(-1) 1` is one positive integer certificate. Its values count
inverse paths, not forward exit times.

Sections 2 and 3 rule out a uniform construction of (C) with fixed residue
precision and bounded rational degree, including coefficients and poles
chosen separately for each height. They also rule out a strict forward
Dirichlet supersolution in that same family. They do **not** rule out increasing
precision, increasing degree, a piecewise rule with unboundedly many height
intervals, or a recursively constructed function outside this family.

## Finite certificates and scope

The shared exact checker constructs all 6560 CRT edges in the specified two-representative tests for moduli 3,9,27,81. It checks a 19-row Farkas certificate for quadratic incoming weights modulo 9 at H=255, a 56-row certificate for cubics modulo 27 at H=1023, and a 32-row certificate for cubics independently on each dyadic height band and modulo 27 at H=1023. The bandwise statement is outside the fixed-degree global rational theorem, and is only the particular certified finite obstruction.

Strictly positive edge dependencies with ranks 5 in dimension 6 and 17 in dimension 18 certify the weak-monotonicity conclusion for quadratics modulo 3 at H=255 and modulo 9 at H=1023. Exact positive cubic coefficients at H=255 show why this finite success does not extend uniformly. These are genuine integer tests, not rational orbit counterexamples.

The theorem is an obstruction to the proposed correction family. It supplies no dyadic coefficient-three cycle separator and is compatible with all known control cycles. Growing residue precision, growing degree and more general height dependence remain outside it.
