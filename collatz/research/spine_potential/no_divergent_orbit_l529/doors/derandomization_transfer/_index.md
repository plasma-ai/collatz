---
name: research/spine_potential/no_divergent_orbit_l529/doors/derandomization_transfer
desc: |
  Dormant door: the derandomization transfer theorem (DTT) -- an
  a.e.-to-everywhere compiler converting one external
  invariant-measure certificate into no-divergence through the
  kernel-proved equivalence. Not built; both
  kill tests unrun. Build recipe, erratum rider, and priced
  increments carried.
tags: []
sources: []
status: dormant
created: 2026-07-24T14:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_divergent_orbit_l529/doors/derandomization_transfer

[[research/spine_potential/no_divergent_orbit_l529/doors/_index|..]]

***

**Status: dormant.** A never-built instrument, graded promising
twice (once at proposal, once at a reopening review) and never
funded; neither of its kill tests has ever run. Recorded here
with its build recipe so a future push starts from the corrected
statement, not the refuted one.

**The instrument.** A compiler theorem: from a hypothesis
package whose key clause (iii) is a certificate that no
invariant probability measure of the relevant symbolic model has
nonnegative drift off the known cycles, compile the conclusion
NO DIVERGENT ORBIT -- an a.e.-to-everywhere transfer, priced at
proposal time as "the one theorem in the portfolio provable
right now, kernel-able". Its fragment is exactly this claim: the
cycle half is NOT delivered (every positive cycle measure has
mean drift strictly below 0 by the product identity, so clause
(iii) cannot even see cycles; cycles must come from the cycle
front's own instruments). With the kernel equivalence package in
this tree (the partition of the conjecture into G0/G1/G2', and
no-divergence iff both horn kills --
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]]),
one external certificate of the (iii) shape converts into both
divergence horns at once; that equivalence landing is what
upgraded this door's value after its original bench.

**Binding erratum rider** (carried from the proposal's audit;
binding on any consumer). The proposal's compiler-theorem
sentence -- "every orbit enters {small} union F, pointwise" -- is
REFUTED AS WORDED: read literally it excludes high integer
cycles, which no hypothesis pays for. The corrected compiled
conclusion is: no divergent orbit, via the trichotomy (enters
{small} / eventually periodic / tends to infinity; only the
third is killed). The provability assessment holds for the
corrected conclusion (F = empty instance) only. Second half of
the rider: for F nonempty, concentration-on-F does NOT imply
entering F -- anti-shadowing content beyond the standard
empirical-measure argument would be needed.

**The priced build order** (each step gated on the last):
(a) the compiler theorem in increment form, kernel-checked;
(b) the clause-(iii) certificate format defined against the
increment delta -- never the bare logarithm as potential;
(c) the twin-map worked example with a mandatory soundness
gate: the twin's three cycle measures must be FEASIBLE for any
candidate format (a format excluding them is unsound);
(d) only then the LP kill probe: Markov measures at growing
2-adic level with drift >= 0 persisting as a compatible inverse
limit off the known cycles -- only inverse-limit persistence
kills. The exact-LP tooling this probe needs exists in this tree
(the d1 lane's pure-fraction simplex with independent verify
legs) up to moderate level; higher level is engineering, not
research.

**What would change this door.** Funding the build order above:
step (a) alone is a mintable kernel theorem; the LP probe
either kills the format cheaply or leaves a certificate target
an external supplier could meet.
