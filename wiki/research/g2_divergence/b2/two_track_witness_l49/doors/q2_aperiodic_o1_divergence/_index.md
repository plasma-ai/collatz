---
name: research/g2_divergence/b2/two_track_witness_l49/doors/q2_aperiodic_o1_divergence
desc: |
  Open door (Q2, divergent component): does the uniform-O(1)
  discrepancy subclass of class A admit an APERIODIC-itinerary
  divergent member? L49 settles the positive-density component of
  the O(1) boundary (fat bad sets exist at C2 = 2); L34's ghost is
  divergent but costs Theta(log N) word-count discrepancy, and
  periodic-itinerary divergence is excluded under o(log N)-tight
  counting. The aperiodic divergent case is exactly what remains.
tags: []
sources: []
status: open
created: 2026-07-23T20:50:00Z
updated: 2026-10-07T21:02:24Z
---

# research/g2_divergence/b2/two_track_witness_l49/doors/q2_aperiodic_o1_divergence

[[research/g2_divergence/b2/two_track_witness_l49/doors/_index|..]]

***

**Status: open** (the surviving component of the discrepancy-boundary
question). Corrected 2026-10-07: a single orbit can place many points
in one word (the ghost does), and L437 (beta-1) already excludes
periodic-itinerary divergence from counting tightness alone, so a NO
here would be the first such exclusion reaching aperiodic itineraries.

**The question.** Class A grants Ax3 a slack of C2 N^(1/2). The
uniform-O(1) subclass replaces it with |count(w, N) - N 2^(-k)| <= C2
for all N, k, w. Does this subclass admit a member with a divergent
orbit whose itinerary is (eventually) aperiodic?

**What is settled, and by what.** The parent claim settles the
positive-density component: uniform O(1) discrepancy (even C2 = 2,
even with Ax-P) is jointly consistent with bad-set lower density
1 - 1/(2m) for every m >= 3 -- so tightening Ax3's slack to O(1) does
NOT restore density control. On the divergent side, two shapes are dead:
the ghost mechanism of
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] adjoins a
divergent ray at Theta(log N) word-count cost -- inside the N^(1/2)
slack of class A, but NOT O(1), so the ghost witness does not enter
this subclass (a divergent ray with eventually periodic itinerary
inflates the counts of its period-word prefixes along a logarithmic
scale of sizes, and a pigeonhole over cutoffs shows the inflation is
unbounded); and periodic-itinerary divergence is excluded not just for
arithmetic members
([[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]], a
Level-M theorem) but class-wide at any counting grade tight enough to
be o(log N) -- which contains the O(1) subclass. (That class-wide
exclusion is (beta-1) of the Tao-grade boundary capstone
[[theory/g2_divergence/b2/L437_tao_grade_boundary/_index|L437]]; L35's
theorem excludes the same shape inside Level M by an independent
mechanism, 2-adic affine integrality.)

**What survives, exactly.** An aperiodic-itinerary divergent member of
the O(1) subclass is excluded by none of the above: the pigeonhole
argument against the ghost uses the periodicity of its word to
concentrate the inflation on finitely many words, while an aperiodic
itinerary can spread the divergent orbit's points below N across many
depth-k words, and nothing then forces any one word past an O(1)
budget. No construction is known either: the parent claim's
relabeling mechanism produces measure-fat attractor basins, not
divergence -- both tracks of every witness here are genuine T0 copies,
with no divergent orbit unless T0 itself has one. New freedom or new
rigidity is needed.

**Why the door matters.** This is the class-level shadow of the
Level-M divergence question (Q1, the open door
q1_level_m_divergent_orbit on
[[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]]): a
YES here would exhibit divergence compatible with the tightest
statistical discipline the class can state, pushing the no-go of this
claim from density to divergence at O(1) grade; a NO would be the
first theorem deriving the exclusion of ALL divergence, aperiodic
itineraries included, from counting tightness alone, without
arithmetic -- a genuinely new mechanism, since the known exclusions
reach only eventually periodic itineraries: L35's rigidity consumes
2-adic affine integrality, and L437's (beta-1) kill needs the
concentration on finitely many words that aperiodicity escapes.
