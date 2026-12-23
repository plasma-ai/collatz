---
name: theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/_proof
desc: |
  Count suffixes across all targets near the singularity.
  For larger distances integrate the kernel at the first
  crossing of each level. A change of measure on products
  supplies the matching lower bound.
tags: []
sources: []
created: 2026-12-22T23:03:57Z
updated: 2026-12-22T23:05:36Z
---

# theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/_index|L14198]].
All sums over $x$ run over positive odd integers. We use
[[theory/models_computation/tao_power_rate/L13868_weighted_jumps_at_one_denominator/_index|L13868 (1) and (2)]]
for the weights, their limit and summability, and its
[[theory/models_computation/tao_power_rate/L13868_weighted_jumps_at_one_denominator/_proof|proof (11) and (13)]]
for two uniform estimates specified below.

## 1. The exponent and a moment bound

Write $c_i=3^{w_i}/2$, $b_i=w_i/2$. Then
$U_{i+1}=c_iU_i+b_i$ and $\rho_s=\mathbb E c_i^s$.
This strictly convex function equals one at zero,
has $\rho_3=15/16$ and satisfies $\rho_{13/4}>1$.
For the last inequality use $3^{1/4}>13/10$ and
$2^{1/4}<119/100$, giving
$$
 3+27\cdot13/10>32\cdot119/100 .
$$
Thus the unique positive root $\kappa$ of $\rho_s=1$
satisfies $3<\kappa<13/4$. Since $3^{12}>2^{19}$ we have
$p>7/12$.
In particular
$$
 0<\gamma<8/3,\qquad (3/2)^{8/3}<3,                          \tag{3}
$$
where the second inequality follows from $3^5<2^8$.
Independence of $c_i$ and $U_i$ and the triangle inequality give
$$
 \|U_{i+1}\|_3\le\rho_3^{1/3}\|U_i\|_3+\|b_i\|_3 .
$$
Iteration gives $\sup_i\mathbb E(1+U_i)^3<\infty$.

Split $D_d(x)=A_d(x)+B_d(x)$ according as the distance
$U_d-x$ is greater than one or in $(0,1]$. We first bound
the sum of $B_d(x)$ at each depth, with a power to spare.
For $A_d(x)$ we bound the sum of the suprema directly.

## 2. A suffix for all targets

Fix $d\ge1$. Write $P(w)=2^{|w|}U_{|w|}(w)$ for the integer
numerator of the offset. Appending bit $e$ replaces $P(w)$
by $3^eP(w)+2^{|w|}e$. For a word $vu$ with suffix $u$ of
length $j$ and count $a$ of ones, put $B=U_{d-j}(v)$ and
$F=2^{-j}P(u)$. Thus
$$
 P(vu)=3^aP(v)+2^{d-j}P(u),\qquad U_d=F+3^a2^{-j}B .
$$
If $0<U_d-x\le2^{-j}$ for any positive integer $x$,
the remainder $r=P(vu)-2^d x$ is the unique representative
of $3^aP(v)$ modulo $2^{d-j}$ in $[1,2^{d-j}]$. Hence
$$
 P(u)\equiv\frac{r-3^aP(v)}{2^{d-j}}\pmod {2^j}.              \tag{4}
$$
The residue is independent of $x$. At fixed $a$ it
determines the suffix. For $a>0$ its parity gives the first
bit $e$. Subtract $e3^{a-1}$ and divide by two to obtain
the remaining numerator modulo $2^{j-1}$ with count $a-e$.
At count zero all remaining bits are zero. This includes
$j=0$ with empty suffix and $j=d$ with $r=1$.

For integers $j\ge0$ let
$$
 Q_j(X)=2^{\alpha j}\Pr\left(
             \bigcup_{x>X}\{0<U_d-x\le2^{-j}\}\right).
$$
The union is over odd targets. It is empty for $j>d$
by integrality of $2^dU_d$.
For $j\le d$ condition **only on the prefix**. A specified
suffix with $a$ ones has probability
$$
 (1/4)^a(3/4)^{j-a}=2^{-\alpha j}3^{-a}.
$$
Conditioning also on the count would give $1/\binom ja$.
For each possible count (4) allows at most one suffix
across the whole union. A one multiplies $1+U_i$ by $3/2$
and a zero cannot increase it. Consequently
$$
 \begin{aligned}
 Q_j(X)
 &\le\sum_{a=0}^j 3^{-a}\Pr\big((3/2)^a(1+B)>X\big)\\
 &\ll X^{-8/3}\sum_{a=0}^j\big((3/2)^{8/3}/3\big)^a
 \ll X^{-8/3}.
 \end{aligned}                                               \tag{5}
$$
Here Markov's inequality at exponent $8/3$ uses the
uniform third moment, and (3) bounds the geometric sum.

For all positive integers $x$, L13868 proof (11) gives
$|x-F|\ge2^{-4(a+1)^2}$. On our event,
$$
             2^{-4(a+1)^2}\le2^{-j}(1+3^aB).
$$
If $a\le\sqrt j/10$, then for all sufficiently large $j$
we have $4(a+1)^2\le j/4$ and $3^a\le2^{j/8}$, forcing
$B\ge2^{j/2}$. The same suffix count and the second moment
give a contribution $\ll 2^{-j}\sum_{a\ge0}3^{-a}$ to $Q_j(X)$.
Larger counts contribute at most $\sum_{a>\sqrt j/10}3^{-a}$.
Thus $Q_j(X)\ll e^{-c\sqrt j}$ for some absolute $c>0$.

Choose $0<\delta<1-3\gamma/8$ and set
$\eta=8(1-\delta)/3-\gamma>0$. Take (5) to the power
$1-\delta$ and the last estimate to the power $\delta$.
There is at most one odd target at distance in $(0,1]$
below any offset. On $(2^{-j-1},2^{-j}]$ the kernel is
at most $2^{\alpha(j+1)}$. Dropping the first-bit indicator
therefore gives, uniformly in $d$,
$$
 \sum_{x>X} B_d(x)\le2^\alpha\sum_{j\ge0}Q_j(X)
       \ll X^{-\gamma-\eta}\sum_{j\ge0}e^{-c\delta\sqrt j}
       \ll X^{-\gamma-\eta}.                                \tag{6}
$$

## 3. Two estimates for partial sums of products

Use the independent bits to form
$$
 R_n=\prod_{i<n}c_i,\qquad
 W_d=\sum_{i<d}b_iR_i,\qquad
 Z_n=\tfrac12\sum_{i=0}^nR_i .
$$
Here $R_0=1$, $W_0=0$ and $W_{n+1}\le Z_n$. The partial
sums $W_d$ increase to a finite $W$ almost surely, since
$\mathbb E R_i=\rho_1^i=(3/4)^i$. Reversing a word shows
that $W_d$ has the law of $U_d$ at each fixed $d$. This
couples the marginal laws without preserving the original
sequence of updates. By L13868 (2),
$$
                     D(x)=\tfrac14\mathbb E\phi(W-x).         \tag{7}
$$

For $n\ge0$ write
$$
 f_{n,0}(t)=\Pr(Z_n>t),\qquad
 f_{n,p}(t)=\sum_{j=0}^n\mathbb E\big(R_j^p[Z_j>t]\big).
$$
They are bounded by $1$ and $(1-\rho_p)^{-1}$ respectively,
since $0<p<\kappa$. For $a=0,p$ and $t>1/2$, $f_{0,a}(t)=0$
and, writing $c$ for the first multiplier,
$$
 f_{n,a}(t)=\mathbb E\left[c^a
            f_{n-1,a}\left(\frac{t-1/2}{c}\right)\right]
                    \quad(n\ge1).                            \tag{8}
$$
Indeed for $j\ge1$, stripping off that multiplier gives
$R_j=cR'_{j-1}$ and $Z_j=1/2+cZ'_{j-1}$ with primes
formed from the remaining bits. Only $f_{n,p}$ sums over
$j$, and its $j=0$ term vanishes in this range.

Multiply the law of each bit by $c^\kappa$ independently.
This is a probability law since $\rho_\kappa=1$. Under the
new law $\mathbb E_*\ln c=\rho'_\kappa>0$ by strict convexity,
so $\mathbb E_*c>1$. Fix $H>0$ with
$H(\mathbb E_*c-1)>1/2$. For $s=\kappa-a>0$,
$$
 \begin{aligned}
 &\mathbb E\left[c^a\left(\frac{t-1/2}{c}+H\right)^{-s}\right]
                                      -(t+H)^{-s}\\
 &\quad=\mathbb E_*(t-1/2+cH)^{-s}-(t+H)^{-s}\\
 &\quad=-s\big(H(\mathbb E_*c-1)-1/2\big)t^{-s-1}
                                      +O(t^{-s-2}).
 \end{aligned}
$$
The expansion at large $t$ uses only the two possible values
of $c$. It is negative above a fixed threshold greater than
$1/2$. Choose a constant $C$ so $C(t+H)^{-s}$ covers the
uniform bound for $f_{n,a}$ from zero through this threshold.
Induction in (8) extends the bound to every $t\ge0$.
Taking the supremum for $a=0$ and the increasing limit for
$a=p$ proves, for $t\ge1$,
$$
 \sup_n\Pr(Z_n>t)\ll t^{-\kappa},\qquad
 \sum_{n\ge0}\mathbb E\big(R_n^p[Z_n>t]\big)
                    \ll t^{-\gamma}.                         \tag{9}
$$

## 4. Integrating the first crossing

Drop the first-bit indicator in $A_d(x)$ **before** replacing
$U_d$ by $W_d$ in law. When $W_d-x>1$, on $x-1\le t\le x$
we have $0<W_d-t\le2(W_d-x)$. Therefore
$$
 A_d(x)\le 2^\alpha\mathbb E\int_{x-1}^x\phi(W_d-t)\,dt .
$$
Move the supremum under the expectation and the integral for
an upper bound. The intervals for different $x$ are disjoint.
For each $t\ge0$, the largest value of $\phi(W_d-t)$ occurs
at the first strict crossing of $t$, or all values vanish.
On each nonempty $[W_n,W_{n+1})$ this crossing is at $n+1$.
The integral over that full interval equals
$$
 \int_{W_n}^{W_{n+1}}(W_{n+1}-t)^{-\alpha}\,dt
                 =\frac{(b_nR_n)^p}{p}.
$$
For $x>X$ only intervals with $W_{n+1}>X-1$ can contribute.
Nonnegativity, $W_{n+1}\le Z_n$, $b_n\le1/2$ and (9) give
for $X\ge2$
$$
 \sum_{x>X}\sup_{d\ge1} A_d(x)
 \le\frac{2^\alpha}{p}\sum_{n\ge0}
         \mathbb E\big((b_nR_n)^p[W_{n+1}>X-1]\big)
 \ll X^{-\gamma}.                                           \tag{10}
$$

## 5. All depths

By (6) and (10) the tail at every fixed depth is
$O(X^{-\gamma})$ uniformly in that depth. Fatou's lemma gives
$$
 \sum_{x>X}D(x)\le\liminf_{d\to\infty}\sum_{x>X} D_d(x)
                   \ll X^{-\gamma}.
$$
It remains to estimate the sum of the separate suprema.
For $Y\ge2$ put $m=\lceil A(\ln Y)^2\rceil$ with $A$ a
large absolute constant. By L13868 proof (13), uniformly for
$d\ge1$,
$$
 |D_d(x)-D(x)|\ll x^{-3/2}e^{-c\sqrt d}+2^{-d/4}
$$
for some absolute $c>0$. Hence
$$
 \sum_{Y<x\le2Y}\sup_{d\ge m}D_d(x)
 \le\sum_{Y<x\le2Y}D(x)
       +O\big(Y^{-1/2}e^{-c\sqrt m}+Y2^{-m/4}\big)
 \ll Y^{-\gamma}.
$$
Choose $1/2+c\sqrt A>\gamma$. The second error decays
faster than every fixed inverse power of $Y$. At depths
$1\le d<m$, (10) costs $O(Y^{-\gamma})$ for all depths
together. Summing (6) over those depths costs only
$O(mY^{-\gamma-\eta})=O(Y^{-\gamma})$. Sum over $Y=2^iX$
for $i\ge0$. This gives the last bound of (1) for $X\ge2$.
L13868 (2) covers $1\le X<2$ by summability. The middle
inequalities follow from Fatou's lemma and subadditivity
of the supremum.

## 6. Sharpness and the choice of depth

Fix $t\ge1$ and let $\sigma$ be the first $n$ with $R_n>2t$.
Under the tilted law of Section 3 this occurs almost surely
by the strong law for $\ln c_i$. The last factor is at most
$3/2$, so $R_\sigma\le3t$. On each finite word ending at
this first crossing the tilted probability equals the original
probability times $R_\sigma^\kappa$. Summing over these
disjoint events gives
$$
 \Pr(\sigma<\infty)=\mathbb E_*R_\sigma^{-\kappa}
                     \ge(3t)^{-\kappa}.
$$
The crossing uses only bits through $w_{\sigma-1}$.
Under the original law, given any such word, the next bit
$w_\sigma$ is one with probability $1/4$, giving
$b_\sigma R_\sigma>t$.
For the upper bound use $W_{n+1}\le Z_n$ and (9). Thus
$$
              (3t)^{-\kappa}/4\le\Pr(W>t)\ll t^{-\kappa}.
$$
Choose a fixed $C>1$ large enough that subtraction gives
$\Pr(x<W\le Cx)\gg x^{-\kappa}$ for all $x\ge1$. By (7),
$$
 D(x)\gg x^{-\kappa-\alpha}=x^{-1-\gamma}.
$$
Sum over odd $X<x\le 2X$ for $X\ge4$ and use the single
target $5$ for $1\le X<4$. This proves the lower bound of (1).

Finally return to the original updates. For fixed $X$,
any run of $h$ ones with $(3/2)^h-1>2X$ ensures a crossing
of $2X$, since the initial offset of the run is nonnegative.
Independent disjoint blocks of length $h$ give such a run
almost surely. At the first crossing,
$$
                       2X<U_\tau\le3X+1/2.
$$
For $X\ge4$ at least $X/4$ odd integers lie in $(X,2X]$,
each contributing at least $(2X+1/2)^{-\alpha}$. This holds
also on $w_0=1$, an event of probability $1/4$. Taking the
expectation gives (2).
