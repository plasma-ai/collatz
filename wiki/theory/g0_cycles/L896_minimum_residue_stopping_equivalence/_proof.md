---
name: theory/g0_cycles/L896_minimum_residue_stopping_equivalence/_proof
desc: |
  A first coefficient crossing supplies a rational cycle minimum;
  conversely a small least parity residue at such a minimum supplies
  a first-crossing stopping-time counterexample.
tags: []
sources: []
created: 2026-10-21T05:27:47Z
updated: 2026-12-09T08:21:53Z
---

# theory/g0_cycles/L896_minimum_residue_stopping_equivalence/_proof

[[theory/g0_cycles/L896_minimum_residue_stopping_equivalence/_index|L896]]

Use the statement's shortcut map, with the first branch applied first.
For any word prefix `p_i` of length `i`, let `k_i` be its weight and
write

\[
 F_{p_i}(z)=\lambda_i z+\beta_i,\qquad
 \lambda_i=3^{k_i}/2^i,\quad \beta_i=S(p_i)/2^i\ge0.  \tag{1}
\]

This follows by induction from `F_0(z)=z/2` and
`F_1(z)=(3z+1)/2`. A full word with `D>0` has the unique positive
fixed point `x=S(w)/D`. Its successive branch values are the
fixed points of the corresponding rotations. Each has odd
denominator and the indicated parity: the rotation identity
`2S_(i+1)=3^(b_i)S_i+b_iD`, together with `S_i=b_i mod 2`, proves
this directly. The usual parity-cylinder induction gives a unique
residue `r(w)` in `[0,2^A)` realizing the first `A` parities. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

For a positive integer orbit, no time before its first coefficient
crossing can be a strict descent: if `lambda_i>=1`, (1) gives
`T^i(n)>=n`. Therefore `(CST)` is equivalent to the assertion
that every finite first coefficient crossing from `n>=2` is a
strict descent. When `tau(n)` is infinite, `t(n)` is infinite too.

## From coefficient agreement to the minimum gap

Assume `(CST)`. Take a word in `(G)`, put `x_i=F_(p_i)(x)` and
`r=r(w)`, and suppose for contradiction that `r<=x`.

The minimum `x>0` cannot begin with an even branch, so `r` is an
odd positive integer. In fact `r!=1`. If it were one, the first
two parities would be `10`. Since `D>0` and `K>=1`, `A>=2`.
The branch composition at time two would give

\[
 x_2=(3x+1)/4<x\quad\text{because }x>1.
\]

For `A=2` this contradicts periodicity; for `A>2` it contradicts
minimality. Hence `r>=3` and `(CST)` applies to it.

Its first coefficient crossing `j=tau(r)` exists and satisfies
`j<=A`, because its first `A` parities are `w` and `lambda_A<1`.
Minimality gives `x_j>=x`, including the endpoint `x_A=x`.
Using (1) at this same prefix,

\[
 T^j(r)-r
 =x_j-x+(1-\lambda_j)(x-r)\ge0.                     \tag{2}
\]

Here `1-lambda_j>0` and `x-r>=0`. This contradicts the strict
descent at a finite first coefficient crossing. Thus `r>x`.

## From the minimum gap to coefficient agreement

Assume `(G)`, and suppose a positive integer `n>=2` has a finite
first coefficient crossing `j` with `T^j(n)>=n`. An even start
would cross and descend at time one, so `n` is odd.

Let `w` be its first `j` parities. Its conductor is positive and
its fixed point satisfies

\[
 T^j(n)-n=(1-\lambda_j)(x-n)\ge0,
 \quad\text{hence }x\ge n>1.                         \tag{3}
\]

For every `1<=i<j`, the first-crossing property gives
`lambda_i>=1`. The first bit is one, so `beta_i>0`. Consequently
`F_(p_i)(x)>x`, proving that `x` is the minimum of its full
rotation orbit. The integer `n` has parities `w`, so
`r(w)=n mod 2^j` as a nonnegative representative. In particular
`r(w)<=n<=x`, contradicting `(G)`. Every finite first crossing
therefore descends, which proves `(CST)`.

## Consequence and its scope

Suppose a nontrivial positive integer cycle exists, and start at
its minimum `m`. Then `m>1`: a cycle containing one is the cycle
`{1,2}`. There is at least one odd step. Multiplying step ratios
around a period gives

\[
 2^A/3^K=\prod_{\text{odd steps}}
          \left(1+\frac1{3n_i}\right)>1,
\]

so `D>0`. Its word has rational fixed point `x=m` and is already
rotated to its minimum. But `r(w)=m mod 2^A<=m`, contradicting
`(G)`. This proves the conditional consequence for all periods,
including repeated words. The equivalence has not supplied the
strict inequality in `(G)`; assuming it remains a stopping-time
premise.
