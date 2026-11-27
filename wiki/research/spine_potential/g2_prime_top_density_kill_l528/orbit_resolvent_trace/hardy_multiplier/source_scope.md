---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/source_scope
title: Fixed forcing, torsion samples, and optimization scope
desc: Exact source and place counterexamples delimit relaxed models without excluding full-source torsion estimates or reoptimized Schur bounds; cyclic lifting has an explicit additional cost.
tags: []
sources: []
created: 2026-10-26T20:26:18Z
updated: 2026-10-26T20:26:18Z
---

# Fixed forcing, torsion samples, and optimization scope

The target estimate concerns one ordinary integer orbit, not an
arbitrary profinite source. These distinctions keep the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/_index|Hardy
construction]] and the local trace route within their actual
hypotheses. The results here are author-recorded scope tests;
none is a classification of all analytic proof methods.

## All-level torsion observations retain the original source

There is a valid relaxed construction. On the profinite integers
Zhat=product_p Z_p, use the parity of the two-adic component to
choose z/2 or (az+c)/2. Division by two is valid on every odd
prime component and on the selected even two-adic numerator.
For a root of unity zeta, define zeta^z using the residue of z
modulo its order. The series F_z(s,zeta)=sum_t s^t zeta^(T^t z)
then satisfies the shift identity, the root-form transfer identity

$$
F_z(s,\zeta^2)=\zeta^{2z}
       +s\,[F_e(s,\zeta)+\zeta^c F_o(s,\zeta^a)],
$$

and all dyadic selectors. Here F_e,F_o split indices by their
literal two-adic parity. Each identity follows coefficientwise
from 2Tz=z or az+c. Depth and formal H2 depend only on the
two-adic component, so a formal half-step seed from L4901 or
L4902, with arbitrary odd-prime components, supplies such a
relaxed example whose parity trace fails the local arc criterion.
This conclusion uses the retained half-step right-limit argument,
not an unexamined natural-boundary theorem. The construction
has a generic forcing zeta^z, not the fixed ordinary forcing.

Suppose a profinite source z is required to satisfy
zeta^z=zeta^n for every root of unity zeta, with n the same
ordinary integer at every level. A primitive M-th root then
gives z=n modulo M for every M, so z=n in the profinite integers.
Already the dyadic roots force z_2=n in Z_2, fixing the entire
parity tape of the actual shortcut orbit of n. An arbitrary
aperiodic formal continuation is no longer available.

For example, prescribed branches 111 from real height 3 give
3,5,8,25/2, whereas the dyadic source for those three bits is
7 modulo 8. At a primitive eighth root the two forcing values
differ by modulus two. At time two the prescribed odd marking
disagrees with the integer exponent 8. The formal half-step
families in L4901 and L4902 therefore do not refute an estimate
retaining all literal forcing values zeta^n. They refute the
relaxed formal-H2 trace implication, as explained in the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/_index|original
trace argument]].

Interior estimates locate a boundary problem but do not change
this distinction. Distinct positive states give
sum_t r^(x_t)<=r/(1-r), and the time Hardy square sum is at
most r^2/(1-r^2). A bounded orbit has a periodic rational tail
with a pole at s=1 whenever its nonzero cycle polynomial at
s=1 does not vanish in u. Only finitely many spatial u are
exceptions. Neither fact proves that every useful estimate must
use non-torsion observations.

## A source update may reoptimize every coefficient

Write M(f)=integral_(T^2)log(1+|f|^2). The exact update
F_(N+1)=u^n+s L F_N gives

$$
|M(F_{N+1})-M(LF_N)|\leq\log3.
\tag{1}
$$

Pointwise this follows in both directions from
1+|z+w|^2<=3(1+|z|^2) when |w|=1. A source-dependent
strict contraction estimate for the transferred logarithmic
mass would give a uniform bound by iteration. Such an estimate
remains unproved; its equivalence to boundedness on the actual
class does not refute a possible proof of it.

Similarly, a bad source cross term for one trial multiplier is
not a lower bound for the next full quadratic minimum. On the
complete source 3, F_2=u^3+s u^5. The trial h=1 has energy
three, while

$$
h=1-\tfrac13s u^2,\qquad
\|h\|^2+\|hF_2\|^2=\tfrac83.
\tag{2}
$$

Every terminal coefficient is retained. This finite improvement
does not establish uniformity; it disproves the identification
of a fixed trial's loss with the optimized loss. The independent
source-21 omitted-coordinate example in the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/interpolation|full
component construction]] makes the same point for indirect
spatial coordinates. Bare monomial noncoercivity leaves the
full-source Schur estimate open.

## The place lower bound needs its root-order hypothesis

The assertion that all entries zeta^(x_(i+j)) are one modulo
a prime above p is false for an arbitrary root zeta. For the
complete source 3 the size-two Hankel determinant is

$$
P_2(u)=u^{3+8}-u^{2\cdot5}=u^{10}(u-1).
\tag{3}
$$

At a primitive cube root its algebraic norm is three. It is a
unit at every prime above two, so its valuation is zero, not
the asserted lower bound N-1=1.

For a primitive p^r-th root, with the normalized prime valuation
v_lambda(zeta-1)=1, the repaired lower bound is valid. All
entries are one modulo lambda. Subtract the first row from
each other row to obtain v_lambda(P_N(zeta))>=N-1 whenever
the determinant is nonzero. The Hadamard/norm upper bound,
with its valuation normalization kept, leaves an N versus
N log N gap. It supplies no forcing to zero at large N.

As an exact finite diagnostic at zeta=i, the lambda-valuations
at sizes 8,12,16,24,32 for ternary source 27 are 7,12,18,23,32;
for finite base-five source 7 they are 7,11,18,23,32. Their
upper ceilings are N log_2 N. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|evidence]]
recomputes the Gaussian-integer determinants, including other
complete and signed controls and zero determinants. These
samples establish no asymptotic gain and no quinary divergence.
A stronger valuation estimate using the original ordinary
source remains open, not refuted by this test.

Two other tempting exclusions lack their required input.
An expanding two-adic branch map can still be analytic, so
expansion alone does not prohibit an analytic zero-counting
argument. No analytic function on a specified compact parameter
domain with the required zero encoding is constructed here.
Likewise a factorization of Fourier transforms for measures
supported on the integers is not a classification of every
operator estimate on a solenoid. These applications are
unproved, rather than general impossibility theorems.

## Cyclic lifting has an additional cross term

For a finite spatial polynomial p=sum_d p_d(s)u^d, its norm
sampled at the M-th roots of unity is

$$
\sum_{r=0}^{M-1}\left\|\sum_{d\equiv r\ (M)}p_d\right\|_{H^2_s}^2.
\tag{4}
$$

Its ordinary norm is sum_d||p_d||^2. A grid larger than the
spatial degree recovers the ordinary norm exactly, but a
cyclic multiplier product can cancel between distinct lifts.
For the complete source n=2^m, N=m, the initial states are
2^m,2^(m-1),...,2. With h=1-s and M=2 the cyclic total
energy is four; the ordinary total energy is 2+2m. This
refutes cost-free lifting, while permitting source-dependent
constants because n varies with m.

For one wrap, write hF_N=U+u^M V, with both U,V of spatial
degree below M, and let G=U+V be the cyclic numerator. Then

$$
\|hF_N\|^2=\|G\|^2+2\|V\|^2-2\operatorname{Re}\langle G,V\rangle.
\tag{5}
$$

Multiple wraps give a sum of squared block norms in place of
the squared norm of their sum. The cross terms cannot be
discarded. The ternary 27/32 height margin separates the
exponents of F_N on sufficiently large shallow-pd grids, but
does not bound every multiplier exponent or these cross terms.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/projected_outer|ordinary
Hardy projection of the time outer factor]] gives a concrete
alternative to cyclic wrapping. It keeps the lost negative
frequencies in an explicit projection error and the fixed
source in an exact commutator identity. The normalization
and complementary error bounds of that construction remain
the live missing estimates.

## Finite windows do not supply a pointwise mixing statement

Two preliminary diagnostics are reproducible through the optional
finite-window program in the evidence. One compares sampled
logarithmic-mass increments after a fixed finite pd window test;
the other counts adjacent parity windows over all positive seeds
below 2^W. The former labels only its declared finite horizon,
not the infinite pd property. The latter is a population count,
not a conditional probability along one fixed orbit. Neither
establishes a uniform source-dependent contraction or mixing law.

The scale comparison remains a heuristic: height bounds constrain
words at lengths comparable to log(x), whereas divergent behavior
would require sustained parity bias. A theorem aggregating this
information along the same original orbit is not supplied by the
finite counts. Signed positive cycles in particular prohibit a
parameter-independent exclusion of every persistent pattern.
This does not refute every possible pointwise mixing estimate;
it records the missing input for that proposed replacement.
