---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/franklin_involution_closure_fibers
desc: |
  Open lead (wild-card lane): a Franklin-style sign-reversing
  involution on enriched closure fibers targeting N_0 = 0 by the
  pentagonal mechanism. The necklace-local instantiation is
  falsified: every necklace size divides the odd corner A, so any
  necklace-preserving involution has a fixed point. The cheapest
  cross-necklace form, dihedral reflection, falls through A <= 18.
  Any survivor must construct an enriched state space mixing
  necklaces, its signed orientation consuming the +1.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T15:05:00Z
updated: 2026-10-07T21:14:34Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/franklin_involution_closure_fibers

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/franklin_involution_closure_fibers/evidence/_index|evidence/]]: Two exact probes. probe.py (necklace-local): exhausts forward toy
fibers, the inhabited twins, and the (K,K) family to A <= 21,
decomposes every fiber into necklaces, and confirms the odd-necklace
fixed-point obstruction. cross_necklace_probe.py (dihedral
reflection): exhausts all 171 cells with A <= 18, finds no fiber
with two necklaces, and shows reflection is not a closure symmetry
on the inhabited twin. Both exit 0 = green.

***

**Status: open.** Tier-0 throughout. The idea (wild-card lane, kept by
doctrine): count closure words by a signed statistic and kill the count
N_0 at the distinguished phase with a sign-reversing involution, the
way Franklin's involution proves the pentagonal number theorem — the
sign IS the instrument.

## The exact structural constraint (evidence/, re-run from this location)

The cheapest instantiation — a necklace-local involution, pairing
within rotation orbits of raw cycle words — is exactly falsified
(`evidence/probe.py --max-A 21`, `evidence/assets/closure_fibers.json`, formulation in
`evidence/formulation.md`): exhaustion of the forward toy fibers
(5,8), (8,13), (13,21), the twins (2,3), (7,11), and the L371(iii)
family (K,K) for K <= 10 (fixtures read live; L371 tier 0, L2 tier 1)
shows every inhabited fiber decomposes into necklaces of size dividing
the period, and an involution on an odd necklace has a fixed point.
The same arithmetic kills the mechanism at the actual forward corner:
every necklace size divides the odd A = 325919355854421968365, so any
hypothetical nonempty corner necklace is odd and necklace-locality
forces a fixed point — the obstruction is independent of the sign of
2^A - 3^K, so this shape cannot consume the forward orientation at
all.

## The cross-necklace instantiation is also falsified

The cheapest canonical cross-necklace pairing — dihedral reflection
[w] -> [reverse(w)] between rotation orbits — fails on the same
battery, extended exhaustively to every cell with A <= 18 (171 cells;
`evidence/cross_necklace_probe.py --max-A 18`,
`evidence/assets/cross_necklace_census.json`). Two independent obstructions:
(i) NO scanned closure fiber contains two necklaces, so a raw
cross-necklace pairing has no state space to act on at small scale;
(ii) reflection is not a closure symmetry — on the inhabited (2,3) and
(K,K) controls it fixes the sole necklace, and on the inhabited (7,11)
twin it sends the sole closure necklace OUT of the fiber (the escaping
source and reflected canonical words are in the log). The twin duty
thus fails for two incompatible generic reasons — fixed necklace or
loss of closure — naming no structural asymmetry, and the putative
sign never reaches the +1 carry orientation.

## What survives, exactly

The falsifications are of necklace-locality and of raw cross-necklace
reflection, not of the Franklin-class idea: an involution acting on
fibers ENRICHED with additional signed states remains untouched. The
constraint the kills leave behind is sharp and binding for any
re-entry, now in two parts: the mechanism must first CONSTRUCT an
enriched state space (raw necklaces provide none through A <= 18 —
inhabited fibers are single necklaces), and its failure on inhabited
twin fibers must come from a named structural asymmetry that the
forward corner lacks — the twin-fiber failure duty, which the
necklace-local version answered for the wrong reason (odd cardinality,
shared by both signs) and the reflection version answered for two
generic ones. The toy exhaustions say nothing about forward fibers
outside the cells they enumerate (the three forward cells (5,8),
(8,13), (13,21) necklace-local; every cell with A <= 18
cross-necklace).

## Lens, twin, fences

Sign-site: the signed statistic itself — but the probed version's sign
site did not consume the +1 (the fixed-point obstruction is
orientation-blind, recorded above), which is exactly what a surviving
enrichment must repair. Twin: the duty is structural — visible fixed
points on the inhabited twin fibers (2,3) and (7,11). No L5/L118/L167
conclusion attempted; no carry form, cover, or translation-invariant
summary constructed (all three pre-filter gates unengaged).
