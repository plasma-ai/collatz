---
name: theory/g0_cycles/L2587_short_transported_threshold_supplier/_refutation
desc: An exact 1277-state high-bridge word fills every independent transported interval in the stated domain while its endpoint pullbacks disagree.
tags: []
sources: []
created: 2026-10-27T12:12:02Z
updated: 2026-10-27T12:12:02Z
---

# theory/g0_cycles/L2587_short_transported_threshold_supplier/_refutation

***

Take the literal word `bridge1277` in
`wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/assets/closure_words.json`.
The same asset records an ordinary forward path of 31 edges from
159487 and an ordinary inverse path of 100 edges into 159487.
Their exponents are respectively the first 31 and last 100 entries
of the word. A middle bridge connects the exponent strings, not
the integer endpoints of those paths.

Direct exact reconstruction gives a primitive word of K=1277,
E=2024 with a positive rational unit cycle and every vertex greater
than one. Every proper homogeneous prefix has gain greater than
one and the full gain has gain less than one. Thus phase zero is
the unique homogeneous record phase. The bound

    H=1277*2^2024/[3(2^2024-3^1277)]

satisfies 2^17<H<2^18, so B=20.

For each phase and each f,h>=1 with f+h<=20 the checker
constructs the exact affine interval and CRT class. For an interval
[L,U) with modulus M and residue r, it checks

    p=r+M*ceil((L-r)/M),       L<=p<U.

If M<=floor(U-L), the inequality follows directly for every residue;
the remaining cases use the exact p. There are
1277*(20*19/2)=242630 tests. All pass. Exactly 3558 have
M>U-L and also pass the explicit representative check. Consequently
none of the intervals required by the statement is empty.

The witness also lies outside the conservative rectangle class:
its largest repeated cyclic word has length 28 and its actual
spread exceeds 3^56. Any two repeated context lengths h,f are
at most 28, so 3^(h+f)>2^abs(s-s')X is impossible.

This does not give an ordinary cycle. At h=12 the two forced
endpoint candidates are p_0=159487 and p_last=850597. Their
pullbacks under the full literal prefix differ, with the last
pullback greater than p_0. The
[[theory/g0_cycles/L2588_coupled_endpoint_closure/_index|coupled
criterion]] therefore excludes the integer realization. Different
intervals were being filled using different hypothetical anchors.

The conclusion is limited to the stated budget and independent
interval test. It does not rule out larger budgets, coupled
comparisons, or all source-conditioned nonlinear threshold functionals.
