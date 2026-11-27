---
name: theory/models_computation/L5875_shared_cycle_conductor_bound/_proof
title: "Proof of L5875"
desc: "Full conductors of shorter positive words in the integer-feasible count strip share less than 2^(279n/500)."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof of L5875

***

The case \(d=1\) is immediate. Otherwise \(d\) is coprime to 6.
Put \(a=n-n'>0\), \(b=k-k'\). Modulo \(d\),
\(2^a\equiv3^b\), with negative powers interpreted as inverses.
Also \(d\le D'<2^{n'}\).

If \(b\ge0\) and \(2^a>3^b\), then \(d\le2^a-3^b<2^a\),
so \(d^2<2^{a+n'}=2^n\). This includes \(b=0\).

If \(b>0\) and \(3^b>2^a\), then \(d<3^b\), so
\(3^{k'}<3^k/d\). Target liveness now gives

\[
 d<2^{n'}\le4^{k'}<(3^k/d)^{\log_3 4},\qquad
 d^{1+\log_3 4}<4^k.
\]

Source positivity implies \(k<n\log_3 2\), whence
\(\log_2 d<n\log4/\log12=\alpha n\).

If \(b<0\), then \(d\mid2^a3^{-b}-1\), and target positivity gives

\[
 d<2^a3^{k'-k}<2^n/3^k\le(2/\sqrt3)^n<2^{n/2}.
\]

Equality \(2^a=3^b\) is impossible for \(a>0,b>0\).
Since \(\alpha>1/2\), the cases prove the first bound. The second
is equivalent to \(2^{442}<3^{279}\), an exact integer comparison
also performed by the evidence. The finite check through \(n=90\)
supplements this proof; it is not an extrapolation premise.

**Scope.** Coprime conductors do not prohibit simultaneous integer
corrections: the full target numerator may acquire its own cancellation.
This theorem bounds only a common-divisor transfer mechanism. Its specific
exponent uses bases 2 and 3 and the positive-unit integer-feasible strip;
no parameter-independent no-cycle conclusion follows for the controls.
