---
name: theory/spine_potential/L11992_capped_residue_price_barrier
desc: "A moving all-odd atom makes the capped homogeneous residue upper-price transfer unbounded."
tags: []
sources: []
id: L11992
statement: |
  Let rho>1, theta>0, alpha=theta log_3 rho<=1, D(K)=floor(theta K log_3 2), and P_K=2^K rho^(-D(K)). For each positive odd M put x_M=2^M-1, y_M=(3^M-1)/2, K_M=floor(log_2 x_M), and J_M=floor(log_2 y_M). A terminal vector supported only at y_M with value P_(J_M) satisfies every nonnegative ball upper bound sum_(z in B_J,z=r mod3^j)u_z<=2^J rho^(-j) for 0<=j<=D(J). Nevertheless a b^M P_(J_M)/P_(K_M) tends to infinity through odd M, where a=2^(-1/4), b=(3/2)^(1/4). Thus this positive upper-price relaxation does not close the actual R_M block transfer. If alpha>1, the same ball bounds cannot hold for H_1(z)=1 at every positive integer with any fixed common multiplicative constant.
status: proved
tier: 0
depends_on: ["L11979"]
created: 2026-10-29T15:01:32Z
updated: 2026-10-29T15:13:35Z
---

# theory/spine_potential/L11992_capped_residue_price_barrier

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11992_capped_residue_price_barrier/_proof|_proof]]: Complete author argument for L11992 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal
verification is claimed.

The [[theory/spine_potential/L11992_capped_residue_price_barrier/_proof|complete author argument]]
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
