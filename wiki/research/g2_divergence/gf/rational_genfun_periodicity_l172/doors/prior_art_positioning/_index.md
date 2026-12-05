---
name: research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/prior_art_positioning
desc: |
  Open scholarship door: pin down the citable prior art for the
  back half of L172's proof (parity-word periodicity => orbit
  periodicity). A prior statement is reported at Lagarias, Acta
  Arith. 56 (1990), Cor. 2.1b (p. 38) + p. 37 dichotomy
  (periodic-point formula essentially Bohm-Sontacchi 1978), and it
  matches the held scan; absorb the citation, and keep the post-2015
  resolution sweep fresh. Correctness of L172 is unaffected either way.
tags: []
sources: []
status: open
created: 2026-07-23T22:30:00Z
updated: 2026-12-05T03:44:34Z
---

# research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/prior_art_positioning

[[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/_index|..]]

***

**The question.** L172's proof splits into a front half (Steps 1-3:
rationality of F_n forces an eventually periodic parity word, via
Fatou and the mod-2 companion-matrix pigeonhole) and a back half
(Steps 4-6: an eventually periodic parity word forces an eventually
periodic integer orbit, via the affine return map and the 2-adic
valuation escape). The back half is close in spirit to known 2-adic
arguments around Lagarias's periodicity conjecture (Lagarias 1985;
Lagarias, Acta Arith. 56 (1990); Bernstein-Lagarias 1996; Wirsching,
LNM 1681). The door's task: fix exactly where the novelty line
falls, with verified citations.

**State of the check.** A targeted search reported a citable prior
statement of essentially the Steps-4-6 half: Lagarias, Acta Arith.
56 (1990), Corollary 2.1b (p. 38) together with the dichotomy stated
on p. 37 -- with the underlying periodic-point formula going back to
[[../library/bohm_sontacchi_1978_cycles_given_length/proposition_5|Bohm-Sontacchi 1978 (card claims checked)]], corroborated by Bernstein-Lagarias 1996,
pp. 2-3. On that reading what L172 contributes narrows to the front
half plus the assembly, exactly the pre-declared fence in
[_proof.md](../../../../../../theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof.md)'s attribution section; the first appearance of
that front half and priority for the assembly are not established.
Consistent with the reading, without settling priority: Bell-Lagarias
2015 cite Lagarias 1990 and still call the section-7 problem open.

**Why the door is open, not closed.** Two tasks remain:

1. The Lagarias 1990 citation matches the held scan of
   [[../library/lagarias_1990_rational_cycles/_index|Lagarias 1990]].
   Corollary 2.1b (p. 38) reads "Any divergent trajectory must have an
   aperiodic parity sequence", and
   p. 37 states, for the 3x+1 function on rationals with odd
   denominator, that "any trajectory is either eventually periodic or
   divergent"; together they give the Steps-4-6 implication on that
   domain, integers included. The corollary's proof cites the
   injectivity of the parity-sequence map from the paper's reference
   [10]. The library card checks Theorem 2.1 (the periodic-point
   formula) and records both statements as claims checked. What
   remains is to absorb
   the citation into _proof.md's attribution section as verified
   prior art.
2. The novelty scan for the Bell-Lagarias sec.-7 resolution is a
   snapshot (negative when swept; five probes recorded in _proof.md).
   Before any external claim of the resolution, refresh the sweep
   (post-2015 and folklore surfaces).

**What this door cannot change.** The truth of Lemma A and C1-C3 is
independent of attribution; only the novelty framing moves. No
outcome of this door demotes the claim.
