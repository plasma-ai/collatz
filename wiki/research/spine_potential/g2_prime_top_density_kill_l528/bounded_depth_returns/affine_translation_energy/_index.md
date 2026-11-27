---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy
title: Full affine counts and the diagonal energy obstruction
desc: |
  Exact P5 translation energies are already minimally flat on the small
  models. A scale-coupled diagonal subtraction gives a sufficient collision
  inequality, whose uniform arithmetic bound remains open.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-10-26T07:07:59Z
updated: 2026-10-27T09:49:46Z
---

# Full affine counts and the diagonal energy obstruction

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/evidence/_index|evidence/]]: Integer cylinder reconstruction, independent literal one-sided counts, exact energies and cross-scale collisions, with signed and base-five controls.

***

**Result.** The ordinary positive-norm estimate cannot remove even one
possible aligned integer when both complete marginal sets are nonempty.
The tested P5 convolutions already attain their exact minimum energy.
The repair is to subtract the diagonal after summing the translation
counts across scales. This gives a sufficient, precisely stated
collision estimate; its asymptotic bound is unproved. The full affine
incidence route is not refuted, and neither P5 nor unrestricted H2 is
excluded.

**Standing.** The derivations and finite checks are author-recorded.
[[theory/g2_divergence/L4250_p5_translation_energy_criterion/_index|L4250's counting implication]]
is proved at tier 0. The source statements below were inspected, with
the reading depth stated there; no source proof is independently
verified or used to assert the missing estimate.

## Exact sets, with both affine translations

Put X=2^b, I_b=[X,2X) intersect Z, and
`D={z>=4:v_2(z) in {2,3}}`. Use the complete windows

```text
L_b=b+1,                  K_b=min{k:3^k>2X},
F_b={z in I_b intersect D: fut(z)>=L_b},
P_b={z in I_b intersect D: past(z)>=K_b}.
```

Future time excludes the block that first exits D. Past membership
requires one positive integral history, and multiple histories of an
integer do not give multiple members of P_b. Then
`N_b=|F_b intersect P_b|` is exactly
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016's absolute band count]].

Here is a complete cylinder description derived from the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/bilateral_counts|integer CRT recursion]].
A future word has state (L,O,E), and an inverse word state (J,K,C):

```text
2^L z_future = 3^O z+E,
z_past = (2^J z-C)/3^K.

(L,O,E) -> (L+d+1,O+d,3^d E+2^(L+d)),
(J,K,C) -> (J+d+1,K+d,2^(d+1)C+2^d 3^K).           (1)
```

Start both states at zero. Stop each word on its first crossing of
L_b or K_b respectively. Thus
`L_b<=L<=L_b+3` and `K_b<=K<=K_b+2`. A future endpoint of
exact depth e in {2,3} imposes

```text
A=2^(L+e+1),
u=(2^(L+e)-E)3^(-O) mod A.                         (2)
```

This retains the terminal-D guard, not just integrality of its affine
value. The complete congruence forces all the earlier block depths in
turn. A past word imposes

```text
Q=3^K,
v=C 2^(-J) mod Q,
z>=ceil((C+4Q)/2^J).                               (3)
```

An integral inverse of depth d automatically has valuation d because
`2z-1` is odd. The oldest predecessor bound in (3) forces every
intermediate predecessor to be positive: reconstruct the chain forward
from its oldest point using the increasing positive affine blocks.
The current endpoint must additionally lie in D. Both A and Q exceed
2X, so each completed cylinder has at most one integer in the band.
Take unions, not word multiplicities, to obtain F_b and P_b.

For a pair of completed words the full joint residue is

```text
w=u+A[(v-u)A^(-1) mod Q],                 modulus A Q.       (4)
```

Test its integer lift against I_b and (3). Equivalently intersect the
two sets of actual band integers obtained above. This equivalence
does not replace (4) by a product of residue densities. Every member
has its own exact affine deposits E,C, and equality in the intersection
identifies the same ordinary integer in both windows.

## The tested energy bound

Define the integer translation count and its energy by

```text
r_b(t)=#{(a,p) in F_b x P_b:a-p=t},
m_b=|F_b||P_b|,
E_b=sum_(t in Z) r_b(t)^2.
```

The specified alignment is t=0, with N_b=r_b(0). For the unnormalized
discrete Fourier transform on Z/HZ, H=2X, the difference range
`-X<t<X` has no wraparound collisions, and Parseval gives

```text
E_b=(1/H) sum_k |Fhat_b(k)|^2 |Phat_b(k)|^2,
N_b<=sqrt(E_b).                                      (5)
```

The sharper zero-frequency split is

```text
N_b <= m_b/H + sqrt((H-1)/H * (E_b-m_b^2/H)).          (6)
```

The obstruction is exact: E_b>=m_b, because there are m_b identical
pairs of representations of a difference. Even ideal flattening
E_b=m_b leaves (5) at sqrt(m_b). More generally, for finite q>=1,
`sum_t r_b(t)^q>=m_b`, and its best possible positive-norm bound
allows one hit whenever m_b>0. Probability normalization does not
remove this: the mass at zero is N_b/m_b and must be multiplied back
by m_b to recover the absolute count.

The complete sets and energies in the deciding models are:

| b | F_b | P_b | N_b | m_b | E_b | E_b-m_b |
|---:|---|---|---:|---:|---:|---:|
| 12 | 5212, 6140 | empty | 0 | 0 | 0 | 0 |
| 18 | 393212, 508508 | 351212, 515336 | 0 | 4 | 4 | 0 |
| 22 | 4702812, 5188264, 7782396 | 5432504, 6313316 | 0 | 6 | 6 | 0 |

For b=18 the same r_b has r_b(42000)=1. A translation-uniform claim
that the positive norm has forced zero is therefore false already on
this model. The selected translation zero being empty is additional
information, not a consequence of E_b=m_b. Perfect single-band
flattening for all b would still only give N_b<=1 on nonempty bands,
which is compatible with L1016's necessary eventual hits.

### One-sided relaxations

Keep the real band and current depth in the relaxed set
`U_b=I_b intersect D`. For b>=4 it has `3*2^(b-4)` elements.
Removing the past condition means the pair (F_b,U_b); removing the
future condition means (U_b,P_b). Their exact energies are:

| b | U_b size | future-only count | future-only energy | past-only count | past-only energy |
|---:|---:|---:|---:|---:|---:|
| 12 | 768 | 2 | 2724 | 0 | 0 |
| 18 | 49152 | 2 | 153372 | 2 | 122808 |
| 22 | 786432 | 3 | 4104572 | 2 | 2401236 |

They are computed without approximating the band:
`E(A,U_b)=sum_(a,a' in A) c_b(a-a')`, where
`c_b(h)=#{z:z,z-h in U_b}`. Count each residue 4,8,12 modulo 16
in the exact overlapping interval; the residue after subtracting h
must also be 4,8 or 12. The same formula computes E(U_b,A).
Thus the joint arithmetic removes almost all of these relaxed
energies, but the exact remaining diagonal still costs one potential
alignment. If even the current-depth condition is removed from the
past set, its three cardinalities are 1,8,6; those are not the P_b
used in (5). The retained inputs include their values and history
multiplicities, so this endpoint distinction is reproducible.

## Repair: subtract the diagonal across scales

For a finite set T of bands put

```text
R_T(t)=sum_(b in T) r_b(t),
M_T=sum_(b in T) m_b,
C_T=sum_t R_T(t)^2-M_T.
```

The band label remains attached to each pair. The exact proof in
L4250 gives

```text
S_T=sum_(b in T) N_b,
S_T(S_T-1)<=C_T,
S_T<=(1+sqrt(1+4C_T))/2.                             (7)
```

For T={12,18,22}, M_T=10 and the total energy is 10, so C_T=0 and
(7) bounds the total by one. A supplementary check of the same
collision predicate for T={3,...,40} gives M_T=37924, total energy
37924, and again C_T=0. These tests evaluate the proposed repair,
including all cross-scale equal differences, rather than merely
rechecking the selected empty fibers.

The missing estimate is, for the actual sets (1)--(3),

```text
C_{3,...,B}=o(B^2).                                  (8)
```

A concrete stronger sufficient version is
`C_{3,...,B}<=A B^(2-delta)` with fixed A>=0 and 0<delta<=2,
uniformly for all sufficiently large integer B. It yields
`sum_(b=3)^B N_b<=1+sqrt(A)B^(1-delta/2)`.
Equivalently, (8) counts ordered solutions

```text
a-p=a'-p',
(a,p) in F_b x P_b, (a',p') in F_c x P_c,
(b,a,p)!=(c,a',p'),                  3<=b,c<=B,       (9)
```

and asks for subquadratic growth in B. This is an absolute integer
incidence estimate, including the full growing windows, their
deposits, both bands and positivity. It is not a density estimate.

Subtracting only the single-band diagonals is insufficient: the
cross terms `2 sum_(b<c,t) r_b(t)r_c(t)` remain. Two singleton
bookkeeping sets at distinct bands, each aligned at zero, have
individual energy one, but aggregate energy four and diagonal two.
The evidence checks this saturated nonzero-collision example. It is
not presented as a P5 history.

**Precise failure point.** No proof of (8), or counterexample to it,
is supplied. The estimate is stronger than the desired information
about the specified translation: it also controls every other
translation. Its uniformity is therefore a real new obligation.
Even a bound of the form `E_T<=M_T X^epsilon` leaves an error
`(X^epsilon-1)M_T`; it does not supply (8). The needed control is
the absolute excess above the exact diagonal. No cancellation
between the nonnegative N_b or between the summands in (9) is
available. The finite successes leave this arithmetic link open.

## Source scope and the recorded barriers

[[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin's intersection and convolution results]]
were inspected in the held arXiv v3: Theorem 1.2 on page 5,
Theorem 2.1 and its remarks on pages 20--21, and Corollary 7.3
with the proof of Theorem 1.2 on pages 56--57. These statements
were checked on the page images. The last proofs were read as
exposition; the inverse theorem's proof and its dependencies were
not verified. No preprint-only premise is adopted.

Theorem 1.2 concerns closed sets invariant under multiplication
by two multiplicatively independent integers on the circle. It
bounds the upper box dimension of every invertible affine
intersection by the positive part of the sum of dimensions minus
one. Corollary 7.3 has homogeneous self-similar sets, irrational
ratio of logarithms of the contractions, and the open set condition.
No such invariant pair containing the present full band-window sets
has been constructed here. Even a dimension-zero conclusion for a
fixed intersection would not give the absolute scale count (8).

Theorem 2.1 applies to finite dyadic probability measures, for
1<q<infinity, and says that failure of a specified flattening amount
forces structured subsets with almost full branching of one factor
at scales where the other branches. Its constants depend on the
parameters and it gives no bound on (9). The issue in (5) is already
visible at the minimum possible energy, before any use of that
structured alternative. The theorem does not select which integer
translation has the surviving unit of mass.

[[theory/g2_divergence/L4101_finite_history_boundary_lifting/_index|L4101's simultaneous finite histories]]
defeat a fixed-future separator, not a bound on the coupled scale
sum (8). The exact rooted interpretation and terminal-D distinction
are consistent with
[[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|L4100's root reduction]]
and the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/joint_transitions|joint surplus transitions]].
The distinct raw normalized CRT residues likewise do not refute
(8). The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion/_index|failed ladder-slicing instantiation]]
locates an invariant-set construction and dimension pump that it
does not supply; it is not an available substitute for (8).

## Signed and base-five controls

For the shortcut map with odd branch `(q*x+c)/2` and even branch
`x/2`, let z=(q-2)x+c. An odd step sends z to qz/2 and an even
step to (z+c)/2. Hence a depth-d unit-gap block and inverse are

```text
f_(q,c,d)(z)=q^d z/2^(d+1)+c/2,
g_(q,c,d)(z)=2^d(2z-c)/q^d.                         (10)
```

For q=3,c=-1, x=5 follows `5 -> 7 -> 10 -> 5`. Its coordinate
z=x-1 is 4 and f_2(4)=g_2(4)=4. Thus it has arbitrarily long
depth-two histories; strict growth, inverse descent and eventual
visits to large bands fail. The energy identities hold but assert
no exclusion of this cycle.

For q=5,c=1 the coordinate is z=3x+1, restricted to z=1 modulo
three. The block multipliers are 25/8 and 125/16. An inverse
requires `5^d | 2z-1`, the shifted lattice, positivity and the
depth guards. The natural odd-count precision uses
`min{k:5^k>2X}`. Actual allowed transitions include z=28 to 88
at depth two and z=280 to 2188 at depth three; both endpoints
remain in D and in the shifted lattice. They skip dyadic bands,
and their inverses are less than half the endpoint. Thus neither
the modulo-three inverse guard nor L1016's visits to every large
band transfers. No generic two-base dimension or energy principle
here excludes this control.

## Consequence for the proof sketch

The complete sketch is: exact affine windows -> actual band sets
-> L4250's collision inequality -> [GAP: (8)] -> a sublinear
absolute scale count -> L1016's P5 exclusion. All arrows other
than (8) have elementary arguments at author standing. Extension
to unrestricted H2 remains a separate L528 obligation.

The ordinary norm estimate fails as an alignment test; further
single-band flattening cannot repair the displayed minimally flat
examples. The scale-coupled repair survives the finite test and
stops at (8). A new argument must control its arithmetic collision
equations or use the specified translation more directly. No such
construction is supplied, and the measured zero excess alone is
not grounds for an all-scale assertion. This is a located unproved
link, not a refutation of every full affine counting method.

The [evidence](evidence/_index.md) retains the exact models, both
one-sided energies, the cross-scale test and the controls.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/_index|full-carry cross-scale refinements]]
give the complete four-history equation, factorial and separated-band
consumers, and an exact common-prefix transport that leaves the selected
zero component unbounded. Their finite band-46 double collision does not
refute (8). The unrestricted-H2 replacement keeps fixed sources and has a
separate unproved uniform counting supplier.
