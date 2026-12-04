---
name: theory/spine_potential/L10493_ge_finite_nonvanishing/_proof
title: "Finite nonvanishing certificates for binary carry forms: proof"
desc: "Exact residual valuation and source-congruence certificates, with the complete real height consumer."
tags: []
sources: []
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T16:55:00Z
---

# Finite nonvanishing certificates for binary carry forms: proof

Use the normalization and aperiodicity proof in the
[[research/spine_potential/ge_bin_source_forms/dictionary|dictionary]].
Linear combination of the state recurrences gives
$$qY_{j+1}=pY_j+Rr_j.$$
If $s$ residuals vanish, $q^sY_{n+s}=p^sY_n$. Since $p,q$ are coprime
and $Y_{n+s}$ is an ordinary integer, $q^s\mid Y_n$.

The next transition is
$$q^{s+1}Y_{n+s+1}=p^{s+1}Y_n+Rq^s r_{n+s}.$$
When $t=v_2(r_{n+s})<7$, its final term has valuation $7s+t$, strictly
less than the valuation of the left side. Both $p$ and $R$ are odd,
so $v_2(Y_n)=7s+t$. This proves nonvanishing without any norm bound.
The condition cannot be replaced by a merely nonzero next residual:
at the positive source $173654016$, the word begins 001 and
$P=128X-243$ has $Y_0=0$, $r_0=0$, $r_1=128$.

For the coset certificate, each state is 106 modulo 115, hence
$$Y_n\equiv106P(1)\pmod{115}.$$
After division by $q^s$, its residue is $t_0$ as stated. Every integer
in that residue class has absolute value at least $m$, proving the
lower bound. Since 106 is a unit modulo 115, $m>0$ exactly when
$P(1)\not\equiv0\pmod{115}$. In addition,
$$q^dP(\rho)\equiv q^dP(1)\pmod{115},$$
so this certificate also ensures $P(\rho)\ne0$.

For an infinite positive survivor write $y_j=C\rho^j-\phi_j$, where
$0<\phi_j<1$. If $H_+=\sum c_i^+$ and $H_-=\sum c_i^-$, then
$$-H_-<\sum_i c_i\phi_{n+i}<H_+$$
with the evident one-sided interpretation if one mass vanishes. Thus
$$|Y_n-C\rho^nP(\rho)|<\max(H_+,H_-)=E.$$
The triangle inequality now proves the contradiction consumer. One
may safely replace $C$ by $y_0+1$ in its upper bound. In the coset
case it is enough that
$$(y_0+1)\rho^n|P(\rho)|+E\le m q^s,\qquad m>0.$$
For the finite-residual certificate the lower bound is $2^{7s+t}$.

For comparison, the older rigidity criterion $H_+<q$, $H_-<q$ also
certifies a nonzero $Y_n$ on an infinite positive survivor. If $Y_n=0$,
the recurrence forces $q\mid r_n$, while $-H_-\le r_n\le H_+$ forces
$r_n=0$. This propagates forever. A fixed nonzero linear recurrence on
a binary sequence implies eventual periodicity: take the first and last
nonzero coefficients, and use its finite digit blocks as deterministic
states. The dictionary excludes such a positive ordinary source.
This rigidity bound does not supply the needed fitting polynomial.

All statements preserve $y=0,-1$. Constant words have zero fitting
forms and no escaping next residual; the positive-source error and
aperiodicity assertions explicitly exclude them. The finite certificates
use actual ordinary integer states, not a family of varying finite lifts.


## Verification record

Author-recorded complete argument. The linked finite evidence checks the stated examples and algebraic specializations. It supplies no independent review of the general proof and no standing for GE_bin. No external theorem is imported as an unproved arithmetic stopping premise.
