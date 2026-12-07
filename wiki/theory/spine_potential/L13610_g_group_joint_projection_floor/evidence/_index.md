---
name: theory/spine_potential/L13610_g_group_joint_projection_floor/evidence
desc: |
  133-bit flint.arb certification of Floor_(2m)(2/5) for m = 1..4,
  L*(2/5), and the unique root a_inf* in (0.4309109161, 0.4309109162),
  plus exact finite enumeration of fixed-scale dispersion at u = 12,
  m = 3.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/spine_potential/L13610_g_group_joint_projection_floor/evidence

[[theory/spine_potential/L13610_g_group_joint_projection_floor/_index|..]]

[[theory/spine_potential/L13610_g_group_joint_projection_floor/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs 40-digit (~133-bit)
certified `flint.arb` ball arithmetic and exact integer enumeration:

1. Certifies `Floor_2(2/5) in (0.555421300378, 0.555421300379)`,
   `L*(2/5) in (1.925702167, 1.925702168)`,
   `Floor_4(2/5) in (0.569134237281, 0.569134237282)`,
   `Floor_6(2/5) in (0.572220813553, 0.572220813554)`,
   `Floor_8(2/5) in (0.573543631955, 0.573543631956)`, and strict
   monotonicity `1/2 < Floor_2 < Floor_4 < Floor_6 < Floor_8 < s*`.
2. Certifies `(5 - 4 p_0) H_2(p_0) > 2.352 > 2` on `[0, 2p_0 - 1]` and
   brackets the unique root `a_inf*` of `(3 - 2a) H_2(q_a) = 2` strictly
   inside `(0.4309109161, 0.4309109162)`.
3. Performs exact enumeration of all `2^12` residue classes for
   `u = 12, m = 3` fixed-`1` placements, confirming exact difference
   counts `255 -> 741 -> 1295 -> 1353` and `k = 2` norm drops.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L13610_g_group_joint_projection_floor/evidence/main.py
```
