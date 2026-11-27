---
name: theory/g1_tower/L10786_extended_repunit_clock_selection
desc: |
  Either repunit factor and either excess parity admit at most one coefficient across a large-depth three-map clock interval.
tags: []
sources: []
id: L10786
statement: |
  In the L10785 interface with q=3, either sign s, either factor epsilon and eta in {0,1}, let d>=max(256,2h) and let I=[a,b] be the nonempty complete signed clock interval with du>k. Every u in I has e>=256, u>d^2, du<5e and W(u)<9721*2^e*(5e)^14. Also M_a>max_I W and M_a>2^e+1. The nested least positive residues c_u=s(2^e-epsilon)*2^(-2e) modulo M_u admit at most the single coefficient c_a anywhere in I. Its divisibility holds exactly through min(b,floor((v3(F_c_a)+k)/d)); its size-admitted clocks form a suffix for s=1 or a prefix for s=-1. Its bank and bit tests and the partner starting bank are independent of u. Every admitted terminal length still needs the full partner decoder. No numerical q=5 conclusion is asserted.
status: proved
tier: 0
depends_on: [L10773, L10785]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:41:49Z
---

# theory/g1_tower/L10786_extended_repunit_clock_selection

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10786_extended_repunit_clock_selection/_proof|_proof]]: Either repunit factor and either excess parity admit at most one coefficient across a large-depth three-map clock interval.

***

Either repunit factor and either excess parity admit at most one coefficient across a large-depth three-map clock interval.

**Dependency roles.** [[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773 supplies the logarithmic clock separation and period bound]]; [[theory/g1_tower/L10785_parity_repunit_interface/_index|L10785 supplies the coefficient endpoint and common partner bank]].

**Standing.** Author-recorded tier 0. The complete argument is in
[_proof.md](_proof.md). No independent review or Lean verification is claimed.
Finite identity checks support the stated scopes and do not prove an infinite
statement by enumeration.

**How to verify.** Read the proof and run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py --lifts-only
~~~

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|evidence page specifies the finite domains and controls]].

## Roadmap

The stated claim has no remaining mathematical gap at author standing.
The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/primary_lifts|primary selection and distinct-factor construction]]
remain open at simultaneous arithmetic admission and the separate full return.
