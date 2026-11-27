---
name: theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/fixed_chains
desc: "Forward cascades, lower-pair collapse, and a moving ceiling cover the two lowest-readout chain families."
tags: []
sources: []
created: 2026-10-27T11:50:49Z
updated: 2026-10-27T11:50:49Z
---

# theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/fixed_chains

***

Standing: author proof, not independently examined. The remaining-chain
classification is finite and checked exactly. The rate arguments use the
rank-three proof in [[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_proof|low-rank argument]], with its qualifications,
and the scalar clipping arguments in [autonomous-auxiliary argument](autonomous_auxiliaries.md). Only the final
Collatz exclusion uses L5348. L5342 Sections 3, 4, and 7 are not premises.

## 1. The exact remaining support family

After the earlier reductions 142 rank-four chain profiles remain. Each has
a single fixed phase. Rename its coordinates A (readout, lowest), M (middle)
and H (highest). Every profile has these properties:

- The zero A row contains only A.
- The one A row is either min(A+a,H+b), or min(A+a,M+b,H+c).
- Each M row is max over its self argument and optionally A.
- Each H row is max over its self argument and optionally A and M.
- A feeds M at at least one digit, and M feeds H at at least one digit.
- A fixed word u sends every erased-weight state into A<=M<=H; both erased
  digit maps preserve that cone.

The two odd-min cases contain 70 and 72 profiles respectively. All weights
are arbitrary finite real numbers, and each map has an outer zero floor for
the actual counter interpretation. Denote the mean of each coordinate's two
self weights by alpha_A, alpha_M, alpha_H.

Let B>=1 bound all weight magnitudes. The erased reset gives, after its last
occurrence, an error at most B*(|u|+age) from the ordered cone. The first
occurrence and maximal age are o(N) on uniformly fair words. Consequently,
for the unfloored and floored actual trajectories, uniformly over prefixes,

    A_k<=M_k+o(N), M_k<=H_k+o(N).                            (ORDER)

No bounded spread is asserted by (ORDER): all three levels may be distinct.

## 2. The odd minimum sees only self and the top level

This is the cascade proof of [feedback argument](feedback.md) Section 2 with additional
forward max arguments permitted at either digit. They cause no new feedback
inside the upper two-coordinate block: M is a max walk driven by A, and H
is a max walk driven by A and M. Every required forward edge is present at
a digit occurring with sublinear gaps.

If alpha_A<=max(alpha_M,alpha_H), the floored rates are

    r_A=max(alpha_A,0),
    r_M=max(alpha_A,alpha_M,0),
    r_H=max(alpha_A,alpha_M,alpha_H,0).

For clarity, if alpha_M>=alpha_A, the A self walk bounds A above, the M
self walk and that upper bound pin M's rate, and the M-to-H edge gives an
H rate at least r_A; the scalar odd cap then pins A. If alpha_H>=alpha_A
instead, the H self walk pins the cap from below while the cascade upper
bounds pin it from above. With A known, both max recurrences unroll at their
last forward input. This includes equality cases and zero floors.

If alpha_A>max(alpha_M,alpha_H), work with H_b without floors. When H-A>2B
the odd min selects its self argument exactly. Start just after the last
time that total gap was <=2B, or at the first reset if there was no such
time. (ORDER) makes the starting spread o(N). On the remaining interval A
is its additive self walk; the upper max cascade has smaller self drifts
and inputs bounded by that walk. Unrolling the two max recurrences gives
H-A=o(N), a contradiction to any macroscopic final spread. Thus the whole
unfloored spread is o(N). Global min/max envelopes give a common rate, and
the explicit common-floor supersolution gives its positive part for G.
The numerical common rate need not be computed.

Therefore all 70 top-only profiles have RSC.

## 3. The odd minimum sees all three levels

First suppose alpha_A<=alpha_M. The self walk bounds A above by its own
rate. The M self path and the M-to-H edge bound both odd caps below by
alpha_M*k-o(N) without floors, or max(alpha_M,0)*k-o(N) with floors.
The scalar clipped-walk comparison gives A its self rate. Unrolling M and
then H gives exactly the same ordered clipped rates displayed in Section 2.

Now assume alpha_A>alpha_M. There are two steps.

### 3a. The lower pair has sublinear spread in the full system

Use unfloored trajectories first. If M-A is greater than 2B plus the cone
error in (ORDER), then both M and H are far above A. The odd min therefore
selects A's self argument, and the M max row also selects its self argument.
While this separation persists the M-A difference is an additive walk with
mean alpha_M-alpha_A<0. Begin after the last time that separation was no
greater than the threshold, or at the first reset. A step crossing that
threshold can enlarge the lower-pair spread by only the cone error plus
2B: its extra H argument is not farther below M than the cone error, and
the M row reads only A,M. Uniform substring
self-weight estimates show that its final positive part is o(N). The
opposite difference is o(N) by (ORDER). Thus

    |A_k-M_k|=o(N), uniformly over prefixes.                 (PAIR)

The threshold is allowed to depend on N but is o(N); it only covers the
explicit weighted-cone error. This is not an assertion that every positive
gap has negative drift while the min is still coupled to another level.

### 3b. Compare with the lower pair without its top cap

Remove H's argument from the odd A row. The remaining two-counter system
has a fixed rank-three chain: A's odd min reads A,M and a max M row reads A
at least once. Since alpha_A>alpha_M, the reversed-drift case of the
rank-three proof gives one common unfloored rate lambda for this pair.
Moreover lambda>=alpha_M by M's self path. The full lower pair is bounded
above by the pair with the extra min argument removed.

In this particular pair the common-rate conclusion also has a direct short
proof: its erased reset orders A<=M; whenever M-A>2B, both rows use only
their self arguments. The drift of that gap is alpha_M-alpha_A<0, so the
same last-small-gap argument as Section 3a gives sublinear pair spread.
Global scalar envelopes then give lambda. Thus this use does not require
an unproved extension of the rank-three result. For the dual-ceiling step
below, negation and the uniform weight shift give a *common* unfloored rate
alpha_H-lambda, so the general common-rate floor supersolution suffices.

If alpha_H>=lambda, H's self path is at least alpha_H*k-o(N), so the extra
cap does not lower the pair's limiting rate. The following explicit dual
floor argument proves this without assuming it. Put a common moving ceiling
alpha_H*k-c_N on *both* coordinates of the cap-free pair, with c_N=o(N)
covering the self-path error and the fixed weight on H's cap argument.
This smaller system is a lower comparison for the full pair: A's imposed
ceiling is below its actual H argument, and capping M can only decrease M.
Negation turns a common ceiling into a common zero floor; subtracting the
linear ceiling turns every retained edge weight into its shift by alpha_H.
The rank-three proof applies to the negated maps as well (min and max swap,
and complementing Boolean cuts preserves rank). Consequently the ceiling
comparison has rates min(lambda,alpha_H)=lambda. Its initial state can be
chosen c_N below the actual one; nonexpansiveness costs only o(N).

This pins the full pair's unfloored rate at lambda; H's max recurrence then
has rate alpha_H. With zero floors the pair without its top cap has rate
max(lambda,0), providing the upper bound. If lambda>0, the same unfloored
ceiling comparison bounds G below at rate lambda; if lambda<=0, zero is the
needed lower bound. H then has rate max(alpha_H,0). Thus floors are handled
explicitly in this case too.

If alpha_H<lambda, the whole unfloored spread collapses. At any interval
where H-A>2B, H's argument cannot be the minimum because A's self argument
is smaller, so the lower pair follows its cap-free two-counter dynamics
exactly. Start after the last small total gap, or at the first reset.
(PAIR) makes the lower starting values equal up to o(N), while (ORDER)
makes the entire starting spread o(N). Its subsequent lower-pair trajectory
is a common translation of the zero-start pair, up to o(N), by topicality
and nonexpansiveness. The rank-three uniform substring estimate gives both
coordinates lambda times elapsed length plus that translation and o(N).
H is a max walk with self drift alpha_H<lambda, driven by these two inputs;
unrolling gives the same upper bound. Hence H-A=o(N). Together with (PAIR)
this proves sublinear full spread.

As before, global min/max envelopes have equal expected rates and hence a
common uniform fair-word rate. To justify the expected-gap step, their span
is at most 2BN. If its expected normalized value did not tend to zero,
there would be a positive-probability set of words with a fixed positive
normalized span. Every fixed finite collection of uniform-fairness tests
holds with probability tending to one (split overlapping block counts into
finitely many disjoint-block classes, or use their bounded variances on a
fixed interval grid). A diagonal choice would give a uniformly fair family
with that positive span, contradicting the proved deterministic estimate.
Clipping the common rate at zero uses the already explicit supersolution.

This proves RSC for all 72 three-argument profiles.

## 4. Coverage and the remaining gap

All 198 rank-four chain profiles are covered without weight
bounds: 12 by autonomous auxiliaries, 18 by the anchored feedback argument,
2 by the first cyclic case, 24 by the forced two-counter block, and the last
70+72 by Sections 2 and 3 here. Exact census and proof-interface tests retain
their disjointness. Each RSC conclusion gives an author exclusion through
the actual positive-integer endpoint consumer, never by word statistics
alone.

The live three-counter residual is therefore 385 profiles: 73 complementary
diamonds, 108 noncomplementary diamonds, and 204 rank-five images. No statement
above covers these by calling their two middle Boolean cuts a fixed ordered
partition. Their possible level choices and coupled weights remain the hard
link. No universal maps and four comparison invariants have been constructed,
and L529 remains open.
