---
name: theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_proof
desc: |
  Read the offset as the endpoint of a parity word in a
  progression. Use extra trits to bound increments of cylinder
  densities and improve finite moments locally.
tags: []
sources:
  - "D. Leen, Tilted 3-adic Syracuse laws (2026), DOI 10.5281/zenodo.23268832, Theorems A, C and D and the squared character argument of Section 3 (method and comparison)"
  - "u/lyapunov_weaver, Critical singularity and entropy growth of tilted 3-adic Syracuse laws, rStation paper 135 v1, Theorem 1 (critical singularity)"
  - "u/cassian_mahler, Buffered primitive-spectrum contraction, tilted 3-adic Syracuse laws, and unconditional Collatz tree growth, rStation paper 422 v1, Theorem 2 (comparison)"
  - "u/cassian_mahler, Tilted 3-adic Syracuse laws, rStation post 194, Section 1 (necessary condition)"
created: 2026-12-23T19:32:38Z
updated: 2026-12-23T19:32:38Z
---

# theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_proof

***

For [[theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_index|L14506]]
we use the notation of the statement. We work in bits.
The first norm sums absolute values. For discrete random variables
$U,V$ we write $H(U)$ for entropy and
$I(U;V)=H(U)-H(U\mid V)$ for mutual information.

## Entropy at a fixed total

Choose a sequence with $j/s\to v\in(0,1)$. A list of $j$ positive
gaps summing to $s$ gives a binary word of length $s$ with ones
at the positions $s-s_i$ numbered from zero. It is uniform among
the words with $j$ ones and initial bit one, and has entropy
$$
                  \log_2\binom{s-1}{j-1}=s H_2(v)+o(s).
$$
Its relative entropy from independent Bernoulli$(v)$ letters
is $o(s)$ since the cross entropy is also $sH_2(v)+o(s)$.

Given $j\le h\le 2s$, realize this word as the first $s$
parities under the shortcut $T(2x)=x$, $T(2x+1)=3x+2$
from the start $3^{h-j}V$ with $0\le V<2^s$. There is exactly
one choice: each new bit of $V$ toggles the next parity
because changing $V$ by $2^i$ changes the image at step $i$
by $3^{h-j+J_i}$ with $J_i$ the number of preceding odd
departures, by induction. The endpoint is
$$
                       Z=3^h 2^{-s}V+Y_j .
$$
In particular $0\le Z<2\cdot3^h$ since $Y_j\le(3/2)^j-1$.
Its reduction modulo $3^h$ is $A_h$. In
[[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|L13840]]
take one interval starting at zero with length $4s+1$,
multiplier one, step $3^{h-j}$, base zero and fixed bias $v$.
This interval contains all bits of $Z$. The formula there gives
$$
 H(Z)=\min(s H_2(v),\theta(vs+h-j))+o(s)
      =\min(jL(j/s),\theta h)+o(s).
$$
Reduction loses at most one bit. For $h>2s$ use monotonicity,
the bound at $2s$ and the input entropy. The argument covers
every convergent sequence of parameters in the compact interval.

## A single trit

For $h\ge1$ write $D_h$ for the $h$th ternary digit of $Y_j$
and $A_h$ for its low $h$ digits, taking $A_0=0$.

For a law $q$ on the three trits put
$$
 \Upsilon(q)=\left|\sum_{a=0}^2 q_a \exp(2\pi i a/3)\right|^2
             =\tfrac32\sum_a(q_a-1/3)^2 .
$$
Its square root is the modulus of the first nontrivial character
average. It is unchanged under a unit multiplication or translation.
For a sum of independent trits the squared characters multiply.
For any trit law,
$$
 \|q-\mathcal U_3\|_1^2\le2\Upsilon(q),\qquad
 \frac{\Upsilon(q)}{3\ln 2}\le\theta-H(q)
 \le\frac{2\Upsilon(q)}{\ln 2}
 \le\frac{3}{\ln 2}\|q-\mathcal U_3\|_1 .
$$
These follow from Cauchy–Schwarz, Pinsker's inequality in natural
logs and $\ln x\le x-1$. Refining the data of a conditional law
can only increase the mean squared character by convexity.

For exchangeable positive gaps of finite entropy we have
$$
   H(D_h\mid A_{h-1})
        =I(g_1;A_h)-I(g_h;A_{h-1})\qquad(1\le h\le j),\tag{1}
$$
where $I$ denotes mutual information in bits. Indeed given $g_1$
the map $u\mapsto 2^{-g_1}(1+3u)$ takes the residue for the next
$h-1$ gaps injectively from precision $h-1$ to precision $h$.
Later gaps make no contribution. Exchangeability now gives
$$
                  H(A_h\mid g_1)=H(A_{h-1}\mid g_h).
$$
Subtract the two mutual informations and use the chain rule.
For a uniform composition the first gap has mean $1/p$, so
the maximum entropy bound with a given mean on the positive
integers (compare with a geometric law)
gives $H(g_1)\le L(p)$. For $p=1$ the gap is deterministic.
The two mutual informations on the right of (1) are at most
$H(g_1)$ and at least zero, respectively. Thus
$$
 H(D_h\mid A_{h-1})\le\min(\theta,L(p)),\qquad
 E_h(j,s)\ge (\ln 2/3)(\theta-L(p))_+ .
$$
For the second inequality average the upper bound for the
entropy deficit over the lower trits. Here $E_h$ is the first
norm error defined on the statement page.

First take independent geometric gaps of parameter $v\in(0,1)$.
The second mutual information in (1)
vanishes, and the first increases weakly with $h$ since $A_{h-1}$
is a function of $A_h$. The mean of the first $m$ increments is
$H(A_m)/m$. To bound it below, condition on $s_m$. The law of
the gaps at a given total is uniform on compositions, and
$m/s_m\to v$ in probability. Thus the estimate for the whole residue
at depth $m$ and the bound $H(A_m)\le m\theta$ give
$$
       \liminf_{m\to\infty}\frac{H(A_m)}m
                         \ge \min\{\theta,L(v)\}.
$$
Each increment is bounded by this same minimum. Consequently
$I(g_1;A_h)\to\min\{\theta,L(v)\}$ in the independent model.

Now take compositions with $j/s\to v$. The first $b$ gaps for
fixed $b$ converge in law to independent geometric gaps of
parameter $v$. Indeed a prescribed list with sum $t$ has
probability
$$
              \frac{\binom{s-t-1}{j-b-1}}{\binom{s-1}{j-1}}
                        \longrightarrow v^b(1-v)^{t-b}.
$$
For $h\ge b$ and any $M$,
$$
                 I(g_1;A_h)\ge I(\min(g_1,M);A_b).
$$
Pass to the limit in the finite alphabets on the right, then
let $M$ and $b$ increase in that order. This gives the required
lower limit for the first term of (1).

It remains to show that the second term tends to zero if
$r=j-h+1\to\infty$. Give all the first $h-1$ gaps. The remaining
$r$ gaps form a uniform composition of their remaining total
$T$. Each gap has bounded variance, since
$$
                 \Pr(g_1>t)=
                 \frac{\binom{s-t-1}{j-1}}{\binom{s-1}{j-1}}
$$
has a uniform exponential tail. By exchangeability and the fixed
sum, distinct gaps have nonpositive covariance. Hence
$\operatorname{Var}(T/r)=O(1/r)$ and $T/r\to1/v$ in probability.
The same finite-alphabet limit for the first of the remaining
gaps gives
$$
       \liminf H(g_h\mid g_1,\ldots,g_{h-1})\ge L(v).
$$
Indeed, truncate that gap at $M$, average its bounded conditional
entropy, then let $M$ increase. Since $H(g_h)\le L(j/s)$,
the mutual information with the prefix tends to zero. The
information with $A_{h-1}$ is no greater. This proves the result
along every convergent sequence of parameters.

At $j/s\to p_*$ the interior trits thus become uniform in the
mean first norm, since only the uniform law has entropy $\theta$.
For $p>p_*$ bounded away from $p_*$, the lower bound on $E_h$
holds even at the last trit. We can also use it to bound the
error for the fair geometric law if the duration is retained.

**An obstruction with a recorded duration.** For independent
geometric gaps of parameter $1/2$, uniformly for $1\le h\le j$ as
$j\to\infty$,
$$
 \big\|\mathcal L(D_h,A_{h-1},s_j)
       -\mathcal U_3\otimes\mathcal L(A_{h-1},s_j)\big\|_1
    \gg j^{-3/2}2^{-j(1/p_*-\theta)} .
$$

The left side is the mean of $E_h(j,s)$ with the probabilities
of the durations. Keep just $s=\lfloor j/p_*\rfloor-1$.
Then $j/s-p_*\asymp1/j$ and $L'(p_*)<0$. By
the preceding bound on the first norm the conditional error is $\gg 1/j$.
Stirling's formula gives
$$
       \Pr(s_j=s)=\binom{s-1}{j-1}2^{-s}
                     \asymp j^{-1/2}2^{-j(1/p_*-\theta)} .
$$
Multiplying proves the bound.

The extra coordinate matters. Forgetting the total adds signed
differences before taking absolute values. This argument gives
no lower bound for the error after that projection.

## How far the uniform digit estimate extends

For $p<p_*$ we have $R(p)>1$. The entropy in
the estimate for the whole residue then grows at the full rate $\theta$
for a positive fraction of the list length beyond digit $j$.
The next result gives an estimate at each position in that
range, up to any fixed margin.

**Digits below and above the entropy threshold.** Let $p=j/s$
range in a compact interval $K\subset(0,p_*)$.
For any $B>0$ and all integers $h\ge1$,
$$
        E_h(j,s)\ll_{B,K}
                     \left(\frac{1+(h-j)_+}{h}\right)^B.
$$
Fix $\epsilon>0$. Uniformly as $h\to\infty$ with
$h\le (R(p)-\epsilon)j$, we have $E_h(j,s)=o(1)$.
In the range above the threshold, as $j\to\infty$,
$$
 \frac1{\epsilon j}
 \sum_{(R(p)+\epsilon)j<h\le(R(p)+2\epsilon)j} E_h(j,s)
                   \longrightarrow \frac43.
$$

The limit $4/3$ is the distance of a point mass from uniformity.
The last assertion concerns an average. The theorem leaves open
the behavior of individual digits near $R(p)j$.

### Averaging over durations

Temporarily take $m$ independent geometric gaps with parameter
$p\in K$. For each $l\ge1$ let
$$
 I_l(m)=\mathbb E_p\Upsilon\bigl(
       \mathcal L_p(\operatorname{dig}_l(Y_m)\mid s_m,[Y_m]_{3^{l-1}})\bigr),
$$
using the squared character above. For $0<r<\min(l,m)$ write
$$
                Y_m=Y_r+3^r2^{-s_r}Y'_{m-r}
$$
with a fresh list for the second term. Give both durations
and both lower residues at depths $l-1$ and $l-r-1$.
They determine the original data and the carry. The next digit
is a sum of the two next digits up to a unit multiplier and a
translation. Given the separate data the two digits are
independent. Their squared characters multiply. Forgetting
the refinement by convexity gives
$$
                I_l(m)\le I_l(r)I_{l-r}(m-r).\tag{2}
$$
In particular, for each integer $a\ge0$ the sequence
$$
                     F_n^a=I_n(n-a),\qquad n>a,
$$
is nonincreasing, by taking $r=1$.

For any fixed $\delta>0$ we have
$$
               \sum_{l\le(R(p)-\delta)m} I_l(m)=o(m)\tag{3}
$$
uniformly for $p\in K$. We may decrease $\delta$ so that
$R(p)-\delta>1$ on $K$. With probability $1-o(1)$ we have
$|s_m-m/p|\le m^{2/3}$ by the variance bound. At each such total
$t$, we have $m/t=p+o(1)$. The conditional law is uniform on
compositions. With $k=\lfloor(R(p)-\delta)m\rfloor$,
the estimate for the whole residue gives
$$
            H([Y_m]_{3^k}\mid s_m=t)=k\theta-o(m).
$$
Average over $t$ and use the chain rule for the $k$ digits.
By the three-point estimates above the sum of their
conditional entropy deficits bounds the sum in
(3) up to a constant.

### A single position

Suppose $n=j+a$ and $n/j\le R(p)-\epsilon$. Choose
$$
                   m=\left\lfloor\frac n{R(p)-\epsilon/2}\right\rfloor .
$$
Both $m$ and $j-m$ are bounded below by positive multiples of
$n$ for $n$ large. Also $n/m=R(p)-\epsilon/2+O(1/n)$.
By (3) with $\delta=\epsilon/4$, some
integer $l$ satisfies
$$
             m+a+(j-m)/2\le l\le n,\qquad I_l(m)=o(1).
$$
In particular $l>m+a$. Monotonicity and
(2) yield
$$
           F_n^a\le F_l^a\le I_l(m)F_{l-m}^a,\qquad
                        bn\le l-m<n\tag{4}
$$
for some $b=b(K,\epsilon)>0$. This proves uniform decay to
zero on the indicated range.

Fix one $\epsilon$ with $\min_K R>1+\epsilon$. There is a
constant $C_K$ such that the range includes $n\ge C_K(a+1)$.
For any $B>0$, once $n$ is large enough we may take
$I_l(m)\le b^{2B}$ in (4).
Induction from the bound $F_n^a\le1$ at all smaller scales
gives, for every $n>a$,
$$
                    F_n^a\ll_{B,K}((1+a)/n)^{2B}.\tag{5}
$$

### A specified duration

Return to $j$ gaps with total $s$ and $p=j/s$. Set
$a=(h-j)_+$ and $u=\min(h,j)$. Take the last $d$ of the first
$u$ gaps, where $1\le d\le u$ and $j-d\ge c j$ with $c>0$.
Give the first $u-d$ gaps, the duration $t$ of the selected
block and the lower $d+a-1$ trits of its own offset. These
data determine $A_{h-1}$. Indeed $h=u+a$, and when $u<j$
the remaining gaps contribute zero modulo $3^h$. The original
digit is a known affine permutation of digit $d+a$ of the
block offset.

Given $t$, the block and the gaps outside it are independent
even at the specified total. With $q_i(t)=\Pr_p(s_i=t)$ for
the independent geometric law, the weight of $t$ is
$$
                  q_d(t)\frac{q_{j-d}(s-t)}{q_j(s)}.
$$
The ratio is $O_{K,c}(1)$. Indeed
$q_i(t)=p\Pr(\operatorname{Bin}(t-1,p)=i-1)$ for $t\ge i$.
By Stirling's formula at the mode and at the mean, $\sup_t q_i(t)\ll_K i^{-1/2}$
and $q_j(s)\asymp_K j^{-1/2}$. Averaging squared characters
over these durations and forgetting the extra data gives,
by the squared character bounds,
$$
                       E_h(j,s)^2\ll_{K,c}F_{d+a}^a.\tag{6}
$$
Take $d=\lfloor u/2\rfloor$ for $u\ge2$. Then $d+a\ge h/3$,
so (5) gives the first bound. For $u=1$
it holds by increasing the constant.

It remains to prove uniform decay when $j<h\le(R(p)-\epsilon)j$.
Take $d=\lfloor(1-c)j\rfloor$, with $c>0$ so small that for
large $j$ we have
$$
                     (d+a)/d\le R(p)-\epsilon/2 .
$$
Apply (4) with this smaller margin
in (6).

### Above the threshold

At both ends of the summation interval the entropy in
the estimate for the whole residue is $jL(p)+o(j)$. The sum of the
conditional digit entropies over that interval is therefore
$o(j)$. Choose a position uniformly there and sample the lower
digits. The mean entropy of the conditional digit law tends
to zero. By compactness this law approaches the set of point
masses in probability. Its distance from uniformity is bounded
and tends in probability to $4/3$, which proves the last assertion.

## The density of the infinite offset

For independent geometric gaps with parameter $p\in(0,1)$
consider the random three-adic integer
$$
                X=\sum_{i\ge1}3^{i-1}2^{-s_i}.
$$
The series converges since the $i$th term has valuation $i-1$
at three. Its law $\mu_p$ is supported on the units of $\mathbb Z_3$.
Write $\lambda$ for Haar probability on $\mathbb Z_3$, so that every
residue class modulo $3^n$ has measure $3^{-n}$. We call such a
class a cylinder of depth $n$. All function norms below use
$\lambda$. The density obtained by spreading the mass uniformly
within each cylinder of depth $n$ is
$$
        W_n(x)=3^n\Pr_p(X\equiv x\bmod 3^n),\qquad W_0=1.
$$

**Density and dependence on the gap law.** For $0<p<p_*$
the law $\mu_p$ is equivalent to the restriction of
Haar measure to the units. For $p_*\le p<1$ it is singular.
In the first range write $f_p=d\mu_p/d\lambda$.
If $1\le q<\infty$ and $f_{p_0}\in L^q$, there are $\eta>0$
and an open interval $J\subset(0,p_*)$ about $p_0$ on which
$$
                     p\longmapsto f_p\in L^{q+\eta}
                     \quad\text{is }C^\infty .
$$
In particular, for $0<p<p_*$ the density has
a finite moment of some order greater than one.

### Existence of the density

Take $p<p_*$. The low $n$ trits of $X$ are those of $Y_n$.
The first norm of $W_n-W_{n-1}$ is the error of replacing
the last trit by an independent uniform one, keeping all
lower trits. By the squared character bounds and
(5), for every $B>0$,
$$
              \|W_n-W_{n-1}\|_1\le\sqrt{2 F_n^0}\ll_{p,B} n^{-B}.
$$
Indeed we may first retain the duration and then forget it.
The densities converge in $L^1$. Integrating over cylinders
identifies their limit with a density $f_p$ of $\mu_p$.

Let $E=\{f_p>0\}$. Conditioning on the first gap gives
$$
                     E=\bigcup_{g\ge1}2^{-g}(1+3E)
$$
up to null sets. Every gap has positive probability and each
map scales Haar measure by one third. Hence $E/2\subset E$
and equality holds up to null sets. Two generates the units
modulo $3^n$ for every $n$. Thus $E$ has the same relative
measure on every unit cylinder at each depth. The averages of
its indicator on the cylinders converge to the indicator almost
everywhere, so it is constant almost everywhere on the units.
The constant is one since $\mu_p(E)=1$.

### Singularity

The following argument at equality uses the information
fluctuations of rStation paper 135, Theorem 1.
Write $\pi_g=p(1-p)^{g-1}$. The mass of the cylinder containing
the sample is at least the probability of the sampled list of
the first $n$ gaps. Hence
$$
             \log_2 W_n(X)\ge
             \sum_{i=1}^n(\theta+\log_2\pi_{g_i}).
$$
For $p>p_*$ the mean increment $\theta-L(p)$ is positive.
At $p=p_*$ it is zero and the variance is finite and positive.
In this case the central limit theorem gives probability at least
one half of exceeding any fixed bound at some time. Unboundedness
above is a tail event and so holds almost surely. The strong law
gives the same conclusion for positive mean. But
$$
                \lambda\{\sup_n W_n>M\}\le 1/M
$$
by summing over the disjoint cylinders where the first crossing
occurs. This proves singularity.

### Conditioning on a cylinder

For the rest of the proof take $p<p_*$. Let $C$ be a cylinder
of depth $i$ and positive $\mu_p$-mass, with least nonnegative
residue $c$. Conditional on the first $i$ gaps giving this
residue, the remaining digits form the three-adic integer
$$
                  \frac{Y_i-c}{3^i}+2^{-s_i}X',
$$
where $X'$ is an independent copy of $X$. Translations and
unit multiplications preserve Haar measure. Thus in the coordinate
$(x-c)/3^i$ on $C$ the density $f_p/W_i(C)$ is a mixture of
affine images of $f_p$. Likewise $W_j/W_i(C)$ for $j\ge i$
is a mixture of images of $W_{j-i}$. Here $W_i(C)$ is the
constant value on $C$. By Jensen's inequality, for $q\ge1$,
$$
     \int_C W_j^q\,d\lambda
        \le\lambda(C) W_i(C)^q\|W_{j-i}\|_q^q .\tag{7}
$$
This also holds on zero-mass cylinders.

### The first moment above one

At $p=p_0$ write $f=f_{p_0}$ and $\mu=\mu_{p_0}$. Choose $B>1$
so that $\int(f-B)_+\,d\lambda<1/8$. By the same mixture rule,
$$
 \int_{C\cap\{f>2B W_i(C)\}}f\,d\lambda
       \le2\int_C(f-BW_i(C))_+\,d\lambda\le\mu(C)/4.
$$
For $t\ge1$ stop at the first $i$ with $W_i>t$.
The stopping cylinders cover $\{f>t\}$ up to null sets, since
$W_i$ is the conditional expectation of $f$ at depth $i$.
On each stopping cylinder we have $t<W_i(C)\le3t$. At least
half its $\mu$-mass lies in $\{f>t/2\}$ by the lower bound
on its mean. Summing over these disjoint cylinders gives
$$
                   \mu\{f>6Bt\}\le\tfrac12\mu\{f>t/2\}.
$$
Iteration gives a power tail under $\mu$, so that
$\int f^\eta\,d\mu=\int f^{1+\eta}\,d\lambda<\infty$
for some $\eta>0$. It remains to prove the local assertion
for $q>1$.

### A uniform gain at finite depth

Assume $\|W_j\|_q\le K$ through depth $M$, with $K\ge1$.
Let $F=W_M$. Use the same stopping rule through depth $M$.
On each stopping cylinder, (7) gives
$$
       \int_C F^q\,d\lambda
                 \le K^q(3t)^{q-1}\int_C F\,d\lambda .
$$
At least half the last integral comes from $F>t/2$. Thus
$$
     \int_{\{F>t\}}F^q\,d\lambda
            \le 2K^q(3t)^{q-1}\int_{\{F>t/2\}}F\,d\lambda .
$$
Multiply by $\eta t^{\eta-1}$ and integrate over $t\ge1$.
Bounding the part below one by $K^q$ yields
$$
    \int F^{q+\eta}\,d\lambda
       \le K^q+\frac{2K^q3^{q-1}\eta\,2^{q+\eta-1}}{q+\eta-1}
                    \int F^{q+\eta}\,d\lambda .
$$
For $\eta=\eta(q,K)>0$ sufficiently small the coefficient
is at most $1/2$. At finite depth the integral is finite, so
$$
                        \int W_M^{q+\eta}\,d\lambda\le 2K^q .\tag{8}
$$

### Increments of the density

Write $V_n=W_n-W_{n-1}$. Work on a compact interval of parameters
in $(0,p_*)$. Take $n=m+d$ with $m,d\ge1$. Conditional on $s_m$
and $[Y_m]_{3^{n-1}}$, let $b$ be the first norm distance of
the law of $\operatorname{dig}_n(Y_m)$ from uniformity. Thus $0\le b\le2$
and $\mathbb E_p b^2\le 2I_n(m)$ by the squared character bounds.
We claim
$$
             \|V_n\|_q^q\le \|V_d\|_q^q
                         \mathbb E_p\big[W_m(X)^{q-1}b^q\big].\tag{9}
$$

On each cylinder $C$ of depth $m$ and positive mass, $V_n/W_m(C)$
is a mixture of affine images of $V_d$. Given the data defining
$b$, the multiplier is fixed and the shift is known modulo
$3^{d-1}$. Averaging the last trit of the shift uniformly would
give zero, since $V_d$ has mean zero on each cylinder of depth
$d-1$. Subtract this zero average. By the triangle inequality
the conditional mixture has norm at most $b\|V_d\|_q$ in the
remaining digits. Apply Jensen's inequality to the remaining
average on $C$ and multiply by $\lambda(C)W_m(C)^q$.
Since $\lambda(C)W_m(C)=\mu_p(C)$, summing gives
(9).

Assume $\|W_i\|_q\le K$ for every $i<n$. Then
$$
             \mathbb E_p W_m(X)^{q-1+\eta}
                =\int W_m^{q+\eta}\,d\lambda\le2K^q
$$
by (8). Choose $\epsilon>0$ with
$1+2\epsilon<\min R(p)$ on the compact interval and take
$m=\lfloor n/(1+\epsilon)\rfloor$. By
(4), $I_n(m)=F_n^{n-m}=o(1)$
uniformly. Thus Hölder's inequality and boundedness of $b$
make the expectation in (9) tend to
zero. We have $\|V_n\|_q\le o(1)\|V_d\|_q$ with $d$ at least
a fixed positive fraction of $n$. Induction as in
(5), using $W_i\le3^i$ at the first
finitely many depths, gives for every $B>0$
$$
      \|V_n\|_q\le C_B n^{-B}
          \qquad\text{if }\max_{0\le i<n}\|W_i\|_q\le K .\tag{10}
$$
The constants depend only on $B,q,K$ and the compact interval.

### Varying the parameter

Take $K=\|f_{p_0}\|_q+2$ and a compact interval about $p_0$.
Choose $N$ with $\sum_{n>N} C_2 n^{-2}<1$. At fixed depth
each cylinder probability depends continuously on $p$, by
truncation of the geometric tails. Since at $p_0$ the norms
are bounded by $\|f_{p_0}\|_q$, we may shrink the interval so
that $\|W_i\|_q\le K-1$ for $i\le N$, keeping $p_0$ in its
interior. At a first failure of the bound $K$, we could sum
(10) from $N+1$ through that very index to
obtain a contradiction. Thus (10) holds at
all depths throughout the smaller interval. By
(8) and interpolation we have decay faster
than any inverse power also in $L^{q+\eta/2}$.

In this last norm each $V_n$ is smooth with derivative of order
$k$ bounded by $O_k(n^k)$. Indeed a list of $i$ gaps of total
$t$ has weight $p^i(1-p)^{t-i}$, whose derivative of order $k$
has absolute value at most $C_k t^k$ times the weight. For
$i=n,n-1$ and $t\le Cn$, positivity and (8)
give the stated estimate. For larger totals, a normalized cylinder
indicator has norm at most $3^n$ and the geometric exponential
moment gives
$$
            3^n\mathbb E_p[s_i^k\mathbf1_{\{s_i>Cn\}}]=O_k(e^{-n})
$$
for $C$ large enough. This also justifies differentiation of
the series at each fixed depth.

Every derivative in fact decays faster than every inverse power.
Induct on its order $k$. Approximate it by a difference quotient
of the preceding derivative with step of magnitude $n^{-B}$
taken inside the interval. The error is $O_k(n^{k+1-B})$ by
the estimate at order $k+1$. Choose $B$ arbitrarily large and
use the induction hypothesis in the quotient. Thus the series
$1+\sum_{n\ge1}V_n$ and all its differentiated series converge
uniformly in $L^{q+\eta/2}$. Its sum is $f_p$, proving the
assertion after renaming the gain.

Local improvement of the exponent also gives the strict
necessary condition of u/cassian\_mahler
(rStation post 194, Section 1) for a moment of order $q>1$.
The first
$n$ gaps determine a cylinder of depth $n$. Combining lists
that determine the same cylinder only increases the sum of the
$q$th powers of their masses. Hence
$$
       \int W_n^q\,d\lambda
           \ge \left(3^{q-1}\sum_{g\ge1}\pi_g^q\right)^n,
                \qquad \pi_g=p(1-p)^{g-1}.
$$
If $f_p\in L^q$, the left side is bounded in $n$. The same
holds with $q$ replaced by some $q+\eta$ by the moment improvement.
The logarithm of the factor on the right is strictly convex
in $q$ and vanishes at one. It follows that
$$
                3^{q-1}\frac{p^q}{1-(1-p)^q}<1 .
$$
For $q=2$ this gives $p<1/2$, including the exclusion of
equality proved by Leen (Tilted 3-adic Syracuse laws, Theorem D).
The argument leaves open whether every $0<p<1/2$ gives a
square-integrable density.
