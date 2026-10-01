---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/abc_strip_collapse_rider/evidence/proof_audit
title: Conditional derivation and scope audit
desc: |
  The frozen formulation of the strip lemma, the correct abc quality
  reparameterization, the floor premise held as a separately named
  conditional input, and the audit trail of each derivation step.
tags: []
sources: []
created: 2026-07-30T03:29:55Z
updated: 2026-07-30T03:32:21Z
---

# Conditional derivation and scope audit

***

Fix \(0<\eta<1\) and put
\(\delta=\eta/(1-\eta)\).  In the plus cell
\[
3^K+\Delta=2^A,\qquad \Delta>0.
\]
The three summands are pairwise coprime and \(\gcd(\Delta,6)=1\), so
\[
\operatorname{rad}(2^A3^K\Delta)
 =6\operatorname{rad}(\Delta)\le6\Delta.
\]
The standard abc statement at exponent \(\delta\), with its constant
\(C_\delta\), gives
\[
2^A\le C_\delta(6\Delta)^{1+\delta}.
\]
Consequently
\[
\Delta\ge c_\eta(2^A)^{1-\eta}
       \ge c_\eta3^{K(1-\eta)},\qquad
c_\eta=\frac1{6C_\delta^{\,1-\eta}},
\]
and therefore the L371 threshold obeys
\[
T=\frac{3^K}{\Delta}\le c_\eta^{-1}3^{\eta K}.
\]
This reparameterization is essential: the \(1-\eta\) exponent is not obtained
by simply retaining the same epsilon appearing as \(1+\epsilon\) in abc.

The same derivation holds for the minus orientation
\(2^A+\Delta_-=3^K\).  The known shortcut cycle
\(5\to7\to10\to5\) has \((K,A,\Delta_-,T_-)=(2,3,1,9)\) and minimum \(5\).
Thus the absolute abc input transports to the twin and the conclusion is
inhabited there; exclusion still requires the plus orientation supplied by
L147(c).  The result is shrinkage-only.

If a separately named floor hypothesis excludes every nontrivial cycle
minimum at or below \(B=2^{71}\), then the conditional strip bound excludes
exactly the integer \(K\) satisfying
\[
c_\eta^{-1}3^{\eta K}\le B.
\]
Equivalently,
\[
K\le\frac{\log(c_\eta B)}{\eta\log3},
\]
provided \(c_\eta B\ge1\).  Ordinary abc supplies no explicit
\(C_\delta\), hence no numerical \(c_\eta\) and no explicit positive kill
range.  With the probe's illustrative \(c_\eta=1/100,\eta=1/10\), exact
tenth-power comparison gives \(K\le406\); with
\(c_\eta=10^{-100}\), the same floor kills no \(K\ge0\).

Finally, this is not an asymptotic strengthening of the held L328 bound.
L328 gives
\[
\delta_K=A-K\log_2 3>\frac1{360K^{13.3}},
\qquad
T=\frac1{2^{\delta_K}-1}
 <\frac{360K^{13.3}}{\log2}
 <540K^{13.3}.
\]
For every fixed \(\eta>0\) and fixed \(c_\eta>0\), this polynomial bound is
eventually smaller than \(c_\eta^{-1}3^{\eta K}\).  At the illustrative
parameters above, exact tenth-power comparison finds the crossover at
\(K=829\), after which the ratio is increasing.  The abc rider can still
accelerate a finite range if an effective constant is supplied; plain abc
does not supply one.
