---
name: theory/g0_cycles/L12769_paid_seed_conductor_transport/_proof
desc: "Proper-arc determinants give the exact conductor gcd of a paid phase-difference seed."
tags: []
sources: []
created: 2026-10-29T17:29:38Z
updated: 2026-10-29T17:29:38Z
---

# theory/g0_cycles/L12769_paid_seed_conductor_transport/_proof

***

The complete cyclic rows are $2^{e_i}N_{i+1}=3N_i+D$.
Both $D$ and each numerator are prime to six, and the gcd with $D$
is unchanged by rotation. Therefore $G$ divides every numerator
difference and is coprime to $Q$. The quotient $Y$ is a positive
odd integer. Also $\gcd(X_i,c)=1$.

Composing the actual rows along the proper arc gives

$$2^s X_j=3^p X_i+cN_a.$$

Subtract $2^sX_i$ to obtain

$$2^s(X_j-X_i)=-(2^s-3^p)X_i+cN_a.$$

Taking gcd with $c$, and cancelling factors coprime to $c$, yields
$\gcd(X_j-X_i,c)=\gcd(2^s-3^p,c)$. Stripping powers of two and
three does not change this gcd because $c$ is prime to six.
For an actual step, division by a power of two and multiplication by
three are also units modulo $c$, so its gcd with $c$ is unchanged.
If the orbit reaches $c$, the initial gcd must be $c$.

Compose any actual prefix to get
$2^F Y_h=3^hY+cN(f)$. Multiplication by $QG$, followed by
$QGY=\Delta$ and $Gc=D$, gives the stated full-divisor identity.
When $Y=cz$, oddness of $c$ makes the exact valuations of $3Y+c$
and $3z+1$ equal. Induction proves the asserted scaling of the entire
ordinary orbit, without assuming it reaches one.

For a binary adjacent arc the determinant $2^{e_i}-3$ is $-1$ or $1$,
so its seed is coprime to $c$. This forbids exact unit arrival for that
seed when $c>1$, but is vacuous at actual $c=1$. The nonbinary source113
has $c=5$, phases $(19,31,49)$ and seed $(49-19)/6=5$; equality at
the unit is allowed. The evidence checks all1070 proper arcs of its
22 specified native binary records and this exact unit example.
The written argument, rather than that finite sample, proves the
general statement.
