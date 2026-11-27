---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/variable_conductors
title: "Variable conductors and the paid original"
desc: "Correct normalized anchors, repeated-word comparison and finite full-image tests on native sources."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T07:07:29Z
---

# Variable conductors and the paid original

***

The exact finite kernel and price are proved in [[theory/models_computation/growing_burst_arithmetic/L8191_native_twisted_kernel_divisibility/_index|L8191]].

For arbitrary native complete ternary bursts put

    z_i=n_i+1, p_i=3^k_i, q_i=2^(k_i+e_i),
    b_i=2^k_i(2^e_i-1), d_i=b_i/q_i=1-2^(-e_i),
    rho_i=p_i/q_i, Pi_i=product_(j<i) rho_j,
    D_i=sum_(j<i) d_j/Pi_(j+1).

Then the **exact** finite identity is

    q_i z_(i+1)=p_i z_i+b_i,
    z_i=Pi_i*(z_0+D_i).

For a finite horizon J define

    C_J=z_0+D_J,
    u_i^(J)=Pi_i*(D_J-D_i)
           =sum_(j=i)^(J-1) d_j*Pi_i/Pi_(j+1).

Thus z_i=C_J Pi_i-u_i^(J). Replacing every summand denominator by Pi_(i+1) is incorrect. A
unit anchor allowance also fails for this variable system. Already the eight distinct,
noncontracting bursts from n_0=27 give

    D_8=12052788332/10460353203 > 1,
    C_8=304942678016/10460353203 > z_0+1.

This is a finite counterexample to that proposed unit allowance. It
does not claim an actual divergent orbit.

There is a correct source-dependent replacement. Since

    C_(j+1)/C_j = z_(j+1)/(z_(j+1)-d_j),
    log(C_(j+1)/C_j) <= 1/n_(j+1),

L6000 bounds C_J on all prefixes of one divergent original:

    z_0 <= C_J <= z_0 exp(K M^(-1/40))

whenever the literal segment lies above M. Thus C_J increases to a
finite C. This does not imply a source-independent bound on the
unnormalized u_i=Pi_i*(C-z_0-D_i). The tail, the varying Pi_i and the
whole original price must all remain.

The repaired repeat consumer for two equal future blocks, starting at
i<j and of total binary length S, is

    2^S divides z_j-z_i,
    z_j-z_i=C_J*(Pi_j-Pi_i)-(u_j^(J)-u_i^(J)).

If the difference is nonzero and T>=|u_j^(J)-u_i^(J)|, then

    C_J >= (2^S-T)/|Pi_j-Pi_i|                      (REP)

when the numerator is positive. A sufficient nonvanishing condition
is `z_0*|Pi_j-Pi_i|>T`. The bounded quantity is C_J, not z_0+1.
Occurrence must pay the earlier prefix multiplier and its tail. No
repetition-frequency theorem is obtained. The direct repetition and
the construction below are both tested on the same actual sources.

## Native image tests and the missing estimate

The full integer kernel is obtained from a unimodular HNF transform;
the transform determinant, exact kernel equations and the integer span
after LLL are checked. The entire two-coordinate image is then reduced
with HNF and LLL, keeping the unimodular transforms and every integral
kernel preimage. Zero source evaluations are retained as zero and not
counted as useful. This tests the relative-image/lift construction with exact preimages.

All 33 banks passed the divisibility and full-price statements of L8191 and their exact identities. Inputs are
noncontracting native prefixes from 27 and 703; Mersenne originals
2^61-1 and 2^127-1; and L5198 primitive short-chain originals at
r=4,8,32, including their fixed 86-letter acquisition and companion
clock 78. Actual repetitions are checked separately. Representative
guaranteed full-image gains are:

| Original | J,t | Price log2(z_0) | Best tested guaranteed image gain |
| --- | --- | --- | --- |
| 27 | 12,4 | about 4.81 | about 4.76 |
| 703 | 12,4 | about 9.46 | about 9.46 |
| 2^61-1 | 32,10 | 61 | about 39.10 |
| 2^127-1 | 32,10 | 127 | about 38.89 |
| primitive short chain r=4 | 20,6 | about 103.39 | about 30.77 |
| primitive short chain r=32 | 20,6 | about 186.24 | about 30.77 |

The signed scalar estimate may fail even when an image row is useful.
For example, at the Mersenne (32,10) banks the short coefficient basis
has no positive-price dominant row for 2^61-1 and a negative-price one
for 2^127-1, while full-image reduction gives the displayed gains.
The latter lifts have hundreds of coefficient bits (about 498 and
816), fully retained. Large lifts are not a contradiction, and the
actual integral coefficients cannot be silently replaced by cheap
formal image coordinates in a subsequent operation.

There is a precise reason the long first burst affects the matrix.
When e_0=1 and k_i<=K for 1<=i<=n, the first kernel equation gives

    3^(max(0,k_0-K)) divides c_0.                   (TW4)

Its i=0 coefficient has ternary valuation -k_0; all other coefficients
have valuation at least -K. The tests retain the resulting tolls 57
and 119/124 at the Mersenne sources. Rows omitting c_0 still pay the
original multiplier in the other Pi_i and G's coefficients. This
explains a concrete cost in the first tests. It is not a no-go theorem:
one fixed initial conductor is a finite cost which a later sourcewise
estimate might amortize.

**Open link:** bound the useful image and
lift cost, or supply a signed scalar row, cofinally on one unchanged
divergent source. The finite kernel is now constructed for arbitrary
conductors; the unbounded-price estimate is not. Repetition alone
still lacks a paid occurrence theorem. Short-vector reduction alone
still lacks a nonzero useful-direction estimate. The source-dependent
HNF image experiment improves several finite certificates but furnishes
no cofinal rate, and approach to the original ceiling from below is
not a contradiction. Under the retained carry premise a universally
sufficient DIV-conditioned construction remains L529-equivalent.

Consequence: the direct arbitrary-conductor extension does not fail
because a common alphabet is missing; TW1 constructs the relevant
finite operation without one. It fails at the same-original useful
height estimate, with explicit local arithmetic costs. The best
surviving full-target continuation is to study the exact image and
source-zero lifts of these nested native matrices, not to extrapolate
the finite image-gain table or hide the Mersenne multiplier.
The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/image_geometry|fixed-original nested image tests]] separate ordinary lattice geometry from the missing native estimate.
