---
name: theory/g0_cycles/L2788_integer_spacing_carry_descent
desc: "Exact carry crossings and odd-integer spacing give conditional maximum descent without a carry-span bound."
tags: []
sources: []
id: L2788
statement: |
  Under L2787, assume the source is a nontrivial positive ordinary
  cycle with K distinct odd states x_i and maximum M. Put u_j=Z_j/3^(j+1),
  sigma(j)=j-c_j, and
  E_j=(sum_(i>j,sigma(i)<sigma(j))u_i
       -sum_(i<j,sigma(i)>sigma(j))u_i)/(3u_j).
  Let omega_(j,t)=beta_t*2^S_(j-t)/Z_j. If omega_(j,(r)) are these weights
  in decreasing order, put delta_j=2*sum_(r=0)^(K-1) r*omega_(j,(r)).
  If E_j-delta_j<2 for every j, the target maximum is at most M.
  One may replace delta_j by 2*sum_t omega_(j,t)*rank(x_(j-t)), where
  rank counts larger source phases; this is at least delta_j.
  The guard holds automatically when max c-min c<=3, and also when
  max c-min c<=4 and every source exponent is at most 3.
  Under either guard, a nonrotation target has strictly smaller maximum
  and decreases the original rank (primitive period in odd coordinates,
  maximum). The target is nontrivial even without the guard.
status: proved
tier: 0
depends_on: [L2787]
created: 2026-10-27T13:22:00Z
updated: 2026-10-27T14:00:10Z
---

# theory/g0_cycles/L2788_integer_spacing_carry_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2788_integer_spacing_carry_descent/_proof|_proof]]: Convergent prefix atoms, finite crossing corrections, and the original primitive-rank comparison.

***

**Dependency role.**
[[theory/g0_cycles/L2787_positive_cyclic_convolution_transport/_index|L2787 supplies the entire literal positive integer target]].
The proof here then uses the spacing of the distinct odd integers in
one source orbit. The same inequality on a rational word is only a
test of a proposed construction; it does not make that word ordinary.

**Standing.** Author-recorded proof, tier 0, in [_proof.md](_proof.md).
The [[research/g0_cycles/nonaffine_words/positive_convolution/evidence/_index|exact witnesses test both guards and the crossing identity]].

## Roadmap

The conditional rank step is proved. The
[[research/g0_cycles/nonaffine_words/positive_convolution/_index|missing supplier must construct a target and satisfy the guard together]].
[[theory/g0_cycles/L2790_positive_convolution_rational_maximum/_index|L2790 refutes maximum descent from positivity alone]].
