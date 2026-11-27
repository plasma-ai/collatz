---
name: research/models_computation/guarded_mod8_termination/heavy_windows
desc: "Interior forcing, endpoint minima and the accepted-heavy-path gap for matrix priorities."
tags: []
sources: []
created: 2026-10-24T17:40:00Z
updated: 2026-10-24T19:52:16Z
---

# research/models_computation/guarded_mod8_termination/heavy_windows

## Argument and exact standings

The goal here is to test lexicographic resets with an internal natural
matrix value in the lower priority. The higher value is weak throughout
a retained guarded derivation; the lower one need be weak only where
the higher one stays equal. Freezing the upper value is therefore a
mathematical requirement, not a cosmetic change of rank.

| Link | Standing and scope |
|---|---|
| Positive finite endpoint family and E4 mask | Author-recorded arithmetic in L1201/L1204. |
| Controlled source Z after an interior heavy output window | Proved in L1209, including the conditional carry and weighted-tail bounds. |
| Preservation of a fixed positive-density regular source language | Proved in L1209; the source bridge and low free piece need not be independent. |
| Source minimum implies target equality | False without endpoint closure; the exact U_20 diagnostic accompanies L1209. |
| Endpoint-closed minimum for bounded automatic upper values | Proved in L1209, including nonsynchronizing automata. |
| Same Z test for an unbounded natural upper value | Conditional on the exact source-configuration and steering premises below. |
| General lower source polynomial bound with bounded survivor products | Proved in L1210 for deliberately chosen periodic parity blocks. |
| Heavy accepted lower output with aperiodic minimal support | Proved in L1211 under its actual joint-marker relevance hypothesis. |
| Zero-count-mask lower values under finite-range upper ranks | Excluded by L1212, without automaticity of the upper rank. |
| General accepted lower output or eventual heavy entrance/exit | Open for noncommuting support and for unbounded surviving products. |
| Lower configuration comparison after 0/1 classification | Conditional on that classification and the joint estimates; the source marker can be preserved as below. |

[[theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction/_index|The bounded-upper theorem and its proof]] provide the
carry bound (CT), weighted source bound (ZT), and regular transfer (RL).
[[theory/models_computation/guarded_mod8/L1210_periodic_guarded_source_tail/_index|The periodic construction]] supplies the general
source estimate under its bounded-survivor hypothesis. Neither theorem
supplies a termination certificate.

[[theory/models_computation/guarded_mod8/L1211_aperiodic_accepted_support_obstruction/_index|The flagged-support argument]]
settles deterministic acceptance only with the stated actual-marker
relevance and trivial local group. The
[[research/models_computation/guarded_mod8_termination/accepted_support|six-state support example]]
shows why global trimming and a neutral heavy window do not suffice in
general. [[theory/models_computation/guarded_mod8/L1212_zero_count_mask_chain_obstruction/_index|Uniform increasing chains]]
exclude that example and all stated zero-count masks beneath any finite-range
upper value. The remaining general bounded-survivor route uses
[[research/models_computation/guarded_mod8_termination/chain_pumping|deterministic periodic preimages and an eventual-support condition]].

## Why marginal smoothing alone is insufficient

For fixed window size h and error epsilon, the proportion of length-m
words with atypical h-window frequencies is at most C exp(-c m).
Split starts into h residue classes to make windows disjoint, use the
exponential-moment bound on their independent indicators, and take the
finite union. If A is odd, v -> A v+b modulo 2^m is a permutation, so
conditioning on an output set of density p bounds the source atypical
probability by C exp(-c m)/p. This tends to zero if log(1/p)=o(m).

That marginal statement does not bound weighted contributions, compare
accepted component rates, or preserve endpoint support. A logarithmic
zero run contributes a large polynomial to Z while changing ordinary
short-window frequencies negligibly. L1209 proves the needed stronger
source estimate after interior forcing rather than inferring it from
ordinary frequencies. An odd multiplier with zero translation can even
preserve trailing zero runs exactly, so the location and translation matter.

## Conditional closure for an unbounded upper natural value

The following implication consumes the exact constant-value configuration
and source steering in
[[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_index|L1205, at its author-recorded standing]]. It neither
re-proves those premises nor asserts independent verification of them.
Only their source conclusion is needed; the rare-window conditioning
does not invoke a polynomial endpoint lower estimate.

**Conditional closure of the unbounded-upper interface for the Z test.**
Suppose an upper natural value U is weak on the retained guarded steps,
and assume precisely L1205's exact constant-configuration conclusion
and its finite group-corner source steering: an old shape P h yPz and
an old reachable unit configuration have U=B0 on every word of that
configuration. These are unreviewed author premises, not new theorems
proved by this section.

Let C=B0+1. The capped value U_C=min(U,C) is a finite-valued automatic
function, by the capped-coordinate construction of L1209 proof Section 5. Form
the joint monoid of the old upper finite configuration and an automaton
for U_C (including the mod-3 residue); this step does not assume Lex-2.
Choose the sandwich idempotent
Q=(P a P)^N as in the joint-marker construction below. Its old projection
is e exactly. Keep the old low suffix yPz and extend its fixed parity
prefix until it also contains Q.
Use Q at the top. The old upper state after that top is unchanged, and
the old last P is still in the bottom. The old group-corner steering
therefore still reaches the old B0 configuration on a positive fraction
of free source words.

Build the new finite Cfg set from Q and its fixed suffix, as in L1209
proof Section 6. At least one state in this set has capped output B0: a source word
in the old B0 event witnesses it. The minimum capped output B over this
new Cfg consequently satisfies

    B <= B0 < C.                                             (NC)

This is the missing non-saturation check. Steer the source to a minimizing
new configuration, with probability bounded below, and use the common
top and bottom construction on beta0 W^k. Then U(x0)=B, because the cap
is inactive at B. Every target lies in new Cfg, so U_C(x1)>=B. Weakness
of the original U gives U(x1)<=B. Together these imply

    U(x0)=U(x1)=B,

and hence exact upper equality at every intermediate rewrite. There is
no need to condition the old polynomial endpoint estimates on the rare
forced window: the finite capped minimum provides an exact target bound.
Regular transfer (RL) and the source Z tail then complete the joint
heavy-window contradiction as in L1209 proof Section 6.

Thus, conditional on those explicit old source-configuration premises,
the Z test also rules out an unbounded natural upper level. The argument
does not merely replace U by a cap and infer equality at saturation;
(NC) is essential. This is a conditional mathematical implication, with
no promotion of L1205's standing.
For a general lower natural automaton the accepted heavy-path interface
is still required, even after this exact upper-equality repair.

## Conditional joint marker for a lower comparison

Here Lex-2 means a valid internal-product classification of the lower
automaton on the actual upper-equality language. Lex-3 means the subsequent
minimum-degree and leading-coefficient comparison on jointly reachable
configurations. Lex-2 remains open for a general lower natural automaton.

**Conditional algebraic repair, not an unconditional matrix barrier.**
Suppose the old upper monoid and idempotent marker P from L1205 are
available, and Lex-2 has already supplied bounded/0-1 internal products
for the lower level. Form the joint finite monoid. Choose a word a
containing all required killing words and whose joint image lies in its
minimal ideal (append a representative of that ideal after the killing
words). Take an idempotent
positive power

    Q=(P a P)^N.

It lies in the joint minimal ideal. Its upper projection is exactly the
old idempotent e: the projected product e mu(a)e lies in the group eMe,
and its idempotent power is the identity e of that group. This is stronger
than merely asserting that minimal ideals project to minimal ideals.

Keep the old low suffix yPz and extend its fixed parity prefix until a
copy of Q occurs farther up the same fixed suffix; the conditional
fixed-window input permits this. Start with Q at the top. Its upper
state is exactly the old state after P. The old last P still makes
the fixed source tail invertible on the old e-image. Thus every old
minimum upper configuration retains uniformly positive source density,
after a bounded free-length phase adjustment. Among the finite joint
configurations, at least one projects to such a minimum. Fix that joint
configuration and use joint finite-state steering for its positive density.

The old upper endpoint comparison applies because both words still have
the old top and bottom shape. If its good-event lower estimates and all
joint lower estimates hold simultaneously, weak upper descent forces
the target back into the old minimum; then the lower degree/coefficient
argument can be minimized over exactly those joint configurations.

This repairs the source-realizability objection in Lex-3 using
an explicit sandwich marker. The endpoint good-event intersection still
uses L1205's author-recorded estimates, and Lex-2 is still a prerequisite.
No independent warrant for L1205 is added. The construction is a conditional
continuation once Lex-2 is solved, not a reason to bypass that gap.

## Remaining accepted-support input and its first test

For a surviving exponentially growing component, an output lower bound
must be realized by an accepted path in the selected endpoint configuration.
If, on upper-equality segments with ell1-ell0>=delta*k and ell_i=O(k),

    Y(x0)<=C*ell0^d*G^ell0,
    Y(x1)>=c*G^(ell1-C0),  G>1,

then lower weak descent is contradicted for large k. A global maximal rate
G does not establish those two compatible bounds. Separately positive
configuration probabilities can have disjoint supports.

For a killed heavy component, L1210 now provides a source polynomial
bound under bounded products in the surviving components. The remaining
test uses one entrance from a bounded surviving component, a killed
component with an internal loop of weight at least 2, and one exit to
a bounded surviving component. In the joint Boolean support monoid and
the upper-minimum configurations, determine whether fixed entrance/exit
words allow repeated use of that heavy loop while leaving the finite
corner unchanged. Try repetition counts divisible by the finite corner's
group orders. If such accepted words exist at a compatible minimum,
C log(m) repetitions for sufficiently large fixed C beat the source
polynomial, while regular transfer preserves positive source density.

The existence of those padding words for a general support monoid is not
proved. The aperiodic actual-marker case is covered by L1211; zero-count
masks have the different uniform-chain solution L1212. If padding fails, separate
a component irrelevant to the minimum language from a genuine reset.
Global trimming is insufficient: Y(w)=Z(w) on words ending 00 and zero
otherwise has a globally useful heavy loop, but vanishes on the all-W
matched family, whose suffix ends 01. This is a support diagnostic, not
a weak T7 interpretation or a counterexample to the full classification.

For an unbounded upper value the conditional cap construction above must
retain its exact source premises, or be replaced by another proof that a
finite selected minimum is below the cap. Capping alone does not justify
upper equality where the cap is saturated.

All endpoint comparisons concern actual finite positive integer segments,
with translations, common suffixes, unit sources and E4 conditions. No
typical family or rational fixed point stands for one infinite positive
orbit. The 3x-1 and 5x+1 cyclic controls remain uncertified, and the full
Conjecture 4.13 and its aperiodic two-block subcase remain open.
