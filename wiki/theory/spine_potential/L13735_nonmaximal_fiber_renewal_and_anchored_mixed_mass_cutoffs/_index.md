---
name: theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs
desc: |
  Exact-interval mixed-mass cutoff M(17/16, 3.6419, 0.003903321 < 1/256),
  zero-import record-fiber renewal M(17/16, 2.9185, 0.003904732 < 1/256) with
  horizon ceiling 4.532794355834977968..., uniform mod-3^13 single-endpoint
  fiber bound poly(q) 2^(0.615 e), non-maximal p = 2, 3, 4 fiber moments at
  a/b = 1/4, prescribed inside-shell visit cutoffs, anchored z = 8/5 (K = 3),
  critical shell z_* (K = 2), and anchored z = 17/16 (K = 6) cutoffs and
  obstructions.
tags: []
sources: []
id: L13735
statement: |
  Write alpha = log_2(3) = 1.584962500721156181..., and for a real parameter
  z > 1, cutoff H > 0, and loss threshold eta > 0, write M(z, H, eta) for the
  exact-interval mixed-mass property that for all sufficiently large B every
  measurable slice of the Collatz scale-H mixed-mass functional at ratio z has
  total bad-interval mass at most eta.
  (a) [Corpus dual-spectral; L13533, L13537, L13609, L13630-L13632,
  non-effective onset via Corvaja-Zannier (2005)] The mixed-mass cutoff
  M(17/16, 3.6419, 0.003903321) holds with 0.003903321 < 1/256, and the
  six-phase witness at horizon 3.89 is eliminated with total bad mass at most
  0.003706451 < 1/256.
  (b) [Zero-import] By the record-fiber renewal inequality M(s) - F(s), the
  unconditional cutoff M(17/16, 2.9185, 0.003904732) holds with
  0.003904732 < 1/256. Moreover, the record-only method hits a sharp ceiling
  at 364^256 > 2 * 363^256, and the exact actual-interval horizon ceiling is
  (C + 1/256) / log_2(34/33) = 4.532794355834977968..., where C > 0 is the
  unique root of 2^C + (17/16) * (2/3)^C = 17/8.
  (c) [Zero-import] Uniformly over odd moduli q >= 1 and single endpoints,
  fiber counts satisfy poly(q) * 2^(0.615 e) via the certified mod-3^13
  Perron eigenvalue bound 1091958 / 10^6. Non-maximal p = 2, 3, 4 moments at
  a/b = 1/4 through depth d = 9 achieve 1.2263226 against the exact support
  floor 4 - 7 * alpha / 4 = 1.226315623737976.... Prescribed inside-shell
  visit cutoffs hold at 0.11881943 (for z = 8/5) and at 0.41253320,
  0.40983493, and 0.40880588 for the three critical occupation benchmarks
  nu_1 = 5761472256199 / 6250000000000, nu_2 = 0.91963, and nu_3 = 0.91878885.
  (d) [Corpus dual-spectral for (1); zero-import for (2)] (1) M(8/5, 3,
  0.265515) holds. (2) Any marginal-window scheme faces strict obstructions
  > 0.21225 over real orders and > 0.252 across the tested 224-row menu.
  (e) [Corpus dual-spectral for (1)-(2); zero-import for (3)] For anchored
  z = 8/5 with K = 3: (1) low cutoff y <= B^0.737 has bad mass <= 0.00999488
  < 1/100; (2) high cutoff y >= B^2.67365 has bad mass <= 0.009999 < 1/100;
  (3) anchored method obstructions block closing the remaining interior gap by
  pure anchored single-window inequalities.
  (f) [Corpus dual-spectral for (1); zero-import for (2)] For critical shells
  z_* = p_0 / (1 - p_0) with K = 2 at the three occupation benchmarks nu_1,
  nu_2, nu_3: (1) anchored low/high shell cutoffs hold at (0.94863, 1.76299),
  (0.94006, 1.76842), and (0.93679, 1.77050), respectively; (2) a continuous
  interior wall and 12 sparse interior subset cutoffs delineate the residual
  interior band.
  (g) [Zero-import] For anchored z = 17/16 with K = 6: high cutoff
  y >= B^3.255, sparse cutoff 2.270, smooth cutoff 2.2769, fixed-time bound
  |T_d^L(n)| <= B^0.46443, and T_1 basin absorption thresholds
  tau <= 5.507175 and tau <= 5.89772 hold, together with matching signed and
  Z[1/5] negative controls.
  [map: Collatz spine potential and non-maximal fiber renewal]
status: proved
tier: 0
depends_on:
  - L13533
  - L13537
  - L13609
  - L13630
  - L13631
  - L13632
created: 2026-12-08T14:55:00Z
updated: 2026-12-08T15:11:51Z
---

# theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_proof|_proof]]: Proof of L13735: exact-interval dual-spectral mixed-mass cutoffs at
z = 17/16, z = 8/5, and critical shells z_*, zero-import record-fiber
renewal and horizon ceiling, mod-3^13 Perron single-endpoint fiber bound,
non-maximal p = 2, 3, 4 moments at a/b = 1/4, and anchored K = 6 cutoffs.

[[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/evidence/_index|evidence/]]: Pure-Python exact rational and 110-dps outward mpmath.iv checks for L13735:
mixed-mass thresholds < 1/256 and < 1/100, record-only ceiling 364^256 >
2 * 363^256, actual-interval horizon ceiling 4.532794355834977968...,
non-maximal moment floor 4 - 7 * alpha / 4, mod-3^13 Perron exponent
margin, anchored 8/5 and critical-shell ordering, K = 6 absorption checks,
and small-modulus q = 4 fiber sanity check.

***

**Exact-interval dual-spectral elimination and zero-import record-fiber renewal establish sharp mixed-mass cutoffs at $z = 17/16$, $z = 8/5$, and the critical occupation shells $z_*$, together with uniform mod-$3^{13}$ single-endpoint fiber bounds, non-maximal $p = 2, 3, 4$ moments near the exact support floor, and matching method obstructions.**

## Statement

Write $\alpha := \log_2 3 = 1.584962500721156181...$. For real $z > 1$, horizon $H > 0$, and loss threshold $\eta > 0$, write $M(z, H, \eta)$ for the exact-interval mixed-mass property that for all sufficiently large $B$, the total bad-interval mass of the scale-$H$ mixed-mass functional at ratio $z$ is at most $\eta$.

**Provenance split.** Clauses (b), (c), (d)(2), (e)(3), (f)(2), and (g) are **wholly zero-import** (elementary arithmetic, exact rational linear programs, and finite-state Perron certificates). Clauses (a), (d)(1), (e)(1)–(2), and (f)(1) depend on the corpus dual-spectral machinery (`L13533`, `L13537`, `L13609`, `L13630`, `L13631`, `L13632`), whose asymptotic onset $B \ge B_0$ is non-effective via [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja-Zannier (2005, Subspace Theorem)]].

1. **(a) All-interval mixed-mass cutoff at $z = 17/16$ *(corpus dual-spectral)*.** The cutoff $M(17/16, 3.6419, 0.003903321)$ holds with $0.003903321 < 1/256$. In addition, the six-phase witness at horizon $3.89$ is eliminated with total bad mass at most $0.003706451 < 1/256$.
2. **(b) Record-fiber renewal and horizon ceilings *(zero-import)*.** By the record-fiber renewal inequality $M(s) - F(s)$, the unconditional cutoff $M(17/16, 2.9185, 0.003904732)$ holds with $0.003904732 < 1/256$. The record-only renewal method hits a sharp ceiling governed by $364^{256} > 2 \cdot 363^{256}$, and the exact actual-interval horizon ceiling is
   $$H_{\max}(17/16) = \frac{C + 1/256}{\log_2(34/33)} = 4.532794355834977968...,$$
   where $C > 0$ is the unique root of $2^C + (17/16)(2/3)^C = 17/8$.
3. **(c) Uniform single-endpoint fibers, non-maximal moments, and inside-shell visit cutoffs *(zero-import)*.**
   - Uniformly over odd moduli $q \ge 1$ and single endpoints, exact fiber sizes satisfy $\mathrm{poly}(q) \cdot 2^{0.615 e}$ via a certified mod-$3^{13}$ Perron eigenvalue bound $\le 1091958 / 10^6$.
   - For non-maximal fiber moments $p \in \{2, 3, 4\}$ at ratio $a/b = 1/4$ through depth $d = 9$, the certified upper exponent reaches $1.2263226$ against the exact support floor $4 - 7\alpha/4 = 1.226315623737976...$.
   - Prescribed inside-shell visit cutoffs hold at $0.11881943$ for $z = 8/5$, and at $0.41253320$, $0.40983493$, and $0.40880588$ for the three critical occupation benchmarks $\nu_1 = 5761472256199/6250000000000$, $\nu_2 = 0.91963$, and $\nu_3 = 0.91878885$.
4. **(d) Horizon $H = 3$ at $z = 8/5$ and marginal-window obstructions.**
   - *(1, corpus dual-spectral)* $M(8/5, 3, 0.265515)$ holds.
   - *(2, zero-import)* Marginal-window schemes encounter strict obstructions $> 0.21225$ over real orders and $> 0.252$ across the tested $224$-row menu.
5. **(e) Anchored cutoffs and obstructions at $z = 8/5$, $K = 3$.**
   - *(1, corpus dual-spectral)* Low cutoff $y \le B^{0.737}$ has bad mass $\le 0.00999488 < 1/100$.
   - *(2, corpus dual-spectral)* High cutoff $y \ge B^{2.67365}$ has bad mass $\le 0.009999 < 1/100$.
   - *(3, zero-import)* Anchored single-window method obstructions prevent closing the residual interior band without additional multi-window input.
6. **(f) Critical shell cutoffs at $z_* = p_0/(1 - p_0)$, $K = 2$.**
   - *(1, corpus dual-spectral)* At the three occupation benchmarks $\nu_1, \nu_2, \nu_3$, anchored low and high shell cutoffs hold at $(0.94863, 1.76299)$, $(0.94006, 1.76842)$, and $(0.93679, 1.77050)$, respectively.
   - *(2, zero-import)* A continuous interior wall and $12$ sparse interior subset cutoffs map the remaining interior gap.
7. **(g) Anchored $z = 17/16$, $K = 6$ cutoffs and $T_1$ basin absorption *(zero-import)*.** High cutoff $y \ge B^{3.255}$, sparse cutoff $2.270$, smooth cutoff $2.2769$, fixed-time bound $|T_d^L(n)| \le B^{0.46443}$, and $T_1$ basin absorption thresholds $\tau \le 5.507175$ and $\tau \le 5.89772$ hold, accompanied by signed and $\mathbb{Z}[1/5]$ negative controls.

## What it says

**Bridging zero-import renewal and dual-spectral cutoffs.** Record-fiber renewal $M(s) - F(s)$ pushes the unconditional zero-import cutoff at $z = 17/16$ to horizon $2.9185$ with bad mass strictly below $1/256$, while proving why pure record-only arguments saturate before $4.532794355834977968...$. Combining exact-interval decomposition with the corpus dual-spectral bounds (`L13533`, `L13537`, `L13609`, `L13630`–`L13632`) extends the horizon to $3.6419$ and eliminates the six-phase $3.89$ witness.

**Non-maximal fiber control and anchored shells.** The mod-$3^{13}$ Perron certificate gives a uniform single-endpoint fiber exponent $0.615$ across all odd moduli $q$, while depth-$9$ non-maximal moments at $a/b = 1/4$ press within $7 \times 10^{-6}$ of the exact support floor $4 - 7\alpha/4$. At $z = 8/5$, $z_*$, and $z = 17/16$, anchored low/high cutoffs carve out the outer bands and isolate the exact interior obstructions.
