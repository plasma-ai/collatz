---
name: theory/models_computation/pair_trace/L6069_changing_label_forest/source_price
desc: "The forest discount cancels on fixed-source selector hits, and late selector splices fail the original binary guard."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6069_changing_label_forest/source_price

***

Use the definitions of [_proof.md](_proof.md), A=union_(k>=1)A_k, and
the unique selector level kappa(a). Reorder the nonnegative Green sum
by the same original positive source and time:

```text
Z_s^forest - 1/(1-2^(-s))
 =sum_(m>=1)sum_(t:x_t(m) in A)
    (x_t(m)/3^kappa(x_t(m)))^s * L_t(m)^(-s).
```

This is exact, including repeated cycle visits. Since the parenthesized
ratio lies in [1/3,1), this sum is comparable, with constants 3^(-s)
and 1, to sum_(m,t:x_t(m) in A)L_t(m)^(-s). The proposed level
discount is canceled by the growing clock of a fixed divergent source.
An infinite number of selector hits by such a source makes the sum
infinite. Sparsity of A alone supplies no bound on that same orbit's
visits. The local-finiteness criterion does not imply the stronger
summability of this expression over all original sources.

An O(B) bound for sum_(a<=B)G_s(a) would suffice for finiteness of
Z_s^forest, by comparison with sum_k 3^(-k(s-1)). Such a bound is
itself an unresolved uniform excursion estimate, as explained in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/ancestry_amplification|the summatory and ancestry sketch]].
It is not a premise of the forest construction.

## Late-splice obstruction

At a=3^k-1-b the canonical selector word begins with the opposite
of a's true plus-map parity. Append it to the actual prefix of length
t from m. By the parity-word bijection with residues modulo powers of
2, this new word keeps the first t binary constraints and reverses the
next one. If 2^t>m, its least nonnegative realizer is m+2^t modulo
2^(t+1), so every positive realizer is at least m+2^t. It cannot be a
smaller-original-source construction in this range.

For m=27 the first selector hit is at t=66, x_t=5 in A_2, with suffix
00. The least realizer of the resulting 68-symbol word is
27+3*2^66=221360928884514619419. Indeed the prefix has 40 odd steps,
so its endpoint at source 27+2^66*h is 5+3^40*h; two even symbols
require h=3 modulo 4. This is a specific failure of a late splice,
not a refutation of early-bit changes or all-start JOIN.

Changing an early head still requires the complete guard
2^M*x_t-C_v=3^P*m', with m'>0 and the desired clock improvement.
The selector word supplies neither this positive head nor its integer
price. Free reselection of its residue discards the original source.
[[theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/_index|The joint-cone construction retains image order, lattice radius, margin, content and precision]]
for this remaining repair.

## Controls

The companion cycle 4,6,9 is the minus-map cycle 5,7,10 after adding
one. Separately, the selector target 5 belongs to A_2, and actual
minus-map heads around 5,7,10 have three-step clock 9/8. Their
analogous Green sum is infinite. The identity above therefore does
not accidentally pay for that control cycle.

Finite completion here is the positive three-map input of L6000-L6001,
not a general assertion for the five-map. No five-map ancestry density
is inferred from a formal p-adic law. The original annular controls,
including stopped energies 1/36 and 1/9800, remain separate from the
forest's reweighted sum. Actual sources 27 and 31, and their genuine
incoming heads, are never replaced by selector words.
