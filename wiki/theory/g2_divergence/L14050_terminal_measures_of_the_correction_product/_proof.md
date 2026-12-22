---
name: theory/g2_divergence/L14050_terminal_measures_of_the_correction_product/_proof
desc: |
  Split the first step and average the correction product
  around each cycle.
tags: []
sources: []
created: 2026-12-17T11:12:36Z
updated: 2026-12-17T11:12:36Z
---

# theory/g2_divergence/L14050_terminal_measures_of_the_correction_product/_proof

[[theory/g2_divergence/L14050_terminal_measures_of_the_correction_product/_index|..]]

***

## Folding the correction product

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$. Put
$a=4/3$, $B=a^3=64/27$, $c=\tfrac12\ln(4/3)$ and
$[w]_B=B^{\{\log_B w\}}$ for $w>0$. Write $x_i=T^i x$,
$e_i=x_i\bmod2$ and $J_n(x)=\sum_{i<n}e_i$. Let
$$
 W_n(x)=\frac{2^n x_n}{x3^{J_n(x)}}=
 \prod_{i<n,\ e_i=1}\left(1+\frac1{3x_i}\right).
$$
In this proof $f$ denotes a general weight and $f_*$ the specific polygon in the statement.
Take a real Lipschitz function $f$ on $[1,B]$ vanishing on
$[1,29/20]$ with $f(B)=f(1)$. Thus $F(t)=f(B^{\{t\}})$ is
Lipschitz on the unit circle. Put
$$
 \bar f=\int_0^1 F(t)\,dt,\qquad
 f_n(x)=f([W_n(x)]_B),\qquad
 \mu_n=\sum_{x=1}^{2^n}\frac{f_n(x)}x\,\delta_{T^n x}.
$$
Here $\delta_y$ is unit mass at $y$. Write $C_0=\{1,2\}$ and
let $u_C$ be uniform probability on a cycle $C$. Write $p_C$
for its basin density. By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] these densities exist and
their sum is at most one.

On deleting $1,2$ the limit in $\ell^1$ of
$(\mu_{M+H}-\mu_M)/H$ as $H\to\infty$, uniformly over integers
$M\ge0$, is
$$
                      c\bar f\sum_{C\ne C_0}p_Cu_C,             \tag{1}
$$
where the sum runs over the other cycles. For the full limit,
suppose that for every start $x$ reaching one at first date
$\tau(x)$ we have
$$
          \frac13\sum_{r=0}^2 f([a^rW_{\tau(x)}(x)]_B)=b.       \tag{2}
$$
Then the full limit adds $cbp_{C_0}u_{C_0}$ to (1).

For a test giving every cycle its full weight, let $f_*$ be
linear between the successive points
$$
 (1,0),\quad(3/2,0),\quad(5/3,1),\quad(2,1),\quad
 (20/9,0),\quad(B,0).
$$
Take $f=3f_*$. The three translates of $f_*$ sum to one.
Indeed by invariance under $w\mapsto[aw]_B$ it suffices to use
$1\le w\le a$. Here $f_*(w)=0$, and $f_*(aw),f_*(a^2w)$ are
$0,1$ up to $9/8$, then $8w-9,10-8w$ up to $5/4$, then $1,0$.
Thus $b=1$ and integration on the circle gives $\bar f=1$.

## The cutoff and the signed sum

If $T^nx$ is off cycles, no earlier inputs can repeat or equal
one. The product estimate in [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]] gives $1\le W_n(x)<29/20$.
Thus every $\mu_n$ is supported on cycle sites. Also iteration
gives
$$
 W_n(x)-1=\frac1{3x}\sum_{i<n} e_i2^i3^{-J_i(x)}
                  <\frac{2^n}{3x}.
$$
Hence $f_n(x)=0$ for $x>2^n$. Extending the defining sum to
all starts is exact.

Let $\varphi$ be any real function on positive integers with
$|\varphi|\le1$. For (1) alone take $\varphi(1)=\varphi(2)=0$.
Put $A_n(y)=f_n(y)\varphi(T^ny)$ and write $\langle\cdot,\cdot\rangle$
for summation of a test against a measure. The even starts at
date $n+1$ give exactly half the previous sum since
$W_{n+1}(2y)=W_n(y)$. Consequently
$$
 \langle\mu_{n+1}-\mu_n,\varphi\rangle
 =\sum_{x\ge1}\frac{2(x\bmod2)-1}{x} A_{n+1}(x)
 =\sum_{y\ge1}h(y)A_n(y)+E_n(\varphi),                        \tag{3}
$$
where, using the signed source of [[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index|L14039]],
$$
 h(y)=\frac{3{\bf1}_{y\equiv2\bmod3}}{2y-1}-\frac1{2y},
 \qquad E_n(\varphi)=\sum_{x\ {\rm odd}}
       \frac{A_{n+1}(x)-A_n(Tx)}x .
$$
Indeed the even parent is $2y$ and the odd parent, when present,
is $(2y-1)/3$. On odd starts the two tests inside the difference
evaluate $\varphi$ at the same endpoint. Their phases differ by
$\log_B(1+1/(3x))$, so each summand of $E_n$ is $O_f(x^{-2})$
uniformly in $n,\varphi$.

## Uniform tails for the phase test

We need
$$
       \sup_{n,\varphi}\left|\sum_{y>Y} h(y)A_n(y)\right|
                        \longrightarrow0.                     \tag{4}
$$
The proof of L14039, equation (3), treats functions of the count
or component. We give the additional step for the phase and an
arbitrary terminal test.

On an octave $[X,2X)$ put $L=\log_2 X$. For $n<L/2$ the product
bound $W_n(y)-1<2^n/(3y)$ makes $f_n$ zero there for large $X$.
Otherwise write
$$
 h(y)=\frac{3{\bf1}_{y\equiv2\bmod3}-1}{2y}+O(y^{-2}).
$$
For any subinterval $I$ of the octave put
$$
 V_y=(3{\bf1}_{y\equiv2\bmod3}-1)\delta_{(T^ny,J_n(y))},
 \qquad S_I=\sum_{y\in I}V_y.
$$
For every fixed $A>0$ we have $\|S_I\|_1\ll_A XL^{-A}$.
Indeed the coefficient of $V_y$ is a fixed linear combination of
the two nontrivial characters modulo three. Test $S_I$ by the
sign of each coordinate. The resulting sign on starts is constant
on fibers of $(T^ny,J_n(y))$. For $d=|I|\ge\sqrt X$ use [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
(3) at modulus three and step one, since $n\ge\tfrac12\log_2 d$.
Shorter intervals cost $O(\sqrt X)$.

For $z\ge1$ and $0\le j\le n$ set
$$
 U_y(z,j)=\frac{\varphi(z)}{2y}
             F\left(\log_B\frac{2^nz}{3^jy}\right).
$$
Then $\|U_y\|_\infty\ll_f X^{-1}$ and
$\|U_{y+1}-U_y\|_\infty\ll_f X^{-2}$. Indeed the change in the
argument is $-\log_B(1+1/y)$ independently of $z,j$. On
$I=[r,s]$ partial summation gives
$$
 \sum_{y=r}^s\langle V_y,U_y\rangle
 =\langle S_I,U_s\rangle+
   \sum_{y=r}^{s-1}\langle S_{[r,y]},U_y-U_{y+1}\rangle
 \ll_{f,A} L^{-A}.
$$
The $O(y^{-2})$ remainder contributes $O_f(X^{-1})$. Taking
$A=2$ and summing over dyadic octaves proves (4).

## Moving averages at a fixed start

Let $C(x)$ be the component containing $x$, with a cyclic
component indexed by its cycle. On components put
$$
 L_\varphi(C)=
 \begin{cases}
  0 & \text{if the component has no cycle},\\
  b\langle u_{C_0},\varphi\rangle & C=C_0,\\
  \bar f\langle u_C,\varphi\rangle & C\ne C_0\text{ cyclic}.
 \end{cases}
$$
For tests zero at $1,2$ use zero in the middle row without (2).
At each fixed $x$ we claim
$$
 \frac1H\sum_{n=M}^{M+H-1}A_n(x)
       =L_\varphi(C(x))+o_x(1)                                  \tag{5}
$$
uniformly in $M$ and $\varphi$. On an escaping path every term
vanishes. On a cyclic path the finite initial segment contributes
$O_{x,f}(1/H)$. On the ordinary cycle, each of its two sites
sees one factor $a$ per lap. The three successive phases at that
site have mean (2), since any intervening factor is a power of
$a$ and $a^3=B$.

For a different cycle of period $P$ with $j$ odd departures the
factor per lap is $2^P/3^j$. Its logarithm to base $B$ is
irrational. Rationality would force $P=2j$ by comparing powers
of two and three, whereas
$$
              2^P=\prod_{z\in C,\ z\ {\rm odd}}(3+1/z)<4^j.
$$
At each site the successive phases therefore average $F$ to
$\bar f$ uniformly in the starting lap. For each nonconstant
Fourier mode this follows by summing a geometric progression,
then by uniform trigonometric approximation for $F$. Each site
occurs $H/P+O_x(1)$ times. There are only finitely many sites on
this fixed cycle and $|\varphi|\le1$, proving (5).

## Passage to the norm

Average (3) over $M\le n<M+H$. For fixed odd $x$, the two terms
in its first-step error have the same limit by (5) since $x,Tx$
belong to the same component. Their summable $O_f(x^{-2})$
bound makes the averaged error $o(1)$ uniformly in $M,\varphi$.

In the principal sum first truncate at $Y$ using (4), then use
(5) on these finitely many starts. The limiting component test
is bounded independently of $\varphi$, so L14039 proof (3)
controls its tail uniformly as $Y\to\infty$. L14039 proof (4)
now gives, with the sum taken in increasing order,
$$
 \sum_{y\ge1}h(y)L_\varphi(C(y))=c\sum_C p_C L_\varphi(C).
$$
Here the component densities sum to one by L13778. The limiting
measure is absolutely summable. Telescoping (3) proves convergence
against all indicated tests with an error uniform in $M,\varphi$.
For a signed measure $\nu$ on these sites,
$$
             \|\nu\|_1=\sup_{|\varphi|\le1}
                             |\langle\nu,\varphi\rangle|,
$$
by taking the sign at each site. Requiring the test to vanish at
$1,2$ gives precisely the norm off those two sites. This proves
(1) and the full assertion under (2).

## Other weights on the ordinary cycle

One can also compute the ordinary term without (2), using the
weak limit $\nu$ in [[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]].
On hitting starts put $D(x)=1/W_{\tau(x)}(x)$ and define
$$
 b(t)=\frac13\sum_{i=0}^2 f([a^i/t]_B).
$$
Then the ordinary part of the limiting measure is
$$
                 c\left(\int b(t)\,d\nu(t)\right) u_{C_0}.
$$

Take $\varphi$ supported on $C_0$. The first-step error can
contribute in this case. Truncate the main term in (3) at $y\le Y$
and the odd error at $x\le R=(2Y-1)/3$. The discarded parts tend
to zero uniformly by (4) and the summable error bound. Combining
the retained terms before averaging gives exactly
$$
 \sum_{\substack{x\le R\\x\ {\rm odd}}}\frac{A_{n+1}(x)}x
 -\frac12\sum_{y\le Y}\frac{A_n(y)}y .
$$
At fixed $Y$ the moving averages replace both tests by
$w(x)=b(D(x))\langle u_{C_0},\varphi\rangle$ on hits and zero
elsewhere, uniformly in $M,\varphi$, by the three lap phases.
Since $w(2x)=w(x)$, this leaves
$Q(R)-Q(R/2)/2-Q(Y)/2$ for $Q(t)=\sum_{x\le t}w(x)/x$.
The function $b$ is continuous on the compact first-hit set.
By L13863 the natural mean of $w$ is
$\langle u_{C_0},\varphi\rangle\int b\,d\nu$.
Partial summation on the two fixed-ratio intervals multiplies
this mean by $(\ln2+\ln(2/3))/2=c$, with error tending to zero
as $Y\to\infty$. This proves the formula.

## A weight vanishing on ordinary hits

For an odd start $x$ reaching one, $W_{\tau(x)}(x)$ is the
reciprocal of the product in [[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826 (2)]].
Removing initial halvings does not change this product.
The products have null closure bounded away from zero.
The negative logarithm to base $B$ on this closure is Lipschitz.
Its image modulo one and the two translates by $1/3$ and $2/3$
therefore have null union. The circle image is compact.
Returning to the folded coordinate proves the assertion about $K$.

Any tent specified in the statement satisfies (2) with $b=0$ and
has $\bar f=1$. Before the first hit of one all odd departures
of a hitting trajectory are distinct and above one, so its
weight vanishes by L13889. At and after the hit its phase
belongs to $K$. This proves the exact support assertion and
the restricted limit.
