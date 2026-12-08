---
name: theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term
desc: |
  Sharp classification of perfect N-th power odd-run-to-valley and 2-run
  mantissa Collatz transitions across all N >= 2 via L13656, L13649, L13637,
  and L13665: N = 2 infinite Pell family, elementary L13649 for N = 3 and
  N >= 4, and uniform-in-(d_0, G_0, d_1, u, v, N) L13656 ceilings for N >= 7,
  N != 8.
tags: []
sources: []
id: L13695
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13656, L13649, L13637, L13665, L13653).
  For odd z >= 1, put d_0 := v_2(z + 1) >= 1, a_0 := (z + 1)/2^(d_0),
  G_0 := v_2(3^(d_0)*a_0 - 1) >= 1, z_1 := (3^(d_0)*a_0 - 1)/2^(G_0),
  d_1 := v_2(z_1 + 1) >= 1, and a_1 := (z_1 + 1)/2^(d_1). Set
  C_ack := ack(13, 28)*ln 6 + ack(13, 30).
  (a) SHARP CLASSIFICATION OF ODD-RUN-TO-VALLEY N-TH POWER HITS (z, z_1) = (u^N, v^N)
  (u, v >= 1 ODD, N >= 2):
  (a1) N = 2 (unconditional infinite Pell family): Infinitely many odd pairs
  (u_k, v_k) given by 2*v_k + u_k*sqrt(3) = (2 + sqrt(3))^(2*k + 1) satisfy
  d_0 = G_0 = 1 and u_k^2 -> v_k^2.
  (a2) N = 3 and N >= 4 (elementary fixed-slice finiteness via L13649): Writing
  d_0 + G_0 = N*q_2 + r_2 (0 <= r_2 < N) and H_{d_0, r_2} := max(d_0*ln 3, r_2*ln 2),
  at N = 3 L13649 (AllDegrees.Siegel) gives max(ln u, q_2*ln 2 + ln v)
  <= 3^(2^420)*(H_{d_0, r_2} + 1); at N >= 4 L13649 (AllDegrees.Mordell and
  SmoothPlane) gives max(h(u), h(2^(q_2)*v)) <= N^(2^420)*(H_{d_0, r_2} + 1)
  (and <= (15*N)^(2*10^8)*(1 + 3*H_{d_0, r_2}) + (15*N)^(4*10^15)) for all
  rational solutions. On d_0 = 1 (arbitrary G_0 >= 1, N >= 4), L13637 at n = 6
  yields (u*v)^(N/2) < 2^(1 + G_0)*v^N <= tower(3, 162)*(6*u*v)^(8/7),
  explicitly bounding u, v, G_0 for all solutions and explicitly bounding N for
  every nontrivial solution max(u, v) >= 3.
  (a3) N >= 7, N != 8 (uniform-in-(d_0, G_0, u, v, N) breakthrough via L13656):
  With gamma_0 := 3^(3/5)*2^(11/20) = 2.830344... < 3 (ln(3/gamma_0) = 0.058213...
  > 1/18), every nontrivial hit (max(u, v) >= 3) obeys the absolute exponent
  ceiling N <= floor(C_ack / ln(3/gamma_0)), and every hit (N >= 7, N != 8)
  obeys max(N*ln u + d_0*ln 3, N*ln v + (d_0 + G_0)*ln 2) < 1.48*N + C_ack
  (with constants 1.47984... and 1.421629... < 1.48), strictly beyond L13637
  (vacuous when 3^(d_0) - 2^(d_0) is squarefree and 3^(d_0) >> u^N) and L13653
  (blind to wild primes dividing u*v).
  (b) UNIFORM 2-RUN MANTISSA N-TH POWER HITS (a_0, a_1) = (u^N, v^N) (N >= 7,
  N != 8, VIA L13656): With gamma_1 := 3^(7/20)*2 = 2.937801... < 3
  (ln(3/gamma_1) = 0.02095... > 1/49), every nontrivial hit (max(u, v) >= 3)
  on 3^(d_0)*u^N + 2^(G_0) - 2^(G_0 + d_1)*v^N - 1 = 0 obeys
  N <= floor(C_ack / ln(3/gamma_1)), and every hit obeys the 5-variable ceiling
  max(N*ln u + d_0*ln 3, G_0*ln 2, N*ln v + (G_0 + d_1)*ln 2) < 1.47*N + C_ack.
  (c) COMPARISON WITH L13665: On fixed-curve slices, elementary L13649 strictly
  dominates L13665 (ack 16-ack 19); on un-sliced variable-(d_0, G_0, d_1, N)
  4-term surfaces, L13656 (ack 13) strictly dominates both. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13656, L13649, L13637, L13665, L13653, L580, L13499]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term/_proof|_proof]]: Complete proof of L13695: N = 2 infinite Pell family, elementary L13649 and
L13637 bounds for N = 3 and N >= 4, asymmetric signed-remainder minimax
splits for L13656 (N >= 7, N != 8) on odd-run and 2-run mantissa hits, and
dominance comparison with L13665, L13637, and L13653.

[[theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term/evidence/_index|evidence/]]: Verification suite for L13695 checking the N = 2 infinite Pell family,
smooth curve genus invariants, exhaustive exact H_Q(c^-1) <= gamma_0^N and
gamma_1^N sweeps for L13656, OffLines on live orbits, squarefreeness of
3^19 - 2^19, and geometric-mean (uv)^(N/2) < 2^(1+G_0) v^N control.

***

## Significance and scope

`L13656` (`FourTermEquation`, requiring $N \ge 7, N \ne 8$) occupies a unique niche among the provisional statements: 4-term $N$-th power Collatz equations with **arbitrary wild-prime non-$S$-unit variable bases** and **unbounded run/gap exponents**. This card gives the complete $N \ge 2$ classification:

- **Sharp $N = 2$ boundary:** The Pell family $2 v_k + u_k \sqrt{3} = (2 + \sqrt{3})^{2k + 1}$ generates infinitely many odd-square Syracuse transitions $(u_k^2 \mapsto v_k^2)$ with $d_0 = G_0 = 1$.
- **Elementary fixed-slice bounds ($N = 3$ and $N \ge 4$):** `L13649` (`AllDegrees.Siegel`, `AllDegrees.Mordell`, `SmoothPlane`) gives purely elementary bounds without Ackermann towers, strictly dominating `L13665`, while `L13637` handles $d_0 = 1$ across arbitrary $G_0 \ge 1$ via $(u v)^{N/2} < 2^{1 + G_0} v^N$.
- **Uniform-in-$(d_0, G_0, d_1, u, v, N)$ breakthrough ($N \ge 7, N \ne 8$):** Asymmetric signed-remainder splits achieve $\gamma_0 = 3^{3/5} 2^{11/20} = 2.830344\dots < 3$ and $\gamma_1 = 3^{7/20} \cdot 2 = 2.937801\dots < 3$ with automatic `OffLines` and primitive $X$, yielding absolute exponent ceilings and simultaneous 4- and 5-variable bounds strictly outside `L13637` and `L13653`.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation/_index|L13656]], [[theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/_index|L13649]], [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]], [[theory/spine_potential/alpoge_2026_diophantine_statements/L13665_sharp_mordell_conjecture/_index|L13665]], and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] are the provisional statements-only imports compared and deployed across the $N \ge 2$ hierarchy.
- [[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]] and [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499]] supply the 2-run mantissa identity $3^{d_0} a_0 + 2^{G_0} - 2^{G_0 + d_1} a_1 - 1 = 0$.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem**. Depends on the unreleased statements-only imports `L13656`, `L13649`, `L13637`, `L13665`, and `L13653`, treated as proved for conditional research while their proofs remain unreleased.

## Roadmap

- [ ] Upgrade standing if and when proofs for `L13656`, `L13649`, `L13637`, `L13665`, and `L13653` are released and independently verified.
