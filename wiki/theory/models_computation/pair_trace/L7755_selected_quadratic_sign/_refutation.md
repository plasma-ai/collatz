---
name: theory/models_computation/pair_trace/L7755_selected_quadratic_sign/_refutation
desc: "The original interval and unequal return cuts give a positive exact quadratic correction at horizon 55."
tags: []
sources: []
created: 2026-10-27T08:43:54Z
updated: 2026-10-27T08:43:54Z
---

# theory/models_computation/pair_trace/L7755_selected_quadratic_sign/_refutation

***

This is an author-recorded finite refutation. Write $x_u=T^u(m)$,
$o_u=\#\{v<u:x_v\text{ odd}\}$,
$\tau_m=\min\{u\ge1:x_u<m\}$, and
$\sigma_m=\min\{u\ge1:3^{o_u}<2^u\}$.
For $N=2^k$ put $t=k+2$, $J=\lfloor(H-t)/4\rfloor$, and let
$q_m$ be $t$ plus the first $1\le j\le J$ with $x_{t+j}\le x_t$,
or $t+J$ if there is no such $j$. Use $q_m=t$ when $J=0$.
Only sources with $\tau_m>t$ are selected before applying the remaining
conditions in the statement.

The fair probabilities are defined exactly by

$$
P^0_l(o,u)=
\begin{cases}
0,&3^o<2^u,\\
1,&3^o\ge2^u,\ l=0,\\
\tfrac12\bigl(P^0_{l-1}(o,u+1)+P^0_{l-1}(o+1,u+1)\bigr),
 &3^o\ge2^u,\ l>0.
\end{cases}
$$

At $N=16,H=55$ the selected sources are 27 and 31, with
$q_{27}=11,q_{31}=8$. The exact total selected reference mass is
$3035157975289/2^{46}$, and both sources survive the coefficient
boundary through 55. Following each original integer orbit, compute
$M_u$ by the finite recurrence above and
$d_u=M_{u+1}-M_u$. Summing the indicated finite rational terms gives

$$
\Xi_{16}(55)
=\frac{1672445723270650983672236123}
       {2475880078570760549798248448}>0.
$$

The retained executable recomputes these terms with fractions, checks
their exact total, and also verifies the independent quadratic telescope

$$
\sum_{m,u}d_u^2=\sum_mM_{q_m}(1-M_{q_m})+\Xi_{16}(55).
$$

Indeed $V(M)=M(1-M)$ obeys
$V(M+d)-V(M)=(1-2M)d-d^2$, and its terminal value is zero
at either terminal indicator. The missing sign is therefore a substantive
false assertion, rather than a dropped boundary in that identity.
