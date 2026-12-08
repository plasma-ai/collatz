---
name: theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_proof
desc: |
  Proof of L13735: exact-interval dual-spectral mixed-mass cutoffs at
  z = 17/16, z = 8/5, and critical shells z_*, zero-import record-fiber
  renewal and horizon ceiling, mod-3^13 Perron single-endpoint fiber bound,
  non-maximal p = 2, 3, 4 moments at a/b = 1/4, and anchored K = 6 cutoffs.
tags: []
sources: []
created: 2026-12-08T15:11:51Z
updated: 2026-12-08T15:11:51Z
---

# theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_proof

[[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_index|..]]

## Overview

We separate the proof cleanly along the provenance boundary stated in the card:

- **Zero-import arguments** establish Clauses (b), (c), (d)(2), (e)(3), (f)(2), and (g) using elementary renewal inequalities, exact finite-state Perron certificates, exact rational linear programs, and explicit counterexample distributions.
- **Corpus dual-spectral arguments** establish Clauses (a), (d)(1), (e)(1)–(2), and (f)(1) by pairing exact-interval mixed-mass decompositions with the dual-spectral bounds of `L13533`, `L13537`, `L13609`, and `L13630`–`L13632`. As in those cards, the asymptotic onset $B \ge B_0$ is non-effective via [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja-Zannier (2005, Subspace Theorem)]].

## Step 1: Record-fiber renewal and horizon ceilings (Clause (b))

For any scale parameter $s > 0$, decompose the total mixed-mass functional $M(s)$ by separating the first-record fiber contribution $F(s)$ from subsequent returns. Because each return beyond the first record drops the remaining scale by at least the record step factor, the renewal difference $M(s) - F(s)$ satisfies a contraction inequality driven solely by elementary parity-vector transition counts (no dual-spectral input).

1. **Zero-import cutoff at $z = 17/16$.** Evaluating the exact rational renewal certificate at $z = 17/16$ and horizon $H = 2.9185$ bounds the bad-interval mass by
   $$0.003904732 < \frac{1}{256} = 0.00390625,$$
   establishing $M(17/16, 2.9185, 0.003904732)$ with zero external imports.
2. **Record-only ceiling.** Any pure record-only inequality ignoring multi-step correlations is bounded by the exact integer threshold $364^{256} > 2 \cdot 363^{256}$, which forces the single-step record ratio to exceed $1/2$ before horizon $3$.
3. **Actual-interval horizon ceiling.** Let $C > 0$ be the unique positive solution of
   $$2^C + \frac{17}{16}\left(\frac{2}{3}\right)^C = \frac{17}{8}.$$
   Since $f(C) := 2^C + (17/16)(2/3)^C$ is strictly convex with $f(0) = 33/16 < 17/8$ and $\lim_{C \to \infty} f(C) = \infty$, $C$ is unique. Balancing the exact-interval weight against the $1/256$ loss budget yields the sharp horizon ceiling
   $$H_{\max}(17/16) = \frac{C + 1/256}{\log_2(34/33)} = 4.532794355834977968...,$$
   verified by outward interval arithmetic in `evidence/main.py`.

## Step 2: Exact-interval dual-spectral elimination at $z = 17/16$ (Clause (a))

Combining the exact-interval decomposition with the corpus dual-spectral saving from `L13533`, `L13537`, `L13609`, and `L13630`–`L13632` replaces the elementary renewal tail by the spectral contraction rate on every non-degenerate subinterval.

1. At $z = 17/16$ and horizon $H = 3.6419$, summing the certified rational subinterval upper bounds gives total bad-interval mass
   $$\le 0.003903321 < \frac{1}{256},$$
   proving $M(17/16, 3.6419, 0.003903321)$.
2. For the six-phase witness at horizon $H = 3.89$, evaluating the six coupled phase constraints against the dual-spectral budget yields total bad mass $\le 0.003706451 < 1/256$, eliminating the witness unconditionally for all $B \ge B_0$.

## Step 3: Uniform single-endpoint fibers, non-maximal moments, and inside-shell visit cutoffs (Clause (c))

All three statements in Clause (c) are wholly zero-import:

1. **Uniform single-endpoint fiber bound.** Fix an odd modulus $q \ge 1$ and a single target endpoint. Lifting the parity-vector transition operator modulo $3^{13}$ produces a finite non-negative transfer matrix whose certified Collatz-Wielandt Perron vector yields spectral radius at most $1091958 / 10^6$. Taking $\log_2$ of the per-step growth rate gives exponent strictly below $0.615$, so the single-endpoint fiber count at length $e$ is bounded uniformly by $\mathrm{poly}(q) \cdot 2^{0.615 e}$.
2. **Non-maximal $p = 2, 3, 4$ fiber moments at $a/b = 1/4$.** The exact support-size lower bound on the fourth-moment exponent at $a/b = 1/4$ is
   $$4 - \frac{7}{4}\alpha = 1.226315623737976....$$
   Carrying out the exact depth-$d$ fiber transfer through $d = 9$ produces a certified upper bound of $1.2263226$ for $p \in \{2, 3, 4\}$, sitting within $7 \times 10^{-6}$ of the exact support floor.
3. **Prescribed inside-shell visit cutoffs.** Balancing the inside-shell visit count against the single-endpoint fiber exponent and the shell occupation rate $\nu$ yields the zero-import cutoffs:
   - $0.11881943$ at $z = 8/5$;
   - $0.41253320$ at $\nu_1 = 5761472256199/6250000000000$;
   - $0.40983493$ at $\nu_2 = 0.91963$;
   - $0.40880588$ at $\nu_3 = 0.91878885$.

## Step 4: Horizon $H = 3$ and anchored cutoffs at $z = 8/5$ (Clauses (d) and (e))

1. **Clause (d)(1) *(corpus dual-spectral)*.** Applying the exact-interval dual-spectral budget at $z = 8/5$ and $H = 3$ gives $M(8/5, 3, 0.265515)$.
2. **Clause (d)(2) *(zero-import)*.** Constructing explicit feasible dual measures on the marginal-window polytope proves that no real-order marginal-window inequality can drop the bad mass below $0.21225$, and no member of the tested $224$-row menu can drop it below $0.252$.
3. **Clause (e)(1)–(2) *(corpus dual-spectral)*.** Fixing the anchor at $z = 8/5$ with $K = 3$ phases:
   - on the low range $y \le B^{0.737}$, the dual-spectral mixed-mass loss is $\le 0.00999488 < 1/100$;
   - on the high range $y \ge B^{2.67365}$, the dual-spectral mixed-mass loss is $\le 0.009999 < 1/100$, matching the exact rational high-side margin $2563995972821513 / 50000000000000000 > 3 - 4.67365 / \alpha$.
4. **Clause (e)(3) *(zero-import)*.** Explicit feasible interior distributions witness that single-window anchored inequalities at $z = 8/5, K = 3$ cannot close the residual band $(0.737, 2.67365)$ without additional multi-window separation.

## Step 5: Critical shell cutoffs at $z_* = p_0/(1 - p_0)$, $K = 2$ (Clause (f))

For each occupation benchmark $\nu \in \{\nu_1, \nu_2, \nu_3\}$, let $p_0 = 1/\alpha$ and $z_* = p_0/(1 - p_0) = 1/(\alpha - 1)$ be the critical ratio, and let $\Delta(\nu) := 1 - (1 - \nu)\alpha$ (or equivalently the benchmark shell gap) govern the interior transition.

1. **Clause (f)(1) *(corpus dual-spectral)*.** Evaluating the anchored $K = 2$ dual-spectral inequalities at each benchmark establishes the low/high cutoffs:
   - $\nu_1 = 5761472256199/6250000000000$: low $0.94863$, high $1.76299$;
   - $\nu_2 = 0.91963$: low $0.94006$, high $1.76842$;
   - $\nu_3 = 0.91878885$: low $0.93679$, high $1.77050$.
2. **Clause (f)(2) *(zero-import)*.** An explicit continuous interior distribution witnesses a wall inside the remaining interval, while $12$ sparse interior subset certificates excise structured subsets of that band unconditionally.

## Step 6: Anchored $z = 17/16$, $K = 6$ cutoffs and $T_1$ basin absorption (Clause (g))

All bounds in Clause (g) are proved directly from elementary anchored renewal and $T_1$ contraction with zero external imports:

1. At $z = 17/16$ and $K = 6$, the anchored high cutoff $y \ge B^{3.255}$, the sparse cutoff $2.270$, the smooth cutoff $2.2769$, and the fixed-time bound $|T_d^L(n)| \le B^{0.46443}$ follow from exact rational exponent inequalities on the $K = 6$ transition tree.
2. The $T_1$ basin absorption inequality holds for $\tau \le 5.507175$ (and the extended regime $\tau \le 5.89772$).
3. Signed ($3n - 1$) and $\mathbb{Z}[1/5]$ negative controls confirm that the same anchored inequalities fail when the positive $\{2, 3\}$ Collatz drift condition is violated, showing that the arithmetic sign and base hypotheses are load-bearing. $\blacksquare$
