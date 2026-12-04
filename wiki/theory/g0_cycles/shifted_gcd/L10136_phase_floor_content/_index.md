---
name: theory/g0_cycles/shifted_gcd/L10136_phase_floor_content
title: "L10136: Phase floors bound the shifted gcd by every cycle value"
desc: "G/(2q) divides every phase-normalized value (x_j+1)/(2^(a_j+1)3^(b_j)); a failure must be high; its real rows and the stated phase lower bounds alone admit high words."
tags: []
sources: []
id: "L10136"
statement: "Let a positive rational 3x+1 cycle have word (e_0,...,e_(m-1)) with D=2^E-3^m>0, H=gcd(e_j-1)>=1, M=2^H-1, reduced form x_j=n_j/q and G=gcd_j(n_j+q). For each phase j let a_j and b_j be the numbers of consecutive letters equal to one beginning and ending at j, and put Y_j=(x_j+1)/(2^(a_j+1)*3^(b_j)). Then Y_j=(M/d)*w_j with w_j=U_j/(2^(a_j)*3^(b_j)) a positive integer, where U_j and d are the ordinary values and normalized denominator of L2731. Hence G/(2q)<=min_j Y_j, with equality exactly when some w_j=1. For every alphabet gcd_j(w_j)=1, so G/(2q) is the rational gcd of the Y_j. In the alphabet {1,H+1}, Y_j is constant along each coast 1^(g-1),(H+1). Consequently a failure of L2730 (d<M) forces H>=2 and is high: min_j Y_j>=M/(M-2). Conversely, for a high word with c=min_j Y_j and any odd d' with M/c<=d'<=M-2, the real values d'*(x_j+1)/(2M) satisfy every adjacent row with intercept d', positivity and every phase floor; so the real rows and these particular lower bounds alone cannot exclude a high word. This does not restrict stronger residue-dependent or adaptive floors. In the alphabet {1,H+1} with coast lengths g_i, a failure also satisfies E*ln2-m*ln3<=sum_i -ln(1-(M-2)/2^(H+g_i)). No exclusion of high words is asserted."
status: proved
tier: 0
depends_on: ["L2731"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# L10136: Phase floors bound the shifted gcd by every cycle value

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10136_phase_floor_content/_proof|_proof]]: Content identity, equality cases, coverage criterion high-word relaxation and the near-critical inequality.

[[theory/g0_cycles/shifted_gcd/L10136_phase_floor_content/evidence/_index|evidence/]]: Checks the identity, equality cases, coast constancy, coverage and relaxation on the q5, q13, q47, six-coast and five-coast controls, the nonclosed (3,5) prefix, exhaustive small binary domains at H=2,3,4 and listed general-alphabet high words.

***

The [proof](_proof.md) retains the complete argument.

The bound is attained: the q5, q13 and q47 cycles have a phase with w_j=1 and ratios 3/5, 7/13 and 7/47. The H=3 six-coast word (3,3,3,7,7,7), which admits no one-big rotation cover and has expanding coasts, has M/min_j Y_j=5814141893539/46048194487>5 and is therefore covered; it remains an existing rational cycle. A cycle in cell (3,5) through the realizable segment 32,48,72,108,162,243 would have cofactor one there and would attain equality with G/(2q)=7/5, so the bound excludes no such cycle.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|The normalization]] supplies the ordinary values U_j, the identity x_j=2M*U_j/d-1 and G/(2q)=M/d.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is asserted. The finite checks do not establish the general statement without the proof.

**How to verify.** Read the proof and run the [local evidence](evidence/_index.md) from the repository root.

## Roadmap

The stated result is complete at this standing. What remains of the target is exactly the high words, where the closing divisor gcd(D,N)<=D/M must be shown by arithmetic; the H=2 slice of that class contains every nontrivial integer cycle with all exponents odd.
