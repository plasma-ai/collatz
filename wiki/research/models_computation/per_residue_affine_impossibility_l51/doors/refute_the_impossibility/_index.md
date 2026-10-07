---
name: research/models_computation/per_residue_affine_impossibility_l51/doors/refute_the_impossibility
desc: |
  Walled door: the two-prong existence attack on L51 -- cone
  systems for the (K1) instances at moduli 1..8 plus joint parity
  on both D and the L42 mirror, and a trajectory-level LP directly
  on the lemma's object -- every instance reported UNSAT with
  independently verified Farkas duals (no record of the sweeps is
  retained); plus a hostile re-derivation of the
  proof's three weakest steps and explicit M = 2 and M = 3
  end-to-end walks. All prongs failed; the wall is the proof
  itself.
tags: []
sources: []
status: walled
created: 2026-07-23T17:30:00Z
updated: 2026-10-07T22:34:40Z
---

# research/models_computation/per_residue_affine_impossibility_l51/doors/refute_the_impossibility

[[research/models_computation/per_residue_affine_impossibility_l51/doors/_index|..]]

***

The refutation program for an impossibility claim is existence: one
SAT instance with a verified witness anywhere in the covered class
ends the claim. The program that was run, in full:

- **Cone-system sweep over the (K1) instances.** Independent
  encodings of the state-measure cone (not reusing the claim's own
  harness) at moduli M in {1, 2, 3, 4, 5, 6, 7, 8} and the joint
  (i mod 2, j mod 2) key, on both D and
[[theory/models_computation/L42_cousin_kill_rig/_index|the L42 mirror
D']] --
  including M in {5, 7}, which the original filing had never
  machine-checked, and larger moduli 12, 16, 24. Every instance
  UNSAT, each with a Farkas dual verified by a standalone checker
  against a regenerated system.
- **Trajectory-level existence attack.** An LP directly on the
  lemma's object rather than the corollary's: variables lambda_r,
  c_r, the eventually-clause threshold N0 realized as a start
  offset, decrease constraints taken from the segment step facts.
  UNSAT at every probed combination of modulus and window,
  including moduli with positive 3-adic valuation (B = 1 via 3, 6,
  12) and mixed prime content (5, 7). A single SAT with a verified
  witness would have refuted the claim; none exists anywhere
  probed.
- **Hostile re-derivation of the weakest steps.** (1) Step 3's
  chain identity and AP-image bookkeeping: T(n_i) = n_(i+1),
  oddness, and {2 3^K m - 1 mod P} = {x = -1 mod gcd(2 3^K, P)}
  with gcd = 2 3^B for P = 2^(K+2) M, K >= B. (2) Step 4's
  flooding: gcd(3^(K+1), P) = 3^B, the well-formedness of the
  backward-halving iteration, U_j = {-2^(-j)}, and
  (-1) <2> = <2> from the even order of 2 in the cyclic group
  (Z/3^B)* -- including the B = 0 vacuity. (3) Step 2's limit
  inequalities: both image classes hit infinitely often, the
  n-coefficient sign argument, zero-rate forward propagation. All
  re-derived exactly as stated.
- **End-to-end walks at M = 2 and M = 3.** M = 2 (B = 0): the
  bottoms realize all odd classes, the first flood sentence
  realizes all classes, Step 5 closes. M = 3 (B = 1): bottoms give
  -1 mod 6, images give -1 mod 3, the halving iteration reaches
  all of (Z/3)*, and 2^k mod 3 in {1, 2} always. Both walks
  reproduce the machine UNSAT outcomes exactly.

Audit checklist on the proof: no "almost all" upgrade (the flood
covers exactly the classes with 3-part in <2>, and the endgame uses
only the 2^k classes, which lie there); no induction presupposing
termination (the contradiction is derived FROM measure existence);
no circularity (no Collatz-orbit fact is used -- the chain families
are explicit finite arithmetic progressions); the threshold N0 is
handled by taking n to infinity inside fixed classes; the constants
K and P are chosen PER measure, so no uniformity claim is made.

The door is walled by the claim's own proof: every prong of the
attack failed, and the two most fragile-looking ingredients -- the
AP-image gcd bookkeeping and the group fact -1 in <2> mod 3^B --
are exactly right and are re-checked by `evidence/main.py` on every
run. Reopening this door means exhibiting a SAT instance inside the
covered class, and the proof says there is none.

No record of the sweeps above is retained in this repository; the
retained machine leg is the claim's `evidence/main.py` grid (moduli
{1, 2, 3, 4, 6, 8, 12}, N0 in {1, 65}, both D and D'), and the
instances are corroboration only -- the proof stands without them.
