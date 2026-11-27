---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/weighted_windows
title: Weighted residual orders and the remaining word-value estimate
desc: |
  Coefficient congruences improve the exact-window images. Finite Smith
  jets certify the optimum over precision at three fixed degrees; a
  canonical cone formula and cyclic controls isolate the open H1 link.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T21:16:01Z
---

# Weighted residual orders and the remaining word-value estimate

The
[[theory/g1_tower/L3485_weighted_window_saturation/_index|finite-jet theorem]]
relaxes exact cancellation while retaining integer coefficients, all
evaluation denominators, and the same original seed. Put q_0=2/p,
alpha=-e f(q_0), p odd, e in {1,-1}, and

    P=A_1 f+(p q-2)C f^2,
    deg A_1,deg B<=L, deg C<=L-1.

Require `v2([q^n](P-B))+n>=T` for every n. Only n<T needs checking.
An integer slack-variable kernel constructs the complete coefficient
congruence module. Its evaluated pair is (e p^L A_1(q_0),p^L B(q_0)),
in Lambda_T(alpha). This is a nonlinear auxiliary in the actual word
series, with a linear congruence system in its chosen coefficients.

## Removing excess cancellation

At the exact-window precision used in the
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers/_index|full-image experiments]],
the weighted image contains the exact-window image in each tested case.
The bounds below are global positive-cone optima, in bits.

|Word|L|T|Exact-window bound|Weighted bound|Image valuation|
|---|---:|---:|---:|---:|---:|
|Shallow burst|20|69|32.674173|34.096781|69|
|Shallow burst|40|138|60.511888|63.511985|138|
|Strict TM|60|188|87.582145|91.571370|188|

The TM image at T=188 has common dyadic content 2^4, which is charged.
The proof of the weighted construction does not require every other
exact-window certificate to have the same coefficientwise order. The
inclusions above are exact finite tests.

## Closing the precision range at a fixed degree

Let R_n be 2^n times the coefficient row at q^n of the 2L+1 generators
q^i f and (p q-2)q^i f^2, n>L. If the row module through J has full rank
and largest dyadic Smith exponent kappa<=J+1, it contains every later
row. Consequently the weighted solution modules scale by 2^(T-kappa)
for T>=kappa, and their primitive optima are constant thereafter.
This is a finite certificate for all future precision levels, not a scan.

|Word|L|Jet J|Rank|kappa|Common power at kappa|Effective precision|Global weighted optimum, bits|
|---|---:|---:|---:|---:|---:|---:|---:|
|Shallow burst|20|112|41|79|0|79|38.674173|
|Shallow burst|40|192|81|161|0|161|79.046840|
|Strict TM|60|272|121|202|6|196|97.291893|

The full Smith lists, image bases and exact witnesses are retained in the
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers/evidence/_index|portable exact evidence]].
It computes Smith exponents using reversible operations modulo 2^(J+2),
compares that algorithm with integer Smith form on 72 small rectangular
matrices, and checks that the image at kappa+1 is exactly twice the image
at kappa after odd saturation. The L=20 examples at T=80,96,128,192 have
common powers 1,17,49,113 and the same effective precision 79.

The [[theory/g1_tower/L3488_zero_gap_nonlinear_rank/_index|zero-gap theorem proves that every H1 word supplies a full-rank finite jet at each fixed degree]].
If c_s!=0 follows 3L zero coefficients with s>3L, the quadratic residual
matrix has full rank by J=2s+L. Extending to max(J,kappa-1) certifies the
Smith stop. This closes availability on H1, but does not assert a
canonical image at every exact-window cutoff. General integral series
with exact residual relations can still have deficient rank. Nor is this
optimum a bound for cancellations between residual terms after evaluation.

## The canonical image and integer controls

Allowing every low coefficient of B permitted by the congruences supplies
(0,2^T). If the first-coordinate ideal has dyadic gcd 2^s, L3485 proves

    Gamma_T^odd=2^s Lambda_(T-s)(alpha),
    Q_T=B_(T-s)(alpha).

The effective precision nu=T-s is nondecreasing. In the certified
full-rank cases it stabilizes at nu_L=kappa-s(kappa)>=L+1.
Increasing degree preserves every old triple up to an odd evaluation
factor, so the optimized degree potential is nondecreasing as well.

Unbounded nu does not imply unbounded Q: for each fixed positive integer
N, B_v(N)<=N and B_v(N)->N. This identifies the value/direction estimate
that rank and precision alone cannot supply. It does not prove that an
H1-specific argument is impossible.

The exact periodic word identity f=F/(1-2^E q^O) gives a zero residual
at degree O, with a=p^O-2^(E+O) odd and e aN+b=0. Thus every control
below already has Gamma_T^odd=Lambda_T(N) at every T and still has
Q_T<=N. The root sieve rejects its exact integer-root direction.

|p|e|x_0|N|Period|O|a|b|
|---:|---:|---:|---:|---:|---:|---:|---:|
|3|1|1|2|2|1|-1|2|
|3|-1|5|4|3|2|1|4|
|3|-1|17|16|11|7|139|2224|
|5|1|1|4|5|2|-7|28|
|5|-1|1|2|2|1|1|2|

The checker verifies the series identities, signs and cone ceilings at
T=16,32,64,128. The inherited obstruction Delta(s)=9(s-7)/4096 and its
admissible root s=7 remain unchanged. Multiplier-specific information
would have to enter the missing word-value argument; the abstract
filtration works for both multipliers and offset signs.

## Hardest link and next construction

For a hypothetical positive integer H1 realizer, the whole-target argument
still requires cofinally unbounded nonzero primitive bounds. In this
weighted positive-cone section that asks for B_nu(alpha) to grow at the
selected levels. The [[theory/g1_tower/L3487_integer_root_free_envelope/_index|signed root-free optimizer gives the stronger integer-specific comparator C_nu]],
which also plateaus at N for a positive integer alpha=N. Its H1 growth is open.
The tending-pd condition has not been shown to control the residual
valuations of near-minimal directions or to force sufficient changes of
direction away from the same integer line.

The credible continuation is to combine the shared coefficient fiber with
growing degree across pd-selected blocks, using weighted congruences to
avoid unnecessary zero conditions. Its first tests already include whole
blocks and freely varied shallow cells. A useful next lemma must connect
future clearance and actual word carries to that fiber action. The
triangular-tail theorem provides a successful subclass comparison; no
transfer from arbitrary H1 to such a tail is assumed. No external value
theorem is used for the signed phase combination.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/transport|retained-precision repair keeps verified order through degree releases]]
and has a nonnegative update law under its canonical-image hypothesis.
Its finite success does not give strict cofinal gain. The
[[theory/g1_tower/L3489_quadratic_linear_image_map/_index|exact linear image map]]
also supplies a coefficient-norm formulation, with the primitive lift-height
comparison still open.
