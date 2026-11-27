---
name: theory/g0_cycles/unit_support/L7869_cyclic_arc_power_acceptance/_proof
desc: |
  Author proof with exact hypotheses, controls and limits.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7869_cyclic_arc_power_acceptance/_proof

***

Every source state is prime to $m$: modulo each prime dividing $m$,
its predecessor equation has nonzero right side. Whole-period and arc
telescoping give

\[
 \prod_t\rho_t=\frac{2^A}{m^k},\qquad
 \prod_{t\ \mathrm{on\ arc}}\rho_t
   =\frac{2^B n_j}{m^\ell n_i}.
\]

The coefficient sum is $bk+d\ell=1$, and therefore

\[
 R_h=\prod_t\rho_t^{h_t}
    =\frac{2^E}{m}\left(\frac{n_j}{n_i}\right)^d
    =\frac{2^E V^p}{mU^p}. \tag{1}
\]

Here $d\ne0$. The positive odd integers $U,V$ are coprime and prime
to $m$. The numerator and denominator in (1) are thus coprime.
For

\[
 K=2^EV^p-mU^p,
\]

one has $\gcd(K,mU^p)=1$. The only candidate input $n$ for an
ordinary ratio $R_h=(mn+c)/(mn)$ is $n=cU^p/K$.
It is a positive integer exactly when $K=c$. In that case $n=U^p$
and the odd successor is $V^p$. All its primes occur in the original
source; no subsequent enlargement of support is needed.

For even $p$, both $U^p$ and $V^p$ are $1$ modulo $8$.
For $(m,c)=(3,1)$ the unit equation forces $2^E\equiv4\pmod8$,
so $E=2$. For $(3,-1)$ it forces $2^E\equiv2\pmod8$, so $E=1$.
For $(5,1)$ it would require $2^E\equiv6\pmod8$, which is
impossible. In the first case $U>1$ also gives $V^p<U^p$.

For odd $k$, the choice $\ell=(k+1)/2$, $d=2$, $b=-1$ makes the
necessary positive-unit condition $2B-A=2$. This is a necessary
condition on that arc, not a theorem supplying such an arc or forcing
its endpoint power equation. Even periods do not admit this choice.

## Closure and the controls

On the five-row ordinary path with inputs
$(143,215,323,485,91)$ and endpoint $137$, the vector
$(1,1,1,-1,-1)$ has actual ratio $235225/235092$.
Omitting the noncyclic boundary gives $235225/245388$ instead; their
quotient is $143/137$. Thus (1) uses actual cyclic closure.

The shared evidence checks every starting vertex and every coprime
arc length on the literal controls, with $d=d_0+qk$, $-2\le q\le2$,
where $d_0$ is the least positive inverse of $\ell$ modulo $k$,
omitting $d=0,1,-1$. It retains all selectors, including those rejected
by $E\le0$. There are no accepted selectors in these finite domains.
The rational word $(1,1,1,4)$ and its offset-$47$ clearing are checked
separately and yield no integer unit row. They are not substituted for
the integer source in the proposition. A cycle-forced acceptance or
counting theorem remains open.
