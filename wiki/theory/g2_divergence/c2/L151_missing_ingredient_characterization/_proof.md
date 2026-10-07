---
name: theory/g2_divergence/c2/L151_missing_ingredient_characterization/_proof
desc: |
  Proof of L151's proved package: the both-signs pin lemma (two
  fixed-point computations plus the transport clause), the chain
  identity with the corrected on-lattice dichotomy, the explicit -1
  closed relations, the witness equivalence that makes the falsifier
  leg terminal, and the flank map with per-leg citations.
tags: []
sources: []
created: 2026-07-23T22:55:00Z
updated: 2026-10-07T20:11:29Z
---

# theory/g2_divergence/c2/L151_missing_ingredient_characterization/_proof

***

## 1. Scope: what is proved and what is not

The claim's statement has three parts. Part (I), Hypothesis MI, is a
hypothesis: this page does not prove it, and nothing below asserts
the conjunction as a theorem. Part (III), MI-1, is a named open
target whose conditional G3 progress is
[[theory/g2_divergence/c2/L162_pin_graft_calculus/_index|L162]]'s theorem,
cited there, not re-proved here. This page proves part (II): the
both-signs pin lemma (sec 2), the falsifier leg's terminal form
(secs 3-5), and the flank map at stated grades (sec 6).

Throughout, T_eps is the accelerated odd map: for odd u >= 1 and
eps in {+1, -1}, T_eps(u) = (3u + eps)/2^a with a = v_2(3u + eps)
the exact 2-adic valuation, so T_eps(u) is again odd. A *chain* is
an orbit segment u_0 -> u_1 -> ... -> u_L (L >= 1 steps), with
per-step doubling counts a_i = v_2(3u_i + eps) and A = sum a_i. A
chain is CLOSED when u_L = u_0; its *relation* is the deposited
rational prod_{i<L} 3u_i/(3u_i + eps), recorded with (L, A).
NON-ROOT means the chain's support is not {1} -- a structural
condition on the chain, never a condition on the deposited value
(root-loop repetitions deposit non-root-looking powers with trivial
support, and sec 4's tails deposit colliding values; the
terminology keeps structure and value separate).

## 2. The both-signs pin lemma

**Lemma (both-signs pin).** 1 is a fixed point of T_eps on both
signs, and the value-pinned anchor object at the class of 1 exists
in the true backward system of both signs with the same floor-scale
transport behavior. Consequently no missing-ingredient
characterization can locate the +1/-1 asymmetry in the existence of
the bare pin at 1.

*Proof.* The fixed points are one line each:
3(1) + 1 = 4 = 2^2, so T_{+1}(1) = 1 with a = 2; and
3(1) - 1 = 2 = 2^1, so T_{-1}(1) = 1 with a = 1. The corresponding
root relations are 3(1)/(3(1)+1) = 3/4 = 3^1/2^2 and
3(1)/(3(1)-1) = 3/2 = 3^1/2^1. The anchor object at the class of 1
-- the value-pinned anchoring axiom's witness, in the sense of
[[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57]]
sec 1's B1 forms -- therefore exists on both signs, and the
transport clause (class-blind anchoring transports across the sign
change at floor scale) is
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]'s
theorem, cited not re-proved. Finally, exact cover fails under 3n-1
as ground truth: the -1 system has explicit non-root cycles (sec 4
re-derives {5,7} and the 17-cycle from orbit machinery). So the
bare pin at 1 is present in a system where cover provably fails:
its existence carries no sign information. QED

The lemma is deliberately small; its content is the NAMING of the
twist. Every candidate characterization must put the
sign-sensitivity into MI-b or into the conjunction -- this is the
datum that shapes the falsifier leg below.

## 3. The chain identity and the corrected on-lattice dichotomy

**Chain identity.** For any chain u_0 -> ... -> u_L of T_eps with
doubling counts a_i and A = sum a_i,

    prod_{i<L} 3u_i/(3u_i + eps) = 3^L u_0 / (2^A u_L).

*Proof.* Termwise, 3u_i + eps = 2^{a_i} u_{i+1} by definition of the
map. So the product's numerator is 3^L prod_{i<L} u_i and its
denominator is prod_{i<L} 2^{a_i} u_{i+1} = 2^A prod_{0<i<=L} u_i;
the interior u_1, ..., u_{L-1} cancel, leaving 3^L u_0/(2^A u_L).
QED

This is the multiplicative form of
[[theory/g2_divergence/c1/L153_offset_sum_telescope/_index|L153]]'s
telescope (log of the product = L log2 3 - A + log2(u_0/u_L));
the identity is re-derived here because the falsifier leg consumes
it exactly, and the two orientations (backward-chain and
forward-orbit) deposit the same Fraction on every chain.

**Sterile images.** T_eps images are never divisible by 3: with
u' = (3u + eps)/2^a, reading mod 3 gives 2^a u' == eps (mod 3), so
u' is 3-coprime. Hence for every L >= 1 chain the endpoint u_L is
3-coprime.

**On-lattice dichotomy (the corrected form).** Call a positive
rational a *lattice point* when it lies in 2^Z 3^Z. Since u_0 and
u_L are odd, the non-2-3 part of 3^L u_0/(2^A u_L) is the non-3
part of u_0/u_L; the deposit is a lattice point iff u_0/u_L is a
power of 3. As u_L is 3-coprime (L >= 1), this says exactly

    on-lattice  iff  u_0 = 3^{v_3(u_0)} u_L.

Two cases:

- *3-coprime (fertile) start:* v_3(u_0) = 0 forces u_L = u_0 -- for
  fertile starts, on-lattice deposits are exactly the CLOSED
  chains. (Conversely every closed chain is on-lattice: u_L = u_0
  cancels and the deposit is the pure lattice point 3^L/2^A.)
- *3-divisible start:* u_0 = 3^m u_L with m = v_3(u_0) >= 1 -- the
  3-POWER TAILS, which deposit lattice points WITHOUT closing.
  These exist on both signs: at +1, the chain 3 -> 5 -> 1 (steps
  10 = 2 * 5 and 16 = 2^4 * 1, so (L, A) = (2, 5)) deposits
  (9/10)(15/16) = 27/32 = 3^3/2^5; at -1, the chain 3 -> 1 (step
  8 = 2^3 * 1, so (L, A) = (1, 3)) deposits 9/8 = 3^2/2^3.

CAUTION, kept as part of the claim: the -1 tail's value 9/8
COLLIDES with the closed {5,7} relation's value (sec 4). Lattice
values do not distinguish closed chains from tails; every
budget/asymmetry statement in this claim is phrased on closed-chain
structure, never on deposited values.

The dichotomy's original uncorrected reading -- "on-lattice iff the
chain is a cycle", with no fertility hypothesis -- is FALSE: the
3-power tails above are its counterexample class. This claim states
and consumes only the corrected form, which is also the form
[[theory/g2_divergence/c1/L153_offset_sum_telescope/_index|L153]] proves.

## 4. The -1 closed relations, re-derived

**{5,7}.** T_{-1}(5) = (15 - 1)/2 = 7 (a = 1);
T_{-1}(7) = (21 - 1)/2^2 = 5 (a = 2). The chain 5 -> 7 -> 5 is
closed with (L, A) = (2, 3) and support {5, 7}, non-root. Deposit:
(15/14)(21/20) = 9/8 = 3^2/2^3, matching the identity.

**The 17-cycle.** Starting at 17 under T_{-1}:
17 -> 25 -> 37 -> 55 -> 41 -> 61 -> 91 -> 17 with doubling counts
(1, 1, 1, 2, 1, 1, 4): the seven steps are 50 = 2 * 25,
74 = 2 * 37, 110 = 2 * 55, 164 = 2^2 * 41, 122 = 2 * 61,
182 = 2 * 91, 272 = 2^4 * 17. Closed, (L, A) = (7, 11), support of
seven odd values with minimum 17, non-root. Deposit:
3^7/2^11 = 2187/2048.

**Roots, both signs.** The fixed point at 1 deposits 3/4 at +1 and
3/2 at -1 (sec 2) -- the pin lemma in relation form.

So the -1 family owns non-root closed on-lattice relations, the
root relation exists on both signs, and (sec 3) the tails exist on
both signs and carry no sign asymmetry. The asymmetry, if any,
lives in the +1 family's non-root closed relations -- sec 5 shows
that locating it there is exactly the conjecture's cycles half.

## 5. The witness equivalence and the terminal form

**Witness equivalence.** The statement "the +1 cut family has no
non-root closed relation" is equivalent to "there is no nontrivial
3n+1 cycle".

*Proof.* A closed T_{+1} chain IS a cycle of the accelerated odd
map, and every closed chain is automatically on-lattice (sec 3), so
a non-root closed relation is precisely a T_{+1} cycle with support
other than {1}. Accelerated-odd cycles correspond exactly to
3n+1 cycles: the odd elements of a 3n+1 cycle form a T_{+1} cycle
(T_{+1} is the return map to the odd values), and conversely a
T_{+1} cycle expands to a 3n+1 cycle by inserting the halving
steps; the correspondence matches support {1} to the trivial
1-4-2 cycle. QED

**Terminal form of the falsifier leg.** The +1 and -1 cut families
are non-isomorphic (as closed-relation structures against the
lattice) in every verified box, and by the equivalence, closing the
witness statement outright is precisely the cycles half of the
conjecture -- the divergence half is untouched, and pair-level
non-isomorphism does NOT reduce to the witness (the families could
remain non-isomorphic even if a +1 non-root cycle existed, since
their relation inventories could still differ). The honest terminal
standing is therefore: in-box verification (no nontrivial +1 cycle
with support minimum <= 10^5 and period <= 10^4, independent
census, machine-checked here;
[[theory/g2_divergence/c1/L153_offset_sum_telescope/_index|L153]]'s
evidence searches least members to 10^6 within 40 odd steps) plus
the cycles-half equivalence. This is a feature, recorded as the
leg's terminal form: the falsifier leg names exactly which
resolution-grade input any completed MI theorem must consume, and
it cannot be closed below that grade. The walled route is recorded
behind [[research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/close_the_falsifier_outright/_index|the outright-closure door]].

## 6. The flank map

Each flank is a theorem filed in this corpus, consumed at its own
statement; none is re-proved here, and none promotes the
hypothesis.

- **Necessity, pin factor.**
  [[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57]]:
  the co-completeness barrier survives value-pinned anchoring at
  every threshold A >= 3^k - 1, so a pin AT or ABOVE the level
  floor adds nothing -- this is what forces MI-a's "below the level
  floor". (L57's sub-floor rigidity is partial -- thresholds A < 2
  -- with the dilation band open; that open band is inside MI-a's
  territory and is one reason MI stays a hypothesis.)
- **Necessity, word channel.**
  [[theory/g2_divergence/c2/L132_rd_entailment_elimination/_index|L132]]:
  the one named word-side enrichment candidate ((ix)_par) is
  entailed by the class laws -- the parity channel is empty, which
  narrows the hunt to the value/anchor channel exactly as
  Hypothesis MI's shape requires.
- **Necessity, lattice cuts.**
  [[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|L152]]:
  per-depth pure-lattice straggler nonemptiness at EVERY depth b --
  any refinement whose extra data is pure-lattice at a fixed depth
  fails one-generation determination. This is the proved core of
  MI-b's "beyond any fixed lattice resolution". The
  affine-refinement case (finitely many affine cuts added) is open
  both sides, behind
  [[research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/decide_the_affine_refinement_case/_index|the affine-refinement door]].
- **Sufficiency, bookkeeping half.**
  [[theory/g2_divergence/c1/L133_boundary_consumption_transitions/_index|L133]]:
  on the +1 side only (L133's scope), at horizon h = 1 the affine
  state sigma_1 determines one generation exactly with zero
  discarded mass, and its pullbacks determine generation g on an
  affine filtration growing per generation; no pin is consumed, so
  the conjunction suffices a fortiori. This claim consumes the BOOKKEEPING half only: the
  cover half (residual emptiness) is not decided by any h = 1
  statement -- it is the depth-uniformity gap
  ([[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]]'s
  residual obstruction), behind
  [[research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/close_the_cover_half/_index|the cover-half door]].
- **Falsifier.** Secs 3-5 above, consuming
  [[theory/g2_divergence/c1/L153_offset_sum_telescope/_index|L153]] in its
  corrected form with independent instantiation of every cited
  instance (evidence/main.py).
- **Both-signs pin.** Sec 2 (this page's lemma).

Together the flanks triangulate Hypothesis MI's shape -- the pin
must be sub-floor (L57), the extra data must exceed every fixed
lattice resolution (L152), the word channel cannot carry it (L132),
and the conjunction suffices at h = 1 for bookkeeping on the +1
side (L133) -- but
the two open flanks (cover half; affine-refinement case) are
exactly why the hypothesis is filed as a hypothesis.
