---
name: theory/g0_cycles/unit_support/L7867_accepted_loop_descent/_proof
desc: |
  Author proof with exact hypotheses, controls and limits.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7867_accepted_loop_descent/_proof

***

## Normalization and nontriviality

Call an edge proper when $g_i>1$. The raw equations compose to

\[
 D N_0=c(C+B),\quad D=2^E-m^r,\quad
 C=\sum_{i=0}^{r-1}m^{r-1-i}2^{A_i},\quad
 B=\sum_{i=0}^{r-1}m^{r-1-i}2^{A_i}(g_i-1),
\]

where $A_i=\sum_{j<i}e_j$ and $E=A_r$. Thus $D$ has sign $c$.
The unique unit-word solution is $x_0=cC/D$. Rotating this calculation
shows $0<x_i<N_i$ at every phase when some edge is proper. These are
the normalization identities of
[[theory/g0_cycles/unit_support/L7864_offset_homogenization/_index|L7864]].

For $m=3,c=1$, divide each edge by its actual endpoint gcd and put
$u_i=N_i/g_i$, $v_i=N_{i+1}/g_i$. Then

\[
 3u_i+1=2^{e_i}v_i,\qquad \prod_i u_i=\prod_i v_i.
\]

If all $e_i\ge2$, then $v_i\le(3u_i+1)/4\le u_i$.
Equality of the products forces equality everywhere, so $u_i=v_i=1$
and $N_i=N_{i+1}$ on every edge, contrary to the distinct-vertex
hypothesis. Some exponent is therefore $1$. A constant positive
unit-word solution at that edge would satisfy $3x+1=2x$, which is
impossible. The normalized cycle is nonconstant. If integral, its
states are odd by their unit equations, and its maximum is strictly
smaller than the raw maximum.

Consequently, if a proper simple accepted loop can be selected among
the vertices of a nontrivial positive cycle of least maximum, and its
normalization is integral, it contradicts that minimality. Primes of
the descendant need not remain in the source support for this closing
argument. Existence and integrality of the selected loop remain open.

## Compression to proper edges

Let $\delta_i=N_i-x_i>0$. Enumerate the proper edges cyclically by $s$.
After proper edge $s$, let $Y_s$ be its target. The following unchanged
run, ending at the next proper-edge tail, has length $r_s$ and exponent
sum $B_s$; both may be zero. Along it,

\[
 \delta_{\rm start}=2^{B_s}t_s,\qquad
 \delta_{\rm end}=m^{r_s}t_s.
\]

Subtracting the unit equation at proper edge $s$ gives

\[
 2^{e_s+B_s}t_s-m^{r_{s-1}+1}t_{s-1}=c(g_s-1). \tag{1}
\]

The system is unique: successive substitution around it has total
coefficients $2^E$ and $m^r$, whose difference $D$ is nonzero. The
normalization already supplies its positive rational solution.

If the normalization is integral, every $x_i$ is odd. Both endpoint
defects are even integers. Since $m$ and $2$ are coprime, the displayed
endpoint equations force $t_s$ to be an integer; the end equation,
with odd coefficient $m^{r_s}$, makes it even. Conversely, if all
$t_s$ are even integers, the defect at an interior position $j$ of a
run is

\[
 m^j2^{B_s-(e_{\rm first}+\cdots+e_j)}t_s.
\]

It is an even integer. Every normalized state is therefore a positive
odd integer. This proves the equivalence in the statement. Moreover,
$t_s\ge2$ and positivity at the start of the run give
$Y_s>2^{B_s+1}$.

For a single proper edge, (1) reduces to $Dt=c(g-1)$.
The common-denominator criterion is $|D|\mid g-1$; when it holds,
$D$ is odd and $g-1$ even, so the resulting $t$ is even.

## Why arbitrary clearing is insufficient

For any exponent word with $cD>0$, clearing its rational unit cycle by
$|D|$ gives positive odd states $C_i$, satisfying
$mC_i+c|D|=2^{e_i}C_{i+1}$. Each $C_i$ is prime to $m$ and odd, and

\[
 \gcd(C_i,C_{i+1})=\gcd(C_i,D).
\]

Thus its offset $|D|$ is its actual endpoint gcd exactly when the
normalized unit word is already integral. The word $(1,1,1,4)$ has
clearing $(65,121,205,331)$ and offset $47$, but all endpoint gcds
are $1$. It is not an accepted gcd loop.

Even accepted loops can fail integrality. The actual ordinary path
supplies the loop

\[
 N=(143,215,323,485,91),\quad e=(1,1,1,4,1),\quad
 g=(1,1,1,1,13),
\]

whose normalization is $(323,491,743,1121,211)/13$.
The shared evidence enumerates the full specified finite raw graphs;
all fifteen proper simple-loop records fail the necessary height
inequality on some unchanged run. This is a finite-domain conclusion.

Proper accepted loops with integral normalization do exist in the
controls: for $5x+1$, the raw loop $(429,1079,2739)$ has exponents
$(1,1,5)$ and gcds $(13,83,33)$, and normalizes to $(13,33,83)$.
Its maximum exceeds the source maximum. This preserves the distinction
between an arbitrary representation and a loop selected below the
height of an actual source. The nontriviality argument uses $3x+1$;
the defect identities themselves hold for either sign and odd multiplier.
