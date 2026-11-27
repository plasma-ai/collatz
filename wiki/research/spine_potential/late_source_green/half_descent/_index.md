---
name: research/spine_potential/late_source_green/half_descent
desc: "A contracting first-half-descent transfer pays all incoming source moments and initial windows; its labelled late-head cost remains open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T13:54:55Z
---

# research/spine_potential/late_source_green/half_descent

[[research/spine_potential/late_source_green/_index|..]]

[[research/spine_potential/late_source_green/half_descent/evidence/_index|evidence/]]: Exact finite carries, half-descent boundaries, complete even-tail constants and actual integer row witnesses.

[[research/spine_potential/late_source_green/half_descent/failures|failures]]: Exact comparison failures and the sharp exponent loss of a marginal-tail bootstrap, with the surviving linked-arithmetic repair.

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|absence of divergent positive orbits]].
This route seeks the stronger full fixed-v Green norm, equivalent to
L7773 after its early tail is paid. All results here are author-recorded.

Use T(n)=n/2 for even n and (3n+1)/2 for odd n,
lambda_t(n)=3^o_t(n)/2^t, s=1/4, and
v(n)=2^v_3(n+1)/(n+1)^(5/4). The same original positive integer and
its unchanged price appear at every actual time.

## Complete sketch

1. [[theory/spine_potential/L8953_half_descent_green_identity/_index|Stop each head at its first actual half descent]],
   with infinity allowed. Its completed endpoint lies between n/4 and n/2
   and its quarter-power coefficient is at most 2^(-1/4). This is a
   strict l1 contraction on completed columns, not on still-open heads.
2. The exact finite-horizon partition includes a reset at the horizon as
   the next head's time zero. Nonnegative limits give the full identity
   M=sum_n b(n)g(n), b=sum_j Q^j v. All unfinished and cycle tails remain.
3. The complete b has tail O(R^(-1/4)) and every source moment below
   1/4. These are unconditional even if some half descents never complete.
4. [[theory/spine_potential/L8956_paid_half_descent_windows/_index|Pay the first floor(log_2 n) steps of every head]].
   Their source-band costs decay at least as 2^(-k/10). The outgoing
   labelled mass r has a proved summable tail; label n preserves the
   threshold n/2 throughout its continuation from z(n).
5. **Open:** prove [[theory/spine_potential/L8957_late_head_summability/_index|LATE-HEAD]],
   sum r(n)ell(n)<infinity. The preceding identity makes this equivalent
   to the full norm, not a strictly weaker target. No head-cost estimate
   follows merely from the finite outgoing mass.
6. [[theory/spine_potential/L8952_finite_norm_excursion_consumer/_index|The distinct-positive-integer consumer]]
   takes that finite norm to EXC(36/5), and hence L529. It uses no
   unproved reciprocal-sum premise and does not classify positive cycles.

The construction replaces an expanding ordinary-time transfer by an exact
downward band transfer whose accumulated source measure is already paid.
The [[research/spine_potential/late_source_green/labelled_windows/_index|labelled second-window continuation]]
adds partial bounds and retains the complete-b expanded-cohort gap.
The unresolved work is its correlated head cost. The
[[research/spine_potential/late_source_green/half_descent/failures|tested closures and repairs]]
show why complete even towers, smooth power rows and an unlabelled tail
bootstrap do not supply that correlation.

## Native controls and integrality

Every odd predecessor is the positive odd integer (2x-1)/3 with x=2 mod3;
every even predecessor is 2x. Conjugation retains the factor
2^(-3/2)((2x+2)/(2x+1))^(5/4) on an even edge. Actual half-descents
strictly lower positive integer sources, so a fixed source has at most
floor(log_2 m) resets. This never assumes that its last head terminates.

For native minus, the 5,7,10 cycle has no half descent from 5 and
coefficient 9/8; its infinite head remains unpaid. Native five has
contracting completed columns but loses the homogeneous quarter-moment
and early-tail contraction. Thus contraction of Q by itself proves too
much if treated as a no-divergence conclusion. The required late bound
has not been supplied for either control or for the positive map.

The [[research/spine_potential/late_source_green/half_descent/evidence/_index|exact evidence]]
keeps 13,20,27,31,63728127, the large renewal witness, moving all-odd
families, complete finite-time partitions and the constructed row witnesses.
Finite panels are not estimates for missing infinite source bands.
