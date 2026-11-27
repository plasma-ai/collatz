---
name: theory/models_computation/burst_compression/L4486_terminal_block_parity
title: "A cofinal terminal-block parity class"
desc: "Convex Toeplitz minors identify the exact first-tail character at orders divisible by three."
tags: []
sources: []
id: L4486
statement: |
  Use the binary series, u_h and m_i of L4485. Let n>=3 be divisible by 3,
  b=ceil(n/2), c=n-b+1, h=1-c and S={c,...,2n}. The saturated lattice
  Lambda={r in Z^(2n+1): supp(r) is contained in S, m_1(r)=...=m_n(r)=0}
  has rank b. Set a(r)=min_{r_k!=0}(v_2(r_k)+3u_{n+1-k}),
  alpha=min_{r in Lambda nonzero} a(r), and
  beta=min_{r in Lambda, m_{n+1}(r)!=0}v_2(m_{n+1}(r)).
  Then alpha=beta=3u_h. The character r -> r_{c+n} mod 2 is nonzero on Lambda;
  v_2(m_{n+1}(r))=beta exactly when r_{c+n} is odd.
  Every such odd vector has a(r)=beta, zero cancellation excess, and a nonzero
  entire two-adic remainder Q_r(z)F(z)-P_r(z). No height bound for the odd class is asserted.
status: proved
tier: 0
depends_on: ["L4485"]
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# A cofinal terminal-block parity class

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4486_terminal_block_parity/_proof|_proof]]: Convex Toeplitz minors identify the exact first-tail character at orders divisible by three.

***

**Statement.** Use the binary series, u_h and m_i of L4485. Let n>=3 be divisible by 3, b=ceil(n/2), c=n-b+1, h=1-c and S={c,...,2n}. The saturated lattice Lambda={r in Z^(2n+1): supp(r) is contained in S, m_1(r)=...=m_n(r)=0} has rank b. Set a(r)=min_{r_k!=0}(v_2(r_k)+3u_{n+1-k}), alpha=min_{r in Lambda nonzero} a(r), and beta=min_{r in Lambda, m_{n+1}(r)!=0}v_2(m_{n+1}(r)). Then alpha=beta=3u_h. The character r -> r_{c+n} mod 2 is nonzero on Lambda; v_2(m_{n+1}(r))=beta exactly when r_{c+n} is odd. Every such odd vector has a(r)=beta, zero cancellation excess, and a nonzero entire two-adic remainder Q_r(z)F(z)-P_r(z). No height bound for the odd class is asserted.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification.

The [complete argument](_proof.md) states the scope and limitations. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/terminal_blocks/evidence/_index|The exact evidence]] rechecks finite instances; it does not establish a cofinal supplier.

## Roadmap

This settles local nonvanishing on a fixed parity class. [[theory/models_computation/burst_compression/L4490_cofinal_dual_parity_price/_index|The cofinal height of this class is isolated by a dual lower bound]]; local nonemptiness alone gives no such bound.
