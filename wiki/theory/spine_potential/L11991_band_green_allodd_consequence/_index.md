---
name: theory/spine_potential/L11991_band_green_allodd_consequence
desc: "A uniform unweighted band Green bound forces a quantitative bound on the actual all-odd image family."
tags: []
sources: []
id: L11991
statement: |
  For the positive shortcut Collatz map let g(x)=sum_(t>=0)(3^o_t(x)/2^t)^(1/4), a=2^(-1/4), b=(3/2)^(1/4), and B_K=[2^K,2^(K+1)) intersect Z. If sum_(x in B_K)g(x)<=C 2^K for every integer K>=0, then for every positive odd y and 1<=M<=v3(2y+1), g(y)<=(C/a)[2/(3b)]^M(2y+1). In particular, for every positive odd M, g((3^M-1)/2)<=(C/a)(2/b)^M.
status: proved
tier: 0
depends_on: ["L11979"]
created: 2026-10-29T15:01:32Z
updated: 2026-10-29T15:13:35Z
---

# theory/spine_potential/L11991_band_green_allodd_consequence

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11991_band_green_allodd_consequence/_proof|_proof]]: Complete author argument for L11991 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal
verification is claimed.

The [[theory/spine_potential/L11991_band_green_allodd_consequence/_proof|complete author argument]]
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
