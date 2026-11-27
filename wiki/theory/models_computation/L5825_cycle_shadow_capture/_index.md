---
name: theory/models_computation/L5825_cycle_shadow_capture
desc: "Guarded cycle-head transfers capture infinite packet families and a fixed delayed-stem family below their original indices."
tags: []
sources: []
id: L5825
statement: |
  Let n=q*8^r-3, q>0 with q=4 mod8, r>=1, and x=q*9^r-3=S^(2r)(n).
  Let f be a literal forward word at x, with counts a_f,b_f, and let G be
  a guarded inverse word at the dyadic shadow f(-3), ending at -3, with
  counts a_G,b_G. If K=2r+v3(q)+a_f-a_G>=0, put
  d=floor((v3(q)+a_f-a_G)/2). Then G followed by (UV)^(r+d)
  gives an integer endpoint m with
  (m+3)/(n+3)=2^(b_G-b_f+3d)*3^(a_f-a_G-2d).
  When this ratio is less than one, m is a genuine smaller co-orbit endpoint.
  In particular: q=60,r=4 mod32 captures 15*8^r-3;
  q=12,r=1 mod8 captures 8^(r+1)-3; and q=12,r=0 mod128,r>=128
  captures 3*8^r-3. For q=199740 and r=4 mod288,r>=4, the positive
  integer A=(64q*8^r-237)/81 has the same packet after the prefix oouu
  and captures (q/4)*8^r-3<A.
status: proved
tier: 0
depends_on: [L5824]
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:12:19Z
---

# theory/models_computation/L5825_cycle_shadow_capture

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5825_cycle_shadow_capture/_proof|_proof]]: Exact shadow transfer, symbolic guards, and original-threshold comparisons for four uniform productions.

[[theory/models_computation/L5825_cycle_shadow_capture/evidence/_index|evidence/]]: Literal packet, symbolic-cylinder, delayed-stem and native-basin checks with exact integer endpoints.

***

These productions use the zero-charge cycle isolated by the
[[theory/models_computation/L5824_negative_reserve_minima/_index|negative reserve theorem]].
The dyadic head preserves the actual integer guards through the available
ternary reserve, and the growing cycle tail has a decreasing repetition count.
Each construction preserves the original threshold, including the delayed stem.

The families leave a complement. The
[[theory/models_computation/L5826_two_center_capture_obstruction/_index|two-center obstruction]]
shows that adding this cycle to the -1 reset cannot by itself cover every
positive original.

## Standing and evidence

Author-recorded proof, tier 0. No independent review or formal verification
is claimed. Run the retained exact checks from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5825_cycle_shadow_capture/evidence/main.py
```

## Roadmap

The stated local result has no remaining author proof gap. The
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|recursive capture sketch]]
still lacks universal forward-meeting selection and an outer termination measure.
