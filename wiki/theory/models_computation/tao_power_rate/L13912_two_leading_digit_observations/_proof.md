---
name: theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/_proof
desc: |
  Align the initial mantissa, bound the product
  before a repeat and separate arrivals by cycle phase.
tags: []
sources: []
created: 2026-12-16T10:03:12Z
updated: 2026-12-16T10:03:12Z
---

# theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/_index|the statement]].
All logs are binary except for $\ln$.

## Aligning the input

Order the 53 exponents by adding 12 modulo 53, starting at zero.
The 41 steps of size 12 and the 12 steps of size $-41$ multiply
the mantissa, modulo powers of two, by
$$
 R=3^{12}/2^{19},\qquad R'=2^{65}/3^{41},
$$
respectively. Here $1<R'<R<65/64$ and $R^{41}(R')^{12}=2$.
Thus their positive log increments make exactly one circuit.
Multiplying by $3^n a$ rotates this list, so some mantissa lies
in $[1,65/64)$. This proves existence of the shift. With
$1\le64M(y)/a<1+1/a\le65/64$ there is no wrap and
$$
       1\le L=M(3^N y)<(65/64)^2<30/29.                         \tag{1}
$$

## Product divided by the last mantissa

Let $P_i=\prod_{j<i}(1+1/(3Z_j))$. If $H_i$ is the number of
shortcut steps from $Z_0$ to $Z_i$ along these odd returns,
then
$$
 Z_i=3^i2^{-H_i}Z_0P_i,\qquad M(Z_i)=M(3^i yP_i).
$$
Suppose $Z_0,\ldots,Z_{i-1}$ are distinct and greater than one.
By [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]],
$P_i<29/20$. We also need
$$
                Z_i>1\quad\Longrightarrow\quad
                   P_i/M(Z_i)<77/60.                           \tag{2}
$$
The [[theory/g0_cycles/L13889_distinct_odd_product/_proof|proof of L13889]]
through the second cut bounds the natural logarithm of the
product before the first odd site below $2^{24}$ by $0.1451$,
allowing an earlier stop. This product is below $7/6$ since
$\ln(7/6)\ge 2/13$. If there is no such site through $i$ this
suffices.

For the remaining suffix restart at an odd $1<x<2^{24}$. On
this path starting at $Z_0=x$ let $F(x)$ be the maximum of
$P_j/M(Z_j)$ before first reaching 1, including $j=0$. Put
$F(1)=0$. At first descent $Z_r=v<x$ take the maximum of
$$
 \frac{2^{H_j+\lfloor\log Z_j\rfloor}}{3^j x}\quad(0\le j<r),
 \qquad \frac{2^{H_r}v}{3^r x}F(v).
$$
This gives $F(x)$ by the product identity and concatenation.
In increasing order of $x$, round each candidate upwards in
units of $2^{-32}$ using the prior upper bound at $v$. The
[[theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/evidence/_index|integer check]]
verifies descent within 4096 shortcuts on every row and gives
maximum numerator $4639348174$, so $F(x)<11/10$. The descent
checks justify existence of the maxima by induction. Multiplying
by $7/6$ gives (2). Neither product estimate requires the endpoint
to be distinct from all departures.

## Pointwise test

If $Z_N>1$ and the earlier sites are distinct, then
$1\le LP_N<(30/29)(29/20)=3/2$, so $U=0$. If $Z_{N+1}>1$
and its earlier sites are distinct, write
$Q=(3/2)LP_{N+1}\ge3/2$. Since $M(Z_{N+1})=M(Q)$, a value
$Q\ge2$ would give
$$
 \frac{P_{N+1}}{M(Z_{N+1})}\ge\frac{2}{(3/2)L}>
                    \frac{58}{45}>\frac{77}{60},
$$
contrary to (2). Thus $V=1$. As one is fixed under odd return,
these prove the two repetition assertions.

For odd $z$ put $m=\lfloor\log z\rfloor$. The next bit satisfies
$$
 B(\operatorname{odd}(3z+1))=2-\lfloor\log(3z+1)\rfloor+m.
$$
Indeed $3\cdot2^m<3z+1<6\cdot2^m$, and stripping twos preserves
mantissa. A one bit forces the next bit zero. When $B(z)=0$ and
the next bit is zero, either $3z+1=4\cdot2^m$, giving successor
1, or the successor has mantissa below $9/8$ and exceeds one.
In the latter case $z\le3\cdot2^{m-1}-1$ and the following bit
is one since $27/8+1/2<4$. The only possible power of two for
$3z+1$ is $4\cdot2^m$, which also forces $B(z)=0$.
This proves the triple assertion. No extra cycle has consecutive
ones or three consecutive zeros. Its bit frequency $f_C$ is
between $1/3$ and $1/2$. Summing the bit identity around the
cycle gives $f_C=2-H_C/J_C$.

On an eventual odd cycle of period $J$, the phase
$\{\log a+n\log 3\}$ is equidistributed on each class of $n$
modulo $J$ by irrational rotation. The shift rule is constant
on finitely many arcs apart from their endpoints. Thus $h$ has
the same limiting law on each such class. Adding $h$ to $n$
gives uniform limiting frequencies modulo $J$, even when several
base dates select the same observation date. On an extra cycle
$U=1$ therefore occurs with positive frequency. Ordinary starts
eventually read $00$ and escaping starts always read $01$.
This proves the fixed-start assertions.

## Mass entering each cycle

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
the components under intersection of trajectories have natural
densities summing to one. Each contains a least site prime to
three. This site is odd and stays prime to three thereafter,
so it minimizes its own tilted orbit and has positive head mass.
Thus each component has positive density. Removing the evens
gives the same relative densities among odds since membership
is unchanged by doubling.

Take any sequence of $b,n$ on which
$(\beta n-b)/\sqrt{2b/\beta}$ has a limit $s$ in the extended
real line. Write $\theta=\log 3$, $\gamma=\beta/2$,
$k=\lfloor b+\theta n\rfloor$ and $X=2^b$. Fix a cyclic
component $C$ and an odd cycle site $v$. Write $m(x)$ for the
first shortcut visit to $v$, infinite off $C$. Use
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
with target $\{v\}$ and weights $1/(x\ln3)$ on $(X,3X]$.
Its normal centers have the form $k_0+t$, with $k_0=\lfloor b/\gamma\rfloor$,
fixed mixture weights on the shifts $t$ and deviation
$\sigma\sqrt{k_0}$ for $\sigma=\theta/(2\gamma)$. The weights
sum to $d_C$ by summing over all dates and using partial
summation on the density of $C$. Indeed each fixed shift gives
total lattice mass tending to one and the masses are bounded
uniformly by the normal integral plus twice the maximum density.
Since
$$
 k-k_0=\sigma(\beta n-b)+O(1),
$$
the harmonic mass with $m(x)\le k$ tends to $\Phi(s)d_C$.
This uses the summed error of L13817 and truncation in $t$.

On every prefix through $cX$, $c>0$ fixed, the fraction with
finite $m(x)$ within any fixed distance of $k$ tends to zero.
Discard an arbitrarily small initial fraction and cover the
rest by finitely many harmonic windows with exponents $b+O(1)$.
On each, the normal maximum tends to zero and the summed error
tends to zero. The weights there are comparable to $1/X$.
The same conclusion holds for first cycle entry, differing from
$m(x)$ by at most one fixed period.

## Transferring the mass and its phase

Label odd sites on this cycle consecutively modulo $J_C$.
Extend the label $D_C$ to the basin by subtracting the odd
count before entry to an odd cycle site. Thus
$D_C(Tx)=D_C(x)+[x\ {\rm odd}]$ on the basin. For any
$J_C$-th root of unity $\zeta$ set $f(x)=\zeta^{D_C(x)}$
there and zero elsewhere. Let $E_k(x)$ indicate that $T^kx$
is on this cycle and put
$$
          F_k(Y)=Y^{-1}\sum_{x\le Y} f(x)E_k(x).
$$
For each fixed multiple $Y=cX$,
$$
 F_k(Y)=\tfrac12 F_k(Y/2)+\tfrac12\zeta^{-1}F_k(3Y/2)+o(1).       \tag{3}
$$
Indeed strip the first step. The odd images occupy the class
2 modulo 3 up to bounded endpoint changes. The function
$fE_{k-1}$ is constant on the fibers of the shortcut endpoint
and odd count at $k-1$. Thus
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
with modulus three removes this restriction, since $k-1$ is
at least a fixed positive multiple of $\log Y$ eventually.
Replacing $E_{k-1}$ by $E_k$ costs $o(1)$ by the preceding
entry estimate.

Iterate (3) a fixed $l$ times. The mean is, up to $o_l(1)$,
the fair binomial average of $\zeta^{-j}F_k(3^jY/2^l)$.
Compare $l+1$ iterations at $2Y$ and at $2Y/3$ with this
average, shifting the index by one in the second comparison.
After aligning the phases the absolute differences of weights
sum to $O(l^{-1/2})$ by unimodality and the central binomial
bound. Sending $b$ and then $l$ to infinity gives
$$
       F_k(2Y)=F_k(Y)+o(1),\qquad F_k(3Y)=\zeta F_k(Y)+o(1).
$$
For $\zeta\ne1$ take powers of three with exponent one modulo
$J_C$ arbitrarily close in ratio to powers of two, by irrational
rotation. For each fixed such pair the means differ by at most
twice the relative discrepancy plus rounding. Thus
$F_k(Y)=o(1)$. For $\zeta=1$ the density of the group generated
by 2 and 3 in the positive reals and the same comparison give
$F_k(cX)=F_k(X)+o(1)$ uniformly on compact ranges of $c>0$,
by a finite net. Partial summation on $(X,3X]$ identifies the
limit as $\Phi(s)d_C$.

Subtract the evens using $f(2u)=f(u)$ and $E_k(2u)=E_{k-1}(u)$.
Taking prefix differences and inverting the finite Fourier
transform gives mass $\Phi(s)d_C$ with uniform phase in the
limit on each of the 64 input cells, under either sampling rule.
The shift $h$ is constant within each cell.

## Comparing the dates

For $x$ in the sampled octave with $m=m(x)$ finite, the number
$J_m$ of odd departures through the first arrival satisfies
$$
       \theta(J_m-n)=m-k+\log v-\log(x/X)-\log P_{J_m}+O(1).
$$
This follows by multiplying the step ratios from $x$, including
any initial halvings. The odd departures before first arrival are
distinct and greater than one, so the product is bounded by
L13889. The date of first odd cycle entry differs from $J_m$
by at most $J_C$. Consequently outside a set of vanishing mass
with $m=k+O_C(1)$, the early starts with $E_k=1$ are on the
cycle at all three observations. The other starts in this
component have not entered by any of the three dates. The
bounded shifts through 54 are absorbed in this comparison.

Thus the early part on each fixed cycle has the same limiting
law at each observation, namely its uniform odd law times
$\Phi(s)d_C$. The remaining part reads $01$ at the first two
observations up to vanishing error by the pointwise test.
Truncate to finitely many cycles and let their mass tend to
$1-e$. The mass reading the forced pair outside the early part
tends to $1-\Phi(s)+\Phi(s)e$. Only early ordinary starts
contribute $000$ in the limit. This proves the three probability
formulas. The early contributions at the two dates cancel up to
$o(1)$ in sum norm. The other contributions have disjoint bit
supports up to $o(1)$, so testing that digit attains the limiting
total variation. The subsequence argument gives uniformity in
$n$, since every sequence of normal coordinates has a convergent
subsequence in the extended real line.

At the central date $\mathbb E V\to(1+e+D)/2$. Each extra
cycle has $f_C>0$ and each component has positive density.
This proves the final equivalence.
