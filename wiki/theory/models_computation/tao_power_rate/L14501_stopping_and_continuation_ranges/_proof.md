---
name: theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_proof
desc: |
  Condition a ternary sum on its first digit. A bound for
  the other fifteen digits gives the exponent for replacing a block.
  Two successive matches supply the lower bounds.
tags: []
sources: []
created: 2026-12-23T07:32:12Z
updated: 2026-12-23T07:32:12Z
---

# theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_proof

[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_index|..]]

We prove [part (d)](_index.md) first. We then derive the bounds
for a cell, the two lower estimates and the survival formula.
The block argument follows the paper's
`paper/parts/p03_long_parity_words/stopping_times_rates.tex`.
We give the details to specify the role of each constant. Write
$$
 \theta=\log_2 3,\quad \lambda=1/\theta,\quad
 r=71/59,\quad d_*=\frac{2/r-1}{2}=\frac{47}{142},\quad
 a_*=\frac1{1-d_*}=\frac{142}{95}.
$$
All logs below are binary unless marked $\ln$. Use $[x]_n$ for
the least nonnegative representative modulo $n$.

## 1. Three points and the centered norm

In Sections 1 and 2 use uniform probability norms on functions.
For a nonnegative triple of mean $a$ and standard deviation $v$,
$$
 \|f\|_r^2\ge a^2+c v^2,\qquad c=77/400.                         \tag{1}
$$
To prove this, maximize $(1-c)a^2+c\mathbb E f^2$ on the compact
positive orthant of $\|f\|_r=1$, allowing zeros. A zero entry can
be increased by $\epsilon$ for a positive linear gain and a
normalization cost $O(\epsilon^r)$. At an interior maximum each
entry solves $A x^{r-1}-cx=(1-c)a$ for a common $A>0$. Strict
concavity gives at most two values, so by scaling it suffices
to take $(1,1,t)$, $t>0$.

Write $t=u^{59}$. The ratio of the two sides of (1) is
$$
 \frac{((2+u^{71})/3)^{118/71}}
      {(554u^{118}+1292u^{59}+1754)/3600}.
$$
Differentiating its logarithm gives the sign of
$$
 P(u)=646u^{71}-1108u^{59}+1754u^{12}-1292.
$$
There are at most three distinct positive zeros by Rolle's
theorem, dividing out the lowest monomial before each derivative.
One is $1$. For
$u_-=1018607/10^6$, $u_+=1018608/10^6$, direct integer powers
give $P(101/100)>0>P(u_-)$ and $P(u_+)>0$. Hence the only
possible minima are $1$ and the root between $u_-$ and $u_+$.
The ratio is one at $1$. On the last interval it exceeds one by
the following integer comparisons after clearing denominators.
$$
 \frac{2+u_-^{71}}3>\frac{190076}{10^5},\qquad
 \frac{554u_+^{118}+1292u_+^{59}+1754}{3600}<\frac{290762}{10^5},
 \qquad 190076^{118}>290762^{71}10^{235}.
$$
This proves (1).

Let $D=3^{14}$, $n=3D$ and $\nu$ be the law of
$\lfloor[Y_{16}]_{3^{16}}/3\rfloor$ given $Y_{16}=2\bmod3$.
The conditional law given residue one is the image of $\nu$
under multiplication by $2^{-1}\bmod n$. Indeed
$Y_{16}=2^{-g_1}(1+3Y'_{15})$ with independent $Y'_{15}$.
For $z=1\bmod3$ one must have $g_1\ge2$ and the remaining
gap after subtracting one has the original law. Thus
$\mathcal Y_{16}(z)=(1-\lambda)\mathcal Y_{16}(2z)$.
Both conditional laws exist, and normalization cancels the factor.

For any probability $\nu$ modulo $n$ put $\omega=e^{2\pi i/3}$,
$$
 C_h=\sum_x\nu(x)\nu(x+h),\qquad
 O_h=|C_h+\omega C_{h+D}+\omega^2 C_{h+2D}|\quad(0\le h<D).
$$
The multiset of $O_h$ is invariant under translation and unit
multiplication of the law. The latter permutes triples and their
entries, and $O_h^2$ is half the sum of squared pair differences.
If $g$ has mean zero on each triple over $x\bmod D$, with
standard deviation $v(x)$, then with $r_0=189/157$, $q_0=189/64$,
$$
 \begin{aligned}
 \|g*\nu\|_2^2
 &\le D^{-1}\sum_{x,h\bmod D}v(x)v(x+h)O_h\\
 &\le D^{125/189}\Big(\sum_h O_h^{q_0}\Big)^{1/q_0}
      \|v\|_{r_0}^2 .
 \end{aligned}                                                   \tag{2}
$$
Indeed, expansion of the square gives a circulant matrix between
two triples with row $(C_h,C_{h+D},C_{h+2D})$ up to order. Its
two nonconstant Fourier modes have modulus $O_h$. Averaging the
inner product on each triple leaves the factor $1/D$. For the
second inequality apply Hölder to the three pair products of
$v(x)^{r_0},v(x+h)^{r_0},O_h^{q_0}$ with weights $125/189$ for
the first two paired together and $32/189$ for each other pair.
Any two indices determine the third. Thus only $v$ has its norm
normalized on $D$ points.

## 2. The integer bound and induction

We specify the [finite calculation](evidence/_index.md). The
following integers suffice. Use $B=10^{23}$ and
$$
 l=630929753571457/10^{15},\qquad b=369070246428542/10^{15}.
$$
Then $l<\lambda$ and $b<1-\lambda$. For example, at $z=2,3$ sum
$2\sum_{i=0}^{39}t^{2i+1}/(2i+1)$ for $t=(z-1)/(z+1)$ and bound
the omitted part of $\ln z$ by $2t^{81}/(81(1-t^2))$.

Start with $A_0(0)=B$. For $j=1,\ldots,16$ initialize $A_j$ to
zero modulo $3^j$. At each $x\bmod3^{j-1}$ start with
$w=\lfloor l A_{j-1}(x)\rfloor$. For $i=1,\ldots,64$ add $w$
to $A_j([2^{-i}(1+3x)]_{3^j})$, then set $w=\lfloor b w\rfloor$.
Conditioning on the first gap proves $A_j/B\le\mathcal Y_j$
entrywise. The integer totals needed are
$$
 \Delta=B-\sum_z A_{16}(z)=2947907304,\qquad
 a_i=A_{16}(2+3i),\quad B_2=\sum_{i<n}a_i=73042271030916448094045 .
$$
Compute $b_h=\sum_{i<n}a_i a_{[i+h]_n}$ as a cyclic convolution
with a reversed copy. For example one can transform modulo
$$
 1152921505870819351,\quad1152921507420501307,\quad1152921507937061959 .
$$
For each modulus $p$ use a root with $w^n=1\bmod p$ and
$\gcd(w^{n/3}-1,p)=1$. These tests ensure order $n$ modulo
every prime factor, hence $1-w^k$ is a unit for $0<k<n$.
The inverse transform therefore uses $w^{-1}$ and the unit
$n^{-1}$. Multiply opposite frequency coefficients and invert.
The three pairwise coprime moduli have product exceeding $B^2$,
so every $0\le b_h\le B_2^2$ is determined uniquely.

For $h<D$ let $d_1,d_2,d_3$ be the three absolute pair differences
of $b_h,b_{h+D},b_{h+2D}$. Then $O_h(a/B_2)^2=\sum_i d_i^2/(2B_2^4)$.
Take $F=2^{160}$ and
$$
 Z=\left\lceil F\sum_i d_i^2/(2B_2^4)\right\rceil,\qquad
 y_0=Z,\qquad y_i=\lceil\sqrt{Fy_{i-1}}\rceil\quad(1\le i\le7).
$$
Let $P_h=\lceil Zy_2 y_3 y_4 y_5 y_7/F^5\rceil$.
Since $1+1/4+1/8+1/16+1/32+1/128=189/128$, the required integer
bound is
$$
 \sum_h O_h(a/B_2)^{q_0}\le F^{-1}\sum_{h<D}P_h
 \le S/2^{120},\qquad S=892633727803199852235.                    \tag{3}
$$
For a replay use $b_h=b_{[-h]_n}$, counting $h=0$ once and
$1\le h\le(D-1)/2$ twice since opposite triples differ only
by permutation. Check $\sum_h b_h=B_2^2$ over all $n$ lags
and $\sum_{h<D}P_h\le2^{40}S$.
The exact conditional law differs from $a/B_2$ in counting
one-norm by at most $2\Delta/B_2$, by adding the missing mass
on this class and renormalizing. The correlation arrays differ
in one-norm by at most twice that. Each $O_h$ therefore changes
by at most $4\Delta/B_2$. The cost in (2) is at most
$4D\Delta/B_2$ since $125/189+1/q_0=1$. The remaining checks are
$$
 \begin{aligned}
 D^{125}(S/2^{120})^{64}&<(1905/10000)^{189},&
 4D\Delta/B_2&<10^{-6},\\
 D^8&<(100922/100000)^{13419},&
 (190501/10^6)(100922/10^5)&<77/400 .
 \end{aligned}
$$
As $\|v\|_{r_0}^2\le D^{2/r-2/r_0}\|v\|_r^2$ with
$2/r-2/r_0=8/13419$, (2) gives
$\|g*\nu\|_2^2\le c\|v\|_r^2$ for either conditional law and
all its affine images by units.

To prove (d) write $C=3^{15(1/r-1/2)}$. For $a\le15$ the
conclusion follows by norm comparison and averaging, including
the trivial group at $a=0$. Use positivity to take $f\ge0$.
For $a\ge16$ write $f=A+g$ with $A$ the mean over the top
digit and $v$ the standard deviation over that digit. Convolution
preserves this orthogonal splitting. The mean term has norm at
most $C\|A\|_r$ by induction at $a-1$.

Reveal the first $a-16$ gaps. Then $Y_a=W+3^{a-16}uY'_{16}$
for fixed $W$ and unit $u$. Prescribing also $R=[Y_a]_{3^{a-15}}$
fixes exactly the low digit of $Y'_{16}$. The remaining fifteen
digits have one of the affine laws above. For each low input
$x\bmod3^{a-15}$ let $V(x)$ be the $r$-norm of $v$ over its
fourteen further digits. At low output $z$, the low input is
$x=z-R$ modulo $3^{a-15}$ and the carry is fixed. Apply the
centered estimate conditionally and average by the triangle
inequality. The two-norm on the upper fifteen digits is at most
$\sqrt c(V*\mathcal Y_{a-15})(z)$, since the marginal of $R$
is $\mathcal Y_{a-15}$. Induction and $\|V\|_r=\|v\|_r$ now give
$$
 \|f*\mathcal Y_a\|_2^2\le C^2(\|A\|_r^2+c\|v\|_r^2)
 \le C^2\|A^2+cv^2\|_{r/2}\le C^2\|f\|_r^2 .
$$
The middle step is superadditivity on nonnegative functions
for $r/2<1$, from concavity after normalizing each summand.
The last is (1). This proves (d), also for unit multiples of the law.

## 3. From a block to a group of blocks

Except in digit inequalities, measure norms now use counting
measure. For a binary word $(e_i)_{i<N}$ let $J_i$ count its
ones before $i$. On the progression the unique index modulo
$2^N$ with this word is
$$
 v\equiv-3^{-K}x_0-\sum_{i<N}e_i2^i3^{-K-J_{i+1}}\pmod{2^N}.      \tag{4}
$$
Indeed changing $u$ by $2^i$ preserves its first $i$ letters
and changes $T^ix$ by $3^{K+J_i}$, which proves bijectivity by
lifting. Iteration and reduction modulo $2^N$ give (4). A block
$[s,t)$ of length $d$ with ones at local indices $i_1<\cdots<i_k$
contributes $-2^s3^{-K-J_t}P$ where
$$
 P=\sum_{j=1}^k 2^{i_j}3^{k-j},\qquad
 0\le P<(d+1)2^{\theta e}\max(2^d,3^k).
$$
Here $e$ is the maximum absolute deviation of the block's prefix
counts from the chord of slope $k/d$. The bound follows from
$j\ge i_jk/d-e$ by taking logs of each summand.

**Digit domination.** Write $p_b(d,k)=b^k(1-b)^{d-k}$ for the
mass of a word at bias $0<b<1$. Fix $k$ and allow any further
restrictions, retaining original masses. Modulo $2^d$, $P$ is
$-3^k$ times the initial residue for this block. Keep the multiplier
fixed and remove the restrictions. Each successive bit conditional
on lower bits has probabilities $b,1-b$ in some order, by lifting
and odd multiplication. Modulo $3^k$ at bias $\lambda$ use the
reverse gaps through successive ones. Then
$P=2^d\sum_{j=1}^k3^{j-1}2^{-s_j}$, and the probability of
these gaps is at least the word mass because $s_k\le d$.
Thus the measure is dominated by the unit multiple of $\mathcal Y_k$,
including the trivial case $k=0$.

For the binary digit law the probability norm bound corresponding
to (d) has constant one and exponent $r_2=1+(2b-1)^2$. On one
bit write $f_t=A+t g$ with $A$ the mean and $g=f-A$. For $f\ge0$
nonzero and $1<r_2<2$, twice differentiating for $0\le t<1$
gives
$$
 (\|f_t\|_{r_2}^2)''\ge
 2(r_2-1)(\mathbb E f_t^{r_2})^{2/r_2-1}\mathbb E(f_t^{r_2-2}g^2)
 \ge 2(r_2-1)\|g\|_{r_2}^2 .
$$
The second step is Hölder, splitting $|g|^{r_2}$ as
$(f_t^{r_2-2}g^2)^{r_2/2}(f_t^{r_2})^{1-r_2/2}$. Integrate from
zero first derivative and use $\|g\|_{r_2}=\|g\|_2$ on one bit.
Convolution preserves $A$ and scales $g$ by $\pm(2b-1)$.
For $b=1/2$ the law is uniform. At greater depth, fixing low
input and output bits fixes the low noise bit and carry. Apply
induction to each upper section and the triangle inequality, then
the one-bit bound to the two input norms.

**Replacement.** Choose $\Omega=2^d$ or $3^k$ with the appropriate
domination above. Suppose the measure $\mu$ of $P$ is supported
in $[0,2^E\Omega)$, $E\ge0$, and the coefficient $c$ in a cyclic
group has order at least $\Omega$. With $U_j$ uniform on
$[0,j)\cap\mathbb Z$ and $c\mu$ denoting pushforward, set
$$
 a_2(b)=\frac{1-(2b-1)^2}{1+(2b-1)^2},\qquad
 a_3=47/71,\qquad \alpha=a_\beta\quad(\Omega=\beta^l).
$$
For any nonnegative $f$,
$$
 \|f*(c\mu)\|_2\ll 2^E\|f\|_2^{1-\alpha}
               \|f*(cU_\Omega)\|_2^\alpha.                       \tag{5}
$$
Split the support into at most $\lceil2^E\rceil$ intervals
of length $\Omega$. After translation each piece is dominated
by the corresponding digit law. Split $f$ along each coset of
$\langle c\rangle$ into successive pieces $f_j$ of length $\Omega$
with a possibly shorter last piece. Fold each integer convolution
modulo $\Omega$, which can only increase its two-norm by positivity.
Wrapping at the actual order instead costs at most $\sqrt2$ from
the integer norm. The digit inequality followed by interpolation
with $1/r_\beta=(1+\alpha)/2$, $r_3=r$, thus bounds each piece by
a constant times
$\Omega^{-\alpha/2}\|f_j\|_1^\alpha\|f_j\|_2^{1-\alpha}$.
The outputs overlap a bounded number of times. Sum squares by
Hölder, using $\sum_j\|f_j\|_1^2/(2\Omega)\le\|f*(cU_\Omega)\|_2^2$
by positivity and support length. This proves (5), omitting
the first factor in norms when $\alpha=1$.

**Separation.** We give the argument of `lem_rate_separation`.
Take $(p_1,p_2)=(2,3)$ or $(3,2)$,
$c_i=\pm p_1^{a_i}p_2^{-b_i}$ for $1\le i\le l$ with $l$ bounded,
$0\le a_1\le\cdots\le a_{l+1}$, $0=b_0\le\cdots\le b_l$, all
exponents integral and $O(m)$. Set $Q=p_1^{a_{l+1}}$, $q\mid Q$
and $h=\log(Q/q)$. For fixed $\delta,\delta'>0$, take translated
integer intervals of lengths $H_i\ge2$ satisfying
$$
 \log H_i\le\min((a_{i+1}-a_i)\log p_1,(b_i-b_{i-1})\log p_2)-\delta m,
 \qquad \sum_i\log H_i\le h-\delta'm .
$$
For large $m$ distinct tuples give sums at circular distance $>q$
modulo $Q$. Otherwise keep only nonzero differences $z_i$ of
entries, preserving the terminal exponent. Gaps can only increase.
Take a representative $w_0$ of the difference of sums with
$|w_0|\le q$, and $w_j=w_0-\sum_{i\le j}c_i z_i$. The last
summand has strictly least $p_2$-valuation, so $w_l\ne0$, and
$v_{p_1}(w_l)\ge a_{l+1}$. Working backwards gives
$$
 a_i\le v_{p_1}(w_{i-1})=a_i+v_{p_1}(z_i)
       <a_{i+1}-\delta m/\log p_1 .
$$
Use coordinate forms at both primes and $w_0$ followed by
successive differences at infinity. Since $v_{p_2}(w_i)\ge-b_i$,
the product of absolute values is at most
$(q/Q)\prod_i H_i\le2^{-\delta'm}$. Clearing denominators by
$p_2^{b_l}$ leaves this product unchanged. The integer vector
has maximum norm $2^{O(m)}$. With fixed dimension along a
subsequence the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
forces one fixed nontrivial rational relation infinitely often.
The linearly separated valuations at $p_1$ preclude cancellation
in such a relation.

**Group estimate.** Take at most $L$ blocks of total length
$\le3m$ with $L$ fixed and each length $d_i\gg_L m$. Let $\mu$
be a translate of the convolution of the images in (5). Choose
$0\le h_i\le\log\Omega_i$ within both exponent gaps above on
every sublist. Let $\bar\mu$ record the masses of consecutive
cells of width $q$ from zero modulo $Q$. For fixed $\epsilon>0$,
$W=\sum_i\alpha_i h_i$, and $\mu\ne0$,
$$
 \log\|\bar\mu\|_2\le-\tfrac12\min(h,W)+\sum_i E_i+
 O\left(\epsilon m+\sqrt{\sum_i d_i^2}+L\right).                 \tag{6}
$$
Indeed $\|\bar\mu\|_2\le\sqrt{2q}\|\mu*U_q\|_2$ by positivity
and the support from one cell. Iterating (5) in the logarithm
bounds the smoothed log norm by $\sum_i E_i+O(L)$ plus its
expectation with each block independently replaced by the
uniform interval with probability $\alpha_i$, deleted otherwise.
For each retained interval mix translates of subintervals of
length $\beta_i^{\lfloor(h_i-\epsilon d_i)_+/\log\beta_i\rfloor}$.
These lengths divide the originals. By the triangle inequality
one may bound each choice separately. The sum of their log
lengths has mean $W+O(\epsilon m+L)$ and standard deviation
$O((\sum_i d_i^2)^{1/2})$. Take an initial sublist up to the
budget $h-\epsilon m$, taking none if negative. Its expected
log volume is at least
$\min(h,W)-O(\epsilon m+L+(\sum_i d_i^2)^{1/2})$
by the mean deviation bound and the maximum
log length. Ignoring singletons, separation applies with
$\delta m\le\epsilon\min_i d_i$ and $\delta'=\epsilon$.
The selected tuples give disjoint translates of $U_q$. For
log volume $s$ their smoothed norm is $(q2^s)^{-1/2}$, which
cannot increase under the remaining convolutions. This proves (6).

## 4. An upper bound for every cell

Let $N=m+\ell$, $M=m$ or $N$, $0<\ell\le d_*M$, $K\le cm$.
Choose the first $M$ letters independently at bias
$p\in[1/2,\lambda]$ and prescribe any remaining letters.
For $Q=2^N$, $q=2^m$, every cell of (4) satisfies
$$
 \Pr(\lfloor[v]_Q/q\rfloor=z)\le 2^{-\ell+o(m)}.                \tag{7}
$$

Partition the first $M$ letters at $\lfloor iM/L\rfloor$ with
$L_0\le L\le L_{\max}(\epsilon,L_0)$ so total deviation from
the block chords is at most $\epsilon M$. To see existence,
refine from $L_0$ blocks by a fixed integer factor $R>4/\epsilon$.
The increase of the mean square of the block averages equals
the mean square change of these averages by orthogonality.
Within $1+\lceil4/\epsilon^2\rceil$ refinements this increase
is at most $\epsilon^2/4$ at some step. Use the old partition.
At new boundaries the deviation is bounded by the sum of absolute
changes on the old block. Between boundaries add one new length.
Cauchy gives total at most $\epsilon M/2+M/R+L$.

Sum over the polynomially many lists of lengths, counts and
ceilings of deviations with ceiling sum at most $\epsilon M+L$.
Each list gives separate restrictions on blocks. Fix the last
two blocks temporarily, averaging at the end with total weight
at most one. Each retained coefficient has order $2^{N-s_i}$
at least $\Omega_i=\max(2^{d_i},3^{k_i})$ by the omitted lengths.
Use (5) with $\sum E_i=O(\epsilon m+L\log(m+1))$ from the
numerator bound. Assign retained blocks alternately to two groups.
For (6) the forward exponents are $s_i,K+J_{t_i}$. With $k_0=0$,
$$
 h_i=\min(d_i,\theta(k_{i-1}+k_i))
$$
works on every sublist, since the preceding block belongs to
the opposite group.

If $\theta k_i>d_i$ choose ternary replacement at $b_i=\lambda$.
Otherwise use binary replacement at whichever of $p,1/3$ gives
greater mass. Then
$$
 A_i=\log\frac{p_{b_i}(d_i,k_i)}{p_p(d_i,k_i)}
 \ge\max(0,d_i\log(4/3)-k_i).
$$
Above $\lambda$ in frequency the weight increases up to bias
$\lambda$. At frequency at least $1/2$ the second expression
is nonpositive. Below $1/2$ use $p_p(d_i,k_i)\le2^{-d_i}$ and
$2^{d_i}p_{1/3}(d_i,k_i)=(4/3)^{d_i}2^{-k_i}$.

On $[1/3,\lambda]$ one has $a_2\ge4/5$ since $\lambda<2/3$.
For adjacent retained blocks
$$
 A_{i-1}+A_i+\alpha_i h_i\ge d_*(d_{i-1}+d_i)-1 .
$$
For $h_i=d_i$ use $\alpha_i\ge2d_*$ and lengths differing by
at most one. Otherwise block $i$ is binary and the left side
is at least $(d_{i-1}+d_i)\log(4/3)+(k_{i-1}+k_i)(4\theta/5-1)$.
Here $3^4>2^5$ and $2^{237}>3^{142}$.

For each group $j$ these pairs ending in it are disjoint and
omit $O(M/L)$ letters. Thus with $A=\sum_i A_i$ and $W_j$ as
in (6), $A+W_j\ge d_*M-O(M/L+L)$. Assign all translations to
one group. For a target cell the two group indices have at most
two possible sums modulo $2^\ell$ because of the low carry.
Apply Cauchy to both sums, then (6) to both groups, restoring
the original weights with a single factor $2^{-A}$. The main
log bound is
$$
 -A-\tfrac12\sum_{j=1}^2\min(\ell,W_j)\le-\ell+O(M/L+L).
$$
The errors including the list count are
$O((\epsilon+L_0^{-1/2})m)+O_{\epsilon,L_0}(\log(m+1))$.
Taking $m\to\infty$ before decreasing $\epsilon$ and increasing
$L_0$ proves (7).

## 5. Matching two sets of digits

We spell out the lower bound used twice below. A digit source
modulo $\beta^a$, $\beta=2,3$, gives each digit each value
with conditional probability at least $\sigma>0$ given the lower
digits. If $U$ is such a source and $X_1,X_2$ have densities
at most $B_1,B_2$ relative to uniform, all independent, then
$$
 \Pr(X_1+X_2+U=z)\ge\beta^{-a}(B_1B_2)^{-c'},\qquad c'=c'(\sigma)>0. \tag{8}
$$
Indeed with $X$ uniform independent of $U$, $Y=z-X-U$, each
next pair of digits of $X,Y$ given the lower pairs has uniform
marginals and joint masses at least $\sigma/\beta$, since the
borrow and previous noise are fixed. For such a pair and nonnegative
functions $f,g$, one has $\mathbb E fg\ge\|f\|_\nu\|g\|_\nu$
for some common $0<\nu<1$ in probability norms. Normalize both
means to one. At $\nu\downarrow0$ strict inequality holds by
Jensen and full support unless both are constant, including when
an entry vanishes. Near constants write
$S=\operatorname{Var}f+\operatorname{Var}g$.
Removing $\beta\sigma$ times the uniform
product law and using Cauchy bounds the left side below by
$1-(1-\beta\sigma)S/2$. The right side is
$1-(1-\nu)S/2+O(S^{3/2})$ for fixed $\nu<\beta\sigma$.
Compactness off this neighborhood and monotonicity give a common
exponent. Iterate from the highest digits down, using the uniform
marginals. Applied to the densities, this gives (8) with
$c'=1/\nu-1$ since $\mathbb E f(X)g(Y)$ is $\beta^a$ times the
desired probability and $f^\nu\ge f B_1^{\nu-1}$, likewise for $g$.

Use modulus $Q=qDD'$ with $D,D'$ powers of $\beta$. Take two
independent base contributions $F_i+q y_i$, $0\le F_i<q$, with
original masses between $2^{-o(m)}$ and one. Add two word
contributions $qU,qDU'$ in order. Use independent sampling laws
for $U\bmod D,U'\bmod D'$ satisfying the digit floor $\sigma$,
the second chosen after the first block counts are fixed.
Except on respective probabilities $\le2^{-\epsilon_i m}$ the
samples give valid words whose original measures dominate the
induced word measures times $2^{-\xi m},2^{-\psi m}$ respectively.
For each of polynomially many possible first count lists we
may enlarge the good first words to a product of two groups
of mass at most one at original weights, independent of the
base contributions, with
$U=U_1+U_2\bmod DD'$. Assume squared counting norms at most
$$
 D^{-1}2^{\zeta m}\quad\text{for }y_i\bmod D,\qquad
 (DD')^{-1}2^{\xi m}\quad\text{for }y_i+U_i\bmod DD'.
$$
Require $\psi\ge0$ and $\xi,\zeta,\epsilon_1,\epsilon_2>0$ with
$(16c'+8)\xi<\epsilon_2$, $(6c'+3)\zeta<\min(\epsilon_1,\xi)$.
Then any cell of width $q$ has original mass at least
$$
                 (DD')^{-1}2^{-O_\sigma(\xi m)-\psi m}.         \tag{9}
$$

To see this, discard low atoms above $D^{-1}2^{2\zeta m}$,
losing at most $2^{-\zeta m}$ in each group. Keep each $F_i$
at or below its median if their medians sum to less than $q$,
at or above otherwise. The carry is now fixed and each
normalized low density is at most $2^{3\zeta m}$. By (8) the
low match has probability at least $D^{-1}2^{-6c'\zeta m}$,
of which at most $D^{-1}2^{(3\zeta-\epsilon_1)m}$ comes from
bad samples by fixing $U$ and the second group. Restore weights
and keep a count list with mass at least $D^{-1}2^{-2\xi m}$.
Enlarge at these counts. Each low mass stays at most
$D^{-1}2^{2\zeta m}$ by convolution. Delete full atoms above
$(DD')^{-1}2^{5\xi m}$ and then low fibers of remaining mass
below $D^{-1}2^{-3\xi m}$. Each low residue has one compatible
partner, so the two costs in matching mass are at most
$2D^{-1}2^{(2\zeta-4\xi)m}$ and $2D^{-1}2^{-3\xi m}$.
Within each surviving compatible pair the two normalized high
densities are at most $2^{8\xi m}$. Apply (8) with the required
high carry, getting $(D')^{-1}2^{-16c'\xi m}$ before a loss of
at most $(D')^{-1}2^{(8\xi-\epsilon_2)m}$ for bad samples.
Restoring weights and summing over the pairs proves (9).

**Building the two groups.** In each use, let $t,s$ be the
lengths of the base and the first addition. Both are comparable
to $m$. Partition separately into $L_0,L_1$ nearly equal blocks
in reading order. For the base require count error from slope
$p$ at most $m^{2/3}$ on all prefixes within blocks. Choose a
list of block counts retaining mass $2^{-o(m)}$, even if a
base total $pt+O(1)$ is required. Indeed that total costs only
a polynomial factor by Stirling, violations have probability
$O(m\exp(-c_1m^{1/3}))$ by the binomial exponential bound, and
there are polynomially many lists. The restrictions factor.
For the first addition require prefix errors $\le\epsilon m$,
then at fixed block counts enlarge to errors $\le2\epsilon m$
within each block, retaining any required local test on the first
block. This permits whole-section errors at most $2L_1\epsilon m$.
Keep the base restrictions throughout this enlargement and use
the product of the original word weights.

In each section give both end blocks to group one and alternate
the others. Omit end blocks from norm estimates by fixing and
averaging. Give translates to group one. Use binary replacement
at $p$ in both sections. Since $\theta p\le1$, and deviation
from the chord is unchanged by reversal, the support costs in
(5) are $O(m^{2/3})$ per base block and $O(\epsilon m+\log m)$
per added block. We verify widths $h_i=d_i$ below for modulus
$qD$ on the base and $Q$ on the combined sections. When each
added group contributes a multiple of $q$, (6) gives the two
required squared norm bounds provided
$$
 \tfrac12 a_2(p)t-\log D,\qquad
 \tfrac12 a_2(p)(t+s)-\log(DD')                                  \tag{10}
$$
exceed fixed positive multiples of $m$. Indeed the weights differ
from their main terms by $O(m/L_0)$ and $O(m/L_0+m/L_1)$.
The other errors divided by $m$ are bounded by arbitrarily small
separation losses plus $o(1)$ and respectively $O(L_0^{-1/2})$,
$O(L_0^{-1/2}+L_1^{-1/2}+L_1\epsilon)$.

Fix $\sigma$ first, then the final sampling law and $\epsilon_2$.
Take $\xi$ sufficiently small, $L_1$ sufficiently large and
$\epsilon$ sufficiently small for its errors, then choose the first
sampling law and $\epsilon_1$. Take $\zeta$ small enough, then
$L_0$ large and the separation losses small. All these choices
precede $m\to\infty$. In (10) we may use $a_2(p)>6/7$ because
$3^{53}>2^{84}$ implies $0\le2p-1\le11/42<1/\sqrt{13}$.

## 6. Barriers and finite survival

For (b) shorten the deadline to $\lfloor a_*m\rfloor$ if needed
for an upper bound, costing $O_C(1)$ in the exponent. Under either
size test every state through the deadline is at least
$2^{m-(1-\theta p)N}$. The correction to $\theta J_N-N$ in
$\log(T^Nx/x)$ is the sum of $\log(1+1/(3T^ix))$ over odd
departures. It is $o(1)$ uniformly since $a_*(1-\theta/2)<1$.
Thus all tests require $J_N\ge pN-o(1)$. Every eligible word
has mass at least $2^{-NH(p)-o(1)}$ at bias $p$. For $N>m$
use (7) at $M=N$, $\ell=N-m$ in cell zero, each word giving
one index. For $N\le m$ use probability at most one and
$2^{m-N}$ indices per word. Both give the upper estimate.

For the lower estimate the count test forces a first one at
positive deadlines, so the affine offset is strictly positive
at each step. This implies both size tests. For $1\le N\le m$
rotate words with $\lceil pN\rceil$ ones after a minimum of
partial sums centered at their own mean. At least
$\binom N{\lceil pN\rceil}/N$ distinct words pass. Stirling and
the multiplicity above suffice. For $N=0$ all indices pass.
For $0<N-m=o(m)$ rotate the first $m$ letters with
$\lceil pN\rceil$ ones. Every extension then passes and the
log count is at least $mH(p)-o(m)$.

It remains to treat $\ell=N-m$ bounded below by a positive
multiple of $m$. Require the first $t_0=\lceil\delta m\rceil$
letters all to be ones, with $0<\delta<1/50$. Read forward with
$$
 q=2^m,\quad D=2^{\lfloor\ell/2\rfloor},\quad D'=2^\ell/D,\quad
 t=m-t_0,\quad s=\lfloor\ell/2\rfloor .
$$
Each addition starting at $j$ with length $d$ contributes to (4)
a multiple of $2^j$ whose quotient modulo $2^d$ is
$3^{-K-J_j}$ times the initial residue of that word. The preceding
counts are fixed for each sampling. Independent letters of bias
$p$ thus give the digit floor $1/4$ and no weight cost. Each
added block contributes a multiple of $q$. For retained blocks
the order is at least $2^{d_i}$. The forward count gap includes
the current block and one preceding block in the same section
even on sublists. Their count is at least $2p d_i-O(m^{2/3}+1)$
in the base and $2p d_i-O(\epsilon m+1)$ in the first addition.
Both exceed $d_i/\theta$ for small enough $\epsilon$ after
$L_1$ is fixed. This proves the required widths.

Put $u=\ell/m\le47/95+C/m$. Dividing (10) by $m$, the margins
are bounded below up to $O(1/m)$ by
$$
 \frac37\frac{49}{50}-u/2,\qquad
 \frac37(49/50+u/2)-u .
$$
Both decrease and are positive at $47/95$. In the final addition
allow prefix errors at most $(1-p)t_0/4$. Choose
$2L_1\epsilon m<(1-p)t_0/4$ uniformly. Each sampling failure
has exponentially small probability by binomial concentration
and a union bound. The initial surplus covers both tolerances
and the $L_0m^{2/3}$ base error after enlargement.
Restore the initial run at cost at most $t_0$ bits. By (9)
the mass at cell zero is at least
$2^{-\ell-O(\xi m)-O(\delta m)}$. The final count is
$pN+O(\delta m)+o(m)$, so division by the maximum word weight
gives log count at least $NH(p)-\ell-O((\xi+\delta)m)-o(m)$.
Send $\xi$, then $\delta$, to zero. The two cases for $\ell/m$
exhaust subsequences, proving uniformity in (b).

For (a) set $p=\lambda$, $K=0$ and $v=\log X$. Use (b) on
each octave $[2^m,2^{m+1})$ through $m=\lfloor v\rfloor$ at
deadline $\min(n,\lfloor a_*m\rfloor)$. Its exponent is at most
$m-\eta\min(n,a_*m)+o(v)$ uniformly, treating bounded $m$
trivially. This main term increases with $m$ since
$H(\lambda)\ge H(2/3)>5/6$ and $a_*<3/2$. Summing gives log
count at most $v-\eta n+o(v)$. On the full octave
$m=\lfloor v\rfloor-1$ one has $n\le a_*m+3$. Use (b) even
for strict survival to get the other direction.

## 7. Every word at a fixed count

For (c) use (7) at $M=m$ with the prescribed suffix. Each
prefix with $k$ ones has weight $2^{-mH(p)+O(1)}$, proving the
upper bound. For $\ell=0$ use the binomial coefficient directly.
For the other direction take $\ell=\lfloor d_*m\rfloor$.

**A sufficient cell.** Write $P$ for the numerator of the prefix,
$a_w$ for the initial residue of the requested word modulo $2^\ell$,
$Q=3^{k+K}$ and $A=3^kx_0/2^m$. Then
$$
 T^mx=A+P2^{-m}+Qu2^{-m},\qquad
 P2^{-m}/Q\le\tfrac12\sum_{i=1}^k3^{-i}<1/4 .
$$
The state is the unique integer in
$[A+P2^{-m},A+P2^{-m}+Q)$ congruent to $2^{-m}(3^kx_0+P)$
modulo $Q$. Set $h=\lceil\ell/\theta\rceil+3$, $q=Q/3^h$,
integral for large $m$ since $k\ge m/2-1$. The real interval
of $v$ with $A+Q/4\le a_w+2^\ell v<A+Q$ has length
$3Q/(4\cdot2^\ell)>2q$. Choose a whole cell $[lq,(l+1)q)$
inside. It suffices for
$$
 V=2^{-\ell}(2^{-m}(3^kx_0+P)-a_w)\pmod Q                         \tag{11}
$$
to lie in this cell modulo $Q$. Taking its representative $v$
there forces $T^mx=a_w+2^\ell v$ by uniqueness.

**Backward widths.** Read backwards. Set $h_1=\lfloor h/2\rfloor$,
$D=3^{h_1}$, $D'=3^{h-h_1}$, $f_j=\lfloor(j+1)/p\rfloor$.
In reading order use the following lengths and counts.
$$
 \begin{array}{c|cc}
 &\text{length}&\text{ones}\\ \hline
 \text{base}&t=m-f_h&k-h-1\\
 \text{first addition}&s=f_h-f_{h-h_1}&h_1\\
 \text{last addition}&f_{h-h_1}&h-h_1+1
 \end{array}
$$
Each count is within $O(1)$ of its mean and each length is
comparable to $m$. Since $\theta p>3/4$, the margins (10)
divided by $m$ are at least, up to $O(1/m)$,
$$
 \frac37(1-4d_*/3)-d_*/2=\frac{147}{1988},\qquad
 \frac37(1-2d_*/3)-d_*=\frac3{994}.
$$
For a block with $j_i$ ones previously read and $v_i$ letters
read through its end, the coefficient of its forward numerator
in (11) is $3^{j_i}2^{-\ell-v_i}$. Use separation with primes
$3,2$ in that order. The denominator increment is at least
$d_i$. The numerator gap includes the current and next blocks
of the same section by the omitted ends. This holds at the
terminal exponent too since the exponent of three in $qD$
exceeds the base count by $K+1+h_1$, and in $Q$ exceeds the
combined count by $K+1+h-h_1$. The two-block count bounds of
Section 6 therefore give $h_i=d_i$ and order at least $2^{d_i}$
on every sublist.

**Sampling and fixing low digits.** In an addition of length
$d$ with $g$ ones let $u_0$ be the number of letters already
read, and $j=0$ or $h_1$ for the first or last addition.
Draw $g$ independent positive geometric gaps of parameter
$p'=p+\delta<3/4$, with separate small tilts for each addition.
Write $s_i$ for their partial sums. Their proposed contribution
to (11) is
$$
 3^{k-h-1+j}\Sigma,\qquad
 \Sigma=2^{-\ell-u_0}\sum_{i=1}^g3^{i-1}2^{-s_i}.
$$
When $s_g\le d$ put the ones at forward positions $m-u_0-s_i$
and fill unused places with zeros. This realizes the contribution
and determines the sampled gaps uniquely. Independently in each
addition condition on a most probable residue $z$ of $\Sigma$
modulo $3^{K+1}$. Each cost is at most a factor $3^{K+1}$.
Move the two constant terms $3^{k-h-1+j}z$ to base group one.
The remainder divided by $q3^j$ is $(\Sigma-z)/3^{K+1}$.

Before conditioning, each digit $i=1,\ldots,g+K$ of $\Sigma$
(numbered from zero) given the lower digits has all probabilities
at least $\sigma=4^{-2\cdot3^{K_0+1}}$. For $1\le i<g$ reveal
the gaps through $i-1$, the parity of gap $i$ and the full
value of gap $i+1$.
The lower digits are fixed. After removing earlier terms and
factoring out a unit and $3^{i-1}$, the relevant expression is
$2^{-g_i}(1+3\cdot2^{-g_{i+1}})$ modulo nine. The three least
gaps of that parity give all three lifts. For $i=g-1+b$ with
$1\le b\le K+1$ reveal the first $g-1$ gaps and the final
gap modulo $2\cdot3^{b-1}$. The order of two modulo $3^b$
is $2\cdot3^{b-1}$, by cubing from $4=1+3$. Again the three
least representatives give the three lifts, and all are at most
$2\cdot3^{K_0+1}$. Each such gap $n$ has probability at least
$4^{-n}$ even before restricting to its class. Average over
the revealed information. Fixing $z$ preserves the bounds from
digit $K+1$ onwards, enough for the $h_1$ and $h-h_1$ required
digits respectively.

Here $d=g/p+O(1)$. Except with exponentially small probability
$s_g\le d$, $d-s_g=O(\delta m)$ and
$\max_{i\le g}|s_i-i/p'|=O(\delta m)$. Indeed $d-g/p'$ is
comparable to $\delta m$, and the log moment generating function
of one gap is $\ln(p'e^z/(1-(1-p')e^z))=z/p'+O(z^2)$ uniformly
near zero. Use exponential Markov bounds at both signs of a
sufficiently small multiple of $\delta$, then a union bound.
The conditioning cost is bounded. Inverting the gap sums shows
that the backward prefix count errors are $O(\delta m+1)$
including the zero padding. The ratio of original to unconditioned
sample weight is
$$
 (p/p')^g\left((1-p)/(1-p')\right)^{s_g-g}(1-p)^{d-s_g}
 \ge 2^{-O(\delta m)} .
$$
Thus the final tilt gives $\psi=O(\delta)$ in (9), and after
choosing $\xi,\epsilon$ one may make the first tilt small
enough for both the weight and prefix tests.

Enlarge the first addition at fixed block counts as in Section 5.
The first block read contains more than $K+1$ ones for large $m$
by the count tolerance. The fixed residue test is local to this
block in group one. Subtract its constant there. Each later block
already contributes a multiple of $q$, so each group separately
has the required divisibility. Both squared norm estimates now
apply. Equation (9) gives mass at least
$3^{-h}2^{-O_{K_0}(\xi m)-\psi m}$ at the required count and
cell. Send $\xi$ and then the final tilt to zero. Since
$\theta h=\ell+O(1)$, division by the common prefix weight
proves the lower bound. Sum over disjoint extensions for shorter
words. Finally the whole count slice has size
$\binom mk=2^{mH(p)+O(\log m)}$ by lifting and Stirling.
Dividing gives (c).
