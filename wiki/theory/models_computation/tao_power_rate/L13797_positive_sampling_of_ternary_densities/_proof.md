---
name: theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof
desc: |
  The mass lost at each odd step gives a summable weight.
  The part retained on an escaping orbit is positive. A
  bound with the gap total retained gives the formula for
  compositions.
tags: []
sources: []
created: 2026-12-12T13:08:02Z
updated: 2026-12-12T13:08:02Z
---

# theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof

[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|..]]

***

## 1. The contribution of a change in one ternary digit

All sites are positive odd integers. Use the notation of
the statement. Write
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)2^{-g(x)},\qquad
 b(x)=\frac{3x}{3x+1},\qquad d(x)=1-b(x).
$$
Put $G_n(x)=\sum_{i<n}g(S^i x)$ and
$B_n(x)=\prod_{i<n}b(S^i x)$. We have
$$
 B_n(x)=\frac{3^n x}{2^{G_n(x)}S^n x},\qquad
 \sum_{n\ge0}B_n(x)d(S^n x)=1-Q(x),
 \quad Q(x)=\lim_n B_n(x).                                     \tag{1}
$$
On an eventually cycling orbit $Q=0$. On an escaping
orbit $Q>0$ by the uniform bound for distinct paths in
the proof of
[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_proof|L13784 (5)]].
Indeed the logarithm of the reciprocal of $B_n$ is the
correction bounded there, up to the first arrival at $S^n x$.

Use arrays of masses at a site $x$ and a nonnegative
integer total $v$. Extend arrays by zero at negative totals.
A bar denotes summation over $v$. The
operator $P$ moves the mass to $(Sx,v+g(x))$, and $A$ makes
the same move after multiplication by $b(x)$. Let $C$ add
an independent gap to the total without moving the site.
It commutes with both operators. Set
$$
 U_0(x,v)=[v=0]/x,\qquad U_j=A^j U_0,\qquad
 V_0=U_0,\qquad
 V_{i+1}(y,v)={\bf1}_{y>3^i}(U_{i+1}-CU_i)(y,v).
$$

We use Sections 1 through 3 of
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|L13783]],
where the arrays $V_i$ are called $B_i$. With independent gap
totals $H_j$ and sums $Y_j$ as in the statement,
$$
 U_j(y,v)=\frac{3^j}{y}\Pr(Y_j\equiv y\bmod 3^j,\ H_j=v),
 \qquad \overline U_j(y)=R_j(y)/y .                              \tag{2}
$$
Indeed peel off the gaps in inverse order from $y$. Each
successive inverse $(2^a y-1)/3$ is a positive odd integer
when integral. The congruence gives exactly these integrality
conditions. The multiplier follows from (1). The eligible
first gaps at any site have just one parity, or there are
none. Thus $R_j\le 2^j$ by summing $3\cdot 2^{-a}$ at one step.

For a set $F$ with invariant indicator $f$, write $\rho_F$
for its density among the odds. By L13783 this exists and
$$
 \sigma_i=PV_i-V_{i+1}-[i=0]CU_0,\qquad
 c\rho_F=\sum_{i,y,v} f(y)\sigma_i(y,v).
$$
Use also the absolutely summable arrays
$$
 \tau_i=AV_i-V_{i+1}-[i=0]CU_0=\sigma_i-(P-A)V_i .
$$
More precisely for every $a>0$ we have
$$
 \sum_{i,y,v}(1+i+v+\log_2 y)^a
    (|\tau_i(y,v)|+d(y)|V_i(y,v)|)<\infty .                    \tag{3}
$$
This is the estimate of L13784 (4) and its proof. There the
terms before subtraction are bounded separately. For the
$d|V_i|$ term one can also see the estimate directly. At
$i\ge1$ the two summands of $V_i$ before the cutoff have
numerators after multiplication by $y$ of mean
$\Pr(H_i=v)$ over residues modulo $3^i$. On $[X,2X)$ with
$2X>3^{i-1}$, covering by periods therefore bounds the mass
at this total with weight $d$ by $O(X^{-1}\Pr(H_i=v))$.
Sum over dyadic $X$ and use the polynomial moments of
$H_i$. The shift at a departure satisfies
$g(y)+\log_2(Sy)=\log_2(3y+1)$, so the same argument bounds
$(P-A)V_i$ with the indicated moments. At zero use
$\sum_y d(y)(1+\log_2 y)^a/y<\infty$.

## 2. Weighted convergence and component masses

There is an exact expansion
$$
 U_j=\sum_{l=0}^j C^{j-l} M_l,\qquad
 M_l=V_l+\sum_{i+n=l-1} A^n\tau_i                               \tag{4}
$$
with $i,n\ge0$. In fact subtract $\sum_{l=0}^j C^{j-l}V_l$
from $U_j$. At the next depth this difference is its
$A$-image plus $\sum_{i=0}^j C^{j-i}\tau_i$. Iterate starting
with difference zero.

For an array $W$ let $\|W\|_d=\sum_{y,v}d(y)|W(y,v)|$.
By (1) each unit at $(x,v)$ contributes at most one in this
norm summed over every iterate by $A$. Thus by (3)
$$
 \sum_l\|M_l\|_d<\infty,\qquad
 u(y):=\sum_l\overline M_l(y)=\lim_j R_j(y)/y .
$$
This also proves absolute summability of the weighted
successive differences in the statement. For the invariant
indicator $f$, the $V_l$ terms contribute
$\sum_{l,y} f(y)d(y)\overline V_l(y)$ to $\sum_y f(y)d(y)u(y)$.
The remaining terms contribute
$\sum_{i,x} f(x)(1-Q(x))\overline\tau_i(x)$ by (1). Since
$\sigma_i=\tau_i+(P-A)V_i$ and $f(Sx)=f(x)$, this gives
$$
 c\rho_F=\sum_y f(y)d(y)u(y)+
          \sum_{i,x}f(x)Q(x)\overline\tau_i(x).                 \tag{5}
$$

The second sum is zero if $F$ contains no escaping path.
To prove strict positivity otherwise, partition the escaping
odds by eventual meeting, allowing different arrival times.
Fix one component $E$ of $F$. Write $q>0$ for the uniform
lower bound on $B_n(x)$ for distinct paths given by the
argument for L13784 (5).

For any $y$ in $E$, each $x$ visits $y$ at most once.
Denote the visit time by $n(x,y)$ and omit nonvisitors.
Write $J(y)=\lceil\log_3 y\rceil$. In (4) summed over totals,
the $V_l$ terms telescope once $j\ge J(y)$ to
$a(y)=R_{J(y)}(y)/y$. We may pass to the limit in the other
terms by (3), since each source contributes at most once.
We may also replace $A,\tau_i$ by $P,\sigma_i$ in (4) and
take the same limit, since $\sum_{i,y,v}|\sigma_i(y,v)|<\infty$.
Thus
$$
 \begin{aligned}
 u(y)&=a(y)+\sum_{i,x:\ x\ {\rm visits}\ y}
             B_{n(x,y)}(x)\overline\tau_i(x),\\
 p(y)&:=\lim_j\overline{P^j U_0}(y)
       =a(y)+\sum_{i,x:\ x\ {\rm visits}\ y}\overline\sigma_i(x).
 \end{aligned}
$$
At finite depth each path ending at $y$ has discount at
least $q$. Thus $qp(y)\le u(y)\le p(y)$.

Take $z\in E$ and $z_k=S^k z$. Then
$a(z_k)\le 2^{J(z_k)}/z_k\to0$. Each fixed $x\in E$
visits every sufficiently late $z_k$ at times tending to
infinity. No other site visits any of them. By domination
in the two series,
$$
 \sum_{i\ge0}\sum_{x\in E}Q(x)\overline\tau_i(x)
   =\lim_k u(z_k)\ge q\lim_k p(z_k)=q c\rho_E .
$$
The density $\rho_E$ is positive by
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at $Sz$, which is prime to three. This proves the sign in (5)
by absolute convergence. Take all sites for the escape
assertion and the basin of one for the identity with $c\rho$.

## 3. A positive increment at one residue

The event $Y_{j+h}\equiv1\bmod3^{j+h}$ gives $h$ integral
inverse steps from one, ending at some odd $y$ with $S^h y=1$.
Each such $y$ specifies those first $h$ gaps uniquely. Put
$\beta_h=3^h 2^{-H_h}$. We have
$$
 1-Y_h=\beta_h y,\qquad 1-Y_{h-1}=\beta_h(y+1/3).
$$
The probability of these $h$ gaps is $2^{-H_h}$. The
remaining independent $j$ gaps must represent $y$ modulo
$3^j$, with probability $3^{-j}R_j(y)$. Therefore
$$
\begin{aligned}
 &3^{j+h}\mathbb E\left[{\bf1}_{Y_{j+h}\equiv1\bmod3^{j+h}}
       \left(\frac1{1-Y_h}-\frac1{1-Y_{h-1}}\right)\right]\\
 &\hspace{24mm}=\sum_{S^h y=1}d(y)\overline U_j(y).
\end{aligned}
$$
Both denominators are positive on the event. Replacing
$\overline U_j$ by $u$ costs $o(1)$ uniformly in $h$ by
Section 2. The sets $S^{-h}(1)$ increase to the basin of
one since $S1=1$. This gives the claimed limit by (5).

## 4. Keeping the total at a displaced argument

Put $\theta=\log_2 3$, $r_h(y)=2h-G_h(y)$, and write $p_j$
for the probability mass function of $2j-H_j$. For every
fixed $0<\gamma<2-\theta$ we claim
$$
 \sum_y d(y)\sup_{h\ge0,\ t\le\gamma j}
 \left| U_j(y,2j-t+r_h(y))-u(y)p_j(t-r_h(y))\right|
                  =o(j^{-1/2}),                               \tag{6}
$$
where the supremum uses integer arguments.

For $l\le\delta j$ in (4), with $0<\delta<1$, the kernel
$p_{j-l}$ is $O(j^{-1/2})$. For each fixed $l,v$,
$$
 \sqrt j\sup_s |p_{j-l}(s-2l+v)-p_j(s)|\longrightarrow 0
$$
by the lattice local central limit theorem, since the
increment has mean zero, variance two and span one.
These are the translations in (4), with $s=t-r_h(y)$.
The summable norms of $M_l$ allow dominated convergence
and removal of the comparison tail.

Choose $\delta(2-\theta)>\gamma$. For $l>\delta j$,
the $V_l$ term is negligible to any power by (3). A unit
of $\tau_i$ at $(x,v)$ undergoes $n=l-i-1$ actual steps
ending at $y=S^n x$, with weight $B_n(x)$. Discard all
sources with $i+v+\log_2 x>\epsilon j$ for fixed small
$\epsilon>0$. Their total weighted cost is negligible to
any power by (3) and the summation in (1). For the remaining
sources the independent total $w$ of $j-l$ gaps must satisfy
$$
           v+G_n(x)+w=2j-t+r_h(y).
$$
The part $w>2(j-l)+\epsilon j$ is exponentially small,
even after taking the supremum, by the exponential moment
of a gap and the bound $j-l\le j$. In the other part use
$r_h(y)\ge-\log_2 y$, since each odd step is at most
$4\cdot2^{-g(y)}$ times its input. Thus
$$
 \begin{aligned}
 G_n(x)+\log_2 y&\ge 2l-(\gamma+2\epsilon)j,\\
 B_n(x)&\le 2^{-(2-\theta)l+(\gamma+3\epsilon)j}
 \end{aligned}
$$
by (1). Choose $3\epsilon<\delta(2-\theta)-\gamma$.
Summing at most $j$ terms per source proves (6).

Consequently
$$
 L(j,h)=\sqrt{4\pi j}\sum_y d(y)U_j(y,2j+r_h(y))
$$
has limit $\sum_y d(y)u(y)$ when $h=o(\sqrt j)$.
Indeed for each fixed $y$ we have $-\log_2 y\le r_h(y)\le h$,
so $\sqrt{4\pi j}\,p_j(-r_h(y))\to1$. If $h/\sqrt j\to\infty$
the limit of $L(j,h)$ is $c\rho$. On visitors to one the
offset stabilizes. Otherwise
$r_h(y)\ge (2-\log_2(10/3))h-\log_2 y$, since all departures
are at least three. The local central limit theorem then
gives zero at such a site after scaling. In both cases use
the uniform scaled peak bound, $\sum_y d(y)u(y)<\infty$
and (5).

## 5. Compositions

Use the first $j$ parts of a composition as inverse gaps
from $y$, with sum $v$. Their contribution to (2) is
$3^j 2^{-v}/y$ on the prescribed ternary class. The
remaining $h$ parts, with sum $w$, are forward gaps from
$y$. Along that branch the image is $(3^h y+P)/2^w$.
The binary congruence in the statement forces this to be
an odd integer. It forces the whole branch by successive
inversion, since at each step the prescribed positive gap
and the odd endpoint force an odd predecessor once integral.
Integrality at each inverse step follows by reducing the
affine equation modulo three and then cancelling three.
The empty list requires only odd $y$.

The total condition $v+w=2(j+h)$ is precisely $v=2j+r_h(y)$.
So $L(j,h)$ equals the stated sum with $1/(r(3r+1))$
replaced by the sum of $1/(y(3y+1))$ over all positive
representatives. The omitted tail per composition is
$O((3^j 2^w)^{-2})$ before the factor $3^j 2^{-v}$.
At fixed $v,w$ there are at most $2^v 2^w$ compositions.
Summing over $w$ and restoring the scaling gives error
$O(\sqrt j\,3^{-j})$. This proves both limits.

Finally a positive exception gives an odd exception prime
to three by stripping powers of two and applying $S$ once.
The visitor count of L13782 at this site gives $\rho<1$.
Thus the lower bound in the statement suffices for full
convergence.
