---
name: research/models_computation/native_source_modules/joint_lift
title: "Complete mixed contacts and the full native span"
desc: "Invariant two-contact numerators, scoped positive-root failures and an exact fixed-divisor representation of every native contact, retaining all original prices."
tags: []
sources: []
created: 2026-10-30T00:31:01Z
updated: 2026-10-30T01:25:10Z
---

# Complete mixed contacts and the full native span

The [two-contact construction](block_lift.md) removes its prescribed pole
and selects a nonzero value at the unchanged original. Its canonical row
is invariant under a constant change of macro basis, and can still have
another positive root. Neither fact closes the useful-height problem.
There is a larger construction: every full native contact has a
two-multiplier representation with one polynomial divisor of fixed degree.
The full head division automatically pays the apparent loss of precision
at the origin. All arguments here have author standing.

The target remains the [native first-odd comparison](first_odd.md): at one
hypothetical divergent ordinary source, obtain guarded contacts with head
excess o(1/X_D), or the sufficient o((2/3)^D), cofinally. Its universal
divergence-conditioned formulation is L529-equivalent by contradiction
and vacuity. The complete positive column hull, or its explicit contact
coordinates below, is the acting tool. No strict weakening to a keystone
is asserted. The seven-interface uniform arithmetic target is still open.

## Invariant joint numerators

Use the exact dictionary of the block-lift page: ell, p, q, delta, s,
beta=q/p, z=X^ell/p, Q=1-z, U, V, and two macro contacts with

A_0 P_1-A_1 P_0=kappa z^K, K=2d,
deg A_i,deg P_i<=d, kappa odd and nonzero.

Write B_i=Q A_i(z), C_i=U A_i(z)+Q V P_i(z). Define the following
macro polynomials; primes in their definitions differentiate at 1:

h=(A_1(1)A_0-A_0(1)A_1)/kappa,
h_t=(A_1'(1)A_0-A_0'(1)A_1)/kappa,
j=(P_1(1)A_0-P_0(1)A_1)/kappa,
l=(A_1(1)P_0-A_0(1)P_1)/kappa,
l_t=(A_1'(1)P_0-A_0'(1)P_1)/kappa,
m=(P_1(1)P_0-P_0(1)P_1)/kappa.

Here and in the next formulas Q means 1-z before substitution. Put

T=h/Q+K h-h_t,
I=T/Q,
J=(j+l)/Q+K l-l_t.                                             (J1)

These quotients are polynomials: h(1)=0, j(1)=1, l(1)=-1,
and h_t(1)=-h'(1), so T(1)=0. The whole canonical pair is

F=U T(z)+V j(z),
G=U^2 I(z)+U V J(z)+V^2 m(z).                                  (J2)

Expand the two complete numerators in (B14) of the block-lift page to
obtain (J2); no norm inequality or omission of low coefficients occurs.
In particular F=V modulo Q. The quantities in (J1) expose exactly the
signed cancellation lost by multiplying separate large row estimates.

For any constant invertible rational matrix T_0 acting on the two macro
rows, every alternating numerator above and kappa are multiplied by
det T_0. Hence (F,G) is unchanged. This includes non-unimodular changes
whose raw determinants and clearings differ. Shortening a constant macro
basis can improve a bound on its presentation, but cannot improve the
actual canonical row's price. This statement concerns the unselected
canonical row; an optional added useful base row is a separate choice.

Increasing the order of this same pole prescription does not change the
row either. For h>=2, the residues

Q^(h-2)(C_1,-C_0)/(kappa z^K) modulo Q^h

are Q^(h-2) times the original order-two residues. Dividing the resulting
combination by Q^h therefore gives exactly (F,G). Other representatives
add Q^h times polynomial multipliers, hence add polynomial combinations
of the original base rows. They are extra contacts, not a gain obtained
from a larger written pole order.

A second complete quotient row is

F_a=-h(z), G_a=-U(h/Q)(z)-V l(z).                               (J3)

It follows by using residues Q(-A_1(1),A_0(1))/kappa. Its head vanishes
at the pole, but its addition can change the canonical row's full price.
For a projective pencil of two pairs, the exact full real price is a
linear-over-affine function on every coefficient-sign interval. Its
minimum is attained at a coefficient zero or at the direction at infinity;
source-zero parameters are excluded. This gives a finite exact pencil
test, without asserting that a pencil contains the best full contact.

## What survives of the root obstruction

In all three languages V(r)>0 at r=p^(1/ell)>2. If F(x)<0 at any
2<=x<r, continuity gives a root xi in (x,r). When F(2)!=0, the
positive-root inequality from the block-lift page gives

||F||_2/|F(2)|-1 >= 2/[(xi/2)^D-1]
                 > 2/[(r/2)^D-1].                              (J4)

Positive polynomial multiplication preserves that root. Consequently this
method cannot provide the required little-o rate on a cofinal set of cuts
with the stated sign witness. It does not prove that every cut has one.

At the unchanged original N=36*389961010600340513669297705657816-5,
the retained macro lengths 2,6,14,18 all have such a root. At lengths
2,14,18 the head is already negative at 2. At length 6 it is positive
at 2 but negative at 21/10, and (21/10)^7<243. Thus merely keeping
the sign of F(2) positive is not a repair.

An exact finite sign test on all odd-normal words in the block-lift
domains finds witnesses in 39 of 42 cases at 9/8, 2588 of 2730 cases
at 243/128, and 42 of 42 cases at 2187/2048. The other 145 cases
are unresolved by that sign grid, not declared root-free. There is a
specific guarded counterexample to a universal root claim: GE word
00110100, with its positive original N=1817949511930969255, has
M=56, full degree 36, and no real head root at or above 2, by an exact
Sturm count. Its full real price is nevertheless greater than 4.
These finite originals do not assert one infinite ordinary survivor.

For the first fixed original, multiplying the canonical pair by (a+X)^h,
a in {1,2,4,8}, with the full degree paid, gives these exact intervals:

| M | Canonical degree | Canonical real price | Multiplied degree | Best tested real price |
| --- | --- | --- | --- | --- |
| 98 | 57 | (2.149,2.150) | 61 | (2.107,2.108) |
| 126 | 71 | (2.087,2.088) | 79 | (1.805,1.806) |

The complete evaluated affine gcd refunds the multiplier's value and
preserves the original primitive pair and odd endpoint. That refund does
not refund the new degree or remove the root in (J4). The narrow canonical
construction therefore needs a change of row or cut, not only this smoothing.

## Every native contact has a fixed-divisor representation

Set M=ell K, E=E_M, and

Delta=Q^2 V,
V=delta X^s(X-1)/(p 2^s).

Let (F,G) be any rational polynomial native contact FE-G=0 modulo X^M,
of full degree at most D. Define

R_0=(C_1 F-B_1 G)/(kappa z^K),
R_1=(B_0 G-C_0 F)/(kappa z^K).                                 (J5)

Both are polynomials. Indeed each numerator is zero modulo X^M,
because C_i=B_i E modulo X^M, and kappa z^K is a nonzero constant
times X^M. The determinant of the base rows is
B_0 C_1-B_1 C_0=Q^2 V kappa z^K. The adjugate identity gives

(F,G)=[R_0(B_0,C_0)+R_1(B_1,C_1)]/Delta,                        (J6)

with exact degree budget

deg R_i <= D-ell d+ell+s+1.                                    (J7)

The divisor has degree 2ell+s+1, independent of K, switch count and
the source. This represents all interleaved native heads at that cut,
including those outside the canonical pole prescription.

The converse retains full precision despite ord_0 Delta=s. Given
polynomial R_i, require exact polynomial division by Delta in both
coordinates. Write epsilon_i=A_i D_K-P_i after substitution; each is
zero modulo X^M. The full finite background gives exactly

B_i E-C_i=-U A_i z^K+Q V epsilon_i.

Head division supplies R_0 A_0+R_1 A_1=Q V F. Consequently

F E-G=[R_0 epsilon_0+R_1 epsilon_1-U z^K F]/Q.                   (J8)

Every term in this numerator has order at least M, while Q(0)=1.
Thus the apparent s missing origin equations follow automatically from
the complete head divisibility. This uses the full finite-background
term; discarding it would not justify the cancellation. No unknown future
digits or change of original is permitted. Exact division, (J7) and the
actual full-degree bound give an explicit search space for all native
contacts at the cut, with neither an additional native-acquisition gap
inside that space nor a useful-height estimate supplied for it.

The complete division price has a useful uniform expression. In the
annulus 1<|X|<r the Laurent expansion

1/Delta=(p 2^s/delta) X^(-s-1)
         [sum_(h>=0) X^(-h)] [sum_(j>=0)(j+1)X^(ell j)/p^j]      (J9)

has nonnegative coefficients and is absolutely summable at 2. Its
weighted norm is 1/Delta(2)=p/[delta(1-beta)^2]. If H_0,H_1 are
the two combined numerators in (J6), convolution therefore proves

N||F||_2+||G||_2 <= [N||H_0||_2+||H_1||_2]/Delta(2).            (J10)

Also (H_0(2),H_1(2))=Delta(2)(F(2),G(2)), with Delta(2)>0.
Thus division does not increase the complete bill/value ratio and,
after coefficient clearing and the entire affine gcd, preserves the
primitive pair, its valuation and its odd endpoint. These are exact
whole-pair statements, not separate slope or endpoint refunds.

This bound is not the missing asymptotic estimate. Each numerator head
is divisible by Q^2, so applying a near-floor bound to its norm alone
meets the earlier positive-root obstruction at degree D+deg Delta.
That degree increment is fixed and cannot turn the resulting lower rate
into little-o(1/X_D). The prospective improvement lies in the actual
signed convolution in (J9), not a triangle estimate of its input or of
the two independent rows. Higher canonical pole order cannot supply it.

The [signed quotient metric](quotient_metric.md) identifies this residual
as the negative mass left after positive convolution. It also gives
normal native finite controls against a contraction factor uniform in
source and contact, while leaving the fixed-source minimizing problem
open. Its separate primitive grouping bound pays every block denominator
and the entire growing reset bank.

## First test of the full space and its remaining gap

At the same fixed original as above, three complete native head spaces
have rational primal and dual certificates. They prove the head minima
below. Their complete low coefficients are then reconstructed; the full
real price differs from the displayed head minimum by less than 10^(-32).
No full-real-price optimum is asserted.

| M | Allowed D | Actual full degree | Head minimum q | Multiplier degrees in (J5) | Primitive valuation | Full odd endpoint |
| --- | --- | --- | --- | --- | --- | --- |
| 98 | 57 | 56 | (1.359,1.360) | 17,13 | 101 | 58609967243557830041527 |
| 126 | 71 | 71 | (1.025,1.026) | 18,18 | 131 | 3676373154709897797 |
| 126 | 79 | 79 | (1.018,1.019) | 26,26 | 131 | 3676373154709897797 |

All three have the actual nonzero-window guard and every literal prefix
at the unchanged N. The last two even have the same complete primitive
affine pair; their coefficient bills differ. In every case the real
excess times X_D is greater than 10^35. They provide neither a useful
cofinal rate nor a small primitive divisor price.

The canonical-basis and higher-pole attempts stop at exact invariance.
The positive-smoothing attempt stops at its retained root. General
polynomial combinations are a live repair, and (J5)--(J8) now expose
their whole space with fixed divisor and all contact guards. The first
test materially improves the finite row, but does not move the uniform
source-height link. That link still requires a source-dependent estimate
on the signed quotient, or a different acquired cut. A growing finite
census alone cannot establish it.

The three block alphabets remain a restriction. Growing Thue reset sums,
arbitrary H1 tapes, mixed phase, fixed-u0 stabilization, original-paid
re-entry and common-endpoint populations are not represented by one
fixed substitution. GE true-root credit, all native exclusions,
admissible primitive generation and universal forbidden-orbit occurrence
remain open. Signed 3x-1 cycles fail positive deposition; the quinary
cycles have complete multiplier 125/128<1 and fail r>2. The algebraic
identities assert no exclusion of those controls.

Run the exact replay from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/native_source_modules/evidence/main.py --part joint_lift
```

It reconstructs all 2814 odd-normal word cases, the four fixed-original
mixed rows, their basis and pole-order controls, paid smoothing, the
guarded root-free example, and the three full head certificates in
`evidence/assets/joint_contacts.json`. The certificates contain only
exact inputs and rational witnesses, proposed by a finite linear program
and reconstructed over the rationals. The replay uses no optimizer or
cached conclusion; it checks every dual equation, actual contact,
coefficient clearing, full content, endpoint and asserted interval.
