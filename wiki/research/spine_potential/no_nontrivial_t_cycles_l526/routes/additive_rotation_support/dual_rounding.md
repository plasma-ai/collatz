---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/dual_rounding
title: Integral dual heights and the failed rounding extraction
desc: |
  The exact denominator is the order of the sum functional on the full
  dual carry quotient. A bounded collision has a positive fractional
  representative of integer height, but its rounded certificate is
  the original conductor times that height. The quotient gives no
  quantitative fiber bound or positive-cone extraction.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-12-05T09:35:23Z
---

# Integral dual heights and the failed rounding extraction

**Target and standing.** Author-recorded work by Plasma AI. This attempts
the exact-unit inverse step in the [support argument](_index.md), using
the checked
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/bounded_digit_carries|bounded
dual carries]]. The aim is a bound on the largest binary fiber, or an
actual sufficient structural extraction, on the whole remaining
integral domain. The rounding operation below is fully defined, and
its proposed small-certificate conclusion fails in a precise factor.
No all-word inverse theorem follows.

## The strict consumer and its direction

Write \(r_i\) for the original rotated numerators, \(W=\sum_i r_i\),
\(M\) for the number of binary subset sums and \(B\) for their
largest fiber. The held inequalities give
\[
 g(M-1)\le W,\qquad 2^K\le MB.
\]
Thus
\[
                    B<\frac{2^K\Delta}{W+\Delta}        \tag{1}
\]
would imply \(M>1+W/\Delta\) and \(g<\Delta\).
On \(q=\Delta/g=1\), \(W/\Delta=\sum_i n_i\),
where \(n_i\) are the actual positive odd integers. A generic integer
set has the opposite average-fiber lower bound by pigeonhole. Therefore
(1) needs an additional cycle-specific argument; it is a sufficient
contradiction target, not asserted to be a weaker or easier theorem.

## The full dual quotient before taking a collision

Use \((Lx)_i=2^{e_i}x_{i+1}-3x_i\), with
\(Lr=\Delta\mathbf1\), and \(\Delta>0\). Put
\[
 \Lambda=L^{-\mathsf T}\mathbb Z^K,\qquad
 T=\Lambda/\mathbb Z^K,
 \qquad a(\lambda)=\sum_i\lambda_i\pmod{\mathbb Z}.
\]
The group \(T\) is cyclic of order \(\Delta\). An explicit
generator has coordinates \(v_i/\Delta\pmod1\), where
\[
 v_i=2^{E_i}3^{-i}\pmod\Delta,\qquad E_i=\sum_{h<i}e_h.
\]
Indeed \(2^{e_{i-1}}v_{i-1}=3v_i\pmod\Delta\),
including the closing row, and \(v_0=1\). This gives a subgroup
of order \(\Delta\), equal to \(T\) by its determinant.
The sum functional has
\[
 \sum_i v_i\equiv3^{-(K-1)}r_0\pmod\Delta,
 \quad |\operatorname{im}a|=q,\quad |\ker a|=g.         \tag{2}
\]
Equivalently, for \(c\in\mathbb Z^K\),
\[
           \sum_i(L^{-\mathsf T}c)_i
                  =(r/\Delta)\mathbin{\cdot}c.          \tag{3}
\]
Thus exact original integrality is precisely that *every* dual lattice
point has integer coordinate sum. It is not a bounded rank statement:
the quotient still has \(\Delta\) elements and the lattice has
dimension \(K\).

For \(0<t<\Delta\), define the positive fractional representative
\[
 h_i(t)=\frac{tv_i\bmod\Delta}{\Delta},\qquad
 J(t)=\sum_i h_i(t).
\]
Every \(v_i\) is a unit modulo \(\Delta\), so
\(0<h_i(t)<1\). Formula (2) gives the exact test
\[
 J(t)\in\mathbb Z\quad\Longleftrightarrow\quad q\mid t.
                                                               \tag{4}
\]
In particular the integer heights are among \(1,\ldots,K-1\),
and \(J(t)+J(\Delta-t)=K\). On \(q=1\) every
nonzero class has such an integer height. This statement uses the
original unit condition before any collision projection.

## The nonlinear rounding attempt

Take a nonzero binary or ternary zero collision \(c\), so
\(|c_i|\le2\) and \(c\cdot r=0\). Let
\(\lambda=L^{-\mathsf T}c\). The bounded-carry proof gives
\(\lambda\notin\mathbb Z^K\) and \(\sum_i\lambda_i=0\).
Round coordinatewise:
\[
 b_i=\lfloor\lambda_i\rfloor,\qquad h=\lambda-b,
 \qquad c'=c-L^{\mathsf T}b=L^{\mathsf T}h\in\mathbb Z^K.
                                                               \tag{5}
\]
The fractional class is nonzero, so (4) and the unit coordinates
give \(0<h_i<1\), and
\[
                  J=\sum_i h_i=-\sum_i b_i
                       \in\{1,\ldots,K-1\}.           \tag{6}
\]
This looks like a small positive certificate. The original numerator
pairing, however, is exactly
\[
 \boxed{c'\cdot r=h\cdot Lr=\Delta J.}                 \tag{7}
\]
Consequently removing powers of 2 and 3 gives
\[
              \operatorname{sf}_6(|c'\cdot r|)
                     =\Delta\operatorname{sf}_6(J)
                     \ge\Delta.                        \tag{8}
\]
It never gives the required strict deficit. The apparent small integer
\(J\) is obtained only after dividing by the original conductor;
that division does not preserve divisibility by the original \(g\).
Moreover \(-3<c'_i<2^{e_{i-1}}\), so the new coefficient alphabet
is not uniformly bounded when the exponents grow.

This failure persists for every integer choice of rounding vector,
not only the floor: for \(b\in\mathbb Z^K\),
\[
 (c-L^{\mathsf T}b)\cdot r=-\Delta\sum_i b_i.           \tag{9}
\]
A zero total gives no certificate; a nonzero total gives a conductor
multiple. Euclidean combinations of these rounded vectors have the same
property. This refutes this entire proposed rounding supplier, not
every nonlinear use of the dual lattice.

There is also no new restriction on a collision from applying (4)
afterwards: (3) already puts every zero collision in \(\ker a\),
for any \(q\). Its fractional representative has integer height
even when the original orbit is rational. Using integer height only
after conditioning on a collision has discarded the useful distinction.

The retained word \((1,1,1,3,1,3)\) makes the factor visible:
\[
 \Delta=295,\quad g=5,\quad
 c=(1,1,-1,1,-1,-1),\quad
 \lambda=\tfrac15(1,-1,1,-1,-1,1).
\]
Its floor rounding gives
\[
 h=\tfrac15(1,4,1,4,4,1),\quad J=3,
 \quad c'=(1,-2,1,-2,4,1),\quad c'\cdot r=885.
\]
The normalized certificate is 295, the **entire** conductor, although
the true gcd is only 5. It selects no omitted component.

## Why the positive-lattice replacement does not yet give a bound

A different possible supplier would find \(\lambda\in\Lambda\)
with \(\lambda_i\ge0\) and \(0<\sum_i\lambda_i<1\).
Equation (3) would then directly contradict exact integrality.
This is a concrete open simplex-avoidance problem, but the definition
alone does not make it easier than the original task.
[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_index|L13570 (tier 0) decides it on words of 1s and 2s: such vectors are one for each position with the letters (1, 2) and state below 3, and the nonzero classes t with J(t) < 1 are as many as those positions]].

It is strictly stronger than merely detecting a nonintegral word. For
the same primitive positive six-letter control, the generator residues
are \((1,99,66,44,19,111)\) modulo 295. Exhausting its 294
nonzero classes gives
\[
          \min_{0<t<295}J(t)=66/59>1,
                  \qquad\text{attained at }t=27.
\]
Every nonnegative representative of a nonzero class has height at least
its fractional representative's height. The zero class consists of
integer vectors. Hence this word has no positive lattice vector of
height below one, although its original denominator is 59 and all its
distinct rational states exceed 1. Nonintegrality, positive branch
matching and primitivity do not automatically supply the proposed vector.
This finite control is outside the integral target and does not refute
a genuinely additional restriction derived from \(q=1\).

The obvious volume argument does not prove existence. The positive
simplex has volume \(1/K!\), whereas \(\Lambda\) has
covolume \(1/\Delta\). Even a volume comparison allowing two
points in one lattice coset would give a *signed difference*, not a
positive vector in that simplex. In addition \(A<2K\) gives
\(\Delta<4^K<K!\) for \(K\ge9\): the inequality starts
at 9 and its ratio increases by \((K+1)/4>1\). Thus the
naive volume comparison is in the wrong direction in the large-period
range. Coordinatewise smallness or ordinary symmetric short-vector
estimates do not imply a positive vector of height below one.

There is an exact compatibility control for dropping primitivity or
distinctness. For \(w=(2)^K\), \(r_i=\Delta=4^K-3^K\)
and all original states equal 1. The dual lattice has exponentially
large index and every sum is integral, yet no nonnegative vector has
height strictly between zero and one. The positive vector
\(L^{-\mathsf T}e_i\) has height exactly one. Hence the
generic cyclic matrix, positive inverse and large determinant alone
cannot be the missing positive-vector argument. This repeated trivial
word is outside the primitive nontrivial domain.

**Post-mortem and remaining choice.** Rounding is nonlinear and keeps
every branch, but its candidate arithmetic output is always a multiple
of \(\Delta\). The unrestricted fiber estimate (1) therefore
does not follow, nor does a literal block structure. The positive-lattice
repair is stronger than the original nonintegrality test and fails on
the retained relaxed control; its elementary volume step also has neither
the size nor the sign needed. No credible uniform supplier is supplied
by these two operations. Retrying requires a new quantitative argument
on the *ambient* dual heights together with actual positive integer
recovery, or an actual structural extraction; enlarging a fiber census
or rounding by another integer vector cannot repair (9).

The [evidence](evidence/_index.md) checks the exact fractional quotient,
the retained rounding witness and the repeated-trivial control. The
proofs of (2)--(9), rather than finite sampling, establish the scope
of the failures. These results add no integral exclusion to the combined
sketch and do not settle L526.
