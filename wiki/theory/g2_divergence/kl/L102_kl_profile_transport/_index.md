---
name: theory/g2_divergence/kl/L102_kl_profile_transport
desc: |
  L102 (KL-profile transport; the exponent-complete wall): any
  uniform-theta backward-counting floor KL(theta, c) satisfied by
  the genuine system (either map form, K = 1, per-root) transports
  to both tracks of S_W(m) at the SAME exponent with explicit
  constants c (2m)^(-theta) / c 3^(-theta). Hence NO uniform-theta
  backward floor at ANY exponent separates genuine from
  dense-bad-set members; the 27/64 grade transfers verbatim
  conditional solely on L52. Proved; map: C and T, form-generic.
tags: []
sources: []
id: L102
statement: |
  KL-profile transport into class A (conditional-generic). Genuine
  system: the charter map C (n -> n/2 for even n, 3n + 1 for odd n)
  and its shortcut form T; fix a map form F0 in {C, T} on Z+. For
  q in Z+ and real x >= q write P^F0_q(x) = #{n <= x : F0^k(n) = q,
  some k >= 0} (k = 0 allowed). (F0, U) satisfies KL(theta, c),
  theta and c in (0, 1], on a root set U if P^F0_q(x) >=
  c (x/q)^theta for every q in U and every real x >= q (threshold
  K = 1). THEOREM: for every m >= 3, if the genuine system
  satisfies KL(theta, c) on U, then the two-track witness S_W(m) of
  L49, in its F0-presentation (each track the phi-conjugate of the
  genuine F0 under the order isomorphisms phi_G, phi_F), satisfies
  P_W,rho(x) >= c (2m)^(-theta) (x/rho)^theta at every G-track root
  rho = phi_G(q), q in U, and P_W,rho(x) >= c 3^(-theta)
  (x/rho)^theta at every F-track root rho = phi_F(q), q in U, for
  all real x >= rho: the SAME exponent theta, the same threshold
  K = 1, per-root-uniform constants depending only on m. The
  counting-transport step is re-proved self-contained. COROLLARY 1
  (profile domination): Theta_A(1 - 1/(2m)) >= Theta_gen for every
  m >= 3, both read in the fixed form F0, where Theta_A(d0) is the sup
  of exponents theta such that some class-A member with bad-set lower
  density >= d0 satisfies KL(theta, c) in its F0-presentation at all
  its structural unit roots for some c > 0 (for F0 = T the member's
  own map; for F0 = C the C-presentation of a member assembled from
  phi-conjugated copies of the genuine map, as S_W(m) is, never the
  member's own shortcut map), and Theta_gen the genuine sup in form F0
  at all 3-indivisible roots. COROLLARY 2
  (WALL, EXPONENT-COMPLETE): no proof mechanism whose input from
  backward-tree counting is a uniform-theta floor KL(theta, c) at
  unit roots -- ANY exponent theta in (0, 1], any constant, K = 1
  threshold, either map form -- can distinguish the genuine system
  from class-A members with bad sets of lower density
  >= 1 - 1/(2m): every such input holds verbatim (same theta) in
  the witness's F0-presentation. The covariance is of the input class
  {KL(theta, c) : c > 0}; a separation must consume an input that
  BREAKS conjugation-covariance. COROLLARY 3 (the 27/64 instance,
  conditional): IF the genuine C-map satisfies KL(27/64, c_*) at
  every 3-indivisible root with c_* =
  8095023335726428583502783/2166063406385685928716795904 (L52),
  THEN S_W(m)'s C-presentation satisfies KL(27/64,
  c_* (2m)^(-27/64)) at every conjugated G-track unit root and
  KL(27/64, c_* 3^(-27/64)) at every conjugated F-track unit root;
  at m = 3 the G-track constant is bracketed exactly:
  17/10000 < c_* 6^(-27/64) < 18/10000. The conditionality is
  solely L52's truth; the transport is unconditional. [map: C and T
  (form-generic transport)]
status: proved
tier: 0
depends_on: [L49, L99]
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T20:37:28Z
---

# theory/g2_divergence/kl/L102_kl_profile_transport

[[theory/g2_divergence/kl/_index|..]]

[[theory/g2_divergence/kl/L102_kl_profile_transport/_proof|_proof]]: Proof of L102: exact affine bounds for phi_G and phi_F; conjugacy
carries predecessor sets exactly with other-track exclusion; the
self-contained counting-transport lemma (injective pushforward on
the main range, gap-range absorbed by the root itself); the
theorem with per-track ratio floors incl. small-q cases; profile
domination, the exponent-complete wall, and the conditional 27/64
instance with exact constant brackets.

[[theory/g2_divergence/kl/L102_kl_profile_transport/evidence/_index|evidence/]]: Machine evidence for L102: exact-integer verification of both
order isomorphisms' affine forms and two-sided bounds (five m
values, negative controls), the track partition and monotonicity,
both theorem ratio floors including small-q cases, a depth-capped
transport instance of the counting lemma through phi_G at m = 3,
and the exact-rational Corollary 3 constant brackets.

***

**Significance: the exponent-complete wall.** This is the load-bearing no-go of
the backward-counting lane. The lane's floors -- from the engine grade 1/4
through 9/40 and up every certified rung -- are all uniform-theta statements:
"P_q(x) >= c (x/q)^theta at every admissible root". The theorem here says that
EVERY such statement, at every exponent simultaneously, transports verbatim into
the two-track witness family of L49, whose bad set has lower density at least
1 - 1/(2m), arbitrarily close to 1. So a uniform-theta backward floor --
however high its exponent, however it was obtained, in either map form -- can
never by itself separate the genuine system from a member that provably fails
to converge on a set of positive density. Any separation must consume an
input that breaks conjugation-covariance: the recorded candidate families
(2-adic affine integrality of the kind that blocks the two-track construction
itself -- see the
rigidity of [[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]] --
class-naming anchoring, positional structure) live behind the
[[research/g2_divergence/kl/kl_profile_transport_l102/doors/covariance_breaking_inputs/_index|covariance_breaking_inputs]]
door. Every later claim in the area that certifies a higher in-class counting
grade stands on the wall's side of this line: raising theta never separates.

**Where the corollaries sit.** Corollary 1 is the profile-domination
form: the class-A counting profile at bad-set density arbitrarily close
to 1 dominates the genuine profile, so the class boundary can never be
pushed below the genuine KL boundary. Corollary 3 pins the concrete
instance: the 27/64 grade of
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]] (whose
truth is the sole conditionality; the transport itself is unconditional)
lands in the witness's C-presentation with the exactly-bracketed G-track
constant 17/10000 < c_* 6^(-27/64) < 18/10000 at m = 3. The area's later
windowed level-3 engine (L130) certifies an unconditional in-class grade
above 27/64, which dominates Corollary 3's conditional grade IN-CLASS;
Corollary 3 retains independent value as the C-presentation transport
statement and as the template for any future genuine grade -- the wall
itself (Corollary 2) is exponent-complete and is not affected by which
rung is certified.

**Honesty: what is and is not claimed.**

- Everything is about COUNTING FLOORS and about proofs consuming them,
  never about the truth of any convergence statement for the genuine map.
- The theorem's floors are asserted at the CONJUGATED roots phi(U) --
  for U the genuine 3-indivisible roots this is exactly the witness's
  own structural unit set on each track (parity labels per L49, 3-adic
  labels per the variants section of
  [[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]]); no claim is made
  at any other root (such roots exist, e.g. the F-track's planted-cycle
  basin roots phi_F(q) with q not in U).
- Corollary 1's quantifier order is per-m: d0 -> 1 along the family,
  never a single density-1 member.
- Corollary 2's covariance is of the input CLASS {KL(theta, c) : c > 0}:
  the transported constant degrades by (2m)^(-theta) resp. 3^(-theta),
  so a hypothetical mechanism consuming a specific constant VALUE is
  outside the corollary (none in the atlas is constant-sensitive that
  way; the loophole is recorded on the door).
- The two presentations (C and T) of a track are transported separately;
  no compatibility between them -- the C-vs-shortcut translation layer --
  is used or claimed anywhere.
- Nearest prior forms, for entailment hygiene: the map-agnostic
  set-counting transfer under a distortion hypothesis (L53) does not
  instantiate a witness, treat root correspondence, or give per-root
  uniformity -- nothing here is entailed by it, and to keep the chains
  decoupled the counting step is re-proved self-contained; the fixed
  backward package carried by S_W
  ([[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]]: BX at every
  level with the x^(1/4) engine floor, and L100's KL-Count(1/4, 1/4)) is
  unconditional at a fixed exponent bundle, whereas this page is
  conditional-generic over ALL floors the genuine system satisfies --
  neither entails the other.

**How to verify.** [_proof.md](_proof.md) carries the complete argument:
the exact affine forms and two-sided bounds for phi_G and phi_F, the
conjugacy transport of predecessor sets with the other-track exclusion,
the ten-line counting lemma with the gap-range absorption (the K = 1
bookkeeping), the instantiation with both ratio floors including the
small-q cases, and the corollaries. `evidence/main.py` re-verifies every
finite leg exactly: affine forms with negative controls, the track
partition, both ratio floors, a depth-capped transport instance through
phi_G at m = 3, and the Corollary 3 brackets by the integer-power scheme.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L102 as the conjugation-covariance wall of its KL lane: profile
transport at the same exponent, so raising theta never separates the
witness from the genuine system]].

**Standing.** Proved (see [_proof.md](_proof.md)); machine evidence green
in quick and full modes. Author-recorded (tier 0): the retained
verification evidence is the reviewer harness under `evidence/verify/`,
a leg without a report or grade. This card describes a fresh-context
refutation review that matched the filed statement to the row
clause-for-clause (c_* digit-exact against L52 across both files; the
(0,1] pin on c verified load-bearing for the gap-range absorption -- an
honest sharpening of the silent row); re-derived the proof in full
(exact affine forms by substitute-and-collect, conjugacy transport with
other-track exclusion, the ten-line counting lemma including the
telescoping gap-range step, ratio floors with the small-q exact cases);
confirmed both evidence modes green with mutation probes convicting red
and fast; and mounted original attacks (end-to-end transported floors on
both tracks at m in {3, 5, 8} in exact 64th-power arithmetic, the
c <= 1 necessity demo, independent Corollary-3 brackets, and Part 1
verified inside the witness C-presentation by BFS) that failed to refute
the claim; no report, grade or verdict of that review naming its subject
revision is retained in this repository. The review's two findings are
closed: the near-tautological transport instance check is superseded by
the end-to-end sweeps of the review harness, retained verbatim under
[[theory/g2_divergence/kl/L102_kl_profile_transport/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier, and
the primary evidence pins its c_* transcription digit-exact against
L52's filed statement (a 1-ulp corruption convicts). The theorem and
every bound were re-derived for this page and the machine legs
re-implemented fresh. The theorem rises and falls with the witness
construction of
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]]
and with nothing else; L99 enters only through the scope note's
identification of the structural unit sets. Corollary 3 is conditional
solely on
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]], cited at
its standing, never consumed unconditionally. On 2026-10-07 the
statement's Corollary 1 was corrected from Theta_A read through a
class-A member's KL(theta, c), unqualified, to Theta_A and Theta_gen
read in the one form F0, the member's KL taken in its F0-presentation
(for F0 = C the C-presentation, not the member's own shortcut map), and
Corollary 2's "holds verbatim in the witness" to "in the witness's
F0-presentation": the Theorem delivers the floors only in S_W(m)'s
F0-presentation, and L49's class-A members are shortcut-form
(`_proof.md`, Setting and Part 3; L49's statement); the same
correction was made to Corollary 1 in `_proof.md`.

## Roadmap

- [ ]
  [[research/g2_divergence/kl/kl_profile_transport_l102/doors/covariance_breaking_inputs/_index|covariance_breaking_inputs]]
  -- what input CAN separate: the recorded candidate families and the
  constant-value-sensitive loophole of the scope clause.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The retained
  reviewer harness there is a leg, not a report; the review described in
  Standing left none.

**Next:**

1. covariance_breaking_inputs -- probe the candidate families in recorded
   order: 2-adic affine integrality / rho-positivity (the kind that
   blocks the two-track construction itself, per L35's rigidity), then
   class-naming anchoring and positional structure; and keep the
   constant-VALUE-sensitive loophole explicitly screened.

## Research

Approaches and exploratory work concerning L102 are collected in
[[research/g2_divergence/kl/kl_profile_transport_l102/_index|its research collection]].
