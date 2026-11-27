---
name: theory/g1_tower/L10781_integer_mean_unit_toll_cycles
desc: |
  An integer mean valuation in a positive unit-toll cycle forces the constant bank-one cycle.
tags: []
sources: []
id: L10781
statement: |
  Let Q>1 be an odd integer, s in {-1,1}, and let positive integers m_i and integers K_i>=1 satisfy 2^K_i m_(i+1)=Qm_i+s cyclically. If c=(sum_i K_i)/t is an integer, then all m_i=1, all K_i=c and 2^c=Q+s. For Q=3^d, the native cases are only d=1,c=2; the negative cases are d=1,c=1 and d=2,c=3. For Q=5^d with s=1 there is no such cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T06:23:12Z
---

# theory/g1_tower/L10781_integer_mean_unit_toll_cycles

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10781_integer_mean_unit_toll_cycles/_proof|_proof]]: An integer mean valuation in a positive unit-toll cycle forces the constant bank-one cycle.

***

An integer mean valuation in a positive unit-toll cycle forces the constant bank-one cycle.



**Standing.** Author-recorded tier 0. The complete argument is in
[_proof.md](_proof.md). No independent review or Lean verification is claimed.
Finite checks have their declared scopes and do not replace the argument.

**How to verify.** Read the proof, then run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py
~~~

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|shared evidence page specifies the exact inputs, domains and limitations]].

## Roadmap

The stated claim has no remaining mathematical gap at author standing.
The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/coupled_selection|joint arithmetic selection and complete integer return remain open]].
