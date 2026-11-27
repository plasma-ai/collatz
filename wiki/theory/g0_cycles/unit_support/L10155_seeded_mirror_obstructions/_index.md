---
name: theory/g0_cycles/unit_support/L10155_seeded_mirror_obstructions
desc: |
  Finite integer-minimum classifications certify extremal means in four ordinary control maps and all-length failures of their transported seeded suppliers.
tags: []
sources: []
id: L10155
statement: |
  For the positive odd shortcut map (3n-1)/2^v_2(3n-1), the least
  exponent mean of a nontrivial periodic orbit is 3/2, attained by (5,7).
  For (5n+3)/2^v_2(5n+3), the largest nontrivial periodic mean is 5/2,
  attained by (3,9). For (3n+5)/2^v_2(3n+5), the largest periodic mean
  strictly below 2 is 5/3; for offset 13 it is 8/5. Exact bounded-minimum
  orbit checks establishing these classifications are specified in the proof.
  Consequently any exponent arrangement of t>=1 copies of the respective
  extremizing source word and B>=1 fixed-seed exponents (1,3,2,2 respectively)
  is nonintegral. For each primitive 5n+3 cycle (43,109,137), (53,67,169)
  and (61,77,97), arbitrary arrangements with t source copies and B>=t
  exponent-3 seeds are also nonintegral. No exclusion for all B<t or a
  maximal-mean classification among primitive 5n+3 cycles is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:21:12Z
---

# theory/g0_cycles/unit_support/L10155_seeded_mirror_obstructions

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L10155_seeded_mirror_obstructions/_proof|_proof]]: Integer-minimum bounds and complete finite orbit checks give the stated global extremal-mean controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
checks are retained; no independent review or whole-cycle exclusion is claimed.



**How to verify.** Read the proof and run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L10153_local_pell_screening/evidence/main.py

The shared entry point checks the literal witnesses and the finite domains
declared by its evidence page. It does not assume a complete S-unit list or
invoke an external integral-point theorem.

## Roadmap

The controls refute complete suppliers that transport to them. They do not refute an intermediate identity shared with those maps; [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/seeded_selector_limits|the source-selector analysis retains this distinction]].
