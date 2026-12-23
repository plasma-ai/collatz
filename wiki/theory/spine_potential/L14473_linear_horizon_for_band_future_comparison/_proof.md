---
name: theory/spine_potential/L14473_linear_horizon_for_band_future_comparison/_proof
desc: |
  Count starts by odd totals at a few integer dates. Cut at
  a maximum of the inverse slope or combine two later cuts.
  Eight rational entropy tangents give an explicit margin.
tags: []
sources: []
created: 2026-12-23T04:43:52Z
updated: 2026-12-23T04:43:52Z
---

# theory/spine_potential/L14473_linear_horizon_for_band_future_comparison/_proof

***

Use the [card's notation](_index.md). The proof needs only
parity counting and the rational bounds in Section 5. The cut
estimate is a finite version of the width argument in
[[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_proof|L13735, equation (1)]].
We can omit the refinement by record increments.

## 1. Price of the comparison bands

All logarithms below have base two except $\ln$. Write
$\alpha=\log 3$, $t=\alpha/4$, $z=2^t$, $D=\log((1+z)/2)$,
$\kappa=2^{D-1/4}$ and $H=K+s$. For each start $E$ let $a_i$
count odd departures before date $i$. A parity word of length
$i$ specifies one residue modulo $2^i$. Indeed the two lifts
of a residue differ at date $i$ by $3^{a_i}$, which is odd.
Thus
$$
 T_d^K(2^K+b)=3^{a_K}+T_d^K(b)\ge 3^{a_K}
 \qquad(0\le b<2^K).
$$
All three maps preserve nonnegativity, with zero fixed.
Under the weights defining $p_K$, the variable $a_K$ is
binomial with parameters $K,p=z/(1+z)$. For $J\ge s$ the
same parity count gives $u_s(J)=\kappa^s$.

Put $h=0.571625$ and $m=\lceil hK\rceil$. Since
$\alpha h>0.906$, all starts with $a_K=m$ land at $J\ge s$.
Write $H_2$ for binary entropy with continuous endpoint values.
The binomial mass at $m$ is at least
$$
 (K+1)^{-1}2^{-K L(m/K)},\qquad
 L(x)=1+D-xt-H_2(x).
$$
Indeed $m$ is a mode for parameter $m/K$, so its mass there
is at least $1/(K+1)$. Changing the parameter to $p$ gives
the displayed factor. On $[h,0.572]$ the derivative
$\log(x/(1-x))-t$ lies in $(0,1)$, and $L(h)<0.00003382$.
For $K\ge2^{32}$ this gives
$$
 \sum_J p_K(J)u_s(J)
 \ge \frac{\kappa^s}{2(K+1)}2^{-0.00003382K}.                 \tag{1}
$$
The single mass works even when the requested height is
near the mean.

## 2. Counting a class of starts

Write $g_i=i-\alpha a_i$ and $M_i=\max_{0\le j\le i} g_j$.
Let $l$ maximize $g_i$ on $[0,K]$, taking the earliest tie.
If $\alpha a_K\ge s$, take $r$ least with $\alpha a_r\ge s$.
Otherwise put $r=K$ and $j=\lfloor\alpha a_K\rfloor$.
In the first case put $j=s$.

Group by $l,r$ and the odd totals at $l,r,K,K+j,H$.
The date $K+j$ follows from $a_K$. There are at most
$(2K+1)^7\le(K+1)^8$ classes in our range. For each interval
$I$ between successive distinct cuts, including date zero,
write $p_I$ for its odd fraction and
$B(I)=|I|(1-H_2(p_I))$. Extend $B$ additively to unions of
these intervals. The number of possible words on an interval
is at most $2^{|I|-B(I)}$ by the binomial theorem.

For a nonempty class $\mathcal C$ put
$N=K-\log|\mathcal C|+4\log(K+1)$. The full first period gives
$$
 N\ge B([0,K)).                                                \tag{2}
$$
For any cut $i\le K$ with fixed $M_i$ and any cut $i+v$
with $0\le v\le K-g_i$, we also have
$$
 N\ge g_i-M_i+B([i,i+v)).                                     \tag{3}
$$
Indeed, for $y=T_d^i(E)$, affine iteration gives
$$
 2^{g_i}y=E+\frac d3\sum_{b<i,\ T_d^b(E)\ {\rm odd}}2^{g_b}.
$$
The correction has magnitude at most $2K2^{M_i}$.
Consequently each image has at most $(4K+1)2^{M_i}$ preimages
in the class. Since $0\le M_i\le K$, all images lie in an
interval of length at most $(4K+1)2^{K-g_i}$. This interval
meets at most $(4K+3)2^{K-g_i-v}$ aligned periods of size
$2^v$. Count the allowed suffix words on each period and
multiply by the preimage bound. The product of the two
linear factors is at most $(K+1)^4$. This proves (3).
Only cuts with a known maximizing date will be used.

## 3. Three choices of cuts

Put
$$
 G(c,b)=\max_{0\le x\le1}\{\alpha c x-b(1-H_2(x))\}.
$$
We bound $t a_H-N$ by assigning to each interval the linear
coefficient of its odd count and its share of the deficit.
All bounds on $G$ used below appear in Section 5.

**Short available period, $\alpha a_K<s$.** Combine (2)
with weight $0.57$ and (3) at $(i,v)=(K,j)$ with weight
$0.43$. The suffix contributes at most
$$
 jG(0.25,0.43)+(s-j)t\le st-0.167\alpha a_K+1
$$
since $G(0.25,0.43)<0.22924$ and $t-0.22924>0.167$.
The term $-(g_K-M_K)$ equals $\alpha(a_K-a_l)-(K-l)$.
Thus the two prefix intervals contribute per letter at most
$G(0.083,0.57)$ and $G(0.513,0.57)-0.43$ after moving the
odd-count term from the suffix. Both are below $0.074$.
We obtain
$$
 t a_H-N\le0.074K+0.39625s+1.
$$

**Full suffix available and $l>r$.** Use equal weights
on (2) and (3) at $(l,H-l)$. Indeed $\alpha a_l\ge s$ and
$g_l=M_l$. Every interval pays at least half its deficit.
Hence
$$
 t a_H-N\le H G(0.25,0.5)<0.225(K+s).
$$

**Full suffix available and $l\le r$.** Then
$M_r=M_K=g_l$. Use weights $0.7307,0.1077,0.1616$
on (2), (3) at $(K,s)$ and (3) at $(r,H-r)$ respectively.
Both full suffixes fit because $\alpha a_r\ge s$.
Subtract $0.01279(\alpha a_r-s)$ from the objective,
adding back at most one since $\alpha a_r-s<\alpha$.
The four per-letter upper bounds, apart from the constant
$0.01279s+1$, are
$$
\begin{array}{c|l}
 [0,l) & G(0.23721,0.7307)\\
 [l,r) & G(0.50651,0.7307)-0.2693\\
 [r,K) & G(0.3577,0.8923)-0.1077\\
 [K,H) & G(0.25,0.2693).
\end{array}
$$
For instance both cut terms charge $1-\alpha p_I$ on
$[l,r)$, and only the cut at $K$ charges it on $[r,K)$.
Empty intervals contribute zero. The first three entries
are below $0.20674202$ and the last is below $0.24658642$.
Therefore
$$
 t a_H-N\le0.20674202K+0.25937642s+1.
$$

## 4. Uniform comparison

In each case write the bound as $AK+Cs+1$. The contribution
of one class to $u_H(K)$ is at most
$(K+1)^4 2^{AK+Cs+1-H/4}$. By (1) and the class count the
ratio in the card is at most
$$
 4(K+1)^{13}
 2^{K(A-1/4+0.00003382)+(C-D)s}.
$$
All three $C$ exceed $D$. At $s/K=0.906$ the exponent per
$K$ is less than $-0.0000124$ in each row. The prefactor
has logarithm below $20\log(K+1)<0.0000004K$ for
$K\ge2^{32}$, by monotonicity of $\log(K+1)/K$.
This proves the assertion with the same onset in all bands.

## 5. Rational bounds

At $p$ in the last column the entropy tangent gives the bound
$$
 G(c,b)\le\max\{b(\log(1/(1-p))-1),
                \alpha c+b(\log(1/p)-1)\}.
$$
The two entries evaluate the tangent at zero and one.
The [integer and rational checks](evidence/_index.md)
verify the strict upper bounds below.

| $c$ | $b$ | Upper bound | $p$ |
| --- | --- | --- | --- |
| 0.25 | 0.43 | 0.22924 | 0.65446588 |
| 0.083 | 0.57 | 0.074 | 0.53990460 |
| 0.513 | 0.57 | 0.504 | 0.72883825 |
| 0.25 | 0.5 | 0.225 | 0.63397460 |
| 0.23721 | 0.7307 | 0.20674202 | 0.58822848 |
| 0.50651 | 0.7307 | 0.47604202 | 0.68168824 |
| 0.3577 | 0.8923 | 0.31444202 | 0.60835559 |
| 0.25 | 0.2693 | 0.24658642 | 0.73494878 |

Use $1.5849625007<\alpha<1.5849625008$,
$0.21168135<D<0.21168136$. For $x\ge1$ and
$y=(x-1)/(x+1)$, bound $\ln x$ by summing $2y^k/k$
over odd $k$ from $1$ through $119$. The omitted sum lies
between zero and $2y^{121}/(121(1-y^2))$. Divide outward
by the corresponding bounds on $\ln 2$. For $z$ the interval
$[1.31607401295,1.31607401296]$ follows by fourth powers.
