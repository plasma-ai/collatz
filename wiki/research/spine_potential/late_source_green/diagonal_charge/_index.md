---
name: research/spine_potential/late_source_green/diagonal_charge
desc: "A linear original-source diagonal Green sum suffices for no divergence; exact signed charges expose its unpaid uniform band estimate."
tags: []
sources: []
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# research/spine_potential/late_source_green/diagonal_charge

[[research/spine_potential/late_source_green/_index|..]]

[[research/spine_potential/late_source_green/diagonal_charge/diagnostics|diagnostics]]: Exact finite certificates and complete finite-source diagnostics distinguish surviving source charges from false propagation closures.

[[research/spine_potential/late_source_green/diagonal_charge/evidence/_index|evidence/]]: Re-runnable exact source and boundary certificates with explicitly finite complete-future diagnostics.

[[research/spine_potential/late_source_green/diagonal_charge/failed_reductions|failed_reductions]]: Height/time weighting, core convolution and progression selection separate valid conditional tools from false shortcuts.

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|no divergent positive orbit]].
It remains open. All structural results, conditional implications and
refutations here are author-recorded at tier 0. The proposed uniform
source charges are sufficient, with polynomial excursion consequences;
they are not known necessary for the target.

## Complete original-source sketch

Use shortcut T, lambda_t(m)=3^o_t(m)/2^t and
v(m)=2^v3(m+1)/(m+1)^(5/4). Let p=7/5, sigma=7/20,
ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x), and tau_g(m)
be the actual ordinary time of the g-th R sample. Define

```text
B_K=[2^K,2^(K+1)) intersect positive integers,   w=v^p,
e_(K,g)(y)=sum_(m in B_K, R^g(m)=y)w(m)lambda_tau_g(m)^sigma,
E_(K,g)=||e_(K,g)||_1,     D_K=sum_g E_(K,g),     D=sum_K D_K.
```

Every original source keeps all its actual futures. These are powers
of individual amplitudes before mergers, not the p-th power of a
merged scalar law. Their transfer H_sigma is linear and retains the
actual integer predecessor guards.

1. The [[theory/spine_potential/L10835_complete_diagonal_green_consumer/_index|diagonal consumer]]
   proves D finite implies a uniform bound on each original sampled
   coefficient. The distinct-integer carry argument, with the final
   incomplete window retained, gives EXC(8 log_2 3) and L529.
   This implication is complete and conditional.
2. The [[theory/spine_potential/L10836_diagonal_source_charge_identities/_index|exact charge identities]]
   give V_K=E_(K,0)=O(2^(-3K/4)), a complete pointwise/core payment,
   and an original-band Cramer telescope with its outgoing boundary.
   **[GAP 1: SIGNED EXTERIOR CHARGE]** A uniform original-band bound
   on the actual cumulative excess is
   [[theory/spine_potential/L10837_uniform_diagonal_signed_excess/_index|open]].
   It would imply D_K=O(2^(-3K/4)).
3. Alternatively put c=(3/4)^sigma and
   Delta_(K,g)=E_(K,g+2)-c E_(K,g). Finite reindexing gives
   (1-c)sum_(g<n)E_(K,g)=V_K+E_(K,1)-E_(K,n)-E_(K,n+1)
   +sum_(g<n)Delta_(K,g). The initial E_(K,1) is summable over K.
   **[GAP 2: TWO-WINDOW DEFECT PRICE]** The proposed bound
   [[theory/spine_potential/L10838_uniform_two_window_defect_budget/_index|sum_g(Delta_(K,g))_+<=C V_K]]
   remains open. It would give D_K=O(2^(-eta K)),
   eta=3/4-(7/20)log_2(3/2)>0, hence the target via step 1.
4. A zero-defect estimate with an eventual original-band threshold
   would also suffice once the lower original bands are paid.
   The [[theory/spine_potential/L10839_all_band_two_window_contraction/_index|all-band version fails]],
   but the finite complete-band tests do not refute an eventual
   threshold. A proposed positivity-preserving induction using fresh
   destination v^p profiles is
   [[theory/spine_potential/L10840_fresh_band_diagonal_envelope/_index|refuted at its claimed nonexpanding mass bound]].
   The surviving source-charge statement keeps the actual sparse law.

These are alternative sufficient suppliers, not independent gaps that
must all close. At the global finiteness level their positive-charge
conditions can be equivalent to D finite; naming a new charge does
not itself prove progress. The additional arithmetic objective is its
uniform price in the same original band. The next proof attempt must
preserve sparse ancestry while controlling the signed two-window
coefficient; replacing it by an average or fresh destination price
loses exactly the information the failed tests expose.

The [[research/spine_potential/late_source_green/diagonal_charge/diagnostics|complete finite tests]]
include cycle tails and required spike controls. The
[[research/spine_potential/late_source_green/diagonal_charge/failed_reductions|failed reductions]]
record undamped occupation, memberwise progression selection, and
the limits of height/time-weighted reductions.

## Relation to the full Green construction

The [[theory/spine_potential/L8977_merger_source_band_summability/_index|original full source-band norm]]
still has two unpaid costs: its diagonal J_p term and its collective
new-merger future term. Both remain necessary for that stated bound
on the merged norm. The replacement D consumer removes the collective
term from its own logical path to L529; it does not solve or discard
that term in the original construction. No full ordinary Green norm
is inferred from D alone. All qualifications on the earlier author
premises and consumers remain in force.
