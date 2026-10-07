---
name: theory/g2_divergence/b1/L105_odd_step_size_law
desc: |
  L105 (SL(eps), odd-step size law): (i) each branch node has the
  unique odd C-preimage (z-1)/3, pinned just below z/3; (ii) exact
  backward-chain law v_r = 2^(E - r alpha) v_0 times a drift
  correction -- upper face, Cap-1, integer-W Cap-2 (repaired: the
  frozen real-W face is refuted by chain (17, 11)), SL(eps)
  packaging; (iii) window 2^E v_0 > 3^r; (iv) cousin covariance
  with flipped correction sign for 3n-1. Proved; map: C.
tags: []
sources: []
id: L105
statement: |
  Charter map C on the positive integers: C(n) = n/2 for even n,
  C(n) = 3n + 1 for odd n; alpha = log2 3; cousin maps appear only
  in part (iv) and are named there. A branch node is an even
  z == 1 (mod 3). A backward C-chain is (v_0, v_1, ..., v_r),
  r >= 1, with every v_{j+1} odd and
  3 v_{j+1} + 1 = 2^(sigma_j) v_j for integers sigma_j >= 0;
  E = sigma_0 + ... + sigma_{r-1}.
  (i) POINTWISE, exact: every branch node z has exactly one odd
  C-preimage u = (z - 1)/3 (conversely every odd u >= 1 arises this
  way from z = 3u + 1, and no other number has an odd C-preimage),
  pinned in the unit interval below z/3:
  z/3 - 1/3 = u < z/3, exactly 3u + 1 = z. On a ray 2^s w
  (3 not dividing w): u_s = (2^s w - 1)/3 < 2^(s - alpha) w (upper
  face), with root-comparison face u_s < w iff s <= 1.
  (ii) CHAIN LAW (the SL(eps) aggregate), exactly:
  v_r = 2^(E - r alpha) v_0 * PROD_{j=1..r} (1 + 1/(3 v_j))^(-1).
  Consequences: UPPER FACE v_r < 2^(E - r alpha) v_0. CAP-1 lower
  face: if v_j > W for j = 1..r, for a real W > 0, then
  v_r > 2^(E - r alpha) v_0 (1 + 1/(3W))^(-r)
  >= 2^(E - r alpha) v_0 (1 - r/(3W)). CAP-2 lower face, INTEGER-W
  form (the integrality of W is load-bearing and part of the
  statement -- for real W this face is FALSE, witness in the
  standing prose): if W is an integer >= 1 and v_1, ..., v_r are
  pairwise distinct integers > W (distinctness is automatic when
  v_0 lies on no C-cycle), then
  v_r >= 2^(E - r alpha) v_0 (1 + r/W)^(-1/3). SL(eps) PACKAGING:
  for rational eps in (0, 1), every backward C-chain with
  r <= eps W odd steps above floor W (real W > 0, v_j > W for
  j = 1..r) has
  (1 - eps/3) 2^(E - r alpha) v_0 < v_r < 2^(E - r alpha) v_0.
  (iii) REALIZABILITY WINDOW: every backward C-chain satisfies
  2^E v_0 > 3^r, i.e. E + log2 v_0 > r alpha.
  (iv) MAP COVARIANCE, correction-sign asymmetry: for the cousin
  3n - 1 the branch nodes are the even z == 2 (mod 3), the odd
  preimage is u = (z + 1)/3, sitting just ABOVE z/3, and the chain
  product flips to PROD (1 - 1/(3 v_j))^(-1) > 1, so the pure
  scaling 2^(E - r alpha) UNDER-estimates 3n-1 chains where it
  over-estimates C-chains; for 5n + 1, u = (z - 1)/5 on even
  z == 1 (mod 5), same algebra at alpha_5 = log2 5. At this grade
  the C-specific content is alpha's value and the correction sign.
  [map: C; cousins named in (iv)]
status: proved
tier: 0
depends_on: [L10]
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T19:56:52Z
---

# theory/g2_divergence/b1/L105_odd_step_size_law

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L105_odd_step_size_law/_proof|_proof]]: Proof of L105 (SL(eps), odd-step size law): preimage algebra for
(i), the chain law (ii) by reading the chain forward through
L10(b)'s exact drift identity with the caps transported at their
correct typing (Cap-2 integer-W), the window (iii) from the
cleared identity, and the cousin covariance (iv) by the same
algebra with flipped sign.

[[theory/g2_divergence/b1/L105_odd_step_size_law/evidence/_index|evidence/]]: Machine evidence for L105: part-(i) preimage and ray-face censuses,
the cleared chain identity and all faces (upper, Cap-1, repaired
integer-W Cap-2, SL(1/2) packaging, window) over the full chain
box, the exact (17, 11) real-W witness with its boundary
W* = 35937/3367, the 2478/85/0 sweep-record reproduction, and the
3n-1 / 5n+1 cousin controls.

***

**Significance.** The exact size ledger of the backward C-tree: one odd
backward step gains exactly alpha = log2 3 in the halving-exponent
ledger (2^alpha = 3 consumed as an identity, never approximated), and
the deviation from pure 2^(E - r alpha) scaling is the explicit drift
product -- bounded above by 1 (upper face) and below by the caps. The
SL(eps) packaging says the ledger has NO slack beyond the
drift-identity correction: above floor W with r <= eps W odd steps,
sizes are pure scaling to within multiplicative eps/3. This is the
exact inventory of size-law input that the predecessor-floor ladder
consumes: the engine of
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]] is
one-sided, consuming ONLY part (i)'s exact pin and upper face and part
(ii)'s iterated upper face (the per-child alpha-gain feeding its
induction) -- never the lower faces, never the window (iii). That
one-sidedness is also this page's blast-radius fact: the Cap-2
refutation episode below touched nothing in the floor ladder. Part
(iv)'s sign asymmetry is the sharpest sub-alpha content separating C
from 3n - 1 at this grade: genuine C sits at an additive -1/3 per odd
step where 3n - 1 sits at +1/3 -- the signed additive term is the
named candidate for a +1-specific invariant, everything else here
being sign-blind infrastructure that instantiates for every qn +- 1
map.

**Standing honesty: the Cap-2 face was refuted as frozen and is filed
here in repaired form.** The claim's original text stated the Cap-2
lower face with W REAL (the typing inherited from Cap-1's "for a real
W > 0"). That face is FALSE: the backward C-chain
(v_0, v_1) = (17, 11) -- r = 1, E = 1, since 3*11 + 1 = 34 = 2*17 --
at W = 109/10 satisfies every hypothesis (11 > 109/10, values
trivially distinct) and fails the face by the exact integer comparison
35937 * 119 = 4276503 < 4284136 = 39304 * 109; the exact failure
boundary for this chain is W* = 35937/3367 = 10.6732..., the face
failing for every real W in (W*, 11). In a sweep of all 2478
distinct-value backward chains with roots <= 30, r <= 4, shifts <= 8,
exactly 85 admit real-W violations and ZERO admit integer-W failures
(`evidence/main.py` reproduces both counts and the witness). Root
cause: the original proof transported the distinct-values cap of
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]](b), whose
extremal step (distinct integers > W occupy at best W+1, ..., W+r)
requires INTEGER W, silently weakening it to real W -- at W = 109/10
the distinct integers > W start at 11 < W + 1. The repair filed in
this page's statement restores the integer typing, exactly matching
the integrality-is-load-bearing form under which L10(b) Cap 2 is filed
in this corpus; [_proof.md](_proof.md) derives the repaired face from
it. The real-W break is invisible to integer enumeration -- an
integer-floor sweep of any size finds nothing, exactly because the
integer-W form is true -- so only a real-floor hunt exposes it.

**What stands unchanged.** Parts (i), (iii), (iv), the exact chain
identity, the upper face, Cap-1, and the SL(eps) packaging are
untouched by the Cap-2 witness -- it violates only the real-W typing
of that one face -- and are filed verbatim. The floor ladder
([[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]],
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]] and
the rungs above) consumes only the upper face, so no in-tree consumer
was ever affected.

**Cousin scope.** Part (iv) is deliberate honesty about what is and is
not 3n+1-specific: branch-node algebra, the chain law, the window, and
the alpha-boost mechanism instantiate for every qn +- 1 map
(sign-blind infrastructure at exponent grade); the C-specific residue
is alpha's value and the sign of the correction. The evidence keeps
the 3n - 1 and 5n + 1 analogs green as controls -- a failure there
would be the anomaly.

**How to verify.** [_proof.md](_proof.md) is the complete argument:
part (i) by two-line preimage algebra, part (ii) by reading the chain
forward and applying L10(b)'s exact drift identity and caps, part
(iii) from the cleared integer identity, part (iv) by the same algebra
with flipped sign. `evidence/main.py` checks (i) exhaustively on
branch nodes and rays, the cleared chain identity and all faces over
the full chain sweep (window (iii) included), the (17, 11)
counterexample with its exact boundary W*, the 85/2478-vs-zero sweep
reproduction, the SL(eps) packaging, and the cousin controls.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L105 as the bad-set lane's exact size ledger: the upper face the
predecessor ladder consumes and the signed additive term it names as
a +1-specific invariant candidate]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), with the Cap-2 face in repaired integer-W form
(the refuted real-W frozen form is recorded above and never citable);
machine evidence green in quick and full modes. One editorial
narrowing, declared: the SL(eps) packaging pins eps to rationals where
the row leaves it unrestricted -- the mechanism (r/(3W) <= eps/3) is
rationality-free, so the restriction is checkability-only. Recorded by
its author (tier 0). This card describes a fresh-context refutation
review -- with the declared Cap-2 repair given the hardest scrutiny --
which matched the filed statement to the row across all four parts with
the repair declared in-statement exactly as required and the standing
honesty complete against the old record; re-derived every face by hand
(the chain identity, the upper face, Cap-1 via Bernoulli, the window,
the cousin sign flips, and the repaired Cap-2's occupancy argument
where integer W is exactly load-bearing); confirmed the evidence green
both modes with three mutation probes convicting red and fast; and
mounted original attacks -- a kill-shot integer-W hunt in a 9x extended
box (22,766 chains, zero integer-W violations, 285 real-W control
violations persisting), the record reproduced by an independent
enumerator, the boundary W* derived from the equality case, and all 85
violating chains individually verified to have integer-free failure
windows -- that failed to refute the claim. The review's harness is
retained verbatim under
[[theory/g2_divergence/b1/L105_odd_step_size_law/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier. No
record of that review (subject, scope, verdict, grade) is retained.

## Roadmap

The four delivered parts, the Cap-2 repair record, and the described
scrutiny are folded into the standing prose. The verification record
and one editorial item stand:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  paths, examination date and verdict, graded by a separate grader, with the
  sole dependency L10 reading tier at least 1 at filing (it reads
  tier 1 in the live ledger). The review described in Standing has
  none; the retained harness is a leg, not a report.

- [ ] Declared editorial narrowing stands: the SL(eps) packaging pins
  eps to rationals where the row leaves it unrestricted
  (checkability-only; the mechanism is rationality-free).

**Next:**

1. Lift the eps-rationality narrowing to the row's unrestricted form
   -- the mechanism (r/(3W) <= eps/3) is rationality-free, so the
   restatement costs nothing mathematical.
2. Pursue part (iv)'s signed additive term (-1/3 per odd step for C
   against +1/3 for 3n-1) as the named candidate for a +1-specific
   invariant -- everything else here is sign-blind infrastructure.
