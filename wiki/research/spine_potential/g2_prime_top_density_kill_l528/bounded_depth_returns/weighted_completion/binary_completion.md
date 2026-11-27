---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_completion
title: Binary completion, zero lines and the legal source restriction
desc: "Sourceful completeness, exact rational exceptions, original-lattice CRT minima and tested repairs, with no inferred dominant-last theorem or arbitrary-H2 extraction."
tags: []
sources: []
created: 2026-10-27T14:10:00Z
updated: 2026-10-31T22:10:48Z
---

# Binary completion, zero lines and the legal source restriction

***

The binary subproblem RC asks whether one positive integer can have an
infinite sequence of depth pairs (2,3) and (3,2). Its shortcut words are
1101110 and 1110110. Such a tape grows, has bounded depths and cofinal
pd starts, so L528 implies RC. No converse or all-H2 extraction is held.
The main
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|actual-pd completion sketch treats arbitrary H2 directly]].

## What the unrestricted window family supplies

Use P=243, Q=128 and deposits e_i=172-36s_i. For an integral
constant-window relation gamma of degree T and length m,
H_gamma=sum |gamma_i|(P/Q)^i. Its complete affine pair has height
at most 459Q^T H_gamma. A nonzero primitive evaluation has surplus
at least 7m-log_2 H_gamma-log_2 459. The exact defect valuation
includes the additional term v_2(4140)=2; dropping it gives a false
equality, although the weaker divisibility survives.

[[theory/g2_divergence/L4395_binary_sourceful_completeness/_index|L4395 proves a short sourceful relation with linear guaranteed margin on every tape]].
Its proof uses a box of integer vectors and repeated integral division
by QX-P. The j-th quotient satisfies
H_j<=binom(d,j)P^(-j)H_gamma, eliminating a spurious repeated degree
loss. At an irrational two-adic seed the resulting affine form is
nonzero. At a rational seed it may be exactly the seed's zero line.

The expanded family of all such relations and prefix root-separation
tests is complete for excluding bounded positive integer seeds: its
unkilled finite-prefix tree is finite exactly when no allowed integer
has an infinite tape. This does not give a positive dominant-last
coefficient, the inequality theta<c, or a prescribed terminal position
T=2m+O(log m). Equivalence with RC is not an impossibility theorem
for a stronger rank, index or weighted argument.

If a zero line first breaks at a later window, its first nonzero
defect is divisible by 128. If it never breaks, the finite binary
recurrence forces eventual periodicity; positive deposits then give
a negative rational seed. The latter observation does not rule out
breaking zero lines. The exact filter (-243,128) on tape 00001000...
has full pair (0,0) and first nonzero defect 128. Nonzero defect
coefficients can cancel in their two-adic sum.

The retained positive integer fixture has 18 legal macros, nonzero
source and primitive pair
(1,-14038596381612258492094717403681372). Every finite rank or
index obstruction has irrational extensions as well, since distinct
binary tapes have distinct two-adic seeds and rational seeds are
countable. Completeness supplies a different relation; it does not
classify finite obstructions as exclusively rational.

## Two-sided arithmetic with the source retained

After at most one macro, the original integer lattice is

```text
y=(115z+172)/36 = 107 mod 115,
F(128a+s)=243a+s, s in {0,1}.
```

Let mu_n be the least positive original-lattice integer allowing n
past and n future letters, and a_L the least source with L future
letters. [[theory/g2_divergence/L4396_binary_center_source_identity/_index|L4396 retains the exact source identity]]:

```text
mu_n=F^n(a_(2n)),
a_(2n)-1 < mu_n/(243/128)^n <= a_(2n),
RC iff mu_n/(243/128)^n tends to infinity.
```

The two-sided conditions are therefore the complete ordinary prefix
at its middle. Their CRT formulation gives a fast exact minimum
algorithm, without supplying independent precision at no source cost.

The stronger sufficient inequality

```text
G: mu_(n+1) >= 243 mu_n
```

is open. Exact minima are recomputed through n=24. They start at
590977, 2831490432, 179016573508992 and 724492650534281857.
Every tested consecutive pair satisfies G, and every tested mu_n
exceeds 243^(n+1). Exhaustively listing all old classes below
243mu_n and checking the extra past/future letters finds no extension
for n=1,...,22. This also proves the finite inequality
mu_23>=243mu_22 without enumerating all depth-23 classes. A separate
complete short-interval test at depth 24 has 682 cells, five left
extensions and eleven right extensions but no simultaneous extension,
proving mu_25>=243mu_24 without computing mu_25. For n>=5
these tested intervals lie below the old conductor 115P^nQ^n.
The analogous asymmetric test for n past and n+1 future letters
passes through n=20. None of these finite results is an induction.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_carries|The exact carry analysis retains the full large witnesses and each finite scope]].

Independent ordinary 2n-letter reconstruction through n=8 gives the
same center minima. Its initial sources start at 311297, 785638017
and 26164011319297. The changing minima are not one fixed orbit.
The exact annular test with h=floor(log_P 2^K),
k=floor(log_Q 2^K) finds no original-lattice points in [2^K,2^(K+1))
for K=7,...,80. Removing the original lattice gives points 128,129
at K=7 and 14337 at K=13. Using half as many past/future letters
instead gives 1,6,45,175 original-lattice points at K=32,48,64,72.
These counts are not independent asymptotic evidence for G.

## Repairs and their precise failures

**Monotonicity.** It gives only
mu_(n+1)>=(243/128)mu_n-(243/128-1), compatible with a bounded
initial source. Replacing that critical factor by 243 is unproved.

**Counting CRT classes.** There are 4^n classes modulo
115P^nQ^n. This number does not control their smallest representative.
The missing input is a short-interval discrepancy estimate on the
legal classes, not an asymptotic independence assumption.

**Carry lifts.** Each old class has exactly four children. When
243mu_n is below the old conductor, G reduces to excluding its
zero-conductor children below that threshold. No uniform exclusion
using the original residue 107 has been proved. Ignoring that residue
is false: in invariant class 12 the corresponding nontrivial minima
are 404352 and 58989952, with 58989952<243*404352. There are 36
such failures among the other classes through n=10. These tests do
not refute class 107 or its reflection class 9.
[[theory/g2_divergence/L4398_binary_two_ended_lifts/_index|L4398 gives the exact full-endpoint recurrence and its minimum-dependent test]].
Its tested finite-state quotient fails on two legal depth-nine cells,
both outside the short interval. Infinitely many scale-growth steps,
not necessarily all sufficiently late steps, would already suffice.

**Nearest-integer rigidity.** For an infinite legal tape one may write
y_t=lambda^t c+e_t, where
e_t=(lambda-1)sum_(j>=0)s_(t+j)lambda^(-j-1) lies in [0,1].
The integer a_t=(y_t-s_t)/Q satisfies

```text
a_t-(c/Q)lambda^t=(e_(t+1)-s_t)/P,
P a_t-Q a_(t+1)=s_(t+1)-s_t.
```

A uniform error less than 1/(P+Q) would force the last integer to
vanish and hence a_0=0 by integrality at every time. The grammar
only gives 1/P. The finite positive legal word 011 has
y_0=155983232, z_0=48829532; with zero terminal error its initial
error is 42665/14348907>1/371. All 21 literal Collatz branches are
checked. This refutes a local improvement from the grammar alone,
not a new restriction on an infinite integer orbit.
[[theory/g2_divergence/L4399_binary_confinement_filters/_index|The exact converse also holds, preserving the original residue class]].
Uniform integer filters do not narrow the formal error radius below
1/P. Even after the integral original-conductor quotient, every
sourceful filter has formal torus span greater than 1/P.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_confinement|The confinement and repetition analysis states the remaining actual-orbit restriction]].

The next arithmetic test remains the class-107 small-lift exclusion,
or a weaker lower bound forcing mu_n/lambda^n to infinity. Its link
to arbitrary H2 would need a paid implication; no binary extraction
is silently assumed.

## Controls and surviving alternatives

The six cyclic rows of 101000 have determinant four; adding the
constant row gives index two and least target multiplier two. The
retained rank-31 fixture has equal coordinates 6 and 37 on every old
row and unequal coordinates in the target. Cyclic-correlation periods
7,15,31 require charged target multipliers 2,4,8. These obstruct
particular monicity and membership inferences, not every completion.

For z'=ceil(243z/128), seed four and filter (243,-371,128), the
complete primitive image is (0,1), precision zero; its seed-zero
line is (1,-4). Signed positive cycles at x=5 and x=17 likewise
give exact zero forms in their own grammars. Quinary depth-pair
macros have P=3125, Q=128, deposits 564,264 in z=3x+1, and negative
surplus rate at T=2m because 3125^2>128^3. These are retained controls,
not claims about a quinary infinite-orbit theorem.

Formal bounded-depth pd geometry alone does not force 23/32: the
word (110)^infinity has no depth-three block. Positive seeds
x_0=8^r-5 realize arbitrarily long prefixes, with block endpoints
z_j=9^j8^(r-j)-4. This is a finite-prefix obstruction, not a
divergent positive integer counterexample. The general-H2 route
instead uses
[[theory/g2_divergence/L4394_fixed_refinement_pd_completion/_index|L4394's direct completion on actual pd returns]],
whose complete primitive-height saving is still open. L4394 is stale
through [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]].
