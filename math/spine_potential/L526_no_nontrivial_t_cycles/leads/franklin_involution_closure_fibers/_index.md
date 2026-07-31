---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/franklin_involution_closure_fibers
desc: |
  Open lead (wild-card lane): a Franklin-style sign-reversing
  involution on enriched closure fibers targeting N_0 = 0 by the
  pentagonal mechanism. The necklace-local instantiation is exactly
  falsified: every necklace size divides the odd corner A, so any
  necklace-preserving involution has a fixed point — at the twin AND
  at the forward corner alike. Any surviving version must mix
  necklaces or carry signed states whose orientation consumes the +1.
tags: []
sources: []
status: open
created: 2026-07-31T15:05:00Z
updated: 2026-07-31T15:12:48Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/franklin_involution_closure_fibers

[[spine_potential/L526_no_nontrivial_t_cycles/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/franklin_involution_closure_fibers/evidence/_index|evidence/]]: The necklace-local involution probe: exhausts forward toy fibers,
the inhabited twins, and the (K,K) family to A <= 21, decomposes
every fiber into necklaces, and confirms the odd-necklace
fixed-point obstruction. Exit 0 = green.

***

**Status: open.** Tier-0 throughout. The idea (wild-card lane, kept by
doctrine): count closure words by a signed statistic and kill the count
N_0 at the distinguished phase with a sign-reversing involution, the
way Franklin's involution proves the pentagonal number theorem — the
sign IS the instrument.

## The exact structural constraint (evidence/, re-run from this location)

The cheapest instantiation — a necklace-local involution, pairing
within rotation orbits of raw cycle words — is exactly falsified
(`evidence/probe.py --max-A 21`, `evidence/run.log`, formulation in
`evidence/formulation.md`): exhaustion of the forward toy fibers
(5,8), (8,13), (13,21), the twins (2,3), (7,11), and the L371(iii)
family (K,K) for K <= 10 (fixtures read live; L371 tier 1, L2 tier 2)
shows every inhabited fiber decomposes into necklaces of size dividing
the period, and an involution on an odd necklace has a fixed point.
The same arithmetic kills the mechanism at the actual forward corner:
every necklace size divides the odd A = 325919355854421968365, so any
hypothetical nonempty corner necklace is odd and necklace-locality
forces a fixed point — the obstruction is independent of the sign of
2^A - 3^K, so this shape cannot consume the forward orientation at
all.

## What survives, exactly

The falsification is of necklace-locality, not of the Franklin-class
idea: an involution mixing distinct necklaces, or acting on fibers
ENRICHED with additional signed states, is untouched by the probe.
The constraint the kill leaves behind is sharp and binding for any
re-entry: the involution must either pair across necklaces or carry
extra state, and its failure on inhabited twin fibers must come from a
named structural asymmetry that the forward corner lacks — the
twin-fiber failure duty, which the necklace-local version answered for
the wrong reason (odd cardinality, shared by both signs). The toy
exhaustion also does not prove forward fibers empty beyond A <= 21.

## Lens, twin, fences

Sign-site: the signed statistic itself — but the probed version's sign
site did not consume the +1 (the fixed-point obstruction is
orientation-blind, recorded above), which is exactly what a surviving
enrichment must repair. Twin: the duty is structural — visible fixed
points on the inhabited twin fibers (2,3) and (7,11). No L5/L118/L167
conclusion attempted; no carry form, cover, or translation-invariant
summary constructed (all three pre-filter gates unengaged).
