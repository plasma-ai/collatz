---
name: theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/feedback
desc: "Anchored feedback, a three-cycle, and a forced two-counter block yield rate obstructions."
tags: []
sources: []
created: 2026-10-27T11:50:49Z
updated: 2026-10-27T11:50:49Z
---

# theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/feedback

***

Standing: author proofs, not independently examined. The endpoint consumer is
L5348 at its inherited author standing. No section of L5342 is used. These
results exclude specified support families; they do not settle the whole
three-counter class or the boundedness target.

## 1. An autonomous middle coordinate can control feedback

Write the coordinates A (readout), B (anchor), C. Suppose:

- B is a floored scalar self row at both digits;
- the zero readout contains A and may contain B, but does not contain C;
- the one readout is a genuine min containing B;
- both C rows are max rows containing C; they may also contain A and B;
- at least one C row contains B.

There are no constants apart from the zero floors; all weights and initial
values are arbitrary finite reals with a nonnegative initial state. Let
beta>=0 be the anchor's floored fair-word rate.

The readout is at most beta*k+o(N), uniformly over prefixes: a recent one
caps it by B plus a fixed weight, and the following zero run has length o(N),
only its bounded self increments and B injections. This bound does not
assume a rate for C. Let c be the mean of C's two self weights. Unrolling its
max recurrence, all non-self injections are at most beta*k+o(N); the self
path, floors, and a recent B injection give the matching lower bounds. Thus

    C_k=max(c,beta,0)*k+o(N).

The minimum of the odd auxiliary arguments now has rate beta, because B is
present and any C argument has rate at least beta. The zero injection rate
is either 0 or beta. The scalar theorem in [autonomous-auxiliary argument](autonomous_auxiliaries.md) gives a
constant rate for A. In particular the apparent A-to-C-to-A feedback cannot
provide a new rate selector in this family. Swapping the auxiliary names is
allowed. Exactly 18 additional residual profiles satisfy these hypotheses;
all have a rank-four chain image.

## 2. The three-cycle tested by construction

Consider the exact support pattern

    H_0(A,B,C)=(A+z_A, B+z_B, C+z_C),
    H_1(A,B,C)=(min(A+a,B+b), max(B+c,C+d), max(A+e,C+f)),
    G_b=max(0,H_b), coordinatewise.

Put alpha_A=(z_A+a)/2, alpha_B=(z_B+c)/2,
alpha_C=(z_C+f)/2, and r_i=max(alpha_i,0). Every weight is finite real;
the result has no sign assumption. The auxiliary-swapped pattern is covered
as well.

**Theorem.** On uniformly fair words this system has constant coordinate
rates. If alpha_A<=max(alpha_B,alpha_C), they are

    rate(A)=r_A,
    rate(C)=max(r_A,r_C),
    rate(B)=max(r_A,r_B,r_C).

If alpha_A>max(alpha_B,alpha_C), all three coordinates have one common
floored rate, whose numerical value is not specified by this proof. Thus
the readout satisfies RSC in every case and is excluded by L5348.

### 2a. The case where A's self drift is not largest

Deleting the odd B cap bounds G's readout above by its own floored scalar
walk, so A_k<=r_A*k+o(N). If alpha_C>=alpha_A, unrolling C's max recurrence
then gives C rate r_C, and unrolling B gives rate max(r_B,r_C). These provide
a known upper barrier for A of rate at least r_A; the scalar clipped-walk
argument gives A rate r_A. If alpha_B>=alpha_A instead, first the upper
bound on A gives C an upper rate max(r_A,r_C), no greater than r_B when
alpha_B is the larger of the two remaining drifts. The self path makes B's
rate r_B. Its cap then gives A rate r_A, and the A injections give C the
claimed rate. Choosing whichever of B,C has the largest self drift covers
the two cases and ties. Uniform prefix estimates are preserved at each step.

### 2b. When A's self drift is strictly largest, spread collapses

Work first with the unfloored H maps. Erase all weights. Two consecutive
ones send (A,B,C) to

    (min(A,B), max(A,B,C), max(A,C)),

which is ordered A<=C<=B. Both zero-weight digit maps preserve this cone.
With all weight magnitudes bounded by M>=1, the actual trajectory after the
last 11 is within M*(2+age) in sup norm of a vector in that cone. On uniformly
fair words the first 11 and the maximal gap between occurrences are o(N).
Thus, uniformly after the first 11,

    A_k <= C_k+o(N), C_k <= B_k+o(N).                         (CONE)

Let the final B-A gap exceed 2M, or else (CONE) already gives o(N) total
spread. Take the last time after the first 11 when B-A<=2M, and start just
after it. At that starting point the entire spread is o(N); one map cannot
increase spread by more than 2M. If no such time exists, start at the first
11, whose entire state has size o(N). Throughout the remaining interval
B-A>2M, so the odd min selects A+a exactly. Hence A is an additive self walk
with drift alpha_A on that interval.

The other two recurrences form a max-plus cascade driven by A: C has its
self walk and occasional inputs from A; B has its self walk and occasional
inputs from C. Unroll both at their last cross input. Every substring's
self-weight sum is alpha_i times its length plus o(N). Since
alpha_A>alpha_C and alpha_A>alpha_B, starting from the o(N) initial spread
each of C and B is at most

    A_start + alpha_A*(elapsed length)+o(N).

The exact A self walk has the same expression with a two-sided o(N) error.
Thus B-A=o(N). Together with (CONE) this proves total H spread=o(N) in every
case. This argument uses a three-level cone; it does not pretend that the
rank-four map resets to two levels.

For an explicit finite bound from zero initialization, let g be the maximum
age since an occurrence of 11 (use the elapsed time before the first such
occurrence), and let E be the maximum prefix error of any of the three
self-increment sums from alpha_i times prefix length. The same last-gap
argument gives, for alpha_A>=max(alpha_B,alpha_C),

    span(H_w(0)) <= 32*M*(g+3)+16*E.                          (SPAN)

Indeed the cone error is at most 2M(g+2), a first-reset state has size at most
M(g+2), and each of the two cascade unrollings costs at most 2M+2E beyond its
input bound. These bounds yield 28M+10Mg+8E, which is smaller than (SPAN).
The displayed generous bound also covers the prefix before any reset.

### 2c. A common scalar rate and floors

The global envelopes min H_w(0) and max H_w(0) are super/subadditive. Their
expected gap divided by length tends to zero. One justification uses (SPAN):
the mean maximal reset age divided by N tends to zero by the geometric bound
on absence of 11 in disjoint pairs; the mean E/N tends to zero because the
self increments are bounded independent fair-digit variables. For example
partition into a fixed number m of intervals: the prefix error within an
interval is at most 2MN/m, and the expected error at each of the m endpoints
is O(M*sqrt(N)) by variance and Cauchy--Schwarz. First let N grow, then m.
This is sufficient for E[E]/N ->0, with no unproved random-orbit premise.

Fekete's scalar bounds give a common expected rate lambda. The sliding-block
argument transfers it to every uniformly fair family, uniformly over
prefixes. Finally the explicit supersolution

    H_prefix(0)+(max(-lambda,0)*k+c_N)*1,  c_N=o(N),

bounds the floored process above while H and zero bound it below. This gives
the common floored rate max(lambda,0). The finite initial vector changes the
rate estimates only by a fixed nonexpansive error.

## 3. Consequence and precise remaining scope

The named construction profile ((1,2,4),(3,6,5)) is therefore excluded for all
weights and initialization, although four finite rational fits passed its
successively enlarged necessary comparison sets. Their actual failures
remain useful replay witnesses, not premises of this proof. Its auxiliary
swap is excluded by the same argument. These two patterns are disjoint from
the autonomous-auxiliary and anchored families. The resulting residual count
is 649-78-18-2=551.

These arguments do not cover arbitrary moving three-level cones, diamonds
whose middle subsets overlap, or rank-five images. In particular a general
weighted multi-level rate theorem is still unproved. The cycle proof
works because in its largest-drift case the only min row decouples across
the total gap, and the rest is a finite max-plus cascade with strictly smaller
self drifts. That is the named hypothesis to test before using this repair
on another support pattern.

## 4. A forced two-counter block removes the middle-readout chains

The exact remaining-chain census has a useful stronger property: each of
its 166 profiles has just one phase. Of these, 24 have fixed ordering
L<=A<=H, with readout A in the middle. Here L is an autonomous scalar max
row at both digits, the zero A row is max(A+z,L+d), the one A row is
min(A+a,H+b), and H is a max row containing self at both digits, reading A
at least once, and optionally reading L. These support facts are checked
exhaustively; no weights enter the classification.

Let beta be L's nonnegative rate. Remove L's arguments from the two-counter
(A,H) subsystem. Its supports remain nonempty. Its minimum Boolean image is
the rank-three chain with fixed upper group {H}: a min A row and at least
one max H row sort the two coordinates in a fixed word. Sections 3--6 of
[[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_proof|low-rank argument]] therefore give two ordered *unfloored* rates
lambda_A<=lambda_H for this subsystem. They may be equal and need not be
known explicitly. Its zero-floored rates are max(lambda_i,0).

The full system dominates that unforced subsystem, since the omitted
arguments appeared only in max rows. Also the full fixed-chain reset and
the bounded weighted-reset error imply A_k,H_k>=L_k-o(N). Thus their lower
rates are at least max(lambda_i,beta,0).

For the upper bound, choose c_N=o(N) greater than the prefix error in L's
rate, every external argument's weight magnitude, and the fixed initial
state. Replace all the L inputs and both zero floors by the common moving
floor beta*k+c_N. This increases the two output maps. Translation by
beta*k+c_N converts this comparison system exactly into the unforced
subsystem with zero floors and every retained edge weight decreased by
beta. Its unfloored trajectories are the original ones minus beta*k, so
their rates are lambda_i-beta. Applying the same rank-three floor result
gives comparison rates max(lambda_i-beta,0)+beta. Its fixed transformed
initial state can be chosen above the actual initial state; c_N accounts
for the extra o(N) error.

Consequently the full A,H rates are exactly max(lambda_i,beta,0). They are
constant and give RSC. L5348 excludes all 24 of these profiles. This proof
does not infer equal unfloored and floored rates; the shift by beta and
clipping are explicit.

The exact first test verifies every support reduction and reset and replays
the moving-floor supersolution with rational arithmetic. The resulting
residual is 527 profiles: 142 fixed chains with the readout lowest and its
feedback component containing all three coordinates, 73 complementary
diamonds, 108 noncomplementary diamonds, and 204 rank-five profiles. The [fixed-chain argument](fixed_chains.md) handles those
142 lowest-readout profiles; none has a moving phase.
