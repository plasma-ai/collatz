---
name: theory/models_computation/tao_power_rate/L13866_two_minima_and_two_means_of_a_subset_count/_proof
desc: |
  Express the count by intervals indexed by odd
  inputs. Avoid dilates of null sets to take the
  long minimum. For the mean sum the reciprocal
  weights at one first target per cycle. An
  irrational rotation gives the integer test.
tags: []
sources: []
created: 2026-12-14T12:48:44Z
updated: 2026-12-14T12:48:44Z
---

# theory/models_computation/tao_power_rate/L13866_two_minima_and_two_means_of_a_subset_count/_proof

[[theory/models_computation/tao_power_rate/L13866_two_minima_and_two_means_of_a_subset_count/_index|..]]

***

Use the notation of the statement. On $[1,R]$ the
count (1) is exactly $N_n^{(m)}$ of
[[theory/models_computation/tao_power_rate/L13864_subsets_in_moving_intervals/_index|L13864]].
Its (2) and (3) give the short minimum and mean,
including the minimum at fixed width. We also use
its local uniform limit off a compact null set.
We keep the date cutoff in every minimum.

## 1. Densities and first visits

A repeated state gives a cycle. Without a repeat
the orbit leaves every finite set. Every cycle has
an odd site, and its odd sites form a cycle of $S$.
Conversely each cycle of $S$ determines a cycle of
$T$ by including the intervening steps. This gives
the three cases in the statement.

Let $P(x)=T^u x$ at the first minimum of
$2^{u/128}T^u x$ over $u\ge0$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
its law on uniform inputs through $X$ converges
to a probability $\pi$ on the positive integers.
Every invariant set $D$, meaning
$x\in D\iff Tx\in D$, has density $\pi(D)$. Thus
the densities of disjoint invariant sets add even
for countably many sets. If $D$ is nonempty, remove
initial powers of two from a member and take one
odd return to get an odd $v\in D$ prime to three.
Then $P(v)\in D$ is still prime to three. It is
odd since halving decreases the tilted value, and
$P(P(v))=P(v)$ by restriction to the remaining path.
By the support assertion of L13778 it has positive
mass. This applies to escape and to every union of
cycle basins. It proves the density and positivity
assertions. Subtracting the even starts through
$2m$ gives the same densities among the odd starts,
since $2x\in D\iff x\in D$.

For each positive odd $y$ let $V_y$ be the positive
starts visiting $y$. For $x\in V_y$ let $h_y(x)$
and $\ell_y(x)$ count steps and odd departures
before the first visit, allowing zero. Put
$$
 D_y(x)=\frac{3^{\ell_y(x)}x}{2^{h_y(x)}y}
       =\prod_{\substack{0\le i<h_y(x)\\T^ix\ {\rm odd}}}
                       \frac{3T^ix}{3T^ix+1}.
$$
The identity follows by multiplication. For fixed
$A,\epsilon>0$ and $m=n$ or $m$ fixed,
$$
 \#\{x\le Am:x\in V_y,\ \ell_y(x)>\epsilon n\}=o(m).           \tag{7}
$$
For fixed $m$ this set is eventually empty. For
$m=n$, the minimizing date satisfies
$u\le128\log_2 x=o(n)$ in this range. Restrict
$P(x)$ to a finite set at arbitrarily small limiting
cost in the fraction of inputs. A first visit by
$u$ uses at most $u$ odd departures. Otherwise
$P(x)$ itself visits $y$, so the additional time
is bounded by the largest first visiting time
among the retained states that visit $y$. This
proves (7) also for nonperiodic $y$.

By [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, §1]]
the sum of the reciprocals on any segment of
distinct states is bounded by an absolute constant.
Since $\ln(1+1/(3v))\le1/(3v)$, the product of the
odd factors above on any such segment is at least
an absolute $b_0>0$. No state repeats on a path
through its first visit to $y$, so $b_0\le D_y(x)\le1$.

For every periodic $y$ the closure $K_y$ of
$D_y(V_y)$ is compact and null. Indeed for the
least odd site $w$ on the same cycle $C$ this
follows from
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826 (2)]].
Initial halvings leave the product unchanged.
If $z$ is the first odd site on $C$ that the path
visits, then
$$
                  D_y(x)=D_w(x)\frac{D_y(z)}{D_w(z)} .
$$
There are only $|C|$ possible factors, so finitely
many dilates of $K_w$ cover $K_y$.

## 2. Exact intervals

For odd $x$ write $G_q(x)$ for the number of steps
of $T$ from $x$ to $S^q x$. Each odd return from
$v$ takes $g(v)=v_2(3v+1)$ steps. Set
$$
 q=2n,\qquad h=G_q(x),\qquad t_x=12^n x2^{-h}.
$$
For $2m\le2^{2n}$ and $1\le t\le R^n$ we have
$$
 N_{n,m}(t)=\sum_{\substack{x>0\ {\rm odd}\\G_q(x)\le12n}}
         \mathbf1_{\{(1-2m/x)t_x\le t<t_x\}} .                \tag{8}
$$
Indeed prescribing the parities at dates $0$ through
$h$ gives one residue modulo $2^{h+1}$. Adding
$2^i$ to an input preserves the first $i$ parities
and adds $3^j$ at date $i$ for $j$ earlier odd
letters, so exactly one new bit gives the required
parity. With odd letters at exactly the listed dates,
$$
 2^{h+1}T^{h+1}x=3^{q+1}x+\sum_{j=1}^{q+1}2^{a_j}3^{q+1-j}.
$$
This gives the residue $b$. The first and last
letters are odd, so $x$ is odd and $G_q(x)=h$.
The interval for $b$ lies inside $[0,2^{h+1})$
since $t2^h/12^n\le2^h3^{-2n}$ and $2m\le2^h$.
Thus any input passing the test is already its
least representative.
Each qualifying $x$ conversely gives its one subset.
Solving the inequalities for $t$ gives (8).

For every $m$ the original finite count is a sum
of indicators of intervals
$[12^n(b-2m)2^{-h},12^n b2^{-h})$. The endpoints
are rational, as are the ends of both test ranges.
Between consecutive endpoints the count is constant,
which proves the rational minimum assertion.

Multiplying $2^{g(v)}Sv=3v+1$ gives
$$
 h\le4n+\log_2 x,\qquad
 t_x=R^n S^qx\prod_{i=0}^{q-1}\frac{3S^ix}{3S^ix+1}.           \tag{9}
$$
Indeed $3+1/v\le4$ and $12^n=R^n3^q$. Thus
$x\le2m$ gives $h\le6n$ under the width bound in
(8). If $z=S^qx$ is nonperiodic, the path has
distinct sites and $t_x\ge b_0 R^n z$.

If $S^qx=y\in C$, then $q-\ell_y(x)$ is a
nonnegative multiple of $|C|$. Each full lap
multiplies the product by $R^{-|C|r_C}$. Hence
$$
 t_x=yD_y(x)R^{n a_C+r_C\ell_y(x)},\qquad a_C=1-2r_C .        \tag{10}
$$
For $[1]$ we have $r_C=1$. Otherwise every odd site
is at least three, so $0<r_C\le\log_R(10/9)<1/2$
since $(10/9)^2<R$. Only finitely many $a_C$ are
below any fixed number less than one. A positive
lower bound on $r_C$ forces a bounded least site.

## 3. The long minimum

For $m=n$ or fixed $m$, the width condition
$2m\le2^{2n}$ in (8) holds for all large $n$.

Fix $0\le s<1$ different from every $a_C$. Let
$U_s$ consist of escaping starts and those entering
cycles with $a_C>s$. For $m=n$ or $m$ fixed we show
$$
 \min_{1\le v\le R}N_{n,m}(R^{ns}v)
      =\#\{x\le2m:x\ {\rm odd},\ x\in U_s\}+o(m).             \tag{11}
$$
This range lies in $[1,R^n]$ for all large $n$.
For nonperiodic endpoints and for endpoints in
cycles with $a_C>s$, the ratio $t/t_x$ tends
uniformly to zero exponentially. Indeed (9) and
(10) apply and the $a_C>s$ are separated from $s$
by a positive gap. Such inputs contribute exactly
when $x\le2m$ for all large $n$. Larger odd inputs
would require $t/t_x\ge1/(2m+1)$ in (8). In
particular every start on the right of (11)
contributes throughout.

For fixed $A>4$, consider the odd inputs through
$Am$ in basins with $a_C<s$. These cycles have
only finitely many sites in total. Take
$0<\epsilon<2$ so small that $a_C+r_C\epsilon<s$
for this finite list. By (7), except for $o(m)$
inputs, every site $y$ of the corresponding cycle
has been visited by $\epsilon n$ odd returns.
Thus (10) gives $t_x<R^{ns}$ for all the retained
inputs.

For $x>Am$ a contribution requires
$$
 u_x=R^{-ns}t_x,\qquad 1<u_x\le2R,\qquad
                    0<u_x-v\le4R/A .
$$
Only endpoints $y$ in the finite list can occur.
By (10) the possible $u_x$ lie in $\lambda K_y$
where
$$
 \lambda=yR^{n(a_C-s)+r_C j},\qquad j\in\mathbb Z,\qquad
             1\le\lambda\le2R/b_0 .
$$
For each $y$ the number of factors is bounded
independently of $n,A$ since they form part of a
geometric progression with ratio $R^{r_C}>1$.
The length of the $d$-neighborhood of each dilate
is at most $2R/b_0$ times that of the
$d$-neighborhood of $K_y$. The latter tends to
zero as $d\downarrow0$. Thus some fixed $d>0$
leaves a point of $[1,R]$ at distance at least
$d$ from all these dilates for each $n$. Choose
$A$ with $4R/A<d$. Taking such a point for $v$
excludes every input above $Am$. This proves (11),
with eventual equality for fixed $m$.

For $m=n$ the upper limit of $B_n/n$ is therefore
at most $\delta_e+\sum_{a_C>s}\delta_C$. Let $s$
increase to one avoiding the thresholds. The sum
tends to zero by countable additivity. Conversely
an escaping odd $x\le2n$ can fail to contribute
at even one $t\in[1,R^n]$ only if $t_x\le R^n$.
Then (9) forces the nonperiodic endpoint $z$ to
satisfy $z\le1/b_0$ and $\ell_z(x)=2n$. By (7)
this costs $o(n)$ over the finite list, including
losses at $t=R^n$. This proves $B_n/n\to\delta_e$
and subtraction gives (2).

For fixed $m$ all escaping odd $x\le2m$ eventually
have $S^{2n}x>1/b_0$, so contribute throughout.
Choose $s<1$ above the thresholds of the basins
represented through $2m$ and different from every
threshold. Equation (11) proves (4).

## 4. Reciprocal weights at one target

Fix a positive odd $y$. Write $\rho_y$ for the
density of $V_y$, which exists by
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807 (1)]]
applied to the singleton $\{y\}$. If $y\in C$ this
is $\delta_C$. For integers $j\ge0$ put
$$
 H_y(j)=\sum_{\substack{x\in V_y,\ x\ {\rm odd}\\\ell_y(x)=j}}
                       \frac1x .
$$
We need
$$
 \sup_{j\ge0} H_y(j)<\infty,\qquad
 \lim_{j\to\infty}H_y(j)=\tfrac12(\ln R)\rho_y .               \tag{12}
$$
To see this, let $F_y(h,j)$ sum $1/x$ over all
positive starts with $(h_y,\ell_y)=(h,j)$.
By [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, (2), (4) and §4]]
there is an absolutely summable array $e_y(a,i)$
on nonnegative indices with
$$
 \begin{aligned}
 F_y(h,j)&=\sum_{a,i}e_y(a,i)p_{h-a}(j-i),\\
 \sum_{a,i}e_y(a,i)&=(1-\tfrac12\log_2 3)(\ln2)\rho_y .
 \end{aligned}
$$
Here $p_k(r)=2^{-k}\binom{k}{r}$ for $0\le r\le k$
and zero otherwise. For $r\ge0$ the binomial
series gives $\sum_{k\ge0}p_k(r)=2$. Thus summing
over $h$ at fixed $j$ is absolutely justified and
gives $2\sum_{a,i:\,i\le j}e_y(a,i)$. The even
starts are exactly the doubles of all starts in
the row since $y$ is odd. They carry half its
weight, giving (12).

## 5. The long mean

Set $m=n$. Under $t=R^{ns}$ the mean $L_n(R^n)$
is the integral of $N_n(R^{ns})/n$ over $0\le s\le1$.
Write $s_x=(\log_R t_x)/n$.

For odd $x\le2n$ the contribution before division
by $n$ is the length of $[0,1]\cap(-\infty,s_x)$.
Escaping starts give length $1+O(1/n)$ by (9).
On each fixed basin, (7) for the finitely many
odd cycle sites and (10) give $|s_x-a_C|<\epsilon$
except for $o(n)$ inputs for every fixed
$\epsilon>0$.
The clipped lengths are bounded by one. First
keeping finitely many basins, then letting the
omitted density tend to zero, gives the limit
$$
                \delta_e+\sum_{C\ne[1]}a_C\delta_C .          \tag{13}
$$
For $2n<x\le4n$ the full logarithmic lengths
$\ln(x/(x-2n))$ sum to $O(n)$, since even over
all integers in this range the sum is
$\ln\binom{4n}{2n}\le4n\ln2$. The divisor is
$n^2\ln R$, so these terms vanish in the limit.

For $x>4n$ the interval ends at $s_x$ and has
length at most $(\ln2)/(n\ln R)$ in $s$. Its
contribution before clipping or imposing the date
cutoff is
$$
 \frac1{n^2\ln R}\ln\frac{x}{x-2n}
             =\frac{2}{n\ln R}\frac1x+O(x^{-2}).              \tag{14}
$$
The errors sum to $O(1/n)$. Even a partial
contribution requires $1<t_x\le2R^n$. Nonperiodic
endpoints therefore have $z\le2/b_0$ by (9) and
$\ell_z(x)=2n$. They cost $O(1/n)$ by (12).

For any fixed union of omitted basins of density
$\delta'$ keep the cutoff $h\le12n$. Then
$t_x\le2R^n$ requires $x\le2^{12n+1}$. Partial
summation using ordinary density bounds the
reciprocal sum on that union through this cutoff
by $(12n+1)(\ln2)\delta'+o(n)$. Thus (14) costs
at most $O(\delta')+o(1)$ there with an absolute
implied constant. This justifies treating one
fixed cycle at a time without a uniform bound
on the periods.

On a fixed cycle's basin we may drop the date
cutoff for the integral. In fact, as in
[[theory/models_computation/tao_power_rate/L13864_subsets_in_moving_intervals/_proof|L13864, §1]],
at each $h$ there are $\binom{h-1}{2n-1}$ words.
Each contributes over $t$-length at most
$2n\,12^n2^{-h}$, and $dt/t\le dt$ here.
The numbers $\binom{h-1}{2n-1}2^{-h}$ are the
probabilities for the sum of $2n$ independent
gaps of law $\Pr(g=j)=2^{-j}$ for $j\ge1$.
Since $\mathbb E(3/2)^g=3$, the cost of all
$h>12n$ in the normalized integral is at most
$$
             \frac{2}{n\ln R}\big(108(2/3)^{12}\big)^n=o(1).
$$
The inversion in (8) still applies to each word.

Fix a single $w\in C$ and put $j=\ell_w(x)$ for
the whole basin. If $j\le2n$ the endpoint is
on $C$. Conversely any endpoint on $C$ implies
$j<2n+|C|$. The extra rows with $j>2n$ cost
$O_C(1/n)$ by (12) and (14). For $j\le2n$,
$y=S^{2n}x$ satisfies $|\ell_y(x)-j|<|C|$ since
the first visits to all sites of $C$ take place
within one lap. Thus (10) gives
$$
                   s_x=a_C+r_Cj/n+O_C(1/n).
$$
Away from bands of width $O_C(1/n)$ about $0,1$
we may therefore take the full length when
$0<a_C+r_Cj/n<1$ and zero otherwise. The spacing
$r_C/n$ leaves only $O_C(1)$ rows in the bands.
By (12) these rows cost $O_C(1/n)$, including
every tie and every clipped interval.
Restoring $x\le4n$ to the reciprocal sum costs
$O((\ln n)/n)$ since each input has just one $j$.
The large inputs ending on $C$ therefore contribute
$$
 \frac{2}{n\ln R}
 \sum_{\substack{0\le j\le2n\\0<a_C+r_Cj/n<1}}H_w(j)+o(1).
$$
For $[1]$ this uses $n<j<2n$, giving limit $\rho$
by (12). For any other cycle $0<a_C<1$ and
$a_C+2r_C=1$, so $0\le j<2n$ gives limit
$2\delta_C$. Each basin is counted once. Taking
the omitted density to zero and adding (13) gives
$$
 \delta_e+\rho+\sum_{C\ne[1]}(2+a_C)\delta_C
              =1+2\sum_{C\ne[1]}(1-r_C)\delta_C ,
$$
as asserted in (3).

## 6. The integer test

Take $n=2k$ and $m=2k$ or fixed $m$. The location
$t=2^k R^{-2k}$ is in $[1,R^{2k}]$ since
$R^2<2<R^4$. Now $t2^h/12^{2k}=2^{h-7k}$.
Rounding both bounds for the integer $b$ down
in (1) gives exactly the test for $Q_{k,m}$.

If $S^{4k}x\ne1$, all $4k$ odd departures are
at least three since $S1=1$. Consequently
$$
 \frac{t}{t_x}=\frac{2^{h-7k}}x
     \le\left(\frac{(10/3)^4}{128}\right)^k
     =(625/648)^k .
$$
For large $k$ this is less than $1/(2m+1)$,
so among these inputs the ones that contribute
are exactly the odd $x\le2m$ by (8) and (9).
They give $M_m+o(m)$ by (7)
at $y=1$, exactly $M_m$ eventually for fixed $m$.
Since $M_{2k}/(2k)\to1-\rho$, this supplies the
lower bound for the lower limit in (5).

If $S^{4k}x=1$, put $\beta=\log_2 R$. By (10)
$$
                 \frac{t_x}{t}=
                 \frac{R^{\ell_1(x)}D_1(x)}{2^k}.
$$
A contribution requires $\ell_1(x)>k/\beta$.
Thus for any fixed $A>4$ these inputs through $Am$
cost $o(m)$ by (7), eventually zero for fixed $m$.
For $x>Am$ a contribution needs
$$
              1<t_x/t\le(1-2/A)^{-1}.
$$
By [[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]]
the closure $K_1$ of the products at one is compact,
null and bounded away from zero. Its image $K$ under
$D\mapsto\log_R D\bmod1$ is compact null on the
circle by the bounded derivative. Taking logarithms,
$k/\beta\bmod1$ must be within
$-\log_R(1-2/A)$ of $K$.

To bound these visits uniformly choose a finite
union $O$ of open arcs covering $K$ of arbitrarily
small total length. Choose $A$ so large that the
required closed neighborhood lies inside $O$.
For any continuous function on the circle the
averages at $k/\beta$ on consecutive blocks tend
to its integral uniformly in the initial index.
Indeed $1/\beta$ is irrational since no positive
power of $4/3$ is a power of two. For every nonzero
integral frequency $d$ the geometric sum over a
block has modulus at most $2/|1-e^{2\pi i d/\beta}|$.
This proves the assertion for trigonometric
polynomials. Continuous functions are uniformly
approximated by convolution with
$$
       \frac1J\left|\sum_{r=0}^{J-1}e^{2\pi i r u}\right|^2 .
$$
These kernels have integral one and tend uniformly
to zero away from any neighborhood of zero, giving
the approximation by uniform continuity.

Take a continuous majorant of the indicator of the
closed neighborhood, between zero and one and
vanishing outside $O$, for instance by linear
interpolation in the distance to the neighborhood.
Thus the fraction of indices in any block of
length $H$ admitting a contribution from $x>Am$
is at most $|O|+o(1)$ as $H\to\infty$. For fixed
$A$ the earlier estimates allow only finitely many
other exceptional indices for each tolerance in
(6), or for equality at fixed $m$. Let $|O|$ tend
to zero. This proves (6), hence convergence in
natural density and the matching upper bound for
the lower limit in (5).

Finally, every nonempty invariant set has positive
density by §1 and every term for a further cycle
in the excess in (3) is positive. Equations (2),
(3) and (5) now give all the equivalences.
