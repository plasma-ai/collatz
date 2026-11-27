---
name: theory/g2_divergence/L4293_fixed_filter_source_annihilation/_proof
title: "Proof of fixed-filter source annihilation"
desc: "An inverse series separates the growing source mode from a bounded digit tail and identifies exactly the fixed filters that cancel the source."
tags: []
sources: []
created: 2026-10-26T10:10:39Z
updated: 2026-10-26T10:10:39Z
---

# Proof of fixed-filter source annihilation

This is an author-recorded proof. Define the absolutely convergent real sums

~~~text
a=sum_(k>=0)(9-epsilon_k)q^k/p^(k+1),
eta_j=sum_(k>=0)(9-epsilon_(j+k))q^k/p^(k+1),
C=v_0-a.
~~~

A geometric sum gives 8/R<=a,eta_j<=9/R, so C>0. Splitting the series
at j and using the affine recurrence gives v_j=C r^j+eta_j exactly.
For H=sum_i|gamma_i|,

~~~text
sum_i gamma_i v_(j+i)=C r^j gamma(r)+sum_i gamma_i eta_(j+i),
|sum_i gamma_i eta_(j+i)|<=9H/R.
~~~

Since r>1 and C>0, the sequence is bounded precisely when gamma(r)=0.
The primitive polynomial qX-p divides such a gamma over Z[X] by
Gauss's lemma. Writing gamma=(qX-p)eta, the recurrence gives

~~~text
gamma(S)v=eta(S)(qS-p)v=eta(S)(epsilon-9).
~~~

This is independent of the source on a fixed tape and is an integer even
when the underlying trajectory is only real. Its integrality cannot imply
integrality or periodicity of that trajectory.

Clearing the full original denominator q^(j+d) leaves zero seed
coefficient and constant q^(j+d) times this integer output. Precision
supplied solely by the denominator lies in the complete content. A
nonzero primitive constant has height one and no positive divisibility
precision. This restricts the proposed operation, not all certificates.

The proof uses expansion and bounded deposits, not a special impossibility
of quinary or signed dynamics. It makes no orbit-exclusion claim for
those controls. A moving polynomial is outside its fixed-polynomial
hypothesis.
