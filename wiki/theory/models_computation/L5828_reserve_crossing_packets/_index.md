---
name: theory/models_computation/L5828_reserve_crossing_packets
desc: "Actual unit digits beyond the negative reserve give infinite packet captures that full cycle saturation provably discards."
tags: []
sources: []
id: L5828
statement: |
  For n=q*8^r-3 and x=q*9^r-3=S^(2r)(n), let K=2r+1.
  If q=12 and r=816 mod1458,r>=816, the inverse word
  (UV)^(r-2) PVPPUVVV V^8 at x gives m=(16384n-1251)/19683<n.
  It uses K+8 divisions. Every word that first forces (UV)^r and then
  uses at most nine further divisions has endpoint larger than m.
  If q=60 and r=147 mod13122,r>=147, the word
  (UV)^(r-5) PVVPUPVUUVUVVU V^10 gives
  m=(131072n+34821)/177147<n and uses K+10 divisions.
  Every word that first forces (UV)^r and then uses at most eleven
  further divisions has endpoint larger than m. There is no P-depth
  restriction in either comparison. At r=816 in the first family and
  r=147 in the second, forcing even one more UV pair than displayed
  loses the attained complete minimum.
status: proved
tier: 0
depends_on: [L5824, L5822]
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:12:19Z
---

# theory/models_computation/L5828_reserve_crossing_packets

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5828_reserve_crossing_packets/_proof|_proof]]: Exact rare ternary guards, literal capture formulas, and complete slope exclusions against saturated continuations.

[[theory/models_computation/L5828_reserve_crossing_packets/evidence/_index|evidence/]]: Complete finite slope exclusions and guarded replays of rare reserve-crossing packet captures.

***

The [[theory/models_computation/L5827_reserve_boundary_window/_index|complete boundary window]]
retains these off-cycle heads. Their additional V tails use actual ternary
unit digits after the shadow reserve has been consumed. Thus they lie outside
the two reset classes excluded by
[[theory/models_computation/L5826_two_center_capture_obstruction/_index|the all-depth reset obstruction]].

The proof uses the normalized-offset bound of
[[theory/models_computation/L5824_negative_reserve_minima/_index|the negative reserve theorem]]
to turn complete finite slope exclusions into uniform endpoint exclusions.
The sharp finite comparisons use
[[theory/models_computation/L5822_ranked_inverse_budget/_index|complete inverse minima]].
No universal selector of these residue classes is asserted.

## Standing and evidence

Author-recorded proof, tier 0. No independent review or formal verification
is claimed. Run the retained exact checks from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5828_reserve_crossing_packets/evidence/main.py
```

## Roadmap

The stated local result has no remaining author proof gap. The
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|recursive capture sketch]]
still lacks universal forward-meeting selection and an outer termination measure.
