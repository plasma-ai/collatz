---
name: theory/models_computation/tao_power_rate/L13864_subsets_in_moving_intervals/_proof
desc: |
  Invert each subset to an odd input. Inputs still
  away from one give a count independent of position.
  The other inputs give short intervals at dilates
  of the first-visit products. Integrate one interval
  of length two at a time and use the odd row law.
tags: []
sources: []
created: 2026-12-14T10:58:20Z
updated: 2026-12-14T10:58:20Z
---

# theory/models_computation/tao_power_rate/L13864_subsets_in_moving_intervals/_proof

[[theory/models_computation/tao_power_rate/L13864_subsets_in_moving_intervals/_index|..]]

***

Use the notation of the statement. The argument
works for fixed $m$ and for $m\to\infty$ with
$\ln m=o(n)$. In either case $m=2^{o(n)}$.

## 1. The exact count

For an odd positive $x$ let $Sx$ be the odd part
of $3x+1$. Write $G_q(x)$ for the date of $S^q x$
under $T$, so $G_0=0$ and each return from $v$
takes $v_2(3v+1)$ steps.

Prescribe the odd letters among dates $0,\ldots,h$
at exactly $a_1,\ldots,a_{2n+1}$. Through date $r-1$
the parities depend only on the input modulo $2^r$.
Adding $2^r$ to that input preserves these parities
and adds $3^k$ at date $r$ if there were $k$ odd
letters before $r$. Indeed each step halves the
difference and each odd step also triples it. Thus
exactly one choice of each new bit gives the
prescribed next parity. Iterating the map gives
$$
 2^{h+1}T^{h+1}x
     =3^{2n+1}x+\sum_{j=1}^{2n+1}2^{a_j}3^{2n+1-j}.
$$
The unique residue of the word is therefore $b$
in the statement. It is odd. The last letter is
odd too, so $G_{2n}(x)=h$.

Since $h\ge2n$, for all large $n$ we have
$R2^h/12^n+2m<2^{h+1}$ for every such $h$.
The interval in (1) then selects only least lifts.
Conversely each odd input satisfying that test
at its own $h=G_{2n}(x)\le12n$ gives exactly one
subset. Put $\tau_x=12^n x2^{-h}$. We have
$$
 N_n^{(m)}(t)
   =\sum_{\substack{x>0\ {\rm odd}\\ G_{2n}(x)\le12n}}
        \mathbf1_{\{\tau_x(1-2m/x)\le t<\tau_x\}} .           \tag{7}
$$
For $N_{n,i}$ use instead the interval
$$
 I_{x,i}=
 \left[\tau_x\left(1-\frac{2i+2}{x}\right),
       \tau_x\left(1-\frac{2i}{x}\right)\right) .              \tag{8}
$$
These intervals partition the one in (7) for
$0\le i<m$, including at ties.

At every finite $n$, each subset in the original
list contributes on $[L,U)$ with
$L=12^n(b-2m)2^{-h}$ and $U=12^n b2^{-h}$.
Thus its contribution to the mean is
$$
    \frac{1}{\ln R}
       \max\left(0,\ln\frac{\min(R,U)}{\max(1,L)}\right).
$$
The minimum is attained at $1$ or at some $U\in(1,R]$,
since the count can drop only at right endpoints.

With no cap on $h$ the inversion simply drops the
restriction $G_{2n}(x)\le12n$ in (7). This costs
$o(1)$ in the mean of $N_n^{(m)}/m$. At any $h$
there are $\binom{h-1}{2n-1}$ subsets. Each costs at
most $2\,12^n 2^{-h}/\ln R$ after division by $m$.
The weights $\binom{h-1}{2n-1}2^{-h}$ give the
law of the sum of $2n$ independent positive gaps
with probabilities $2^{-g}$. Each gap has
$\mathbb E(3/2)^g=3$. Hence the cost is at most
$$
        \frac2{\ln R}\left(108(2/3)^{12}\right)^n=o(1).
$$
By the partition this also bounds the average of
the costs for the $m$ individual intervals (8).
The uncapped count is a nonnegative sum over words.
By monotone convergence the bound gives a finite
measure, even if the count diverges at some points.
We may work without the cap for integrals.

## 2. Small inputs

Let $P(x)=T^u x$ at the first minimum of
$2^{u/128}T^u x$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
the laws of $P$ for uniform inputs through $X$
are tight as $X\to\infty$. Every invariant set $A$,
meaning $x\in A\Longleftrightarrow Tx\in A$, has
natural density equal to its probability under the
limiting law. If $A$ is nonempty, this density is
positive. Indeed from a member remove powers
of two and take one odd return to get an odd $v$
prime to three. Its minimizing state $P(v)$ is odd,
since halving decreases the tilted value. It remains
prime to three and is its own minimizing state by
restriction to the remaining path. This is a fertile
head, hence has positive limiting mass. Apply this
to $V$ and its complement. Thus $\rho>0$, and
$\rho=1$ exactly when all inputs reach one. Since
$2x\in V$ exactly when $x\in V$, subtracting the
even inputs through $2m$ gives $M_m/m\to1-\rho$
for growing $m$.

For every fixed $B>0$,
$$
        \#\{x\le Bm:x\in V,\ l(x)>n\}=o(m).                   \tag{9}
$$
For fixed $m$ the set is eventually empty. Otherwise
$2^{u/128}\le 2^{u/128}P(x)\le x$ gives
$u\le128\log_2 x=o(n)$ throughout the range.
Restrict $P(x)$ to a fixed finite set at arbitrarily
small limiting cost as a fraction of the inputs.
Those states in the set visiting one have bounded
remaining time. Hence on the retained visitors even
$h_0(x)\le n$ for large $n$. This proves (9).

First take $x$ with $S^{2n}x\ne1$. All $2n$
odd departures $v_j=S^jx$ are at least three,
since $S1=1$. Multiplying the return equations gives
$$
 \frac{t2^h}{12^n x}
    =\frac{t}{12^n S^{2n}x}
                  \prod_{j=0}^{2n-1}(3+1/v_j)
    \le R(25/27)^n=:\epsilon_n .
$$
For large $n$, $(2m+1)\epsilon_n<1$. Thus no odd
$x>2m$ in this case qualifies. For $x\le2m$
the displacement lies strictly between zero and
one, so $x$ contributes at every $t$ to precisely
the pair $i=(x-1)/2$. Also $2^h\le x(10/3)^{2n}$
puts it below the cap. The count from this case is
therefore constant in $t$, at least $M_m$ and,
by (9), equal to $M_m+o(m)$. The excess counts
visitors still away from one at the tested return.

## 3. Locations of the remaining intervals

Now $S^{2n}x=1$. Every further return from one
takes two steps. Consequently
$$
 h=h_0(x)+2(2n-l(x)),\qquad
 \tau_x=R^{l(x)-n}D(x).                                       \tag{10}
$$
By [[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]]
the closure $K_D$ of the products is a compact null
subset of $[b_0,1]$ for some $b_0>0$, and $\nu$
is atomless of mass $\rho$ there. This proves the
assertion on $E$. Every positive $D$ has exactly
one dilate $R^j D$ in $[1,R)$. The endpoint $R$
adds no mass by atomlessness, so $\Sigma$ has
mass $\rho$ and no atoms.

A contributing $x$ has $\tau_x>t\ge1$, hence
$l(x)>n$. By (9) the number through $Bm$ for
fixed $B$ is $o(m)$, uniformly in $t$. For $x>4m$
a contribution requires
$$
              1<\tau_x\le\frac{R}{1-2m/x}<2R .
$$
Thus $l(x)=n+j$ for $1\le j\le J$, with $J$
fixed so that $R^J b_0>2R$. Any compact subset
of $[1,R]\setminus E$ is a positive distance $d$
from the finite union of $R^j K_D$ for these $j$.
At a point of that compact subset, (7) forces
$$
                  d\le\tau_x-t\le2m\tau_x/x<4Rm/x .
$$
Such inputs also lie below a fixed multiple of $m$.
Equation (9) now proves local uniform convergence
to $p$ after division by $m$. For fixed $m$ every
excess is eventually zero there by integrality.
Since each $e_i$ is already counted everywhere,
the same gives eventual equality for a fixed pair
by using $m=i+1$.

The lower bound $M_m$ holds throughout $[1,R]$,
and one fixed point off $E$ supplies the matching
upper limit for the minimum. At fixed width this
also proves its eventual equality in (3). Almost
everywhere convergence gives convergence in
probability, which forces every median to converge
to the same constant after normalization.

## 4. Logarithmic lengths at large inputs

For a continuous $\psi$ on $[1,R]$ we show
$$
 \frac1m\sum_{i=0}^{m-1}
 \left|\int\psi N_{n,i}\,d\lambda
       -e_i\int\psi\,d\lambda-\int\psi\,d\Sigma\right|
                         \longrightarrow0 .                  \tag{11}
$$
By §1 we may omit the cap. For $S^{2n}x\ne1$
the absolute errors after removing $e_i$ sum to
$o(m)$ by §2. In the remaining case $x\le4m$ costs
$o(m)$ summed over $i$ by (9), since at each
$t$ a given $x$ contributes to at most one pair.

For $x>4m$ only the finitely many rows $l=n+j$
of §3 matter. All have $l\le2n$ for large $n$.
On each row use
[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863 (1), the odd input law]].
With $\beta=\log_2 R$ and $c=(\ln R)/2$, it gives
$$
 \sum_{\substack{x\in V,\ x\ {\rm odd}\\ l(x)=n+j}}
      \frac{\delta_{\tau_x}}x
       \ \Longrightarrow\ c\,(D\mapsto R^jD)_*\nu .             \tag{12}
$$
The same law gives total weight $o(1)$ on
$x\le 2^{\beta n/2}$, since the cutoff in
$(\log_2 x-\beta l)/\sqrt{2l}$ tends to $-\infty$
and the measures are tight. For any $x>4m$ the
logarithmic length of (8) is at most $4/x$,
by integrating $1/(x-s)$ over $2i\le s\le2i+2$.
Hence we may restrict to $x>2^{\beta n/2}$ at
cost $o(1)$ uniformly in $i$.

Extend $\psi$ by zero outside $[1,R]$. The integral
for such an $x$ is exactly
$$
 \frac1{x\ln R}\int_{2i}^{2i+2}
    \frac{\psi(\tau_x(1-s/x))}{1-s/x}\,ds .
$$
Since $s/x\le2m\,2^{-\beta n/2}=o(1)$ and
$\tau_x\le R^J$, this is
$2\psi(\tau_x)/(x\ln R)+o(1/x)$ uniformly in $i$
and $x$ away from any fixed neighborhoods of
$\tau_x=1,R$. In the neighborhoods both terms
are $O_\psi(1/x)$. By (12) their total cost has
upper limit tending to zero as the closed
neighborhoods shrink, since neither endpoint is
an atom. Thus (12) also applies to the extended
test and the total error is $o(1)$ uniformly in $i$.

Summing over $j$ gives $\int\psi\,d\Sigma$ since
$2c/\ln R=1$. The omitted $j\le0$ can meet the
interval only at $1$, of zero mass. This proves
(11). Summing inside the absolute value gives (4)
using $M_m/m\to p$. Testing with one gives the
means in (2) and (3) and both assertions in (5),
taking fixed $m=i+1$ for one pair.

## 5. The distribution of the means

For growing $m$ replace $A_{n,i}$ by $\rho+e_i$.
By (5) this costs $o(1)$ in the average of every
fixed Lipschitz test, including $u\mapsto|u-1|$.
The proportions of the two values $\rho,1+\rho$
tend to $\rho,1-\rho$ respectively. This proves
both parts of (6).

By §2 full convergence is equivalent to $\rho=1$.
The minimum and median tests follow from their
limits, the deviation test from $\rho>0$, and the
zeroth mean test from $e_0=0$. For $0<\epsilon<\rho$
the fraction above $1+\epsilon$ tends by (6) to
$1-\rho$. At $\rho=1$ it tends to zero for every
$\epsilon>0$. This proves all the equivalences.
