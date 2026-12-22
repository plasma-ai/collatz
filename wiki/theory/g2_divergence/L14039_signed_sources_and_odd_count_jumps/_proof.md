---
name: theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_proof
desc: |
  Split the inverse branches and group the resulting signed
  weights first by count and then by component.
tags: []
sources: []
created: 2026-12-17T08:56:14Z
updated: 2026-12-17T09:26:30Z
---

# theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_proof

[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index|..]]

***

## The signed source

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Let $J_n(x)$ count odd departures before date $n$ and put $e(x)=2(x\bmod2)-1$. Write
$$
 S_n(j)=\sum_{x=1}^{2^n}\frac{e(T^n x)}x[J_n(x)=j],
 \qquad Q_n(j)=S_n(j)-S_n(j+1),\qquad G_n(j)=3^j2^{-n}.
$$
All infinite sums over starts use increasing order. Set
$$
 h(y)=\frac{3[y\equiv2\bmod3]}{2y-1}-\frac1{2y},\quad
 d_n(j)=\sum_{y\ge1}h(y)[J_n(y)=j],\quad D_n(j)=\sum_{k\ge j}d_n(k).
$$
The first $n$ parities run once through all binary words on a full set of residues modulo $2^n$. Indeed adding $2^n$ preserves these parities and increases the endpoint by $3^{J_n}$, so the two lifts give opposite next parities. This proves the assertion by induction. Write
$$
 h(y)=\frac{3[y\equiv2\bmod3]-1}{2y}+O(y^{-2}).
$$
The numerator times any function of $J_n(y)$ has period $3\cdot2^n$ and mean zero by coprimality, proving convergence. Summing $h$ through $X$ gives the odd harmonic sum through $(2X-1)/3$ less half the harmonic sum through $X$, with limit $c=\tfrac12\ln(4/3)$.

Let $\widetilde S_n$ extend $S_n$ to all positive starts. On each residue class modulo $2^n$ the signs alternate. The first omitted weight is at most $2^{-n}$, including on the zero class represented by $2^n$. Hence
$$
 |S_n(j)-\widetilde S_n(j)|\le b_n(j),\qquad b_n(j)=2^{-n}\binom nj
$$
with zero outside $0\le j\le n$. The even and odd inverse branches at $y$ have weights $1/(2y)$ and $1/(2y)+h(y)$. Each split converges by alternation on progressions of step $2^n$ or $3\cdot2^n$. Consequently
$$
 \widetilde S_{n+1}(j)-\tfrac12(\widetilde S_n(j)+\widetilde S_n(j-1))
 =\sum_y h(y)e(T^ny)[J_n(y)=j-1]
 =2D_{n+1}(j)-D_n(j)-D_n(j-1).
$$
The last equality counts which starts at $j-1$ cross the threshold on the next departure. Thus $\widetilde S_n-2D_n$ follows binomial averaging from $(\ln2)[j=0]-2c[j\le0]$, giving
$$
 \widetilde S_n(j)=(\ln2)b_n(j)+2D_n(j)-2c\sum_{k\ge j}b_n(k).    \tag{1}
$$
Taking first differences gives $Q_n(j)=2d_n(j)+O(b_n(j)+b_n(j+1))$. The error is uniformly $O(n^{-1/2})$. For $a_n=\lceil3n/5\rceil$ the binomial upper tail gives some $\kappa>0$ with
$$
 \sum_{j\ge a_n}|Q_n(j)-2d_n(j)|\ll e^{-\kappa n}.                \tag{2}
$$

## Uniform tails and components

Two starts are in the same component if their paths meet, allowing different dates. Write $C(y)$ for the component of $y$. For every $A>0$,
$$
 \left|\sum_{y>Y}h(y)g(y)\right|\ll_A(1+\ln Y)^{-A}              \tag{3}
$$
uniformly for $|g|\le1$ depending only on $J_n(y)$ at any one date, or only on $C(y)$.

On $[X,2X)$, for a count function with $n<\tfrac12\log_2 X$ the period above gives $O(\sqrt X)$ for the sum of the leading numerator times $g$ over any subinterval. Otherwise use [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (3)]] at modulus three and step one. The numerator is a linear combination of the two nontrivial characters. On each subinterval of length $D\ge\sqrt X$ the time is at least $\tfrac12\log_2 D$, and $g$ is constant on fibers of $(T^n y,J_n(y))$. For a component function take time $\lceil\log_2 X\rceil$, since the endpoint determines the component. The bound is $O_A(D(1+\ln X)^{-A-2})$. Shorter intervals cost $O(\sqrt X)$. Partial summation with $1/(2y)$, the summable remainder and summation over dyadic intervals give (3). In particular, choosing signs by count bounds the sum of absolute grouped tails. We never sum the absolute individual weights on the half-line.

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a),(b)]] the component densities $p_C$ are the masses of the components under one probability measure, so they sum to one. Each is positive. Every path has an odd departure. Its image $y$ and all subsequent states are prime to three. The first minimum of $2^{i/128}T^i y$ occurs at an odd state, as an even state would decrease the tilted value at the next step. That state minimizes its own tilted path at date zero and has positive mass by the support statement.

For any bounded function $f$ of the component,
$$
 \sum_{y\ge1} h(y) f(C(y))=c\sum_C p_C f(C).                    \tag{4}
$$
Indeed $f(C(y))$ has mean $\mu=\sum_C p_C f(C)$ by first retaining finitely many components of arbitrarily large total mass. Write $H(t)=\sum_{x\le t} f(C(x))/x$ and $L=(2X-1)/3$. The left side through $X$ is $H(L)-\tfrac12 H(L/2)-\tfrac12 H(X)$ since $C(x)=C(Tx)$. Partial summation on the two fixed-ratio intervals gives $\tfrac12\mu(\ln2+\ln(2/3))=c\mu$.

## Critical counts

Put $\alpha=\log_3 2$ and $t_n=\lceil\alpha n\rceil$. A path with no repeat escapes to infinity. Let $A_m$ count sites at most $2^m$ on one such path, and write $h=H_2(\alpha)$ for binary entropy. For $1\le z\le2^m$ we have $T^m z\le3^{J_m(z)}$. Indeed the upper bound $2^i b$ with positive integers $i,b$ becomes $2^{i-1}b$ on an even step and $3\cdot2^{i-1}b$ on an odd step, since the odd input is at most $2^i b-1$.

The sites counted by $A_m$ have distinct images at date $m$. Thus at most $A_{m-1}$ have $J_m\le\alpha(m-1)$. The rest give distinct parity words with more than $\alpha(m-1)$ ones. The first binomial coefficient in that tail is $O(2^{hm}/\sqrt m)$ by Stirling, and the ratios of consecutive coefficients are bounded above by a fixed number less than one for all large $m$, since $\alpha>1/2$. Therefore
$$
 A_m-A_{m-1}\ll 2^{hm}/\sqrt m,\qquad
 \#\{n:x_n=T^n x\le B\}\ll B^h/\sqrt{\ln(2B)}\quad(B\ge1)
$$
by geometric summation. Since $h<1$, summing reciprocal weights by octave gives $\sum_n1/x_n<\infty$. Hence
$$
 x_n=xG_n(J_n(x))\prod_{\substack{i<n\\x_i\ {\rm odd}}}
       (1+1/(3x_i))\le C_x G_n(J_n(x)),                         \tag{5}
$$
so $J_n(x)-\alpha n\to+\infty$.

On a cycle of period $P$ with $l$ odd departures the product correction is strictly greater than one, hence $l/P<\alpha$. A cycle other than $\{1,2\}$ stays above six, since all smaller starts through six reach one. Thus $2^P\le(22/7)^l$ and $(22/7)^3<32$ gives $l/P>3/5$. On any periodic tail $J_n(x)=(l/P)n+O_x(1)$, with frequency $1/2$ for ordinary hits.

It follows that membership of $J_n(x)$ in $[t_n,n]$ or $[a_n,t_n)$ eventually agrees with escape or entry to an extra cycle, respectively. Write $\rho_\infty,\rho_*$ for the densities of these two unions of components. Truncate at fixed $Y$ in (3), pass to the limit on those starts and then let $Y$ grow. Equations (2) and (4), with the jumps telescoped, give
$$
 S_n(t_n)\longrightarrow 2c\rho_\infty,\qquad
 S_n(a_n)-S_n(t_n)\longrightarrow 2c\rho_*.            \tag{6}
$$
Both eventual indicator comparisons persist under bounded integer shifts of $t_n$ and $a_n$ because the distances to the two thresholds tend to infinity for each fixed start. For shifted lower thresholds use (1) with the same exponential estimate, since they still exceed $0.59n$ for all large $n$.

If either fate is absent, the sum of $|Q_n(j)|$ over its range tends to zero. Indeed the first $Y$ sources eventually avoid that range, and (3) applies to the signs of the remaining grouped terms.

## A positive jump near each fixed start

Fix any $x\ge1$, put $p=p_{C(x)}$ and take an integer $Y\ge\max(2,x)$ so that each tail in (3) costs at most $cp/8$. At date $n$ join two starts in $[1,Y]$ if they belong to the same component or have the same count $J_n$. Among all vertices reachable from $x$ in this graph let $F$ be the counts present and $\mathcal C$ the components present. On $[1,Y]$ the two indicators
$$
 [J_n(y)\in F],\qquad [C(y)\in\mathcal C]
$$
agree. Apply (3) to each separately and (4) to the second. Then
$$
 \sum_{j\in F}d_n(j)\ge c\sum_{C\in\mathcal C}p_C-cp/4\ge3cp/4.
$$
Since $|F|\le Y$, the uniform pointwise error after (1) gives some $j\in F$ with $Q_n(j)\ge cp/Y$ at every sufficiently late date.

This $j$ stays within a fixed radius $K_x$ of $J_n(x)$. Fix one meeting at dates $u,v$ for each pair through $Y$ in the same component. Their counts at any common date differ by at most $u+v+|u-v|$, by comparing the two lengths of the shared suffix once both paths have reached the meeting. Take $K_x$ to be $Y-1$ times the largest of these bounds. A simple connecting path has at most $Y-1$ edges, and equal-count edges cost zero. The argument includes starts reaching one.

For an extra cycle the entire radius eventually lies in $[a_n,t_n)$ with $G_n(j)\le e^{-\sqrt n}$ by the strict frequency bounds. For an escape it eventually lies in $[t_n,n]$ among valid counts. Moreover, by (5) every count in the radius has $G_n(j)\ge n$ outside
$$
 E_x=\{n\ge1:x_n<C_x3^{K_x}n\},\qquad
 \sum_{n\in E_x}\frac1n\le C_x3^{K_x}\sum_{n\ge1}\frac1{x_n}<\infty .
$$
Thus every sufficiently late date has a positive jump bounded away from zero in $[t_n,n]$ if there is an escape, and in $[a_n,t_n)$ if there is an extra cycle. The cycle conclusion still holds with $G_n(j)\le e^{-\sqrt n}$. The escape conclusion with $G_n(j)\ge n$ holds outside a set of finite reciprocal sum.

## A sparse set of dates

Let $M_n$ be the maximum of zero and the $Q_n(j)$ for $a_n\le j\le n$ satisfying
$$
 G_n(j)\ge n\qquad\text{or}\qquad G_n(j)\le e^{-\sqrt n}.
$$
Every positive start reaches one if and only if there is a set $D$ of positive dates with $\sum_{n\in D}1/n=\infty$ and $M_n\to0$ along $D$. Under convergence both absolute sums after (6) vanish, so all dates work. An extra cycle prevents decay on every unbounded set. For a fixed escape, discarding $E_x$ still leaves divergent harmonic sum in $D$, and the positive jumps there prevent decay. The existence of such a set remains open.

## Arbitrary sets of dates

For each $K$ let $D_K$ be any set of $K$ distinct positive dates. In the maximum $M_n$ replace $G_n(j)\ge n$ by $G_n(j)\ge F(K)$, giving $M_{n,K}$. Take first $F(K)=K^{1/h}$. Under convergence the sum of $|Q_n(j)|$ for $j\ge a_n$ tends to zero by (2) and (3), since each fixed start eventually has count below $a_n$. Thus for every tolerance only finitely many dates can exceed it, independently of $K$. On an extra cycle the small multiplier range forces the same positive lower bound as before at every late date.

On a fixed escape the jump near $J_n(x)$ has multiplier at least $x_n/(C_x3^{K_x})$ by (5). For some $\eta_x>0$, the occupation bound therefore gives, over all dates,
$$
 \#\{n\ge1:M_{n,K}<\eta_x\}
 \ll_x 1+F(K)^h/\sqrt{\ln(2F(K))}=o(K).
$$
The same conclusion holds for any fixed $F(K)\ge1$ with $F(K)=o((K\sqrt{\ln K})^{1/h})$. When $F(K)\le K$ use $h<1$, and otherwise use $\ln F(K)\ge\ln K$.

Intersect this exceptional set with any $D_K$. A miss forces every median to be bounded below by a fixed positive number for all large $K$. Under convergence every median tends to zero. Both conclusions are uniform over the sets, with no nesting or rule for choosing them required.

## Summability at the entropy exponent

For the same $A_m$ on an escaping path one has the stronger bound
$$
 A_m\ll 2^{hm}(m+1)^{-3/2},\qquad \sum_{n\ge0}x_n^{-h}<\infty .       \tag{7}
$$
Here is an elementary proof. The integer ceiling used above gives $T^i z\le 2^{m-i}3^{J_i(z)}$ for $1\le z\le2^m$ and $0\le i\le m$.

We need a walk estimate. Let $S_i$ sum $i$ independent increments distributed as $B-\alpha$ or all as $\alpha-B$, where $B$ is Bernoulli of mean $\alpha$. Write $f_i=C\log_2(1+i)$ for fixed $C>0$. For $u\ge0$ let $q_n$ be the probability that $u+S_i+f_i\ge0$ for every $i\le n$. Then
$$
                      q_n\ll_C(1+u)/\sqrt{n+1}.
$$
Stop at the first failure or at $n$. The expected final shifted value on survivors, with zero on failures, is at most
$$
 H_n=1+u+\sum_{i=1}^n(f_i-f_{i-1})q_{i-1}
$$
since the overshoot on failure is at most one and the centered sum has stopped mean zero. Survivors above $\epsilon\sqrt n$ cost at most $H_n/(\epsilon\sqrt n)$. For the others condition on the first $\lfloor n/2\rfloor$ increments. Stirling's bound for the largest binomial atom gives
$$
 q_n\le H_n/(\epsilon\sqrt n)+C'(\epsilon+n^{-1/2})q_{\lfloor n/2\rfloor}.
$$
Choose $\epsilon$ small and then $n$ large so the second coefficient is at most $1/4$. Induction using monotonicity of $H_n$ gives $q_n\le C''H_n/\sqrt{n+1}$ after increasing $C''$ for small $n$. Thus
$H_n\le H_{n-1}(1+C''(f_n-f_{n-1})/\sqrt n)$, whose factors have summable excess over one.

Choose $C$ with $Ch>1$ and a large positive integer $b$. Put
$$
 d_i=b+\lceil C\log_2(1+\min(i,m-i))\rceil\qquad (1\le i\le m).
$$
For all large $m$ these indices are at most $m$. At most $A_{m-d_i}$ of the sites counted by $A_m$ have $J_i-\alpha i<-\alpha d_i$ since their images are distinct and at most $2^{m-d_i}$. All remaining sites give different length-$m$ words. Count them by independent Bernoulli bits of mean $\alpha$. At fixed total $j=\alpha m+v$ we need $v\ge-\alpha b$.

On the first $\lfloor m/3\rfloor$ bits the centered walk stays above $-\alpha(b+1)-\alpha C\log_2(1+i)$. On the last $\lfloor m/3\rfloor$ bits read backwards with sign reversed, the centered sum at length $i$ is $J_{m-i}-\alpha(m-i)-v$ when the total is $j$. Thus this last block alone must pass the same barrier lowered by $\max(v,0)$. Before conditioning on the total these two necessary tests are independent. Together they cost $O_b((1+\max(v,0))/m)$. Given both outer blocks the middle must have one exact count, costing $O(m^{-1/2})$. Each word at that total has probability $2^{-hm}(\alpha/(1-\alpha))^v$. Summing the geometric tail with the linear factor yields
$$
 A_m\le\sum_{i=1}^m A_{m-d_i}+O_b(2^{hm}m^{-3/2}).
$$
Choose $b$ so that $2^{1-hb}\sum_{i\ge0}(1+i)^{-Ch}<1$. This bounds the sum of $2^{-hd_i}$. Dividing by $2^{hm}(m+1)^{-3/2}$ changes the coefficients by factors $1+o(1)$ uniformly since $\max d_i=O(\log m)$. Induction and summation by octave give (7).

The same exceptional set estimate now has denominator $(\ln(2F(K)))^{3/2}$. Thus the median criterion holds for $F(K)=o((K(\ln K)^{3/2})^{1/h})$ with $F(K)\ge1$, by splitting at $K$ as above. Also the exceptional dates in the test with $G_n(j)\ge n$ satisfy $\sum_{n\in E_x}n^{-h}<\infty$ by (7).
