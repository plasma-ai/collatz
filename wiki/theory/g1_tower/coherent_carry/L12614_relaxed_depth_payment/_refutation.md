---
name: theory/g1_tower/coherent_carry/L12614_relaxed_depth_payment/_refutation
desc: Verification of the formal H1 word, fixed eliminated height bound, finite tail potentials, and failure of every linear payment.
tags: []
sources: []
created: 2026-10-29T19:37:44Z
updated: 2026-10-29T19:37:44Z
---

# theory/g1_tower/coherent_carry/L12614_relaxed_depth_payment/_refutation

***

Let $d_j=\lceil\log_2(j+1)\rceil=\operatorname{bitlength}(j)$ and
concatenate $1^{d_j}0$ for $j=1,2,\ldots$. Each head depth grows at
most logarithmically in its index, while elapsed clocks grow at least
linearly, so every future envelope is finite and attained.
Adjacent head depths increase by at most one, and distinct successive
heads are at least two clocks apart. It follows that every head is pd:
future heads increase $3d$ by at most three per run while losing at
least four to the elapsed-clock term; internal run positions have
still smaller scores.

At any position of a late run $j$, either at least $d_j/2$ ones remain,
giving envelope at least $3d_j/2$, or the next head lies at most
$d_j/2+1$ clocks away and has depth at least $d_j$, giving envelope at
least $2d_j-2$. This includes the intervening zero. Hence $E_n\to\infty$.
Run $j$ contributes $d_j(d_j+1)/2$ over $d_j+1$ clocks. Since $d_j$
tends to infinity, the depth average tends to infinity along run ends.

The odd letter with $s$ preceding odd letters has depth at most $s+1$.
Indeed at head $j$, $s\ge j-1$ and $d_j\le j$; within the run $s$
increases and the depth decreases. Consequently
$D(N)\le S(N)(S(N)+1)/2$, which implies $W_0=0$ because $N\ge S(N)$.

For the stronger height hypotheses take the fixed value $B=3$.
At head $j\ge2$,

$$
S-Z=\sum_{i<j}(d_i-1)\ge j-2.
$$

If $d_j=d\ge2$, then $j\ge2^{d-1}$ and
$d\le2+2^{d-2}\le3+(j-2)/2$. The initial head also satisfies the bound.
Within a run depth decreases and $S-Z$ increases. At the zero depth
is zero and $S-Z\ge0$. Thus at every clock

$$
d_n\le3+\frac{S(n)-Z(n)}2
\le3+\log_2(3/2)(S(n)-Z(n)),
$$

$$
d_n\le3+\frac23S(n)-\frac12Z(n).
$$

Summing the weaker odd-letter estimate $d\le3+2s/3$ gives
$D(N)\le3S(N)+S(N)(S(N)-1)/3$. The required initial bound holds
because $W_0=0$.

Every tail maximum $W_n$ is finite. If $n$ lies in run $j$ or its
following zero, then after $s$ later odd letters the current run index
is at most $j+s+1$. Its depth is at most
$b+s$, where $b=\operatorname{bitlength}(j+2)$. A prefix with $s$
odd letters therefore has objective at most
$s(b-5/2)-s^2/2$, negative for $s\ge2b$. Only finitely many earlier
letters need testing. Horizon zero gives $W_n\ge0$.

Since $D(N)/N$ is unbounded along run ends, nonnegativity of $W_N$
and $W_0=0$ make any proposed finite $G+CN$ payment impossible.
For the concrete rate-zero triangular budget at $B=3$, the first
103 letters give $D=213$, $S=82$, and $W_{103}=W_0=0$, so
$W_{103}-W_0+D-206=7>6$.

The missing integer hypothesis is not hidden at a limiting step. The
word begins 1011. Its complete prefix has $S=3,T=29$, and hence
$27M+29\equiv0\pmod{16}$ requires $M\equiv9\pmod{16}$.
There is no positive integer $M<8$ in that cell. Thus the displayed
formal $B$ is a bound on the relaxed depth tape, not the height of a
coherent ordinary source. No integer orbit or L527 counterexample is
constructed.
