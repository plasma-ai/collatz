---
name: theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/evidence
desc: |
  Pure-Python exact rational and 110-dps outward mpmath.iv checks for L13735:
  mixed-mass thresholds < 1/256 and < 1/100, record-only ceiling 364^256 >
  2 * 363^256, actual-interval horizon ceiling 4.532794355834977968...,
  non-maximal moment floor 4 - 7 * alpha / 4, mod-3^13 Perron exponent
  margin, anchored 8/5 and critical-shell ordering, K = 6 absorption checks,
  and small-modulus q = 4 fiber sanity check.
tags: []
sources: []
created: 2026-12-08T15:11:51Z
updated: 2026-12-08T15:11:51Z
---

# theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/evidence

[[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_index|..]]

[[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/evidence/main.py|main.py]]: ...

***

## What `main.py` checks

1. **Exact mixed-mass loss thresholds (Clauses (a), (b), (e)).** Exact `Fraction` checks confirm $0.003903321 < 1/256$, $0.003706451 < 1/256$, $0.003904732 < 1/256$, $0.00999488 < 1/100$, and $0.009999 < 1/100$.
2. **Record-only and actual-interval horizon ceilings (Clause (b)).** Exact integer check $364^{256} > 2 \cdot 363^{256}$, and 110-dps outward `mpmath.iv` bisection solving $2^C + (17/16)(2/3)^C = 17/8$ and verifying $(C + 1/256)/\log_2(34/33) = 4.532794355834977968...$.
3. **Fiber exponent and non-maximal moment floor (Clause (c)).** 110-dps outward `mpmath.iv` check that $4 - 7\alpha/4 = 1.226315623737976... < 1.2263226$, that the certified mod-$3^{13}$ Perron bound $1091958/10^6$ gives per-step exponent strictly below $0.615$, and that the four inside-shell visit cutoffs ($0.11881943$, $0.41253320$, $0.40983493$, $0.40880588$) are strictly positive and ordered monotonically with $\nu_1 > \nu_2 > \nu_3$.
4. **Anchored $z = 8/5$, critical shells $z_*$, and $K = 6$ cutoffs (Clauses (d)–(g)).** Exact rational and 110-dps `mpmath.iv` checks for the anchored $8/5$ high-side margin $2563995972821513 / 50000000000000000 > 3 - 4.67365/\alpha$, the monotone ordering of the three critical shell pairs $(0.94863, 1.76299)$, $(0.94006, 1.76842)$, $(0.93679, 1.77050)$, the $K = 6$ ordering $0.46443 < 2.270 < 2.2769 < 3.255 < 5.507175 < 5.89772$, and a direct small-modulus ($q = 4$, $e \le 8$) single-endpoint fiber enumeration sanity check.

## What the run cannot show

- This fast pure-Python verifier does not replay the full $3^{13}$-state Perron matrix power iteration, the $140$-instance rational linear programs, or the $N = 131{,}072$ subinterval grid sweeps that produced the numerical certificate tables; those are verified offline by the compiled certificate suite.
- The asymptotic onset $B \ge B_0$ in Clauses (a), (d)(1), (e)(1)–(2), and (f)(1) is inherited from the corpus dual-spectral cards (`L13533`, `L13537`, `L13609`, `L13630`–`L13632`) and is non-effective via Corvaja-Zannier (2005).
