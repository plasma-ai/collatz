---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/signed_schreier_geometry/evidence
desc: |
  Machine evidence for the signed Schreier geometry lead: the
  complete residue-class replay of Kohl's identities, the
  orbit/component correspondence checks, ball and descent profiles
  for G_T and G_5, the negative BFS control, the orbit-count
  corollary, and the descent-depth/stopping-time comparison.
tags: []
sources: []
created: 2026-07-26T09:23:52Z
updated: 2026-07-26T09:40:56Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/signed_schreier_geometry/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/leads/signed_schreier_geometry/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/signed_schreier_geometry/evidence/main.py|main.py]]: Driver
for the two probe legs: the Schreier leg replays Kohl's Proposition 2.1/2.2
identities on residue classes with the orbit/component correspondence, the
Schreier-ball and descent profiles for G_T and G_5, and the negative BFS
control; the descent leg checks the at-least-five-G_T-orbits corollary on Z
and the descent-depth bound d(n) <= 3 sigma_T(s(n)) + 1 against the measured
envelope and hard-seed census. Deterministic, one to three minutes; BFS legs
are evidence only within their stated radii.

Generators: G_T uses
(tau_{0(2),1(2)}, tau_{1(2),2(4)}, tau_{1(4),2(6)}), G_C uses
(tau_{1(2),4(6)}, tau_{1(3),2(6)}, tau_{2(3),4(6)}), and G_5 uses
(tau_{0(2),1(2)}, tau_{1(2),2(4)}, tau_{0(3),2(3)}).

Domain: the class-transposition actions and sign controls run on Z with the
output split by sign, while the transitivity question lives on N_0.

Truncation: the finite searches are radius-12 Schreier balls from seeds
{2,3,5,7,11,25,50,100,199}, radius-16 descent searches on 1 <= n <= 20000,
a radius-16 negative multi-source BFS from -200 <= n <= -1 with a
1,500,000-vertex cap, radius-18 descent searches on 1 <= n <= 4000, and the
radius-16 hard-seed census on that last window, so every BFS statement is
scoped only to those radii and seeds.

Sign-site: c = tau_{1(4),2(6)} is the unique G_T generator coupling moduli 2
and 3, and on n = 1 mod 4 it acts by n -> (3n + 1)/2, where the +1 enters.

Finite-ball limitation: transitivity on N_0 quantifies over infinitely many
sites while a radius-R ball certifies only finitely many memberships, and
non-meeting within radius R never separates two infinite orbits; under the
orbit/component correspondence these ball and descent profiles are
finite-level word statistics, which leg (b) of
[[spine_potential/L526_no_nontrivial_t_cycles/leads/ggt_symbolic_instrument_graves/_index|the
GGT symbolic instrument graves]], via L30 (tier 1), fences as carrying no
Collatz content, so they calibrate G_T against G_5 and the negative controls
and are never a separating invariant.

***

main.py runs both legs (util/schreier_probe.py,
util/descent_probe.py); deterministic, standard library, about one
to three minutes; exit 0 = every exact check passes. The Schreier
leg writes output/results.json.
