---
name: research/g0_cycles/integral_return_folding/defect_transport/ternary_returns
desc: "Expanding ternary returns and the missing source-conditioned cyclic entrance and exit."
tags: []
sources: []
created: 2026-10-27T23:35:00Z
updated: 2026-10-28T00:08:26Z
---

# research/g0_cycles/integral_return_folding/defect_transport/ternary_returns

The whole-target argument chooses a primitive ordinary countercycle least
in (A−K, number of exponents above one). A complete literal ordinary target
with the same K,A and fewer blocks contradicts that choice, even when the
target leaves the source language. The missing implication is a strict
cyclic selection for every such least source.

[[theory/g0_cycles/L2936_ternary_return_descent/_index|L2936 supplies complete
ternary returns]] and their insertion in the dyadic recovery interface.
With P=(1,2), Q=(1,2,2), the binary word P^2 Q^2 P expands and has the
literal target (1^9,3,2,5), saving four blocks. P Q^2 P contracts and saves
three. Their arbitrary concatenations, the other displayed returns, and
unbounded Q insertions preserve both original counts. A positive rational
example (P^2 Q^2 P)^7(P Q^2 P) has counts (94,149), minimum above 2239
and the same complete reduced denominator as its target. It is not ordinary.

Words over P,Q already have a dyadic descent. The additional use here is
inside an interrupted recovery, where the intermediate chart is
H=(x+2)/3 rather than G=(9x−11)/8. The
[[theory/g0_cycles/L2449_mixed_recovery_literal_descent/_index|complete
recovery window]] remains necessary in the stated construction. Inserting
expanding returns and repaying both counts broadens that window; it does
not remove its entrance or exit hypothesis.

The exact exit tool is a dual 3x−1 path. For charts
C_(lambda,alpha)=lambda(x+5)−alpha and source s, set

    z=alpha+lambda*(rho_s+5Delta_s)/3^K_s.

A positive target word v gives an exit to C_(mu,beta) exactly when its
3x−1 branches carry z to the positive odd integer beta, with
mu=lambda*3^(K_v−K_s)*2^(A_s−A_v). All lengths are allowed. A local
exit must still satisfy ordinary positive endpoint integrality; its affine
formula alone does not impose that condition on an arbitrary integer source.

For H and source P^r Q, a forced initial run reduces the dual seed to
1+2*3^r. At r=1,2 it is trapped by the 5-cycle; at r=3,4 by the
17-cycle. Thus allowing arbitrary target counts cannot yield a beta=1
exit there. Changing beta to seven supplies an actual algebraic PQ exit,
but its chart and counts do not close. Appending a second Q repairs r=1,2
to C_(3/8,1); one further source P with empty output restores H and repays
both counts. The proof keeps these three repairs at their exact scopes.

The finite grammar test uses states G,H,M=(x+3)/2. G has P and Q loops
and the displayed entry to H. H has the five returns and the recovery
exit, and can pass to M with an empty source and target (1). M has the Q
loop, the recovery exit and each non-E return with its first target one
removed. Only a complete one-turn path from G to G with a strict saving
is accepted. Testing every cyclic cut rejects all three label words below,
where a label s expands to (1^s,2,2):

    S1=(1,0,2,1,1,1,2,1,2,2,1,2,2,1,2,2,1),
    S2=(0,1,0,2,1,2,1,2,2,2,2,2,1,2,2,1,1),
    V7=(1,1,1,2,2,0,1,1,2,2,1,1,2,2,1,2,2).

Each is a positive rational source with (K,A)=(58,92), not an ordinary
countercycle. Their rejection only disproves coverage by this grammar.
The evidence retains the complete membership procedure and the exact words.

The remaining construction must select closed charts, repay both counts or
prove a different strict primitive rank, and retain full-conductor ordinary
integrality for one source. A bound on carries along open paths is ruled
out at the scope of
[[theory/g0_cycles/L2935_unbounded_ordinary_carry/_index|L2935's ordinary
prefix family]]. The explicit dual exits give an alternative tool, but no
theorem forces their phases to close on every ordinary countercycle.

Neither local minimum guards nor averaging the ternary quotient's forcing
supplies the missing cyclic input.
[[theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction/_index|L2937]]
constructs arbitrarily long ordinary source prefixes staying above their
initial value while every one of arbitrarily many initial depth-one
quotients reaches one. Its fixed-word correction lemma also shows that
restoring unit forcing without changing the word recovers the source.
These precise failures leave changed words, full cyclic selection and
source-conditioned dual exits available.

The universal strict ordinary supplier is equivalent to L526 by least-rank
minimality in one direction and vacuity in the other. The tool proposed for
that equivalent form is the unbounded dual-exit relation with original
count repayment and full ordinary closure. Its first tests are the exact
traps, successful repairs and complete inserted windows above. No strict
weakness classification is asserted for the restricted construction.
