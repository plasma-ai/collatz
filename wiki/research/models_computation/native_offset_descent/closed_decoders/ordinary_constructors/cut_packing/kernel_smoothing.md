---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/kernel_smoothing
title: "Ordinary kernel selection and context smoothing"
desc: "Smooth context recovery and strict restricted suppliers leave a source-dependent power-digit and whole-height selection problem."
tags: []
sources: []
created: 2026-10-29T22:43:44Z
updated: 2026-10-30T00:40:51Z
---

# Ordinary kernel selection and context smoothing

***

The target is exclusion of every positive ordinary nonterminal 3x+1
cycle. Choose a hypothetical cycle of least complete maximum
M=max_i(3x_i+1). A positive ordinary nonterminal cycle whose every
production is below M is contradictory. The universal supplier is
equivalent to the target: it implies exclusion by least maximum and
follows vacuously from exclusion. It is not a weaker keystone.

## Argument and held links

1. For an ordinary cyclic source with type (n,E), let D=2^E-3^n>0.
   A power-digit kernel satisfies 2^a_i U_(i+1)=3U_i-2^d_i. It gives
   y_i=-U_i/2^d_i and b_i=a_i-d_i+d_(i+1). Positive b, an integral
   kernel, E<2n, and y_i<max x are simultaneous obligations.
2. [[theory/models_computation/L9732_coupled_exponent_transfers/_index|L9732 supplies rational minimax descent and the integral coupled-transfer interface]].
   A single rational minimum transfer loses ordinary integrality, with
   reduced denominator D. Its ordinary residue-language supplier is
   restricted to concatenations of 12 and 3(15)^k2.
3. [[theory/models_computation/L12889_finite_context_kernel_recovery/_index|L12889 supplies smooth recovery for consistent full P/Q context codes]].
   Integer macro loads force K and every offset into Z[1/6]. On an
   actual ordinary source, the coprime periodic denominator then forces
   integer kernel values and ordinary target closure. This does not
   produce the required power digits or prove their height.
4. [[theory/models_computation/L12888_ordinary_context_smoothing/_index|L12888 supplies strict ordinary targets for guarded two-level and context-defined source languages]].
   The scalar {1,m+1} map succeeds exactly at its actual quotient guard.
   The {1,3} and {1,7} guards are automatic. Context offsets also cover
   all isolated fives, including the scalar mod-5 resonances, and all
   words made from 1^s5^r with s>=4 and r in {1,2}. These kernels recur
   around the source and charge every target production.
5. [[theory/models_computation/L12891_reset_core_suppliers/_index|L12891 supplies recurring reset and joint-core languages]].
   A common slope 2029/3888 couples isolated and triple fives under
   explicit low-gap guards. At 49/72, joint cores couple isolated fives
   to the double/triple language. Both constructions use ordinary
   recovery and charge every intermediate production.
6. [[theory/models_computation/L12892_reset_padding_bound/_index|L12892 makes all outer padding decidable at a fixed slope and core]].
   Its signed inverse-path bound gives complete fixed-state decoder
   failures. Joint cores remain outside the separate-core failures.
7. [[theory/models_computation/L12893_current_letter_kernel_collapse/_index|L12893 classifies current-letter offset kernels on all four 1,5 pairs]].
   They reduce to scalar smoothing or its forward shift and add no
   coverage on the remaining mod-5 resonant sources.
8. [GAP] The remaining ordinary source must force a power-digit kernel
   with positive native exponents, ordinary cyclic closure and smaller
   complete height, or be excluded directly. Neither the P/Q language
   nor the unrestricted alphabet complement has such a selector.

For P=12122 and Q=1212122, retain the actual positive integral cut
z=(13x-319)/93312, z=10 modulo 13. Its maps are
Pz=243z/256 and Qz=(2187z+1)/2048. L9718 retains the input
congruences and maximum-cut floor. Rational fixed cycles in the tests
below do not stand in for ordinary cyclic sources.

The alternative transient J_r construction and its exact triadic
return filter remain in
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/transfer_limits|the transfer and transient-return analysis]].
A finite positive integral path, including one reaching 1 below the
source maximum, does not provide the required recurring nonterminal
target. The L2921-dependent composition and L9689 are not used here.

## Exact source-scale obstruction and its scope

[[theory/models_computation/L12890_source_scale_kernel_obstruction/_index|L12890 rules out the full rational span of the specified ten rounding rows on ten profiles]].
The sources are P^2QP^rQ^3 and P^3Q^2P^rQ for r=8,...,12; the moduli
are 1,2,3,4,8,9,16,27,2^(8r),3^(5r). Two power-digit progression
certificates force both scale coefficients to vanish, even when the
coefficients are unrestricted rationals. The seven remaining phase
classes have a derived normalized digit bound of four and exactly
175 native patterns. None lowers the complete maximum on these profiles.

This theorem is stronger than a bounded coefficient-cube failure. It
does not quantify over other moduli, all r, all P/Q words, or all
ordinary sources. The actual-source selection question is still open.

For the r=8 first profile, two tested repairs escape that two-direction
elimination:

- The nearby family adds 2^63,2^65,3^39,3^41 to the ten rows. Its
  row rank is 13, with 75 phase classes and normalized native digit
  bound 41.
- The mixed family adds 2^64*3^40,3*2^64,2*3^40. Its rank is 12.
  The progression at phases 52,37,57 forces the coefficients of the
  product row and 3*2^64 row to sum to zero. The remaining rank is 11,
  with 72 phase classes and normalized native digit bound 31.

L12890's evidence reconstructs these dimensions and native bounds.
They describe residual search spaces, not a successful target or a
proof of absence. Discovery tests with coefficients in [-64,64] and
digits at most 3 returned exact ties; no exhaustive conclusion is
taken from the floating optimization. The next task is a source-forced
selection theorem in a surviving space, not a larger unchecked census.

## Context consistency and the local correction boundary

For a three-letter context t=L0 L L2, let Gamma_t be the weighted sum
of 2^d-1 on its processed letter. The four state-cut digits are shared.
The exact affine consistency conditions are

    Gamma_PPQ+Gamma_QPP=Gamma_PPP+Gamma_QPQ,
    Gamma_PQQ+Gamma_QQP=Gamma_QQQ+Gamma_PQP,
    17496(Gamma_PPQ-Gamma_PPP)+18432(Gamma_QPP-Gamma_PPP)
      +2048(Gamma_PQQ-Gamma_QQQ)+2187(Gamma_QQP-Gamma_QQQ)=0.

With lambda=K-1, elimination gives

    lambda=(1807/93312)*(Gamma_PPQ/256+243Gamma_PPP/3328
                         +Gamma_PQQ/2187+2048Gamma_QQQ/303993).

Enumerating shared first digits and all within-letter digits in {0,1}
gives 7182 consistent load vectors: 972 letter-local and 6210 contextual.
For each load vector, allow every native digit realization of that load.
Even the best context-by-context choice cannot strictly lower the
complete maximum on P^2QP^8Q^3. The evidence beside L12890 reconstructs
the load domain and evaluates all possible realizing patterns with exact
fractions. This statement has binary digits as a hypothesis.

The full-window theorem in L12889 proves a different, unbounded
rigidity fact: if both pure-P and pure-Q interiors have digit zero,
every consistent nonnegative-digit code is the identity. Nonzero
interior loads remain outside that result. Selecting only contexts
actually present also changes the consistency graph: the first profile
has seven length-three contexts, omitting QPQ, and ten length-four
contexts. Bounded discovery tests on those support graphs returned
exact ties at digits at most 3. A general support-dependent selector is
unproved, and its smooth recovery must be checked for its own graph.

A literal correction leaving one target label on the original ordinary
periodic orbit is impossible: deterministic native iteration makes the
two periodic orbits identical. Localizing the forcing instead gives a
global Green response, whose weighted numerator still needs divisibility
by D. Dyadic or triadic divisibility of one source cut does not discharge
that coprime conductor obligation.

## Complementary suppliers and their remaining coupling problem

The scalar supplier for {1,m+1} uses
rho=(2^k-1)/(2(2^m-1)), K=1+rho and digits 0,k. Its exact ordinary
guard is J|x_i+1, where J=(2^m-1)/(2^gcd(m,k)-1). Testing k=m/p
for primes p|m suffices among all intermediate shifts. A common affine
scalar kernel on three distinct source exponents gives only identity
or a forward shift; its digit magnitudes are an affine function of
2^a taking three power-of-two values.

The isolated-five context rule K=5/4 avoids that scalar guard, but it
does not decode a double-five run in the same pure-low state. The
paired-five rule K=167/96 repairs that failure on the stated grammar.
For a return on 1^s555 to its pure-low state, however, the required
numerator is

    3^(s+3)+418427*2^(s-4).

At s=5, positive peeling ends at 23 instead of 1. Additional leading
lows peel as 1 and preserve the failure. This is an exact failure of
that recurring state, not an ordinary-source exclusion.

A finite nonnegative digit tail immediately before an isolated high
letter m+1, with digit zero and offset K-1 elsewhere, has

    K=1+sum_j (3/2)^j(2^d_j-1)/(2(2^m-1)),
    m>=d_0>=...>=d_(L-1)>=1.

Strict comparison with that high label requires
K<min((3/2)^L,min_j 2^d_j(3/2)^j), hence
(3/2)^(L-1)<2(2^m-1)^2. The resulting complete finite check leaves
nine slopes for an isolated three; none decodes an isolated five.
Thus this particular common-slope reset construction cannot couple both
heights. The bounds, nine failures and 44- and 4844-tail domains are
reconstructed beside L12888. Persistent offsets, overlapping corrections
and actual-source arithmetic lie outside that obstruction.

## Reset cores and ordinary-source grouping

Put u=x+1 and L_a(u)=(3u+2^a-2)/2^a. A word w gives
L_w(u)=(3^m u+N(w))/2^E. A reset y+1=kappa(x+1), source w and
target b of count shifts (l,delta) obey

    kappa_next=kappa*3^l/2^delta,
    N(b)=kappa*3^l*N(w).

A closed smooth reset chain restores both counts and recovers ordinary
labels by the denominator coprime to 6. This exact interface underlies
L12891. Its 2029/3888 loops supply arbitrary mixtures of isolated and
triple fives when the following low gaps are at least 11 and 8. Its
49/72 loops supply double/triple cores and the five joint cores
111 5 1^g 555 11 with g in {2,3,4,6,7}. Arbitrary cyclic
concatenations and extra reset lows are covered, including a restricted
language with all three run lengths.

For a target word of excess e ending outside 1, the bound in L12892 is

    3*9^(h-1)<=2^e*7^(h-1), h=v3(N), h>=1.

It follows by inverse integral steps from u=0, or t=1-u=1, under
t_prev=(2^a t+1)/3. After the first step t is an odd integer at least
3, and each further multiplier is at most (7/9)*2^(a-1). This is a
finite inverse-path bound, not a contradiction for signed cycles.
With exact leading stripping it gives a finite decoder test for every
outer padding of a fixed core. The 2029/3888 double, 49/72 isolated
and 167/96 triple failures therefore hold at all outer padding.
Deleting padding need not preserve a local height comparison, so only
decoder failures receive that infinite conclusion.

Joint cores evade these separate-core failures. At internal gap 5,
however, the joint isolated/triple core has no decoder at any outer
padding for the four tested shared double/triple slopes 49/72,
95/144,95/96,683/864. L12892 states the full internal-gap range
0..64; nothing excludes larger or different joint cores.

The failed current-letter repair is exact: its four power loads satisfy
16A+B=16C+D. Binary uniqueness leaves scalar smoothing or its shift;
longer contexts and source-selected supports are outside the classification.
The gap-separation argument is also scoped: two identities of fixed shapes
P 1^g Q and P'1^(g+e)Q' split the 3^g and 2^g coefficients. This
says nothing about g-dependent target cores or a single actual gap.
Pure-low uniqueness likewise requires equal counts; otherwise the source
word 1 can map to target 11 while changing the reset slope by 3/2.

The unresolved link is a cyclic selection theorem using the unchanged
ordinary source. The successful joint cores justify investigating grouping
and longer state interfaces, but a growing collection of accepted words
is not such a theorem. Remaining P/Q sources, missed low gaps, runs of
at least four fives and other exponent values remain unsupplied.

## Controls and implication

Every positive result retains exact ordinary source residues or smooth
recovery, positive integer labels, exact native valuations, n and E,
and every unhalved production. The matched 5x+1 source 33,83,13 admits
both a nonintegral rational smoothing and the genuine descent to
17,43,27; neither is a universal cycle exclusion. Signed and terminal
controls retain their different hypotheses. The 1319 height-increase
and 6005 height-decrease witnesses remain checks of the original native
interface, not evidence of general coverage.

The hardest universal supplier implies L526 by least maximum, and
L526 implies it vacuously. The cycle alternative is described in
[[../library/lagarias_1985_generalizations/_index|Lagarias's published trajectory classification]],
*The 3x+1 Problem and Its Generalizations*, American Mathematical Monthly
92(1) (1985), 3--23, DOI 10.2307/2322189, section 2. No additional
recognized open-problem implication is known. No negative-real
periodic-word argument excludes an ordinary source here, and no converse
to a one-way Z-number bridge is used.
