---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/carry_coefficient_coupling
title: The carry coefficients in the short-witness problem
desc: |
  Sparse positive coefficients with long zero runs can have a positive
  integer 2-adic seed, so those properties alone cannot supply a short
  nonzero lattice certificate. Actual word coefficients have dyadic
  prefix sums. Their linear summation transform gives exactly the old
  certificate. A gap-one H1 control also retains positive even density.
tags: []
sources: []
created: 2026-10-21T08:00:18Z
updated: 2026-10-21T08:00:18Z
---

# The carry coefficients in the short-witness problem

***

The
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/siegel_lattice_certificate|kernel
certificate]] separates two obligations: nonvanishing somewhere in a
rational kernel space, and a useful height bound for such a vector.
This page tests a proposed supplier for the second obligation. The
proposed inference from sparse nonnegative coefficients, subexponential
growth and long zero runs is false. The control below satisfies all
those hypotheses and has a fixed positive integer seed. It is **not a
Collatz word series**. The exact rule it violates is then retained in
a replacement calculation, which gives no height improvement by itself.

All arguments are author-recorded, tier 0, by Plasma AI. Neither the
control nor the failed calculation excludes an actual H1 orbit.

## A sparse series with a positive integer seed

Set `p_j = j(j+1)/2` for `j >= 1` and `u_0 = 1`. Recursively define
nonnegative integers `c_n` and positive integers `u_n` by

    c_(p_j) = 2^(j+1) (floor(3u_(p_j-1)/2^(j+1)) + 1) - 3u_(p_j-1),
    c_n = 0                      when n is not any p_j,
    2u_n = 3u_(n-1) + c_n.                                    (C)

At `p_j` the new `u_(p_j)` is a positive multiple of `2^j`, and
`1 <= c_(p_j) <= 2^(j+1)`. The following `j` steps have zero carry;
each divides the previous state by two and multiplies by three.
They are integral because of that divisibility. The next injection is
at `p_(j+1) = p_j+j+1`, so this proves the recursion is defined forever.

Let `f(q) = sum_(n>=1) c_n q^n`. Its support is exactly the triangular
positions `p_j`, its intervening zero runs have lengths `j`, and

    kappa(M) = log2 max(1,c_1,...,c_M) <= sqrt(2M)+1.             (4)

Thus `f(2/3)` converges in the reals, is positive there, and `f` is
nonrational by the zero-run recurrence argument of Lemma 4 of the
certificate page. It also converges 2-adically. With
`h(q) = -3 sum_(n>=0) u_n q^n`, equation (C) gives the formal identity

    (q-2/3) h(q) = 2 + f(q).

All `u_n` are integers, so `h(2/3)` converges in `Q_2`. Evaluation
there proves

    2 + f(2/3) = 0 in Z_2.                                    (5)

There is no contradiction with the positive real value. In the reals
`u_n >= (3/2)^n`, so `h(2/3)` does not converge. The formal product
cannot be evaluated there by multiplying its two factors.

The support is the same as the formal gap-one word with successive
depths `1,2,3,...`. Its coefficient weights differ: the first nonzero
coefficients are `c_1=1`, `c_3=7`, `c_6=10`, and `c_10=28`.
Consequently this is a counterexample to an inference about the series
properties just stated, not a positive divergent orbit or an alternative
realizer of that word.

**Consequence for the proposed height supplier.** Fix
`0 < epsilon < 2-log2 3`, put `M=2L-floor(epsilon L)`, and choose
`c < 2-epsilon-log2 3`. Lemma 1 and (5) imply that, for all large `L`,
every kernel vector with `H(A) <= 2^(cL+o(L))` satisfies

    Lambda_A(2) = 0.                                          (6)

Indeed its absolute value is below `2^(M+1)` by (4), while it is an
integer divisible by that power. Proposition 5 applies to this
nonrational series, so the full kernel has a nonzero certificate at
infinitely many levels. At those levels its last successive minimum
is at least

    2^(M+1) / (3^(L+1) (2 + (L+1) 2^kappa(L))),

whose logarithm is
`(2-epsilon-log2 3)L - O(sqrt(L)+log L)`.
The elementary pigeonhole argument nevertheless supplies one vector
of subexponential height. Thus a genuinely long direction coexists
with a short one at sufficiently large nondegenerate levels.
Qualitative nonvanishing does not transfer to the short vectors.

The three proposed generic suppliers all fail here. (Bal) contradicts
the displayed last-minimum bound. On the short span (6) gives
`2 alpha_L + beta_L = 0`, so (Pencil) fails. For (W), the real identity
and (6) give `R_A(2/3) = (2+f(2/3)) A(2/3)`; the strict real witness
test fails whether or not `A(2/3)` vanishes.

This closes only a height argument that forgets the actual carry
weights. It does not refute (Bal), (Pencil), or (W) on a specified
class of Collatz word series.

## The exact arithmetic constraint and its attempted use

For an actual word series, let `E_n` count the even steps having at
most `n` preceding odd steps, and set `E_(-1)=0`. Then

    c_n = 2^(E_n) - 2^(E_(n-1)),
    1 + sum_(i=0)^n c_i = 2^(E_n).                            (7)

This is because the contributing even-step indices are precisely
`E_(n-1),...,E_n-1`. Conversely, a nonnegative integer sequence whose
prefix sums in (7) are powers of two determines nondecreasing integer
`E_n`. Putting `E_n-E_(n-1)` even letters before the next odd letter
reconstructs the word and its coefficients. Infinite words in the
present scope require `E_n` to be unbounded. On the gap-one face the
increments of `E_n` are at most one. This is an exact coefficient
dictionary, not an integer-realizability theorem.

The sparse control fails (7) already at `n=3`, where its prefix sum
plus one is `9`. Its positive seed therefore cannot be imported as a
counterexample to L527. It identifies the arithmetic information a
short-vector argument must retain.

The next attempted coupling was to expose (7) by summing the
coefficients. Define

    G(q) = sum_(n>=0) 2^(E_n) q^n = (1+f(q))/(1-q).

At `q=2/3`, a seed `N` of `f` gives the integer seed
`N_tilde = 3(N-1)` of `G`. This supplies a series with pure powers of
two as coefficients, and long odd runs become plateaus in those
powers. But transporting an existing certificate through this identity
gains nothing. If `A f = B_A + R_A` with the middle gap of Lemma 1, set

    A_tilde = (1-q) A,    B_tilde = A+B_A.

Then `A_tilde G = B_tilde + R_A`, and evaluation gives exactly

    N_tilde A_tilde(2/3) + B_tilde(2/3)
       = N A(2/3) + B_A(2/3).

Clearing denominators at degree `L+1` rather than `L` multiplies the
old integer certificate by `3`. Its 2-adic precision is unchanged;
removing that common odd factor recovers precisely the old primitive
certificate. The change of coefficients therefore gives no height
saving for the transported vectors.

Disposition: the coefficient constraint (7) is retained, but its
linear summation transform is rejected as a supplier of new demand.
A different construction for `G` is not ruled out. It would need a
proved height or nonvanishing gain using the power-of-two values,
rather than only this invertible change of series. No such gain is
established here.

## A positive-moment repair fails its necessary condition

A distinct attempt would use the positivity of the coefficients of
`G` to construct a real nonvanishing witness by orthogonality against
a positive measure. The proposed input was a representation
`2^(E_n) = integral t^n dmu(t)` with `mu` a positive measure on
`[0,infinity)`. It has a cheap necessary test: Cauchy-Schwarz applied
to `t^(n/2)` and `t^((n+2)/2)` gives

    2^(E_n+E_(n+2)) - 2^(2E_(n+1)) >= 0.                    (P)

An even-step event followed by at least two odd steps gives instead
`(E_n,E_(n+1),E_(n+2))=(k,k+e,k+e)`, with `e>=1`. The left side is
`2^(2k+e)(1-2^e)<0`. On a gap-one word it is already `-2^(2k+1)`.
In particular every deep gap-one tail has infinitely many such failures.
Exponential rescaling of the coefficients multiplies this determinant
by a positive factor and cannot repair it. Using `c_n` itself as the
moments fails as well: a zero positive moment at positive degree forces
all later positive-degree moments to vanish, whereas the word series
has later nonzero coefficients.

Thus nonnegative coefficients alone do not supply the positive measure
this proposed construction needs. This rejects that orthogonality
supplier before building an auxiliary polynomial, not every use of
orthogonal polynomials or real positivity. A different measure or a
different exact representation, with a proved height gain, would be
new input. No such representation is supplied here.

## Gap one does not imply a sparse coefficient series

The known
[[research/g1_tower/shared_break_ledger_l428/leads/record_margin_separation/_index|forward
record-margin separation]] retains shallow non-pd anchors under H1.
The following variant tests whether their density can be discarded.
For `s=1,2,...`, set `a_s=ceil(sqrt(s))`, `m_s=3s-a_s`, and concatenate

    block_s = 1^(4s) 0 (10)^(m_s).                            (8)

Every even gap between canonical anchors has length one. The deep
anchor in block `s` has depth `4s`; all other anchors have depth one.
Consecutive deep-anchor scores differ by
`10-20s+4a_s < 0`. Relative to its first even exit, the next deep
anchor has score

    Q_s = 3(4s+4) - 2(1+2m_s) = 10+4a_s,

while the intervening shallow anchors have scores at most one.
Later deep scores are smaller than that next deep score. Thus exactly
the deep anchors are pd, all future maxima are attained, and
`Q_s -> infinity`. By the interior-run criterion, the minimum pd
depth in block `s` is `ceil(Q_s/5)`, which tends to infinity.
This is H1, including its record margin and interior-run quantifier.

The block has `7s-a_s` odd steps and `3s+1-a_s` even steps, so its
cumulative even/odd ratio tends to `3/7`. Partial boundary blocks
have length `O(s)` against cumulative length of order `s^2`, hence

    kappa(L)/L -> 3/7.                                      (9)

Theorem 6 of the certificate page subtracts `kappa(L)/L` from its
budget, so it cannot apply here: `3^7 > 2^11` implies
`3/7 > 2-log2 3`, even before allowing height or slack costs. The
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/orbit_value_certificate|orbit-value
floor]] removes that subtraction for positive realizers. This control
therefore no longer limits the certificate's budget. It still refutes
the inference `g=1 and H1 => kappa(L)=o(L)` over words. It does not
assert an integer realizer of (8).

The control is on the growth side as well. The clock multiplier of
block `s` is
`3^(7s-a_s)/2^(10s+1-2a_s) > 2^(s-1)`, again by `3^7>2^11`.
The possible within-block loss is only exponential in `s`, whereas
the accumulated logarithmic gain is quadratic in `s`. Thus its
homogeneous clock tends to infinity.

It also belongs to the door's residual cell. Write `T_s` for the
start of block `s`, `p_w(K)` for factor complexity and `H*_w` for the
positional-height envelope. Each marked run `0 1^(4s) 0`, for `s>=2`,
is unique. A length `14s+6` factor starting anywhere in block `s`
contains the next marked run. For `K>=128`, take
`s=floor(K/16)-2 >= K/32`. Every factor of length `K` starting
before `T_s` is unique, and `T_s>=4s(s-1)`, so
`p_w(K)>=K^2/512`. At `T_s`, for `s>=4`,
`log2 H_w(T_s) >= (s-1)(s-2)/2 >= s^2/8`.
For `T_s <= N < T_(s+1)`, one has `N<=7s^2`, hence
`log2 H*_w(N)>=N/56`. Consequently

    H*_w(p_w(K))/2^K >= 2^(K^2/28672-K) -> infinity.

The definitions and the same marked-run argument are recorded on the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/unit_term_reach|term-count
reach page]]. This control is in `C_res intersect DIV* intersect H1`
with `g=1` throughout; it is not a positive integer counterexample.

## What remains for the target

The short-witness implication is still conditional. The sparse
non-word control settles the failure of one proposed supplier, not
the actual word-specific height problem. The summation calculation
retains the missing arithmetic but does not exploit it quantitatively;
the attempted positive-moment supplier fails its necessary minor test.
The gap-one control prevents silently identifying H1 with sparsity.

None of these arguments uses TENDING to obtain new arithmetic. In
(8), TENDING is checked only to test the coverage claim. The
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/sustained_margin_count|fixed-source
composition from F(V)]] remains the route's explicit TENDING-dependent
conditional contradiction. F(V) and a sufficient short-witness law
for actual words remain unproved. The orbit-value floor gives the
certificate branch general-history coverage once such a law is
supplied.
There is no contribution to L578's financing cap or L579(vi)'s bank
telescope, and no certificate proved to bind before height arrival.

[Route evidence](evidence/main.py) checks finite prefixes of (C), the
coefficient-rule failure, the exact certificate identities, and the
literal gap-one block words. The infinite statements above rest on
their displayed proofs, not on the finite checks.
