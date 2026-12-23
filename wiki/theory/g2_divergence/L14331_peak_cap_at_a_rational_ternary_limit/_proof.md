---
name: theory/g2_divergence/L14331_peak_cap_at_a_rational_ternary_limit/_proof
desc: |
  A limiting suffix gives an integer backward path with slopes
  bounded away from zero. Counting small signed sites forces
  periodicity. Lift the lap to positive paths with either of
  two prescribed types of converging endpoint.
tags: []
sources: []
created: 2026-12-23T00:40:27Z
updated: 2026-12-23T00:40:27Z
---

***

We prove the [[theory/g2_divergence/L14331_peak_cap_at_a_rational_ternary_limit/_index|cap criterion of L14331]]
by elementary arithmetic. Read the departure parities of a path
backwards, writing $e_i$ for the parity $i$ steps before its endpoint
and $J_i=e_1+\cdots+e_i$. Put $J_0=B_0=0$ and
$$
 B_i=2B_{i-1}+3^{J_{i-1}}e_i,\qquad L_i=3^{J_i}2^{-i}.
$$
If $X_i$ is the site $i$ steps before the endpoint $w$ of a positive
path, composition gives
$$
 2^i w=3^{J_i}X_i+B_i .                                        \tag{3}
$$
For the signed map $S_d$ the offset is $dB_i$.

## A single history from varying paths

Choose a witness to (1) for each $n$. Pass to a subsequence on
which every fixed number of last parities stabilizes, by taking
nested infinite subsequences and then a diagonal. Every fixed
suffix exists eventually since $t\ge n$. For each $i$ put
$$
 z_i=\frac{2^i a-dB_i}{3^{J_i}}
     =dX_i-\frac{2^i(dw-a)}{3^{J_i}} .                         \tag{4}
$$
The left expression is fixed once the bits stabilize. The right
one is integral when $n\ge i$ because $J_i\le i$. For $i\ge1$
the subtracted integer is even. Thus $z_i$ has parity $e_i$,
since $d$ is odd. The recurrence for $B_i$ gives
$2z_{i-1}=3^{e_i}z_i+de_i$, so $S_d(z_i)=z_{i-1}$ and $z_0=a$.

At each fixed $i$, (3) and the cap give
$$
 1\le ML_i+\frac{B_i}{2^i w}.
$$
As $w\ge n\to\infty$ this gives $ML_i\ge1$ for every $i$.
If any $z_b$ were divisible by three, its only predecessor
would be $2z_b$, since $3\nmid d$. All further predecessors
would be even, giving $L_{b+j}=2^{-j}L_b$. This contradicts
the bound. In particular every $z_i$ is nonzero.

## Counting distinct signed sites

Suppose $u_0,u_1,\ldots$ are distinct nonzero integers with
$S_d(u_{i+1})=u_i$. We show
$$
 \sum_{i\ge0}|u_i|^{-1}<\infty .                               \tag{5}
$$
Let $A_m$ count the sites of magnitude at most $2^m$. For $m\ge1$
set aside the first $m$ indices. Among the remaining sites counted
by $A_m$, at most $A_{m-1}$ satisfy $|u_{i-m}|\le2^{m-1}$, since
their images $u_{i-m}$ are distinct.

If the $m$ steps from $u_i$ have $j$ odd departures, then
$$
 |u_{i-m}|\le 3^j\frac{|u_i|}{2^m}
              +\frac d2\sum_{k=0}^{j-1}(3/2)^k
           \le (1+d)3^j .
$$
The sum bounds each addition by ignoring later even halvings.
For the remaining images it follows that
$3^{j/2}>2^{(m-1)/2}/\sqrt{1+d}$.

The $m$ parities of a signed input correspond bijectively to
its residue modulo $2^m$. Equal parities halve the difference
at each step with a possible factor of three. Thus two inputs
differing by an odd multiple of $2^k$ first differ in parity
at date $k$. Each residue occurs at most three times in
$[-2^m,2^m]$, so summing $3^{j/2}$ costs at most
$3(1+\sqrt3)^m$ there. Consequently
$$
 A_m\le A_{m-1}+m+3\sqrt{2(1+d)}\,g^m,\qquad
 g=\frac{1+\sqrt3}{\sqrt2}<2 .
$$
Since $A_0\le2$ and $g>1$, this gives $A_m=O_d(g^m)$.
The sites with $2^{m-1}<|u_i|\le2^m$ cost at most
$2^{1-m}A_m$ in (5). Summing proves (5).

## The entire history is periodic

Fix any $b\ge0$. The tail $u_i=z_{b+i}$ has slopes
$P_i=L_{b+i}/L_b\ge1/(ML_b)$. The signed step implies
$$
 P_{i+1}|u_{i+1}|\le P_i(|u_i|+d/2),\qquad
 P_j|u_j|\le |u_0|\exp\left(\frac d2\sum_{i<j}|u_i|^{-1}\right).
$$
If this tail were injective, (5) and the positive lower bound on
$P_j$ would confine it to finitely many integers. Thus every tail
has a repeat. A repeat $u_i=u_j$ with $j>i$ gives
$S_d^{j-i}(u_0)=u_0$ by applying $S_d^i$ to the two copies and
following the path. Hence every $z_b$ is periodic. Its cycle
contains $a=S_d^b(z_b)$, so all these cycles coincide.
Each site has just one predecessor on that cycle.

Let $p$ be the period. Then $L_{kp}=L_p^k$, so $L_p\ge1$.
Equality would give $3^{J_p}=2^p$ with $p>0$. Also
$$
 L_i(z_i+d)-L_{i+1}(z_{i+1}+d)
 =\begin{cases}
   0 & e_{i+1}=1,\\
   dL_i/2 & e_{i+1}=0.
  \end{cases}
$$
Comparison at $i$ and $i+p$ gives $z_i+d\le0$ since
$L_{i+p}=L_pL_i>L_i$. This proves (2).

## Realizing the exact cap on converging paths

Conversely repeat the lap in (2) backwards. Since $L_{i+p}=L_pL_i$,
the cap inequality holds at every length. The same predecessor
argument excludes $3\mid a$. Take a multiple $t$ of $p$ large
enough for $J_t\ge n$, possible since $L_p>1$. In particular
$t\ge n$.

Choose arbitrarily large integers $w$ with
$dw\equiv a\pmod{3^{J_t}}$. We can take $w$ in either of the
two families in the statement. Indeed
$v_3(4^r-1)=1+v_3(r)$ for $r\ge1$. For $3\nmid r$ the binomial
expansion of $(1+3)^r$ gives valuation one after subtracting one.
Cubing a number congruent to one modulo three increases this
valuation by one, by factoring the difference of cubes. Thus
$4$ generates the subgroup congruent to one modulo three in
the units modulo $3^l$ for $l\ge1$. Multiplying by $2$ supplies
the other coset, so powers of two reach the required unit class.
Using $4$ modulo $3^{J_t+1}$ also makes $(4^k-1)/3$ traverse
every residue modulo $3^{J_t}$. The residues repeat in each family.

For $0\le i\le t$ define
$$
 X_i=\frac{2^i w-B_i}{3^{J_i}},\qquad
 dX_i=z_i+2^i\frac{dw-a}{3^{J_i}} .
$$
The second expression is integral by the congruence, and the
first has denominator a power of three. Since $3\nmid d$, each
$X_i$ is integral. All are positive for sufficiently large $w$.
For $i\ge1$, $X_i$ has parity $e_i$ as the added term in $dX_i$
is even. Thus (3) gives $T(X_i)=X_{i-1}$ and $X_0=w$.
The nonnegative $B_i$ give $w\ge L_i X_i$, so every
$X_i\le Mw$, including when $ML_i=1$. Taking $y=X_t$ proves (1).
A power of two reaches one by halvings. The odd endpoint
$(4^k-1)/3$ first goes to $2^{2k-1}$.

The internal predecessors on the cycle are unique and extra laps
only increase the slopes at corresponding positions. Taking the
ceiling of the largest reciprocal slope in the first lap therefore
gives the least integer cap.
