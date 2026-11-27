---
name: research/spine_potential/g1_tower_kill_l527/trace_contact_balance/partner_repairs
desc: Exact clean and reflected partners, integral projection, full denominators and native prefix margins.
tags: []
sources: []
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T06:20:51Z
---

# research/spine_potential/g1_tower_kill_l527/trace_contact_balance/partner_repairs

***

## Reflection, clean cancellation and support

[[theory/g1_tower/L11745_one_flip_partner_defect/_index|L11745]] proves the autocorrelation, the wrapped term in the
actual reflected partner T_h(Q)=rev_(h-1)(CQ), and the complete rank 58/58
T=255 failure. The data are recomputed from the full HNF kernel. The smaller
T=63 test has an exceptional nonzero repaired image, so the finite failure
is not an all-order absence theorem.

For the CLEAN source, put P_g(Q)=G_0^* rev_g Q=X rev_(g-1)(C_0 Q),
with Q in K_g^0 and Q(1)=0. Then C_0 P_g(Q)=(T+1)rev_g Q,
P_g(Q) belongs to K_(g+1)^0, its Q norm is multiplied by sqrt(T+1), and
P_(g+1)P_g(Q)=(T+1)XQ. These follow directly from
G_0G_0^*=T+1-Phi and Phi Q=Q(1)Phi. At T=255 at least three of the
retained sum-zero inputs have identically zero cross with their exact partner.
Thus exact membership and the norm identity do not ensure separation on every
input. This is a clean-source control, not a change of the prescribed source.

For the flipped source, in the cyclic ring define

    Qhat=T_h(Q)+2s_c X^(-c-1)rev_h Q.

Since this equals G_0^* X^(-1)rev_h Q,
G_0 Qhat=(T+1)X^(-1)rev_h Q-Q(1)Phi. The dense clean-image term cancels,
but the correction can exceed the allowed input support. A retained complete
input at each of T=63,255 exhibits this exact support failure. Removing one
matrix defect does not preserve both contact cuts for free.

## A rounded first-test repair

Nearest-plane rounding of T_h(Q) in a complete Q-coordinate kernel basis
produces an integer contact; the R component is restored by all low product
coefficients. The finite calculation includes complete coefficient content,
all contacts, both clock crosses, and the full original prefix. The seed is
the first retained full-pair reduced basis row.

| T | log2 full norms, seed and rounded pair | psi determinant | ternary margins, either offset | five-map margins |
|---|---|---|---|---|
| 63 | 1.73, 5.22 | -2 | 20, -350 | -393, -1683 |
| 255 | 8.94, 12.88 | -558 | 1403, 1407 | -3026, -3020 |

All pairs have complete coefficient content one and both evaluated crosses
are nonzero. The finite module-coordinate reversal has complete common
denominator log2 approximately 35.6,266.5 at the two orders; its minimal-basis
cross constant has log2 approximately 36.6,267.5. The evidence verifies every
coordinate reconstruction before reversing the coefficient polynomials.
These particular prices do not lower-bound every directly reduced repair.

For a target t and the real Q-coordinate contact space V,

    dist(t,K_(h,Q))<=dist(t,V)+mu(K_(h,Q)).

Also dist(t,V)>=||A t||/||A||. A bound on the global covering radius mu
suffices to price all integral repairs, but the inequality has no converse for
the special target family. No claim that every special repair is equivalent to
last-minimum balance follows from it.

## Exact projection with the entire denominator paid

Let B_q be a complete Q-coordinate basis. Orthogonal projection is

    pi(t)=t B_q^t (B_q B_q^t)^(-1) B_q.

The test takes a seed in grade h-1 by imposing BOTH q_h=0 and r_(h-1)=0
on the full pair lattice. It uses the filtered partner P_(h-1)/2, clears the
least common denominator of every projected Q coordinate, divides by their
complete integer gcd, and restores R. The Q gcd equals the full pair gcd
because R is an integer linear function of Q.

| T | seed log2 norm | denominator log2 | numerator gcd | output log2 full norm |
|---|---|---|---|---|
| 255 | 8.95383 | 489.60242 | 1 | 501.51041 |
| 1023 | 31.90793 | 3127.17429 | 1 | 3163.06764 |

The crosses are nonzero at the a=3 and5 clocks. Complete original-bank margins
for either ternary sign are (1460,914),(9101,5929), and for multiplier 5 are
(-2929,-3513),(-8395,-11588). The output files contain every seed and output
coefficient; the entrypoint reconstructs them from retained inputs.

Projection proves exact membership. Its generic denominator bound costs
O(kT), and an o(kT) complete output bound remains unproved. The finite sizes
are not asymptotic lower bounds. A source-specific numerator cancellation or
another integral lift could still repair this route.

## Boundary tests

[[theory/g1_tower/L11748_parity_coset_transference/_index|L11748]] proves full-metric parity-coset transference and both
bottom/top sufficient valuations. The finite dual lower brackets 2^(-9),
2^(-32) at T=255,1023 are exact; the nearest-plane coset upper bounds are
not asserted optimal. A cofinal lower bound is the remaining arithmetic input.
The full dual Gram matrix, not a selected set of Q coordinates, is used.
