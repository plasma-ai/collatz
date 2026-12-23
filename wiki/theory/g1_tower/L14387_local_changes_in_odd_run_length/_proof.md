---
name: theory/g1_tower/L14387_local_changes_in_odd_run_length/_proof
desc: |
  Subtract a periodic rational orbit on each stretch of equal
  run lengths. Weight by the actual even count to get a common
  recurrence. A grid near the changes propagates equal sums to
  dates where their integer coefficients can be recovered.
tags: []
sources: []
created: 2026-12-23T00:53:06Z
updated: 2026-12-23T00:53:06Z
---

# theory/g1_tower/L14387_local_changes_in_odd_run_length/_proof

[[theory/g1_tower/L14387_local_changes_in_odd_run_length/_index|..]]

***

Use the notation of [L14387](_index.md), writing $k,P,R$ for
the parameters at $m$. The argument uses integer divisibility
and counting. All logs are binary. Put $g=\log(3/2)$, so
$$
              \frac12<g<\frac35
$$
by $(3/2)^2>2$ and $(3/2)^5<8$.

## 1. A common recurrence

The positive constant term on each odd branch and the bound
$x_{t+1}+1\le(3/2)(x_t+1)$ give
$$
       x\,3^{t-e(t)}2^{-t}\le x_t\le (x+1)(3/2)^t .
$$
Since $a_j\to\infty$ and $d$ is fixed, the mean block length
tends to infinity. Each completed block contributes $d$ even
departures and the unfinished block at most $d$. Thus $e(t)=o(t)$
and $\log x_t=gt+o(t)$.

Group consecutive blocks of equal length into stretches. There
are at most $k+1$ stretches meeting $[m,6m)$. On each, continue
its block $1^a0^d$ periodically in both directions. At any
phase the $p=a+d$ prescribed affine branches compose to
$$
                v\longmapsto\frac{3^a v+C}{2^p},
                  \qquad 0<C\le p3^p .
$$
Indeed let $I$ be the positions of ones in the rotated word,
numbered from zero. If $u_i$ counts the ones after position $i$,
then $C=\sum_{i\in I}2^i3^{u_i}$ with $u_i\le p-1-i$.
For all large $m$ every block meeting the window has
$3^a>2^p$ because $a_j\to\infty$. Its fixed point in the chosen
phase is $-C/(3^a-2^p)$. Applying the first branch takes it to
the fixed point of the rotated word, by composition and uniqueness.

Let $r_t$ be the fixed point for the phase at $t$ of the
stretch containing $t$. Include one factor $3^a-2^p$ per stretch
meeting the window in a product $D$. Thus $Dr_t$ is integral,
$-P3^P\le r_t<0$ and $\log D=O((k+1)P)$. Set
$$
 Z_t=3^{e(t)}D(x_t-r_t),\qquad
 A=1+e(6m)+(k+1)P+\log(2m).
$$
These $Z_t$ are positive integers and the preceding bounds give
$$
           2^{gt}\le Z_t\le 2^{gt+O_x(A)} .                    \tag{2}
$$

For $t,t+1$ in the window let $r'_{t+1}$ be the continuation
from $r_t$ on the current stretch. On an odd departure the
affine difference is multiplied by $3/2$. On an even departure
it is halved and $3^{e(t)}$ acquires a factor of three. Hence
$$
 \begin{aligned}
 2Z_{t+1}&=3Z_t+\delta_{t+1},\\
 \delta_{t+1}&=2\cdot 3^{e(t+1)}D(r'_{t+1}-r_{t+1}).
 \end{aligned}                                                \tag{3}
$$
The continuation uses the old denominator, also a factor of $D$.
Thus the errors are integers of magnitude at most $2^{O(A)}$,
zero except possibly at changes. A change at $m$ is counted
in $k$ but no step into $m$ is needed.

## 2. Putting the changes near a grid

Suppose (1) fails. Along a subsequence satisfying the hypotheses
we have $k\le(1-\eta)\log R/\log 100$ for some fixed $0<\eta<1$.
Set $Q=\lceil R^{\eta/3}\rceil$. For $i=0,\ldots,100^k$ take the
vector with coordinates
$$
          \left\{\frac{iQ(c-m)}{5m}\right\}
$$
over the $k$ change dates $c$, with braces denoting fractional
part. Divide each coordinate into $100$ equal intervals. Two
vectors occupy the same box. Multiplying the positive difference
of their indices by $Q$ gives an integer $q$ with
$$
 Q\le q\le Q100^k=O(R^{1-2\eta/3})=o(R).
$$
For $M=5m/q$ each $c$ is within $M/100$ of a grid point $m+vM$
with $v$ integral. When $k=0$ take $q=Q$.

We have $M\to\infty$ and $M=o(m)$ since $q\to\infty$ and
$q=o(m^{1/3})$. In particular
$$
 \frac{q(1+e(6m))}{m}\le\frac qR=o(1),\qquad
 \frac{q(k+1)P}{m}=O(m^{-1/6}\log m).
$$
Also $q\log(2m)/m=o(1)$, giving $A=o(M)$. This permits
different odd fractions on the stretches.

## 3. Moving an equality forward

Take
$$
 n=\lfloor 2q/5\rfloor,\quad \ell_*=q-n-1,\quad
 h=\lfloor M/50\rfloor,\quad r=\lceil M/25\rceil,
$$
$$
 s_i=\lfloor m+(i+1)M\rfloor-h\quad(0\le i<n),\qquad
 t_\ell=\lfloor\ell M\rfloor\quad(0\le\ell\le\ell_*).
$$
Each sample $s_i+t_\ell$ precedes $m+(i+\ell+1)M$ by at
least $h$ and less than $h+2$. The grid indices run from
$1$ to $q-1$, so every sample lies inside the window for
large $m$. Each interval
$(s_i+t_\ell,s_i+t_{\ell+1}]$ can meet only the change
neighborhood of the first of its two grid points. Indeed
$h>M/100$ and $h+2+M/100<r$ eventually. Every error in
that interval therefore occurs in its first $r$ steps.

For $\ell<\ell_*$ put $u=s_i+t_\ell$ and
$b=t_{\ell+1}-t_\ell=M+O(1)>r$, independent of $i$. From (3),
$$
 2^b Z_{u+b}=3^b Z_u+3^{b-r}E_{i\ell},\qquad
 E_{i\ell}=\sum_{j=1}^r2^{j-1}3^{r-j}\delta_{u+j}.
$$
The weights sum to $3^r-2^r$, so
$|E_{i\ell}|\le 2^{r\log 3+O(A)}$.

For integer digits $0\le v_i<B=\lfloor 2^{9M/10}\rfloor$ put
$$
                X_\ell(v)=\sum_{i<n}v_i Z_{s_i+t_\ell}.
$$
If $X_\ell(v)=X_\ell(v')$, the odd factor $3^{b-r}$ can be
cancelled modulo $2^b$. Thus $2^b$ divides
$\sum_i(v_i-v'_i)E_{i\ell}$. Its magnitude is at most
$$
 nB\,2^{r\log 3+O(A)}
       \le 2^{(9/10+(\log 3)/25)M+o(M)}<2^b,
$$
since $\log n=O(A)$ and $\log 3<8/5$. The sum vanishes,
giving $X_{\ell+1}(v)=X_{\ell+1}(v')$. An initial equality
persists through $\ell_*$.

## 4. Recovering the digits

Write $t=t_{\ell_*}$ and put
$$
 S=s_{n-1}-s_0=2m+O(M),\qquad
 \lambda_i=(3/2)^{s_i-s_0},\qquad
 W=Z_{s_{n-1}+t}/\lambda_{n-1}.
$$
By (2), $\log W\ge g(s_0+t)=4gm+O(M)$, since
$(q-n)M=3m+O(M)$. Solve (3) backwards from the last sample
to each $u=s_i+t$. With $w=s_{n-1}+t$ this gives
$$
 Z_u=(2/3)^{w-u}Z_w-
           \frac13\sum_{j=1}^{w-u}(2/3)^{j-1}\delta_{u+j}.
$$
The first term is $\lambda_i W$ and the absolute weights on
the errors sum to at most one. Consequently
$$
               |Z_{s_i+t}-\lambda_i W|\le 2^{O(A)} .
$$
An equality at the final shift implies
$$
 \left|\sum_{i<n}(v_i-v'_i)\lambda_i\right|
     \le \frac{nB\,2^{O(A)}}{W}
     \le 2^{-4gm+o(m)}<2^{-S}
$$
because $4g>2$. The denominator divides $2^S$, giving equality
of the two sums of powers. After multiplication by $2^S$, the
coefficient of digit $i$ is
$3^{s_i-s_0}2^{s_{n-1}-s_i}$. Reduce modulo
$2^{s_{n-1}-s_{n-2}}$ to recover the last digit, whose
coefficient is odd. Each adjacent spacing is $M+O(1)$, so
every such modulus exceeds $B$ for large $m$. Subtract the
last term, divide by that power of two and repeat. The lists
agree throughout.

Consequently $X_0$ takes $B^n$ different integer values. Since
$nM=2m+O(M)$ and $n=o(m)$, their count has logarithm
$n\log B=9m/5+o(m)$. But $s_{n-1}\le3m$, so by (2) they all
lie between zero and $nB\,2^{3gm+O_x(A)}$. This allows at most
$2^{3gm+o(m)}$ integers. Since $3g<9/5$, this is too few for
all large $m$. The contradiction proves (1).

## 5. Consequence for the run lengths

For fixed $0<\epsilon<1$ and large $J$ with $a_J\le(\log J)^2$,
use the disjoint windows with $m=6^i$ and
$J^\epsilon\le m\le J/6$. Every block meeting them has index
at most $J$ since $b_j\ge j-1$. Eventual monotonicity and
$a_j\to\infty$ give $P(m)\le a_J+d\le\sqrt m$ for large $J$.
Also $R(m)\to\infty$ since $e(6m)=o(m)$. Hence (1) gives at
least one change in each window eventually. Any sequence of
exceptions would itself satisfy the hypotheses of (1).

Taking $\epsilon=1/2$ and counting increases gives
$a_J\gg\log J$ for all large $J$, including those with
$a_J>(\log J)^2$. Thus $e(t)=O(t/\log t)$. Indeed if $u$ blocks
are completed by $t$, then $e(t)\le d(u+1)$. For $u>\sqrt t$
the last half of those blocks have total length $\gg u\log t$,
and for $u\le\sqrt t$ the bound follows directly.

It follows that $R(m)\gg\log m$. For each fixed $\epsilon$,
(1) now gives at least $(1-o(1))\log\log J/\log 100$ changes
per window uniformly, again by the sequence criterion. There
are $(1-\epsilon)\log J/\log 6+O(1)$ windows, and each change
increases the length by at least one. Sum and let $\epsilon$
decrease to zero to obtain
$$
          \liminf_{J\to\infty}\frac{a_J}{(\log J)\log\log J}
                \ge\frac{1}{(\log 100)(\log 6)} .
$$
Indices with $a_J>(\log J)^2$ already satisfy this lower bound.
