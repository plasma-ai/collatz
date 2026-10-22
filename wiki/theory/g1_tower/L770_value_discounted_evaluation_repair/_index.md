---
name: theory/g1_tower/L770_value_discounted_evaluation_repair
desc: |
  A simple determinant root gives an exact divisor of the common
  model's rational denominator and a value-discounted correction.
  Either a growing denominator divisor or the explicit correction
  margin excludes the logarithmic-family literal seed.
tags: []
sources: []
id: L770
statement: |
  Put alpha=log_2(3), choose arbitrary b_j in {0,1}, and set
  d_j=floor(log_2(j+1))+6,
  g_j=floor((alpha-1)d_j)-2+b_j,
  r_0=0, r_(j+1)=r_j+d_j+g_j, and
  w=1^d_0 0^g_0 1^d_1 0^g_1 ....
  Put O_t=sum_(i<t)w_i and
  nu=-sum_(t>=0) w_t 2^t/3^O_(t+1) in Z_2.
  For each n>=1 choose an integer 2^n<=k_n<=3*2^(n-1)-1.
  Set k=k_n, d=n+6, h=d alpha, a=floor(h)-2,
  D=3^d, x=2^a, q=x/D, M=ceil(8k/d), and
  H_M(z)=sum_(i=0)^(M-1) 2^(sum_(j=0)^(i-1)b_(k+j)) z^i.

  Suppose that for infinitely many n there are integer rows
  v=(P,Q), w0=(U,V), both satisfying contact M:
  QH_M-P and VH_M-U are divisible by z^M.
  Let delta=max(deg P,deg Q), beta=max(deg U,deg V),
  C1=max(1,||P||_infinity,||Q||_infinity), and
  C2=max(1,||U||_infinity,||V||_infinity).
  Suppose delta<=beta<=5M/8+o(M), log(C1*C2)=o(Md),
  Q(q)V(q)!=0, and Delta=PV-UQ is nonzero with a simple
  root at q. Put Qh=D^delta Q(q), Vh=D^beta V(q), and
  g=gcd(|Qh|,|Vh|). Put s=delta+beta-M-1 and
  S=Delta/[z^M(Dz-x)], Sh=D^s S(q), and
  Bstar=g/gcd(g,(D-2^d)x^(M+1)Sh).
  Suppose, on this same infinite set, either
  (A) the positive integers Bstar are unbounded; or
  (B) the following margin tends to positive infinity:

    aM-(delta+beta-1)h+log_2 g
      -log_2(C1*C2)-log_2(beta-delta+2) -> +infinity.

  Then nu is irrational. Contact and the simple root ensure that
  s>=0, S is an integer polynomial of degree at most s, and Sh!=0.
  The existence of such rows, the simple root, and (A) or (B)
  are hypotheses; no supplier for every binary word is asserted.
status: proved
tier: 0
depends_on: [L766]
created: 2026-10-20T23:05:42Z
updated: 2026-10-20T23:05:42Z
---

# theory/g1_tower/L770_value_discounted_evaluation_repair

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L770_value_discounted_evaluation_repair/_proof|_proof]]: A homogeneous determinant derivative gives an exact model-denominator
divisor. Centered representatives also price a local correction,
with its coefficient cost discounted by signed literal growth.

***

## Conventions and scope

Degrees are the actual maximum degrees of the two entries,
not extra homogenization degrees. The homogeneous evaluations
Qh and Vh use those respective degrees. The gcd is positive.
Coefficient height is the maximum absolute coefficient.
All asymptotic conditions refer to the same supplied sequence.

A simple root means Delta(q)=0 and Delta'(q)!=0. A double
root is outside this statement. If the determinant is nonzero
at q, the ordinary independently evaluated pair already
supplies a nonzero literal form. The present statement addresses
two certificates on the simple-root arithmetic class.
The gcd in Bstar is positive even when Sh is negative.

The hypothetical rational seed may have either sign. The literal
shifted value is y_k=Z_k-1, with its fixed rational-denominator
interface. The argument does not replace it by a positive
realizer or an arbitrary rational function.

## Significance

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/_index|arithmetic
cover]] retains the fixed rational denominator of the literal
seed. The homogeneous determinant identity proves that Bstar
divides the reduced denominator of the common rational model.
Unbounded Bstar therefore supplies literal non-equality.

The alternative correction needs a coefficient price as well
as field-level independence. A bounded-coefficient representative of a
rational value avoids an unnecessary power of D in the local
multiplier. Literal equality then bounds both denominator values
by the reciprocal of the large signed shifted seed.

The resulting correction preserves contact M and restores
independent evaluation after a simple determinant root.
The divisor g pays its remaining coefficient cost. The full
common 3-adic valuation can also certify failure of 3-integrality;
that branch does not add balanced survivors. No top coefficient
or residue in a modular kernel is substituted for an evaluated
integer divisor.

## How to verify

Read [_proof.md](_proof.md) and
[[theory/g1_tower/L766_height_adapted_rational_model_exit/_proof|L766's
fixed-denominator and signed-growth argument]]. The proof gives
the exact denominator divisor, the integer multiplier, its
height, the root-division identity, and both correction prices.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/evidence/_index|arithmetic-cover
evidence]] checks finite representatives and contact-row corrections.
No finite computation is a premise of the unbounded assertion.

## Current standing

Complete author-recorded argument by Plasma AI, tier 0.
L766 is an author-recorded dependency. No independent
verification or formal proof is retained.

## Roadmap

Uniform coverage still requires a supplier of an unbounded
denominator divisor or the correction margin, and control of
repeated determinant roots. Iterating the one-root
correction without charging each new height is not such a supplier.
No conclusion about the remaining profiles or the whole L527
target is asserted.
