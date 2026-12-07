---
name: theory/g2_divergence/L13597_tame_depth_phase_transition/evidence
desc: |
  Exact integer checks for L13597: B = 1 tame-depth trapping on positive
  orbits with depth-greater-than-1 prefixes, B = 2 escape control, and
  exact-integer 8-epoch verification of the B = 2 countermodel w*
  (6 epochs under --quick).
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:33:28Z
---

# theory/g2_divergence/L13597_tame_depth_phase_transition/evidence

[[theory/g2_divergence/L13597_tame_depth_phase_transition/_index|..]]

[[theory/g2_divergence/L13597_tame_depth_phase_transition/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13597_tame_depth_phase_transition/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13597_tame_depth_phase_transition/evidence/main.py --quick
```

## What is checked

Using exact integer arithmetic (zero floating point, computing
`ceil(O log_2 3) = (3**O).bit_length()` for `O >= 1`), [main.py](main.py)
verifies:

- **Clause (a) trapping on real orbits:** for `n in {3, 11, 12, 23, 21}`
  (each having a nontrivial depth-greater-than-1 prefix before `t_1`),
  verifies the hypothesis `a_t <= 1` on `T_(0,W) cap [t_0, inf)`, traces
  the inductive sequence `(s_k)`, checks that every odd time `t >= t_1`
  lies in `T_(0,W)`, checks `a_t <= 1` on the whole tail, and verifies
  reach-1.
- **Depth-2 escape mutation control:** verifies that allowing `110`
  blocks on `0 (110)^10` strictly escapes `T_(0,0)`.
- **Clause (b) countermodel `w^*`:** constructs an exact 8-epoch prefix
  `W_1 ... W_8` (`6001` bits; 6-epoch `3515` bits under `--quick`) and
  checks on epochs `1..7` against epoch `8` (`1..5` against epoch `6`
  under `--quick`): `z_m in T_(0,0)` with `H(z_m) in [-2, -1]`,
  `H(t) > m` on `[u_m, t_(m+1))`, `a_t <= 2` and `B_t < B_(u_m)` on
  `[t_m, u_m)`, strictly decreasing chain `B_(u_1) > B_(p_1) > ...`,
  depth-1 anchor `p_m`, `B_t < B_(p_m)` for all later `t`, and exact
  clearance `Q_(p_m) = 4 <= 5`.

## What is not checked

Finite-prefix verification of `w^*` checks the first 7 epochs against
epoch 8; the infinite-horizon inequalities for all `m >= 1` are
established by the written proof.
