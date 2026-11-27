---
name: theory/g2_divergence/L4352_unit_defect_integral_window_lift/_proof
title: "Proof: Integral lifting at a unit first window defect"
desc: "A first binary unit defect gives an exact triangular lift with a weighted bound; an odd modular pivot can instead demand an exponentially large integral multiplier."
tags: []
sources: []
created: 2026-10-26T13:11:02Z
updated: 2026-10-26T13:11:02Z
---

# Proof: Integral lifting at a unit first window defect

***

Use `Lambda_l(a)={(gamma,t) in Z^(a+2): sum gamma_i epsilon_(i+s)=t
for 0<=s<l}`. Put
`D_j(s)=epsilon_(d+j+s)-epsilon_(j+s)` for j<k. The first h rows
vanish. In the last k rows the entries with j+s<m-1 vanish and those
with j+s=m-1 equal u. In reverse column order this is triangular with
diagonal u, hence unimodular.

Because k<=d, every polynomial of degree at most d+k-1 has a unique
decomposition `g+(X^d-1)b` with deg g<d and deg b<k. The initial
h constraints are exactly those on g. Unimodularity supplies a unique
integral b canceling the final k residuals. Evaluation at X=1 proves
preservation of the coefficient sum and hence of `t-9 sum gamma_i`.

Choose any already constant initial column. Its difference from a
remaining binary column has g-weighted absolute value at most H.
Backward substitution in the triangular system gives
`|b_j|<=H+sum_(l>j)|b_l|<=2^(k-1-j)H`.
Summing the resulting geometric series proves

```text
sum_(j<k)|b_j|r^j <= H(2^k-r^k)/(2-r),
U_r(gamma) <= U_r(g)+(r^d+1)sum_(j<k)|b_j|r^j.
```

The equality of the first m-1 windows is part of the hypotheses, so
this result alone covers no branch beyond that shorter repetition.
For d=m the usual paired repetition margin is
`7(m-1)-m log_2(243/128)`, positive and increasing for large m.

For the last assertion take the binary word with its sole one at
position k+1, and the coefficient polynomial 1+DX. Its first k
defects vanish, then the defects are D,1,0,... . Reversing k shifted
rows produces the indicated bidiagonal matrix. Its solution for the
first unit coordinate has entries `(-1)^j/D^(j+1)`, j=0,...,k-1.
The smallest common denominator is D^k, although the matrix is
invertible modulo two. This refutes only the modular-to-integral
unit-pivot inference. The word has long zero repetitions, so it does
not refute repetition-or-weighted completion.
