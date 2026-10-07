---
name: research/models_computation/nonaffine_boundary_empty_l140/doors/boundary_cone_corroboration
desc: |
  Open machine-corroboration program: per-cutoff boundary-only cone
  systems for shape (b) — variables (lambda_k, c_k), constraints
  per refined residue class with corner and slope conditions along
  each realized edge family — would give finite-LP UNSATs with
  Farkas duals for each K, corroborating the theorem-level kill in
  the certificate discipline of L137. Designed but never built; the
  decision does not depend on it.
tags: []
sources: []
status: open
created: 2026-07-23T18:30:00Z
updated: 2026-10-07T21:10:46Z
---

# research/models_computation/nonaffine_boundary_empty_l140/doors/boundary_cone_corroboration

[[research/models_computation/nonaffine_boundary_empty_l140/doors/_index|..]]

***

**Open.** Shape (b)'s kill is theorem-level (per-residue
affinity plus
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]
Corollary S through
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]);
no LP corroborates it, in the way on-disk Farkas duals decide 30
of the 32 cells of the interior grid of
[[theory/models_computation/L137_macro_step_cone/_index|L137]].

**The program.** For each cutoff K (and optional mod-M
refinement), build the boundary-only cone system: variables
(lambda_k, c_k) for k = 0..K; one constraint per refined residue
class mod lcm(2^(K+1), M) encoding phi(n) > phi(T(n)) along each
realized edge family out of that class, split into corner and
slope conditions exactly as in L137's normalization. Each system
should be finite-LP UNSAT over Q; a Farkas dual per K is a
certificate-discipline corroboration of the shape-(b) theorem —
an independent, mechanical witness that would also localize any
proof error to a specific K if one existed.

**Why it stayed open.** The decision does not depend on it: the
theorem covers every K at once, while any LP run covers finitely
many. The program's value is redundancy in the L137 style (two
independent routes to the same UNSAT), plus a concrete artifact a
verifier can re-check without reading the proof. Building it is
mechanical on top of L137's committed encoder conventions; the
work was designed but never executed, and nothing here warrants a
tier.
