---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/initial_phase
desc: An omitted initial depth invalidates a uniform finite pd clock budget; the paid repair stays open.
tags: []
sources: []
created: 2026-10-28T23:00:53Z
updated: 2026-10-28T23:00:53Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/initial_phase

***

The initial-depth counterexample and its proof below are author-recorded.
The pd convention is that of [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577's
anchor-score criterion]]. The complete row uses the native source chart;
the repaired sufficient estimate remains open.

Consider a proposed estimate HS that quantifies over all finite stretches of complete pd rows with
deep anchor depths and asserts, for constants C,D_0,

```text
K_stretch <= C(log2 u_0+sum log2(2+k_i)).             (HS)
```

It omits the initial phase d_0. A census restricted to bounded d_0 or
to stretches of at least two rows does not test these quantifiers.

## Complete counterexample family

[[theory/g1_tower/L11117_initial_phase_clock_counterexample/_index|L11117 constructs the unbounded one-row family]].
Its full argument is at [[theory/g1_tower/L11117_initial_phase_clock_counterexample/_proof|the claim proof]] and
does not assume orbit termination. For every g>=3, it chooses d with
`3^d=1-2^g+2^(2g) mod 2^(2g+1)`, `v2(d)=g-2`, and source
`x_0=2^d-1`, `u_0=1`. The initial anchor and its next pd anchor are
globally pd, with next depth at least g and complete clock k>=2g.
HS would force k<=C log2(2+k), an impossibility as g grows.

## Exact finite witnesses

The congruence is solved by bit lifting, not an exponential search. Modular
checks cover g=3,4,5,6,7,8,12,24,48,96. Complete terminating integer orbits
for the first five have:

| g | d_0 | u_0 | next pd depth | complete k | termination time |
| --- | --- | --- | --- | --- | --- |
| 3 | 30 | 1 | 3 | 6 | 287 |
| 4 | 76 | 1 | 4 | 8 | 688 |
| 5 | 472 | 1 | 5 | 10 | 4303 |
| 6 | 176 | 1 | 6 | 12 | 1319 |
| 7 | 1376 | 1 | 7 | 14 | 12471 |

The evidence follows each complete orbit to 1, includes the recurring cycle
when deciding all future maxima, rebuilds its full source row, and checks
`A^5<3^(3k)`. In these five examples the next raw anchor is itself pd.
The proof does not rely on that finite coincidence.

## Strongest directly justified repair: open

On complete rows with `3d_(i+1)>2G_i`, a credible repaired supplier is

```text
K <= C(d_0+log2 u_0+sum log2(2+k_i)).                (HS*)
```

Equivalently the initial cost pays `log2 B_0`. A fixed starting state on an
H1 tail pays d_0 only once, and Jensen still gives
`sum log2(2+k_i)=o(K)`. HS* would therefore imply L527.

The proposed entropy estimate ENT would imply this repair, not HS as written.
Indeed the complete positive height bound of L1452 is
`log2 H<=alpha(K+d_0)+log2 u_0`. Combine it with the original norm lower
bound and ENT to obtain

```text
(delta-epsilon alpha)K
 <= (1+epsilon)log2 u_0+epsilon alpha d_0
       +C_epsilon sum log2(2+k_i).
```

Choosing epsilon<delta/alpha proves HS*. The native initial phase is exactly
the term this calculation cannot discard. The L1453 linear term-count
uniformity also implies a paid bound. No converse is proved, and neither
HS*, ENT nor L1453 uniformity has been shown strictly stronger than, or
equivalent to, L527. Their precise classification here is a uniform sufficient estimate, with
any stronger relation to L527 unproved.

The modular family does not break HS*: its initial d grows at least
exponentially in g. The remaining task is to control repeated rows after
that legitimate initial payment. The current estimates provide no such
uniform control. Merely inserting the missing charge is not a proof of HS*.
