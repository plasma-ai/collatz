---
name: theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_proof
desc: |
  Remove the periodic tail uniformly in the frequency cutoff.
  Separate odd labels on the logarithmic circle. Each pair of
  sources merges at most once, and the subsequent loss telescopes.
tags: []
sources: []
created: 2026-12-25T02:32:53Z
updated: 2026-12-25T02:41:11Z
---

# theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_proof

***

For [[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_index|L15105]]
let $e(t)=\exp(2\pi\mathrm i t)$. Use counting measure on positive
odd sites. Write $\|F\|_K^2=K^{-1}\sum_{1\le |k|\le K}|F(k)|^2$
for frequencies. This includes both signs and omits zero.

## The finite part of each row

Put $h(x)=1/x$, $b(x)=3x/(3x+1)$ and
$$
 Wf(y)=\sum_{Sx=y}b(x)f(x),\qquad
 p_r(x)=\prod_{0\le l<r}b(S^l x),\qquad p(x)=\lim_r p_r(x).
$$
Conditioning on the first gap gives $W(R_m h)=R_{m+1}h$.
Indeed each integral parent $x=(2^g y-1)/3$ is positive odd
and $b(x)/x=3/(2^g y)$. The eligible $g\ge1$ have at most one
parity, so $0\le R_m\le 2^m$. Put
$$
 \beta_i(y)=[y>3^{i-1}]D_i(y)/y,\qquad
 \phi_i(y)=(W\beta_i)(y)-\beta_{i+1}(y)=\mathbf{1}_{y\le3^i}\,(W\beta_i)(y)\quad (i\ge1).
$$
All parents of $y>3^i$ exceed $3^{i-1}$.
Also $D_1(1)=0$. Thus $D_1h=\beta_1$, and iterating gives
$$
 D_{n+1}h=\beta_{n+1}+a_n,\qquad
 a_n=\sum_{i=1}^n W^{n-i}\phi_i,\qquad
 a_{n+1}=Wa_n+\phi_{n+1}.                                      \tag{1}
$$
Since $Sx\le2x$, $a_n$ vanishes above $3^n$, agreeing with the
cutoff definition on the card.

In the
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof|proof of L13797, equations (1) to (5)]]
sum over the auxiliary duration $v$. Its $V_i$ sum to $\beta_i$
for $i\ge1$, since adding a free gap preserves the sum. Its
discounted operator $A$ becomes $W$, so $\overline\tau_i=\phi_i$
for $i\ge1$ and $\overline\tau_0=Wh-\beta_1-h=0$. In particular
$$
 \sum_{i\ge1}(1+i)^B\|\phi_i\|_1<\infty\quad(B>0),\qquad
 \sum_{i,x}\phi_i(x)p(x)
 =\tfrac12\ln(4/3)-\sum_y\frac{\lim_m R_m(y)}{y(3y+1)}.          \tag{2}
$$
The second equality uses all odds as the invariant set.
The right side is positive if any positive orbit escapes.
The same input gives $p(x)>0$ on escaping paths. On an eventually
periodic path $p(x)=0$ since each lap has product strictly below one.
These exhaust the possibilities by determinism.

## Uniformity in the frequency cutoff

The coefficients $D_m$ have mean zero over the odd representatives
of a period of length $2\cdot3^m$. Thus the series for $A_n(k)$
converges in increasing order for each $n,k$, by partial summation.
Equivalently, with $\tau=2\pi k/\ln 2$ and
$P_m(z)=\sum_{y\ge1,\ y\text{ odd}}D_m(y)z^y$ for $|z|<1$,
$$
 A_n(k)=\frac{3^{-\mathrm i n\tau}}{\Gamma(1-\mathrm i\tau)}
       \int_0^\infty t^{-\mathrm i\tau}P_{n+1}(e^{-t})\,dt.
$$
Indeed the partial sums defining $P_m(e^{-t})$ are bounded by
$O_m(e^{-t})$ by the same cancellation. Integrate finite sums
first and use dominated convergence.

Write $\epsilon_m=3^{-m}\sum_{y\bmod 3^m}|D_m(y)|$. By
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), (E3)]]
at consecutive depths, $\epsilon_m\ll_B(1+m)^{-B}$ for every
$B>0$, treating $m=1$ directly. We show that
$$
 \sup_{K\ge1}\left\|\sum_y \beta_m(y)e(k\log_2 y)\right\|_K
 \ll_B (1+m)^{-B}.                                               \tag{3}
$$
On $Y<y\le2Y$ with $Y\ge3^{m-1}$ the absolute mass is
$O(\epsilon_m)$ by covering with periods, and the squared mass
is $O(2^m\epsilon_m/Y)$ by the supremum bound. Partial sums
of $D_m$ on odds are $O(3^m\epsilon_m)$. Thus at $|k|\le K$
the tail above $Y$ is $O((1+K)3^m\epsilon_m/Y)$ by partial
summation. Use dyadic intervals from $3^{m-1}$ up to the first
endpoint at least $(1+K)3^m$ and this tail bound thereafter.
For $K\le3^m$ the absolute mass on the $O(m)$ intervals suffices.

For $K>3^m$ the phases $\log_2 y$ modulo one on each interval
have circular spacing $\gg1/Y$. More generally, two distinct
positive odd integers at most $H$ have spacing $\gg1/H$.
Multiply the smaller by the power of two nearest on the log
scale to their ratio. The resulting integers are unequal and
both at most $2H$. Apply the mean value theorem to the logarithm.
For unequal phases at distance $\delta$ the normalized geometric
sum over $1\le|k|\le K$ is $O(1/(K\delta))$. In each row of
the matrix of inner products of the exponentials, at most a
constant number of phases occur per distance interval of length
$1/Y$. The absolute row sum is $O(1+Y\ln(2Y)/K)$, including
the diagonal. Using $2|uv|\le |u|^2+|v|^2$, the norm of the
interval sum is therefore
$$
 \ll (2^m\epsilon_m)^{1/2}
       \left(Y^{-1/2}+\sqrt{\ln(2Y)/K}\right).
$$
Summing the parentheses costs
$O(3^{-(m-1)/2}+(\ln(2K))^{3/2}/\sqrt K)$, since $K>3^m$.
This proves (3).

## Measuring a finite row

For a finitely supported real array $a$ put
$$
 H_a(k)=\sum_y a(y)\left\{b(y)e(k\log_2(Sy/3))-e(k\log_2 y)\right\}.
$$
Take $K=\lfloor 2^t\rfloor$ and $a^*=a{\bf1}_{y\le K}$. Then
$$
 \int_0^\infty
 \left|\|H_a\|_K^2-2\|a^*\|_2^2-2\|Wa^*\|_2^2\right|\,dt
 \ll \|a\|_1^2 .                                                 \tag{4}
$$
Expand in ordered pairs $y,z$ with $M=\max(y,z)$. For $K<M$
the pair has no comparison term. The bracket at $M$ is
$O(K/M)$ because its phase displacement modulo one before
multiplication by $k$ is $\log_2(1+1/(3M))$, and $1-b(M)\ll1/M$.
The other bracket has modulus at most two.

For $K\ge M$ translate all four phases by $\log_2 3$. Their
labels are $3y,3z,Sy,Sz$, positive odd integers at most $3M$.
The first two are divisible by three and the last two are not.
Equal phases therefore give exactly
$2[y=z]+2b(y)b(z)[Sy=Sz]$, the two comparison terms. The
remaining averages are $O(M/K)$ by the spacing and geometric
sum estimates. Thus the error for this pair is bounded by
$C|a(y)a(z)|2^{-|t-\log_2 M|}$. Integration and summation prove (4).

## The cost of all mergers

Set $L=\sum_i\|\phi_i\|_1$, $p_n^*=\sum_{i=1}^n W^{n-i}|\phi_i|$
and
$$
 r_n=\sum_y(1-b(y)^2)p_n^*(y)^2
     +\sum_{y\ne z,\ Sy=Sz}b(y)b(z)p_n^*(y)p_n^*(z).
$$
For every set $E$ of sites expansion gives
$$
 \left|\|W(a_n{\bf1}_E)\|_2^2-\|a_n{\bf1}_E\|_2^2\right|\le r_n,
 \qquad \sum_n r_n\le2L^2.                                       \tag{5}
$$
For the sum, track an ordered pair of source entries $(i,x)$
and $(i',x')$ after both are present. At distinct sites they
can acquire a common successor only once. That contribution
to the second sum costs at most their absolute initial product.
From their first common site the first sum charges the loss
of their product from one date to the next. It telescopes to
at most the same budget. This also covers pairs already
together when the second entry appears.

Multiply $A_{n+1}-A_n$ by $e(kn\log_2 3)$. By (1) the finite
part is $H_{a_n}$ plus the contribution of $\phi_{n+1}$ with its phase.
The latter and both omitted tails have combined norm
$O_B((1+n)^{-B})$ uniformly in $K$ by (2) and (3). All row
norms are bounded, since $\|a_n\|_1\le L$. Write
$J_n(K)=\|A_{n+1}-A_n\|_K^2$. Combining (4) and (5) yields
$$
 \int_0^T\left|
 J_n(\lfloor2^t\rfloor)-4\sum_{y\le 2^t}|a_n(y)|^2
 \right|\,dt
 \le C L^2+2T r_n+O_B(T(1+n)^{-B}).                              \tag{6}
$$
Taking $B=2$ gives the summable error claimed on the card.

For a single cutoff $K\ge2$ and $0<R\le\log_2 K$, apply the
same argument only on $[\log_2 K-R,\log_2 K]$. The unnormalized
energy is monotone, so $J_n(\lfloor2^t\rfloor)\le2K2^{-t}J_n(K)$
on that interval. Hence
$$
 4\sum_{y\le K2^{-R}}|a_n(y)|^2
 \le\frac{2(2^R-1)}{R\ln2}J_n(K)+CL^2/R+2r_n+O((1+n)^{-2}).
$$
If $K_n\to\infty$ and $J_n(K_n)\to0$, take fixed $R$ first
and then let $R\to\infty$. The squared mass below every
$o(K_n)$ cutoff tends to zero.

## Escaping classes and critical heights

Call $(i,x)$ a source if $\phi_i(x)\ne0$. Its site at $n\ge i$ is
$S^{n-i}x$. Group the escaping sources by eventual equality of sites
at a common date. Put
$$
 w_j=\sum_{(i,x)\in j}\phi_i(x)p(x),\qquad
 D=\sum_j |w_j|^2.
$$
These sums converge absolutely by (2). In particular $D>0$ on
escape by (2), and $D=0$ if no positive integer escapes.
We have $\|a_n\|_2^2\to D$. Indeed, for any finite selection of
sources, eventually all mergers that will occur have occurred.
The cycling contributions tend to zero and in each escaping
class the sum tends to the corresponding partial sum for $w_j$.
Omitting sources of total absolute mass $\eta$ changes either
second norm by at most $\eta$. This proves the limit.

Choose one representative per class and denote its site by $y_{j,n}$
once present. Consider $K_n\to\infty$ and any subsequence on which
$y_{j,n}/K_n\to c_j\in[0,\infty]$ for all $j$. Such a subsequence
always exists by countable extraction. If $c_j=\infty$ its bracket
in (4) tends to zero uniformly at $|k|\le u K_n$ for bounded $u$.
For each remaining class introduce two phase labels with coefficients
$$
 (t_{j,-},d_{j,-})=(\log_2(3y_{j,n}),-w_j),\qquad
 (t_{j,+},d_{j,+})=(\log_2(Sy_{j,n}),w_j).
$$
The common phase translation in (4) gives these signs, and
$b(y_{j,n})\to1$. For every fixed finite selection of classes the
labels eventually come from distinct odd integers. A common successor
at one date would give permanent equality thereafter.

Pass to a further subsequence so that for every pair of labels
$a,b$, the representative of $t_a-t_b$ in $[-1/2,1/2)$ multiplied
by $K_n$ converges in the extended reals. Group labels with finite
limit together. This is an equivalence relation since for any fixed
triple the two bounded scaled differences add without wrapping,
eventually. In each group $G$ choose a reference and denote the
finite limits relative to it by $q_a$. Distinct labels in $G$ have
distinct $q_a$ by the spacing bound, since their integers are
$O_{a,b}(K_n)$.

For all $u>0$ on this subsequence,
$$
 F(u):=\lim_n J_n(\lfloor uK_n\rfloor)
   =\sum_G\int_{-1}^1
           \left|\sum_{a\in G}d_a e(uvq_a)\right|^2\,dv.          \tag{7}
$$
First restrict to a fixed finite set of sources and use its partial
weights. Between groups the geometric sum tends to zero. Within a
group the two signs of $k$ give the displayed Riemann integral.
This convergence is uniform on compact subintervals of $u>0$.
Each omitted source contributes at most $2\sqrt2$ times its absolute
mass in norm, both for the adjacent finite rows and in the direct
sum of the integral norms. Every retained source eventually agrees
with its class representative, even if the latter was omitted. Equation (3) handles the periodic
tails independently of $u$. This proves (7) by finite approximation.

In particular,
$$
 \lim_{u\downarrow0}F(u)=4\sum_{c_j=0}|w_j|^2,\qquad
 \lim_{u\to\infty}F(u)=4\sum_{c_j<\infty}|w_j|^2.                 \tag{8}
$$
For the second limit, unequal $q_a$ give vanishing cross terms.
For the first, each integral tends to $2|\sum_{a\in G}d_a|^2$.
At $0<c_j<\infty$ the scaled displacement of the two labels tends
to $1/(3c_j\ln 2)$, so the labels belong to one group and cancel
in that sum. Among labels with $c_j=0$ any two have integers
$o(K_n)$ and hence diverging scaled distance. Thus each group
has at most one of these labels. Absolute summability justifies
both limits.

If all ratios tend to zero or infinity, (7) is constant with value
$4\sum_{c_j=0}|w_j|^2$. Thus the same limit holds on the original
subsequence without the second extraction. In particular, extract
common limits $v_j$ of $\log_2(y_{j,n})/n$, possible since
$Sx+1\le(3/2)(x+1)$. For every $\alpha>0$ different from all
$v_j$, take $K_n=\lfloor2^{\alpha n}\rfloor$ to get the formula
on the card. The countably many possible equalities are why (7)
retains the relative phases.

## Resolution for a growing block

Let $0\le h\le n$, $l=\log_2 n$,
$K\ge 3^h(3/2)^n2^{-0.04824l^2}$ and
$\sum_{j=0}^h |u_j|^2=1$. We prove uniformly that
$$
 \left\|\sum_{j=0}^h u_j A_{n+j}\right\|_K^2=2D+o(1).             \tag{9}
$$
The periodic tails cost $o(1)$ in norm by (3) and Cauchy.
After a common phase translation, each site $y$ at date $n+j$
in the finite part has odd label $3^{h-j}y$. All sites are
prime to three by (1), since every $\phi_i$ is supported on
images of $S$. Thus labels at different dates are distinguished
by their valuations at three.

Write $\delta=10^{-6}$. We first bound all labels from sources
at $i\le\delta l^2$. We need the following uniform consequence
of [[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_proof|L13719 (a), the rounded bound and its transfer]].
For $x\le3^{\delta l^2}$, in the first $N=\lfloor n/2\rfloor$
shortcut steps the even count $E_N$ is at least $0.048242l^2$
for all large $n$. To see the uniformity, suppose $E_N\le l^2$.
With $T$ the shortcut, put $w_t=3^{E_t}(T^t x+1)$,
$v=w_N$, $q=2/3$. Then
$$
 q^{N-t}v-w_t=\sum_{t\le j<N,\ T^j x\ {\rm even}}3^{E_j}q^{j-t}.
$$
Set $b_0=\lceil\log_{3/2}((x+1)3^{E_N})\rceil=O(l^2)$.
The identity at zero gives
$0\le J=\lfloor\log_{3/2}v\rfloor-N\le b_0$.
If $[t,t+b_0]$ misses all even dates before $N$, the errors
at $t,t+1$ for $0\le t<N$ are at most
$q^{b_0}(3^{E_N}-1)/2<1/2$. Rounding therefore gives an exact
rise at $J+t$ in the rounded sequence of L13719. Its defective
positions are covered by one initial interval and one interval
per even date, all of diameter $b_0$. The uniform rounded
bound gives
$$
 1+E_N\ge (c-o(1))
          \left(\log_2\frac{N+J}{1+b_0}\right)^2,
 \qquad c>0.04824224714425 .
$$
The logarithm is $l-O(\log l)$, giving the stated consequence.

For such a source $(i,x)$ let $r\le n+j-i$ be the first odd
return index attaining $y=S^{n+j-i}x$. For $r<N$ use
$y+1\le(3/2)^N(x+1)$. Otherwise let $H_r$ be the sum of its
first $r$ gaps. There are $H_r-r\ge E_N$ even shortcut steps,
and
$$
 y=(3/2)^r 2^{-(H_r-r)} x/p_r(x).
$$
The $r$ previous states are distinct, so
$\ln(1/p_r(x))\le\sum_{a=1}^r1/(3a)=O(\ln n)$.
Using $x\le3^i$, both cases give
$$
 3^{h-j}y\le 3^h(3/2)^n 2^{i-j-0.048242l^2+O(l)}
          =o(K/n^2).
$$

For a source with $i>\delta l^2$, retain its contribution at
date $n+j$ only when $j\ge i+\lceil l^2\rceil$. Then
$S^{n+j-i}x+1\le(3/2)^{n+j-i}(x+1)$ gives the same
$o(K/n^2)$ conclusion by $i-j\le-l^2$. The discarded terms
cost at most
$$
 \sqrt2\sum_{i>\delta l^2}(i+\lceil l^2\rceil)^{1/2}\|\phi_i\|_1=o(1)
$$
in the norm of the combination. Indeed there are at most
$i+\lceil l^2\rceil$ discarded dates for this $i$, so Cauchy
and (2) suffice. This treatment avoids multiplying a fixed
source tail by $\sqrt n$.

Combine retained contributions at each site into $a'_{n+j}(y)$.
Let $M$ be the largest label retained, taking $M=1$ for empty
support. Then $\ln(2M)=O(n)$ by $y\le3^{n+j}$, and
$M=o(K/n^2)$ uniformly. By the row sum estimate used in (3),
the off-diagonal absolute row sums are $O(M\ln(2M)/K)=o(1)$.
Each diagonal is two. The squared coefficient sum is
$\sum_j |u_j|^2\|a'_{n+j}\|_2^2=D+o(1)$, since every truncated
row differs from its full finite row in first norm by at most
$\sum_{i>\delta l^2}\|\phi_i\|_1=o(1)$. This proves (9).
For the adjacent difference one can use $K\ge(3/2)^n
2^{-0.04824l^2}$ without the fixed factor three. All the
$o(K/n^2)$ estimates for $h=1$ still hold. Taking coefficients
$(-1,1)/\sqrt2$ then gives $J_n(K)=4D+o(1)$.

## Using only finitely many starting integers

In [[theory/models_computation/tao_power_rate/L15104_transition_for_signed_cutoffs/_proof|L15104 (1)]]
take the real exponent $z=1$. The operator there becomes $W$.
The initial difference $Wh-h$ is $((x\bmod3)-1)/x$ by the
gap sum. The full difference after $m$ returns is $D_{m+1}(y)/y$.
For $2\le X\le3^n$ and $m\ge n$ the larger cutoff in that
estimate is $3^m$. Its parameter $U$ is comparable to $1+\ln X$.
Consequently, for every $P>0$,
$$
 \left\|W^m\left({\bf1}_{x\le X}(Wh-h)\right)-a_m\right\|_1
       \ll_P (1+\ln X)^{-P}.                                  \tag{10}
$$
Multiplying each coefficient by its phase and summing sends
the first norm to at most $\sqrt2$ times that norm in
$\|\cdot\|_K$, uniformly over $K$. The first term in (10)
gives exactly $A_{m,X}$. By (3) the omitted periodic tail
also costs $O_P((1+\ln X)^{-P})$. For a unit combination
of $h+1$ rows the total error is therefore
$O_P(\sqrt{h+1}(1+\ln X)^{-P})$. Taking $P>B/2$ proves
the assertion by (9) and its adjacent version.
