---
name: theory/models_computation/fixed_source_rigidity/L11299_native_guard_price_obstructions/_proof
title: "L11299: proof"
desc: "Exact fixed native sources refute factor-25 guard pricing even after one extra degree, exhibit a cheaper same-source lift, and show that a guarded infimum need not be attained."
tags: []
sources: []
created: "2026-10-29T12:30:00Z"
updated: 2026-10-29T12:52:21Z
---

# L11299: proof

***

All sources below use p=243,q=128,c=115 and
y0=(115N+251)/36. Every finite digit and endpoint is checked
against that same positive integer source. The guard means that
the minimally cleared integral window coefficient sum is a unit
modulo 5. The complete original form, localization and exact
quotient algorithm are supplied by
[[theory/models_computation/fixed_source_rigidity/L11297_localized_original_quotients/_index|L11297]].
The polynomial/window comparison is
[[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|L11295]].
The index 25 identified by
[[theory/models_computation/fixed_source_rigidity/L11298_native_local_image_stabilization/_index|L11298]]
is not used as a price bound.

## Balanced factor-25 failure

At N=1511403748048010407,y0=4828095306264477696,word 00010110,
s=0,d=4, the digit Hankel determinant is 1 and K=58. The exact
fully paid balanced polynomial minima are

    mu=909431223045961696610441232384/115,
    mu5=568526555463999825359679464144896/529.

The first integral pair is
A=(1,0,-1,-1,1), P=(0,0,0,1,0), with full affine gcd 27945
and original images (2278153105,11946031461).
The guarded pair is
A=(-5,-1242,5,1247,1237), P=(0,0,0,-5,-1242), with full gcd 128547
and images (-288302763455,-1511783327893). Its coefficient sum
is 1242, a unit modulo 5. Their ratio is the first exact fraction
in the statement, greater than 135.90. Both images are optimized,
not prescribed. The balanced norm is exactly the scope of
[[theory/models_computation/fixed_source_rigidity/L11288_paid_odd_quotient_norm/_index|L11288]].

Rational image inversion imposes the guard as 5-integrality of
the coefficients and v a unit modulo 5. Exact congruence neighbors
of all l1 breakpoints are checked within a Gram bound. For this
short witness, a separate exhaustive 10503-point rectangle gives
the same minimum. Thus a coefficient-box upper estimate is not
being treated as a lower certificate.

## An actual extra-degree gain at the same source

The balanced window interval is 1,...,5 with k=3. Adjoin window 0,
keeping R=5,contact 8 and K=58. This allows numerator degree 5
and denominator degree 4. The original image HNF changes from
((27945,612),(0,1035)) to ((115,684),(0,1035)). Their index ratio
is 243, a unit at 2 and 5, so the localized allowed images agree.
The exact unbalanced window minima are

    mu=314723608487812500980148593491968/42665,
    mu5=42947257982409142000733774675968/529.

Their ratio is about 11.00581471. At the guarded optimum the
freely chosen images are (30638671245,160661076647), giving
primitive original form 30638671245N+66622395653. An attaining
integer window row is (5751,137,137,0,-137,0), with full gcd 609408.
Its even part is refunded, and its remaining value is exactly
2^58*160661076647. An odd-clearing attaining row is
(9705922605,115161358,194010484,39424563,-154585921,-39424563),
with full gcd 1020562632441 and the same primitive image. The
zero-image direction is (-243,371,115,-128,-243,128). These
particular rows have equal polynomial and window bills; no
general equality of the two norm minima is asserted.

## The extra-degree factor-25 claim is still false

At N=99802932692171431,y0=318814923877769856,word 01100010,
take windows 0,...,5,k=3,K=58. The exact unrestricted and guarded
window minima are

    48354833747099330881291026432/115,
    5430034016879912554461697421606912/196259.

The unrestricted row (1,0,0,1,-1,-1) has full gcd 42665 and
images (-2760498065,-955852767). The guarded row
(-225,0,0,16841,225,225) has full gcd 1766331 and images
(276216587195,95643026347). Both attain their minima.
The ratio is 771654245124851819705/11727132583814596683>65.80.
The image lattice already has local index 25. All six rational
LP bases and an enclosing 5037-point original-image rectangle
are enumerated exactly. The complete polynomial price ratio is
at least this window ratio divided by 1+1/y0, still greater than 25.

This refutes that universal factor, including after one extra
numerator degree. It does not refute a larger source-dependent
factor, more unbalanced contacts or an eventual grouped estimate.

## A genuine nonattained guarded infimum

At N=23363736312348891708583,y0=74634157664447848513536,
word 0001011011,R=6,k=4,K=72, the only minimizing image pairs
are +/-(20928972750695,103545331013453). The unique real
optimal lift at the positive pair is

    (4/2645,-4/2645,-4/2645,-17/23805,
      4/2645,0,17/23805).

Its least denominator 23805 is divisible by 5, so this lift is
excluded by the native guard even when every even refund is
allowed. Its complete window cost is
2118964858121238715536410297456580886528/2645. All seven LP
bases and the enclosing 1107-point image rectangle verify the
uniqueness and the absence of another minimizing image except
its negative. Therefore the guarded infimum is not attained.

The integer zero-image direction is
(-486,256,486,-13,-371,-115,128). From an exact localized HNF
lift, multiples with denominator 11^j approach the real optimum
while preserving both images. At j=8,16,24,32 the relative
excesses are about 5.95e-5,2.06e-13,1.25e-22,4.37e-30.
Each approaching row has its full original gcd, native guard
and final conductor checked exactly. Their existence follows
also from the density theorem, not from the decimal values.

## Evidence scope and controls

The retained inputs are in the owning evidence's
assets/window_inputs.json. The focused command recomputes
the rational contact kernels, complete image lattices and minima;
no saved success output is a premise. The exact finite algorithm
and its geometric bounds are proved in L11297. A finite scan
of 32 declared normal-order words contains five extra-degree
factor 25 failures. Six windows of one unchanged longer original
show improvements but no monotonicity as k or R changes.

The infinite positive 3/2 control passes the complete quotient
identity with price 34520 above its floor 256. The signed 3x-1
cycles through 5,17 and quinary cycles through 13,17 retain their
different signs, charts or p<q multiplier. Signed 0,-1 remain.
Every example here is finite; none yields a hypothetical infinite
survivor by changing the source with the horizon. No eventual
source-dependent bound or whole-conjecture conclusion is refuted.

## Verification record

This statement, its complete written argument and the stated finite
computations are author-recorded. No independent verification or Lean
construction is claimed. The only external implementation dependencies
are the repository's integer/rational Python, python-flint and SymPy
environment; no external mathematical theorem is imported. The finite
checks are rerun by the command on the claim card and write only disposable
output. The remaining eventual source-price and whole-orbit consumer gaps
are not part of this theorem.
