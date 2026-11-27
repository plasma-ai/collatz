---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/occurrence_limits
title: "Occurrence-clock obstructions at their exact scope"
desc: "Formal bounded-depth words defeat uniform small-arc waiting and linear-early repetition together, while cofinal and original-source-dependent bounds remain possible."
tags: []
sources: []
created: 2026-10-28T03:48:09Z
updated: 2026-10-31T22:10:48Z
---

# Occurrence-clock obstructions at their exact scope

***

## Phase waiting and early repetition

## Iid block control

For every infinite 10/110 concatenation, exactly the one-positions are pd.
Compare 3d_t-2t with depths 1 or 2 at ones and 0 at zeros: a zero is beaten
by the next one; a one beats all later scores. Thus pd gaps<=2 and depths<=2
hold on the infinite word, not just on a sampled suffix.

For iid block choices with P(10)=p, the limiting one-density is
(2-p)/(3-p), above log_3 2 for p=.1 or .2. A length-L letter match synchronizes
at a zero and forces at least floor((L-4)/3) consecutive block matches.
Exposing the later copy in order bounds its probability by pmax^K, also for
overlap: each new choice is forced by an earlier choice. A union bound over
block-start pairs up to J, followed by Borel--Cantelli on dyadic J, makes
maximum agreement O(log J) almost surely. Two-sided agreement cost is at most
log2(3) times the matched factor length, hence also logarithmic.

The finite check uses a complete suffix array. The probability argument supplies the infinite conclusion; no ordinary integer realization follows.

## Long holes with logarithmic matches

The stronger formal construction tests a uniform pd occurrence clock. Set

    rho=log_3 2, beta_t=-rho t mod 1,
    I=log_3([7/5,141/100)).

Hits of I are separated by at least 84. For every 1<=d<84 the script checks
that no 3^k/2^d lies strictly between 140/141 and 141/140. This exact finite
check covers k=0,...,d; no other k can be in the interval. Any rotation or
smaller subarc has the same separation property.

Schedule alternating long baseline and avoidance epochs. In an avoidance
epoch force a zero at every hit of a chosen small phase arc. Trim 84 places
at epoch boundaries to keep all forced zeros globally separated by >=84.
Enumerate a rational basis of arcs of width at most |I|, each repeatedly,
with avoidance lengths tending to infinity. Between consecutive forced zeros
a distance g>=84 apart, partition g into chunks of length 84..167. In each
chunk of length L choose independently with probability 1/2 between initial
zero gaps (2,3) and (3,2), then fill the remaining L-5 with gaps two and three
using the minimum number of zeros. The alternatives have the same length and
endpoints and first differ at offset two. A chunk contains at most L/3+1
zeros. Every interval therefore contains at least (55/84) times its length
ones, up to an absolute boundary error. Since 3^55>2^84, the formal affine
history expands uniformly exponentially. Its normalized deposits converge,
and its formal theta differs from beta by a limiting shift plus vanishing error.

The pd mask is exactly the ones: gaps<=2, depths<=2. In a long baseline all
chunks have length 84 except its end, and offset one is always pd. These
phases follow rotation by -84rho, so baseline lengths tending to infinity
make the limiting pd phase set the whole circle. Yet every small open arc
contains a subarc whose pd visits have arbitrarily long gaps: use its
scheduled avoidance epochs and an inner arc to absorb the vanishing error.

Independent coins prevent this from replacing long holes by linear-early
repetitions. First differing positions of consecutive coin chunks are at gaps
at most 167. A length-L factor match forces at least L/167-2 coin choices.
Expose coins in chronological order: the earlier bit matched to the first
differing position of a later chunk is already determined, including when it
lies in the same chunk before that first difference. Thus overlap causes no
loss, and the match probability is at most 4*2^(-L/167). Union bound all
start pairs <=J and take L=668 log2 J+O(1). On dyadic J the probabilities
are summable. Almost surely every agreement among those starts is O(log J).
L9438 also excludes hidden q-adic gain beyond the block suffix code.

One may retain a fixed positive real affine trajectory in this comparison.
Uniform block expansion gives z_t>=c 2^(g t), g>0. For i<j split on p=j-i.
If p>=epsilon j, interval expansion makes zj/zi large. Otherwise write

    2^p(zj-zi)=(3^a-2^p)zi+E,  0<=E<3^p.

The nonzero integer 3^a-2^p has absolute value at least one. Taking epsilon
sufficiently small ensures zi>2E, so the difference is still exponentially
large. Thus log2|zj-zi|>=c'j-O(1), uniformly over i<j. Its logarithmic
repetition precision cannot beat that size. This is a formal branch history,
not the parity history of one ordinary integer. The integrality premise has
not been supplied. Indeed the coin law is nonatomic while integer parity
tapes form a countable set.

The finite fixture has 60,000 letters, 133 forced zeros in a 20,000-step
avoidance interval and 684 independent coin chunks. Exact phase membership,
full pd mask and suffix comparisons are rebuilt by
`evidence/util/phase_holes.py`. The infinite conclusion follows from the
written probability argument.

The simpler deterministic-mask test in `evidence/util/formal_selection.py` also constructs
positive finite original lifts: 600,1200,2400 letters with respectively
600,1200,2400 source bits. Every prescribed branch is checked on each fixed
source. Their unspecified actual future is not assigned formal global pd
labels. These growing sources do not become one infinite original seed.

**Exact scope.** The construction defeats uniform/syndetic waiting bounds
for every phase subarc from word geometry, even with no linear-early repeat
as an alternative. It does NOT refute cofinally many well-placed banks, a
bound using the actual source price, or every weighted supplier. In particular
the cofinal quantifier repair L9437 is outside the obstruction. A generic
claim that every 'fast occurrence or repetition' formulation is refuted would exceed the scope of this construction.

[[theory/g2_divergence/L9437_cofinal_pd_bank_schemas/_index|L9437 retains cofinal finite schemas]]. [[theory/g2_divergence/L9434_quantitative_pd_refinement_banks/_index|L9434 supplies a different quantitative actual-pd bridge]].
Both are stale through [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]].
