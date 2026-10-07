---
name: research/g2_divergence/c1/odd_children_rotation_l14/doors/phase_tower_exact_system
desc: |
  Open door: exploit the rotation's exactness by building the exact
  system that carries what finite residue data cannot -- the 3-adic
  phase tower (one level up per odd step) and the fractional
  log2-phase. Records the truncation autopsy direction and the
  substitution-presentation recipe that consumes the child-chain
  law. Status: open.
tags: []
sources: []
status: open
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T20:46:11Z
---

# research/g2_divergence/c1/odd_children_rotation_l14/doors/phase_tower_exact_system

[[research/g2_divergence/c1/odd_children_rotation_l14/doors/_index|..]]

***

**Status: open.**

**The way in.** The claim makes the backward tree's 3-adic bookkeeping
exactly regular; the door is to exploit that exactness rather than relax
it. The obstruction analysis (quantified in
[[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]], whose evidence and
prose carry the identities) shows where counting arguments leak: a size
cutoff truncates rotation windows mid-period, and the truncated tail's
residues depend on phase data that lives one 3-adic level up -- v_0 mod 3^h
needs u mod 3^{h+1}, and types refine one level per odd step, so the tower
never closes at a finite level. The doctrine this door records: **an exact
system must carry the phase as a coordinate** -- both the 3-adic phase
(c_0, one level up per generation) and the size phase (the fractional part
of log_2((3x+1)/u), a perturbed irrational rotation by log_2 3) -- rather
than bounding either away.

**Recorded approach: the substitution presentation.** The one concrete
recipe on record for making the tower self-similar consumes this claim's
child-chain law v_{t+1} = 4 v_t + 1 directly: pull every child-level
affine cut back through v = (2^m u - 1)/3 and seek a single fixed affine
substitution S with cuts(g+1) = S(cuts(g)) -- generation-(g+1) data as one
substitution applied to generation-g data (the candidate S rescales the
2-power, deepens the 3-power, and adjoins one new additive term per
generation). If such a presentation lands, the phase tower becomes a
substitution-dynamical exactness statement -- the shape an exact-cover
endgame wants. The cut-level substitution identity is proved in general
(L163(a): one new additive term and one 3-power per generation), so what
remains is the self-similar presentation of the whole filtration. Kill
test: transition-stability of the finite truncations at the next
generation. Its first stage is decided negatively (L163(b): the
one-generation-exact state sigma_1 is not two-generation determining);
whether any fixed truncation is transition-stable is open. Sign
discipline at every rung: these cuts are deciders, and the additive term
is exactly the inverse map's -1 -- any schema-grade claim built from
them must state in one sentence where that -1 is consumed, or it dies on
the 3n-1 falsifier.

**What would close it.** Either the substitution presentation proved
rung-by-rung (the tower made self-similar), or a proof that no finitely
presented exact system carries the phase (which would wall this door and
sharpen the obstruction into a theorem about the whole method class).
Neither exists; nothing is wrong with the door -- it is open, and the
heavy lifting (the g -> g+1 induction) has only its first rung derived
elsewhere (the boundary-consumption transition-system line, L133/L163 in
the ledger), beside the general substitution identity of L163(a).
