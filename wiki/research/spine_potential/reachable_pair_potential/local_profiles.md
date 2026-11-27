---
name: research/spine_potential/reachable_pair_potential/local_profiles
desc: "Restricted bit-window and summable CRT-perturbation no-go arguments, with their exact regularity and cross-scale hypotheses."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/spine_potential/reachable_pair_potential/local_profiles

***

These are author-recorded obstructions to specified scalar profile classes.
They do not exclude arbitrary reachable-pair or history-dependent
potentials. Throughout \(r(x)=g(x)^2\) for the positive shortcut map.

## Separated top and bottom bit windows

Let \(s=\lfloor\log_2 x\rfloor\), with nonnegative integer
functions \(k(s),t(s)\). Assume, for all sufficiently large \(s\),

\[
t(s)\le s-2,\qquad k(s')+t(s)\le s-1\quad(s'=s,s+1).       \tag{1}
\]

Suppose \(\Phi(x)\) depends only on \(s\), the bottom \(k(s)\)
bits of \(x\), and its top \(t(s)+1\) bits
\(\lfloor x/2^{s-t(s)}\rfloor\). No positive such function can
both tend to infinity with \(x\) and obey
\(r(x)\Phi(Tx)\le\Phi(x)\) at all sufficiently large odd inputs.

Put \(h(s)=s-t(s)\), and start with
\(z_0=2^s+2^{h(s)}-1\), which is odd and
\(-1\pmod{2^{h(s)}}\). If \(z\) has this property, then
\(Tz+1=3(z+1)/2\), so \(Tz=-1\pmod{2^{h(s)-1}}\).
Its scale \(s'\) is \(s\) or \(s+1\). By (1), all read low
bits at the new scale are already one. Set all its unread bits from
position \(k(s')\) through \(h(s')-1\) to one. This changes neither
read window nor scale, yields a representative \(z'\ge Tz\), and
restores \(z'=-1\pmod{2^{h(s')}}\). Repetition gives
\(z_{i+1}\ge(3/2)z_i\) while
\(\Phi(z_{i+1})=\Phi(Tz_i)\le\Phi(z_i)/r(z_i)\).

Since \(\log r(z)=-2\log(1+1/(3z))\ge-2/(3z)\), the
product of these losses is at least \(\exp(-2/z_0)>0\).
Thus \(\Phi(z_i)\) is bounded along representatives tending to
infinity, a contradiction. This sequence consists of actual integers
and tested odd edges, but its intervening changes of representative are
legitimate only because \(\Phi\) is constant on the declared classes.

Condition (1) is not automatic whenever some bit is unread. For example
\(k(s)=s-1,t(s)=0\) leaves a bit unread but violates the cross-scale
condition with \(s'=s+1\). No all-bits necessity is established.

## A summable CRT perturbation class

Suppose
\(\Phi(x)=h(x)F(s,x\bmod2^{k(s)}3^{j(s)})\), where \(h>0\)
is nondecreasing and satisfies the genuine local regularity bound

\[
h(z)/h(y)\le(z/y)^\theta\quad(z\ge y),\qquad\theta\ge0.    \tag{2}
\]

Assume \(k(s+1)\le k(s)+1\),
\(2^{k(s)+2}3^{j(s)}\le2^{s-1}\), and
\(\sum_s\epsilon(s)<\infty\), where
\(\epsilon(s)=4\cdot2^{k(s)-s}3^{j(s)}\).
Again a coercive positive \(\Phi\) cannot satisfy the odd-edge
Bellman inequality at every sufficiently large odd input.

To prove this, start at a sufficiently large scale and choose an odd
representative \(z=-1\pmod{2^{k(s)+2}}\). Its image \(y=Tz\)
has residue \(-1\pmod{2^{k(s)+1}}\). At its scale \(s'\in\{s,s+1\}\)
this implies \(y=-1\pmod{2^{k(s')}}\). The Chinese remainder
theorem lets one retain the residue modulo \(2^{k(s')}3^{j(s')}\)
and choose \(z'=-1\pmod{2^{k(s')+2}}\), with
\(|z'-y|\le2^{k(s')+2}3^{j(s')}=\epsilon(s')2^{s'}\), inside
the same dyadic shell. Existence within the shell follows because its
width is at least twice that modulus; choose the nearest admissible
integer that stays in the shell.

Summability permits starting where \(\epsilon(s)\le1/32\).
Then \(z'\ge(1-\epsilon(s'))y\ge(93/64)z>\sqrt2z\).
A dyadic scale is visited at most twice. If \(z'\le y\), monotonicity
of \(h\) is favorable; otherwise (2) costs at most
\((1+\epsilon(s'))^\theta\). Multiplying the Bellman inequalities
and these summable perturbation costs yields a finite upper bound on
\(\Phi(z_i)\), since \(\sum 1/z_i<\infty\) too. This
contradicts coercivity.

Dyadic doubling alone does not imply (2). For \(x\ge3\), take
\(h(x)=2^{\lfloor\log_2(x/3)\rfloor}\). It is nondecreasing
and \(h(2x)=2h(x)\), but \(h(3072)/h(3071)=2>3072/3071\).
The near-identity comparison genuinely needs (2). Neither profile proof
transfers verbatim to the minus or five maps: the first uses the
sign-specific identity \(Tz+1=3(z+1)/2\), and the five map can cross
two scales. No generalized no-go result for those maps is asserted here.
