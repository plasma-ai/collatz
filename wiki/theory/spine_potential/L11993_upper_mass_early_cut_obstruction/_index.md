---
name: theory/spine_potential/L11993_upper_mass_early_cut_obstruction
desc: "Even complete Green upper-mass information cannot close the separate scalar support certificates at the specified early cuts."
tags: []
sources: []
id: L11993
statement: |
  Use the guarded source sets A_M(N), O_M(N), weights q_M(N), and shared terminal identity of L11979 and L11985. At N=615 and every integer h in {12,...,20}, let Z_h be the union of actual h-step endpoints of all comparator originals and B_h={u:0<=u_z<=g(z) for z in Z_h}. Put R_(M,h)(u)=q_M 3^M [sum_(x in A_M)(H_h(x)+f_h(x)u_(T^h x))]/[sum_(x in O_M)(H_h(x)+f_h(x)u_(T^h x))]. All g(z) for this finite set are finite, and sum_(M=1..8) sup_(u in B_h) R_(M,h)(u)>27/20. Hence no allowances of total at most27/20 dominate all eight rows on B_h, or on any set defined solely by nonnegative linear upper bounds valid at the complete vector g restricted to Z_h.
status: proved
tier: 0
depends_on: ["L11979", "L11985"]
created: 2026-10-29T15:01:32Z
updated: 2026-10-29T15:13:35Z
---

# theory/spine_potential/L11993_upper_mass_early_cut_obstruction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11993_upper_mass_early_cut_obstruction/_proof|_proof]]: Complete author argument for L11993 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal
verification is claimed.

The [[theory/spine_potential/L11993_upper_mass_early_cut_obstruction/_proof|complete author argument]]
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
