---
name: theory/models_computation/tao_power_rate/L14161_two_lengths_for_denominator_restricted_words/_proof
desc: |
  Track the denominator from the first wrong branch.
  Apply the Gaussian estimate to the remaining free
  letters. Compare the two thresholds with the odd
  count on the original orbit.
tags: []
sources: []
created: 2026-12-22T05:55:15Z
updated: 2026-12-22T05:55:15Z
---

# theory/models_computation/tao_power_rate/L14161_two_lengths_for_denominator_restricted_words/_proof

***

For [[theory/models_computation/tao_power_rate/L14161_two_lengths_for_denominator_restricted_words/_index|L14161]]
we use the uniform count of distinct values at integer inputs.
We derive the reduction to one input as in `word_value_prefix`
and `word_value_inputs` in
`paper/parts/p02_two_starts/word_values.tex`.

## The forced prefix

Put $b=x+2^k$. If the $q$ ones of $w$ have positions
$0\le s_1<\cdots<s_q<k+m$, composing the branches gives
$$
 w(b)=\frac{3^q b+N(w)}{2^{k+m}},\qquad
 N(w)=\sum_{a=1}^q 3^{q-a}2^{s_a}.
$$
Thus the reduced denominator divides $2^m$ precisely when
$2^k$ divides $3^q b+N(w)$.

Suppose the first $r$ steps follow the actual parities of $b$
and the next letter disagrees. Applied to an integer of the
wrong parity, that branch produces an odd numerator over two.
At a reduced fraction $u/2^h$ with $h\ge1$ and $u$ odd, either
next branch gives
$$
 \frac{3^e u+2^h e}{2^{h+1}}
$$
with odd numerator. Thus the final reduced denominator is
exactly $2^{k+m-r}$. An error at $r<k$ excludes the word.
Conversely, after $k$ correct steps the value is integral
and any $m$ branches give a denominator dividing $2^m$.
Hence there are exactly $2^m$ retained words, one per suffix.
For $k=0$ every word is retained. For $m=0$ only the true
word remains, including the empty word if $k=0$.

Let $J_i(x)$ count odd departures before time $i$, and put
$j=J_k(x)$. The difference of the sites from $b$ and $x$
at time $i\le k$ is $2^{k-i}3^{J_i(x)}$. Indeed it starts
at $2^k$ and is even before time $k$, so both sites take
the same branch at every step of the prefix. In particular
the forced letters are the parities of $x$, and the suffix
starts at
$$
 B_k=T^kb=T^kx+3^j.
$$
This proves the needed case of `lemma_parity_bijection` in
`paper/parts/front_matter/conventions_and_engines.tex`.

## The argument of the normal distribution function

Let $s_1,\ldots,s_j$ be the positions of the ones in the
forced prefix. The affine formula gives, as in `word_value_lifts`,
$$
 \frac{B_k}{3^j}=1+\frac{x}{2^k}+
                  \sum_{a=1}^j\frac{2^{s_a-k}}{3^a}.
$$
The sum is at most $\frac13\sum_{s=0}^{k-1}2^{s-k}<1/3$.
Thus for $\theta=\log_2 3$ we have
$\log_2 B_k=\theta j+O_x(1)$.

By [[theory/models_computation/tao_power_rate/L14160_distinct_values_of_rational_words/_index|L14160]],
for any positive integer $B$ and $m\ge1$, the number of
distinct values of the $2^m$ free words at $B$, divided by
$2^m$, is
$$
 \rho_m(B)=\Phi\left(\frac{\log_2 B-\gamma m}{(\theta/2)\sqrt m}\right)
                 +O(m^{-1/6})
$$
with an absolute error constant. Here $\Phi$ is the standard
normal distribution function and $\gamma=1-\theta/2$.
All suffixes are free, so $D_{k,m}(x)=\rho_m(B_k)$.
The estimate applies uniformly to the changing input $B_k$.
Both suffix lengths grow proportionally to $k$. It suffices
to show that
$$
 \frac{\theta J_k(x)-\gamma m}{\sqrt k}
$$
tends to positive or negative infinity in each case. The
bounded error in the logarithm then has no effect on the limit.

## The length $4k$

We derive the needed odd count bound from the step ratios as
in `lemma_odd_frequency` in
`paper/parts/front_matter/conventions_and_engines.tex`.
For $y_i=T^ix$, multiplication of the ratios gives
$$
 \begin{aligned}
 k+\log_2(y_k/x)
   &=\sum_{\substack{0\le i<k\\y_i\ {\rm odd}}}\log_2(3+1/y_i)
     =\theta J_k(x)+\mathcal E_k(x),\\
 \mathcal E_k(x)&=\sum_{\substack{0\le i<k\\y_i\ {\rm odd}}}
                 \log_2(1+1/(3y_i)).
 \end{aligned}
$$
The paths
$$
 9,14,7,11,17,26,13,20,10,5,8,4,2,1
 \qquad\text{and}\qquad 6,3,5
$$
account for every start through ten. Hence if $x$ never visits
one, each $y_i\ge11$. Since $y_k\ge1$ we obtain
$$
 J_k(x)\ge \frac{k-\log_2 x}{\log_2(34/11)}.
$$
Now $3^{12}>2^{19}$ and $3^5<2^8$ give
$19/12<\theta<8/5$. Also $(34/11)^3<32$. Consequently
$$
 \theta/2<4\gamma<5/6<19/20<\theta/\log_2(34/11).
$$
On a visit to one, the cycle $1,2$ gives
$J_k(x)=k/2+O_x(1)$. Thus $\theta J_k(x)-4\gamma k$ is
negative by a linear margin for large $k$. On every miss
it is positive by a linear margin. This gives first coordinate
zero on a visit and one on a miss.

## The length $\lfloor k/\gamma-k^{2/3}\rfloor$

A repeated site forces eventual periodicity. Without a repeat
the positive integer sites leave every finite set. Thus the
remaining alternatives are exactly those of `lemma_trichotomy`
in the same file. At this length
$$
 \gamma m_k=k-\gamma k^{2/3}+O(1).
$$
If the orbit enters a cycle with odd fraction $p$ then
$J_k(x)=pk+O_x(1)$. A lap must contain an odd departure,
since halving alone strictly decreases the site. The correction
in the step ratio identity over this lap is therefore positive.
The two endpoints are equal, so $\theta p<1$. It follows that
$$
 \theta J_k(x)-\gamma m_k
  =-(1-\theta p)k+\gamma k^{2/3}+O_x(1).
$$
This gives second coordinate zero on every eventual cycle.

On escape the sites are distinct. A logarithmic bound suffices
here in place of the uniform bound in
`lemma_reciprocal_bound_distinct_sites`. Indeed the $r$th
smallest of the first $k$ sites is at least $r$. For $k\ge1$,
$$
 0\le\mathcal E_k(x)\le\frac1{3\ln 2}\sum_{r=1}^k\frac1r
                  \le\frac{1+\ln k}{3\ln 2}.
$$
Using $y_k\ge1$ in the step ratio identity gives
$$
 \theta J_k(x)-\gamma m_k
   \ge\gamma k^{2/3}-\log_2 x-\frac{1+\ln k}{3\ln 2}.
$$
Here rounding $m_k$ down can only increase the difference.
After division by $\sqrt k$ the lower bound tends to positive
infinity. Thus escape gives second coordinate one. In the
stated order the limits are $(0,0)$ on reaching one, $(1,0)$
on entering any other cycle and $(1,1)$ on escape.
