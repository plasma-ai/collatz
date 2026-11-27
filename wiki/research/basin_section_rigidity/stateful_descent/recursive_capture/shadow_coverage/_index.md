---
name: research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage
desc: "Shadow transport, variable-length capture productions, and exact failures of fixed-exit and reset covers."
tags: []
sources: []
created: 2026-10-28T11:20:10Z
updated: 2026-10-28T11:20:10Z
---

# research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage

[[research/basin_section_rigidity/stateful_descent/recursive_capture/_index|..]]

[[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/evidence/_index|evidence/]]: Portable author checks for shadow capture, finite-cover obstruction, and complete reset-transfer failure.

[[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/finite_domains|finite_domains]]: Exact replay domains, all-parameter reductions, completed orbit checks and diagnostic limitations.

[[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/reset_transfer|reset_transfer]]: An exact deferred-tail decoder refutes transfer through every reset head; a compatible ternary guard gives a scoped repair.

***

The target is a terminating literal certificate S^i(n)=S^j(m), 0<=m<n,
for every positive original n. The section 3n+2 and strong-induction
consumer are stated in
[[research/basin_section_rigidity/stateful_descent/capture|the faithful capture reduction]].
A completed smaller-orbit union is available only after those owners'
convergence is justified. Universal coverage and the outer termination
measure remain open; no theorem here proves the conjecture.

The map has branches o=(3x+1)/2 on odd x, u=3x/4 on x=0 mod 4,
and p=(x-2)/4 on x=2 mod 4. Inverse letters P=4y+2, U=4y/3,
V=(2y-1)/3 have respectively no guard, y=0 mod 3, and y=2 mod 3.
All words are chronological.

## The construction and its missing link

1. An expanding packet n=q8^t-3 ends at X=q9^t-3. After an actual exit w,
   split its value into a dyadic shadow gamma=w(-3) and the exact
   discrepancy sigma_w*q9^t.
   [[theory/models_computation/recursive_capture/L5867_guarded_shadow_capture/_index|Guard transport]]
   permits inverse computations on the shadow while the actual ternary
   budget remains available. Every accepted endpoint is still an integer
   below the unchanged original.
2. A shadow head reaching -1 permits a V tail that pays for sufficiently
   long packets. A head reaching -3 permits a UV tail exactly when its
   normalized price is strictly below 1. Equality is an unpaid return.
   [[theory/models_computation/recursive_capture/L5868_negative_cycle_rates/_index|The negative-cycle rate comparison]]
   proves that no additional negative integer cycle has a better
   asymptotic rate than -1; it does not classify all negative basins.
3. The proposed finite cylinder cover by fixed exit/head words is false.
   [[theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction/_index|The exceptional zero-parameter path]]
   gives positive finite approximants t=2^K avoiding every such finite list.
   The obstruction does not apply to recursive words of unbounded length.
4. Two variable-length rules genuinely pay: an actual p o^H p exit gives
   (n-3)/2, and an actual p o^H uoppoopuooop exit gives (3n-15)/8.
   Both work for arbitrarily long packets and runs, and both pay below the
   compatible earlier original N=(64n-45)/81. Their word identities,
   exact offsets and guards are in L5867's proof.
5. The [[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/reset_transfer|deferred-tail reset construction]]
   keeps all reset heads and allows an arbitrary amount of the long run
   to remain. Its finite symbolic decoder has a decreasing inner count.
   An explicit full-spectrum counterexample nevertheless defeats the
   proposed uniform transfer. Extending that suffix through eight
   letters also fails the factored query, a finite result only.
6. [[theory/models_computation/recursive_capture/L5865_companion_changing_capture/_index|Actual ternary guards with a changed companion]]
   escape this binary obstruction on an infinite compatible subfamily.
   The whole failing binary word is compatible with n=70 mod 81,
   whose endpoint (64n-25)/81 is smaller. A CRT witness selects a family;
   it does not force an already specified original into that guard.
7. **Open, C-equivalent outer link:** force the actual original to
   encounter a productive guard, an adequate completed anchor, or a finite
   sequence of actual forward exits with a well-founded quantity charging
   every unpaid cost. The inner decoder's rank is not that quantity.
   With literal descent allowed, universal termination is equivalent to
   the conjecture under the smaller-owner induction. No strictly weaker
   keystone warrant is asserted.

The next same-frame construction must couple the actual ternary digits to
variable exits and companion changes, keeping the original threshold.
Its compatibility test survives: the obstructed binary pattern and a
productive actual ternary guard have simultaneous integer realizations.
Its missing implication is occurrence for the given original and a rank
across failed exits. More compatible cylinders alone do not provide it.

## Precise limits and controls

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/finite_domains|finite-domain record]] distinguishes literal
certificates, completed-orbit diagnostics, all-parameter symbolic
decisions after finite reduction, and bounded absences. For q=1,t=512,
plain descent takes 361 post-packet steps; this does not pay an
intermediate original threshold by fiat. The held much larger stress
original remains the same integer described in
[[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/limits|the packet-interface limits]].

The explicit plus identity UV(6)=5 relates section values 20 and 17.
Their completed native 3x-1 basins have minima 5 and 17, and native
5x+1 basins have minima 13 and 17. Thus that literal section identity
fails in both controls. The shadow, negative cycles and rational fixed
points remain auxiliary; no unknown native orbit receives a terminal
basin. A 2-adic path only supplies arbitrarily deep finite obstructions,
never a positive-integer counterexample.

Other gaps retain their prior scopes: rough-unit return occurrence,
arbitrary-row same-unit decrease through larger units, exhaustive
mixed first-integer induction, and a pointwise bridge for absorption
remain open. L5855 supplies only its eight-cycle count inequality,
not endpoint minimization. The
[[research/basin_section_rigidity/stateful_descent/recursive_capture/_index|complete recursive sketch]]
records how these auxiliary questions differ from the outer capture gap.

All results here are author-recorded. The proofs establish the conditional
rules and scoped obstructions; the
[[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/evidence/_index|executable evidence]] checks their stated finite
domains. There is no proof or refutation of the conjecture.
