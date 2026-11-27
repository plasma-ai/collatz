---
name: theory/g1_tower/L10782_critical_repunit_recurrence
desc: |
  The repunit coefficient has an exact square coordinate, nonuniform residue image, and logarithmic precision under exponent-period lifts.
tags: []
sources: []
id: L10782
statement: |
  For s in {-1,1}, a_e=s(2^e+(-1)^e)/2^(2e+1), z_e=(-2)^(-e), and delta_e=s(-1)^e, one has delta_e a_e=(z_e+z_e^2)/2. For e>=2, v3(1+2z_e)=1+v3(e-1). At fixed parity and modulus 3^n, n>=2, the normalized residues are exactly (9y^2-1)/8 modulo 3^n; their density among all residues tends to 1/24. If e>=2 and j>v3(e-1), then v3(a_(e+2*3^j)-a_e)=2+j+v3(e-1); at e=1 the value is 2+2j for j>=0. These inherited digits grow only logarithmically in the new exponent, whereas any native preferred-repunit clock at exponent f needs du-k>2f log_3(2)-1-log_3(f).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T06:23:12Z
---

# theory/g1_tower/L10782_critical_repunit_recurrence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10782_critical_repunit_recurrence/_proof|_proof]]: The repunit coefficient has an exact square coordinate, nonuniform residue image, and logarithmic precision under exponent-period lifts.

***

The repunit coefficient has an exact square coordinate, nonuniform residue image, and logarithmic precision under exponent-period lifts.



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
