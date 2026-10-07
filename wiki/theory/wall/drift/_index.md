---
name: theory/wall/drift
desc: |
  The drift family: exact prefix-discrepancy floors on positive
  C-orbits and what they forbid — the quantified drift floor and its
  packing cap, the super-logarithmic crash exclusion, the zero-state
  carry defect calibration, the span depth-capacity ledger, and the
  packing consumption cadence.
tags: []
sources: []
created: 2026-07-23T20:55:00Z
updated: 2026-10-07T20:21:03Z
---

# theory/wall/drift

[[theory/wall/_index|..]]

[[theory/wall/drift/L111_superlog_crash_exclusion/_index|L111_superlog_crash_exclusion/]]: L111 (super-logarithmic crash exclusion): along every divergent
positive C-orbit, D_p >= -(log n_0 + 1/2 + (1/6) log p)/log 6
for every p >= 1, hence liminf D_p/log p >= -1/(6 log 6); any
golden-mean word with liminf D_p(w)/log p strictly below that
threshold is the itinerary of NO divergent positive orbit --
every super-logarithmic decay profile dies, not only linear.
The threshold itself is out of reach: no exclusion within a
bounded offset of it, no realizability claim above. Proved;
map: C.

[[theory/wall/drift/L134_depth_capacity_ledger/_index|L134_depth_capacity_ledger/]]: L134 (span depth-capacity ledger): the exact span transport
identity 2^{e_S} n_{t2} = 3^{a_S} P_S n_{t1} prices any germ's
end-of-span depth: 2^{d2+e_S} <= q 3^{a_S} P_S n_{t1} +
2^{e_S}|r|, with the +1 funding mass P_S exact and
packing-capped under distinctness. Base balance: the trivial
cycle's funding exactly offsets drift, so deficit readings need
an off-base floor; the 5x+1 mirror gains. Accounting only -- it
forces nothing and excludes no schedule. Proved; map: C.

[[theory/wall/drift/L259_packing_consumption_cadence/_index|L259_packing_consumption_cadence/]]: L259 (packing consumption at the corrected cadence): L63's
packing cap, consumed against the factor-6 mark schedule.
Reciprocal-R ledger and dwell-count ledger; the R-path-cap floor
2000/1649, exactly 6x the demand coefficient 1000/4947; the
at-or-below-standing-peak dwell reading excluded at M* = 2 and
every M in [2, 60]; certified overshoot norm g(6) > 3 > g(10):
packing binds tighter at factor-6 spacing. Schedule only -- no
orbit realizability claimed. Proved; map: Syracuse.

[[theory/wall/drift/L63_quantified_drift_floor/_index|L63_quantified_drift_floor/]]: L63 (quantified drift floor): along any positive C-orbit the
exact identity n_p = n_0 M_p P_p floors the prefix discrepancy,
D_p >= -(log n_0 + E_p)/log 6; on divergent orbits distinct odd
values cap E_p <= 1/2 + (1/6) log k_p unconditionally. Density
edge at every p with O(log p / p) error; linear-decay crash
words like (100)^inf are itineraries of no divergent orbit.
Sign-directional: the 3n-1 mirror floor is stronger. Proved;
map: C, 3n-1 mirror in-statement.

[[theory/wall/drift/L64_zero_state_carry_defect/_index|L64_zero_state_carry_defect/]]: L64 (zero-state carry defect): the (3,+1)/(3,-1) depth-l Terras
automata are mirrors via psi(A,u) = (A, A-u) away from the zero
state; mod-2^j refined counts differ exactly where reachability
of the residue states (1,0) and (1,1) differs, always by +-1,
with no deviation below l = ord_{2^j}(3). Sign-blindness dies
exactly on the 2-adic marginal stratum 3^a === 1 (mod 2^j).
Calibration claim: supports no proof chain. Proved; map: T,
both signs in-statement.

***

The drift family is the wall's quantitative floor terrain: exact
identities along positive orbits that price how fast the odd-step
density (equivalently the prefix discrepancy) can dip, and the
exclusions that follow. The quantified drift floor carries the exact
window identity, the unconditional packing cap, the density edge at
every cut, and the crash-stratum squeeze with its sign-direction
mirror; the super-logarithmic crash exclusion turns the floor into a
word-exclusion theorem for every word whose liminf D_p/log p lies
strictly below -1/(6 log 6), the threshold itself out of reach; the
zero-state carry defect is a Terras-side calibration datum, locating
where the sign-blindness of the (3,+1) and (3,-1) Terras automata
fails under 2-adic refinement, and no proof chain consumes it; the
depth-capacity ledger prices end-of-span depth by exact span
transport, and the consumption cadence prices the packing cap against
the factor-6 mark schedule. The floor's sign direction — the 3n-1
mirror cannot dip below 1/n_0 at all, while the +1 system dips by at
most the logarithmic packing budget — is where the floor consumes the
sign of the additive constant.
