---
name: theory/spine_potential/L11994_compulsory_prefix_terminal_packet
desc: "Mandatory comparator prefixes give an exact translated support rule and a finite complete signed certificate."
tags: []
sources: []
id: L11994
statement: |
  For the shared terminal coefficients A_M,D_M,alpha_M(z),d_M(z) of L11985, set c_z=alpha_M(z)-eta d_M(z). If ell_z<=u_z<=U_z on a finite terminal set, the support value of A_M-eta D_M+sum c_z u_z is A_M-eta D_M+sum c_z ell_z+sum (U_z-ell_z)max(c_z,0). For a partition into groups I with u_z>=ell_z and sum_(z in I)u_z<=P_I, where sum_(z in I)ell_z<=P_I, the last sum is replaced by sum_I(P_I-sum_(z in I)ell_z)max(0,max_(z in I)c_z). For the actual N=615 packet, h=88,L=16, ell_z=H_16(z), U_z=g(z), and eta_(1..8)=(62739,28886,17621,9637,6907,6088,1984,525)/100000 make all eight singleton-box support values negative. Every earlier clock1<=m<104 has S_m(615)<27/20. The only positive nonbase signed terminal direction is z=4616 in row M=1; its full Green price is finite and is paid by three even steps to577.
status: proved
tier: 0
depends_on: ["L11979", "L11985"]
created: 2026-10-29T15:01:32Z
updated: 2026-10-29T15:13:35Z
---

# theory/spine_potential/L11994_compulsory_prefix_terminal_packet

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11994_compulsory_prefix_terminal_packet/_proof|_proof]]: Complete author argument for L11994 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal
verification is claimed.

The [[theory/spine_potential/L11994_compulsory_prefix_terminal_packet/_proof|complete author argument]]
states the exact hypotheses and limitations. The
[[research/spine_potential/late_source_green/terminal_prefixes/_index|terminal-prefix Green sketch]]
explains its role in the conditional attack on L529.

**How to verify.** Read the proof and
[[research/spine_potential/late_source_green/terminal_prefixes/evidence/_index|the executable scope]].
The shared exact entry point is:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/terminal_prefixes/evidence/main.py
```

## Roadmap

The stated conditional or finite scope is resolved at author standing.
The uniform terminal-price supplier remains open. No quantitative converse,
original fixed-v norm bound, or weaker-keystone classification is asserted.
