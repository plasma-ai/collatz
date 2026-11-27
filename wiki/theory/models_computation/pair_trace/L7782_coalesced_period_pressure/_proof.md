---
name: theory/models_computation/pair_trace/L7782_coalesced_period_pressure/_proof
desc: "Complete ternary periods of maximal inverse heights have a strict exponential pressure gain below the fair numerator seven."
tags: []
sources: []
created: 2026-10-28T01:26:30Z
updated: 2026-10-28T01:26:30Z
---

# theory/models_computation/pair_trace/L7782_coalesced_period_pressure/_proof

***

By [[theory/models_computation/pair_trace/L7781_coalesced_endpoint_transport/_index|the literal periodic recurrence]],
it suffices to work on $q=3^n$ endpoint classes.
A length-$n$ inverse word with $o$ odd branches is valid on one class
modulo $3^o$, hence on $3^{n-o}$ classes modulo $q$.
Indeed the successive odd divisions impose one affine congruence with
coefficient a power of two, invertible modulo $3^o$; its reduction at each
earlier odd division supplies that earlier congruence.
Every valid inverse branch stays positive for a positive endpoint in the
$+1$ map. The maximum of the valid $v^o$ is at most their sum, so

$$
R_n(v)\le\sum_{o=0}^n {n\choose o}3^{n-o}v^o=(3+v)^n.
$$

For the second bound, sum the max recurrence over the complete period.
The even-parent sum is $3R_{n-1}(v)$ and the odd-parent sum is
$vR_{n-1}(v)$. There are $3^{n-1}$ collisions, each subtracting a minimum
at least one when $v\ge1$. Thus

$$
R_n(v)\le(3+v)R_{n-1}(v)-3^{n-1}.
$$

Solving from $R_0(v)=1$ gives the stated second bound.

Put $\beta=2^{7/3}$, so $4=\beta^{6/7}$. Concavity of $u^{6/7}$ gives

$$
\frac{R_n(4)}{3^n}
 \le\left(\frac{R_n(\beta)}{3^n}\right)^{6/7}
 \le(1+\beta/3)^{6n/7}.
$$

The integer comparison $126^3>128\cdot25^3$ gives $\beta<126/25$.
Consequently $R_n(4)\le[3(67/25)^{6/7}]^n$.
Finally

$$
\frac{\rho^7}{7^7}
 =\frac{197832481803603}{201060302734375}<1.
$$

No Haar statement about a fixed ordinary orbit follows from these finite
period sums. Unit reflection preserves the bound; it cannot alone
distinguish the minus-map control.
