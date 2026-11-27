---
name: theory/g2_divergence/L4358_adaptive_residue_normalization/_refutation
title: "Refutation: adaptive parity is periodic on the trivial cycle"
desc: "On the orbit of 1 the adaptive quotients alternate 2,3, so the unconditional parity-aperiodicity and selector sentences of L4358 fail; every orbit that reaches the cycle 1,2 fails the same way."
tags: []
sources: []
created: 2026-10-31T20:26:15Z
updated: 2026-10-31T22:10:48Z
---

# Refutation: adaptive parity is periodic on the trivial cycle

***

## The orbit of 1

Take x_0=1, so z_0=2, the shortcut orbit is 1,2,1,2,... and
epsilon_t=1,0,1,0,.... The weight recursion
`2w_(t+1)=3^epsilon_t w_t+1-epsilon_t` from w_0=1 gives

```text
w_(2k)=2-(3/4)^k,   w_(2k+1)=3-(3/2)(3/4)^k,
```

by induction on k: `w_(2k+1)=(3/2)w_(2k)` and
`w_(2k+2)=(w_(2k+1)+1)/2`. Hence 1<=w_t<3, so a_t=0, M_t=1, r_t=0
and u_t=z_t:

```text
u_t=2,3,2,3,...
```

## What fails

The statement is refuted-as-stated. The statement attaches its
divergence hypothesis only to the sentence "If x_t diverges,
D(T)=sup_(v>=0)(Q_(v+T)-Q_v)=o(T)." The sentences after it carry none,
and the orbit of 1 meets every hypothesis that remains.

- **Aperiodicity.** u_t mod 2 is 0,1,0,1,..., a periodic tape, and on
  the progression of even t it is constantly 0. The sentence "The parity
  of u_t is aperiodic; indeed both parities occur infinitely often on
  every arithmetic progression" is false.
- **Selectors.** For every start t_0 and every h>=3, the parity Hankel
  matrix with entries u_(t_0+i+j) mod 2, 0<=i,j<h, has equal rows i and
  i+2, so its determinant is zero. The leading normal orders stop at
  two and are not cofinal. The proof's aligned defect rows
  `(u_(t_0+s),...,u_(t_n+s),1)` modulo two repeat with period two, so
  any integral (gamma,mu) whose first two defects vanish has every
  defect even, and no odd-next selector of order m>=2 exists. The
  sentence "Thus cofinal leading normal orders supply integral odd-next
  selectors on the same fixed seed" fails as well.

## Every orbit that reaches the cycle

For z_0>=2 the ratio `z_t/w_t=1+(z_0-1)/(1+c_t)` exceeds one. Once z_t
lies in {2,3}, `w_t<z_t<=3`, so a_t=0 and u_t=z_t from then on, and both
failures recur. No divergent orbit is claimed or needed.

## What stands

The [proof](_proof.md) uses divergence for its vanishing rotation
errors, as its Scope section says, so it argues the aperiodicity and
selector sentences only for diverging orbits. The clauses that use no
divergence are proved at author standing: 0<=a_t<=O(t), 1<=u_t<3z_0,
omega_t<4, the e_t and d_t transport, the formula for O'_t, the spread
bound D(T)+2 and Omega_s<rho*s+1. So are the proof's phase recursion
and the limit R of z_t/w_t, and, under divergence, w_t tending to
infinity with phase increments tending to zero, D(T)=o(T) and the
aperiodicity. The selector existence and the 2^T W source pair have a
complete argument in L13250's proof.
[[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250 states the normalization with divergence on each of those conclusions]].
