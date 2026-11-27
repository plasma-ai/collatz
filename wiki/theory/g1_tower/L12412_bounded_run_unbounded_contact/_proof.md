---
name: theory/g1_tower/L12412_bounded_run_unbounded_contact/_proof
desc: Bounded odd-run prefixes admit arbitrarily high nonroot contact at fixed grade, so run length alone does not bound Pade order.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12412_bounded_run_unbounded_contact/_proof

***

The first coefficients are c_0=0, c_k=2^(k-1) for 1<=k<=K, c_(K+1)=0 and c_(K+2)=2^K(2^e-1), where e>=1 counts the final displayed E and any immediately following E steps in the suffix. Multiplication by 1-2z cancels all coefficients through degree K except the term z, which is removed by R. The next coefficient is -2c_K=-2^K. Thus the exact contact order is K+1 while deg Q<=2 and deg R<2.

All later source coefficients have binary order at least K, because the prefix has already supplied K even steps before its double odd run, and subsequent even steps only increase that bank. At degree K+2 the residual has binary order K; at later degrees every residual coefficient has binary order at least K. Therefore every later evaluated residual term has binary valuation at least 2K+2, strictly larger than the first term's order (K+1)+K=2K+1. The residual evaluated at 2/3 is nonzero with exactly that valuation.

At grade 2 the original image is

```text
3^2(Q(2/3),R(2/3))=(-3,6).
```

Its complete gcd is 3, giving primitive image 2-X. Since Q(w)C+R(w)=-(QF-R)(w), and the primitive division changes no binary order, v2(2-C)=2K+1.

The displayed word has only single odd runs until its final double odd run. An appended formal H1 suffix changes none of the decisive coefficients; for example, append odd blocks of successively increasing lengths separated by one even step. The same score comparison as for that suffix shows its sufficiently late pd depths tend to infinity. The finite prefix has no effect on the eventual condition.

The strictly periodic control (OE)^infinity has F=z/(1-2z), and the same Q,R give exact contact at every order but a root image at C=2. The displayed construction removes that root exception. It still does not give one ordinary seed for all K, nor refute a bound that includes a sufficiently large surrounding window's complexity. It disproves a bound on contact order using only grade plus the maximal odd-run length in the contacted prefix.

The shared evidence reconstructs the decisive coefficients for K=8,32,128. The arbitrary-K proof above supplies the quantified conclusion. Author-recorded, with no independent verification asserted.
