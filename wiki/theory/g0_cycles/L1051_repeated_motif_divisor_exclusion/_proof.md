---
name: theory/g0_cycles/L1051_repeated_motif_divisor_exclusion/_proof
desc: "Argument and exact scope for L1051."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1051_repeated_motif_divisor_exclusion/_proof

***

Use the usual closure $x=\rho/\Delta$. Put

$$
X=2^{h+2},\quad Y=3^h,\quad D=X-Y,\quad r=3^h-2^h,
\quad K=hp+q,\quad A=(h+2)p+q.
$$

The block $V$ has conductor $D$ and numerator $r$; the word $1^q$
has numerator $3^q-2^q$. Composing these affine maps and summing the
geometric series for $V^p$ gives

$$
D\rho(w)-r\Delta(w)
=(D+r)X^p(3^q-2^q)
=3\,2^hX^p(3^q-2^q). \tag{1}
$$

If $\Delta\mid\rho$, (1) implies $\Delta\mid(3^q-2^q)$:
only the coefficient $3\,2^hX^p$ is cancelled, and it is coprime to
$\Delta$. No coprimality of $D$ is required.

For $q\ge1$, positivity and integrality therefore give

$$
0<\Delta\le3^q-2^q,\qquad
\varepsilon=\Delta/2^A<3^q/2^A<3^{-hp}.
$$

Writing $\delta=\log_2 3$, positive conductor gives
$2p>(\delta-1)K$. Since $h\ge1$ and $\delta>3/2$,
$\varepsilon<2^{-3K/8}$. [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective two-logarithm measure]], with the same
$1-e^{-\Lambda}$ estimate, gives
$\varepsilon>1/(1080K^{133/10})$.
Consequently $2^{15K}<1080^{40}K^{532}$.
The exact base and monotonicity checks

$$
2^{5100}>1080^{40}340^{532},\qquad
2^{15}340^{532}>341^{532}
$$

prove $K<340$. If $h\ge4$, then $A/K\le(h+2)/h\le3/2<\delta$,
so no positive conductor exists. Enumerate $h\in\{1,2,3\}$,
$p,q\ge1$, $hp+q<340$. Test first
$0<\Delta\le3^q-2^q$ and $\Delta\mid(3^q-2^q)$.
The sole survivor is $(h,p,q)=(1,1,2)$, with $\Delta=5$, $\rho=49$;
full divisibility fails. The evidence checks this complete remainder.
For $q=0$, repetition fixes $\rho/\Delta=r/D$; its values for
$h=1,2,3$ are $1/5,5/7,19/5$, all nonintegral. This completes the family.

The literal three-block instances are

$$
5\cdot3433-1805=6\cdot8^3(3^2-2^2),
$$

and

$$
7\cdot42125-5\cdot9823=12\cdot16^3(3^2-2^2).
$$

The first has $\gcd(5,1805)=5$. The second is $(1,3)^3 1^2$,
whose cyclic blocks are $((4,2),(2,2),(2,2))$.
Both force the impossible divisibility $\Delta\mid5$.

For a general parse into fixed words $U,V$, the same composition rule gives

$$
D(V)\rho(w)-\rho(V)\Delta(w)
=[D(V)\rho(U)-\rho(V)D(U)]S_U,
$$

where $S_U$ is the sum of prefix/suffix monomial weights at the
$U$ occurrences. The proof above succeeds because those occurrences form
one geometric run. Unrestricted interleaving leaves unboundedly many
terms and no proved sufficiently small residual. For letters $1,2$,
the exact identity is already $S_1=(\rho-\Delta)/2$; on an integer
candidate $x\ge3$, this is $\Delta(x-1)/2\ge\Delta$.
It introduces no additional integrality condition.
