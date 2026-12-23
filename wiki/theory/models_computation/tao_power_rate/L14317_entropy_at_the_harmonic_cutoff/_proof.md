---
name: theory/models_computation/tao_power_rate/L14317_entropy_at_the_harmonic_cutoff/_proof
desc: |
  Count strict arrivals before truncating the inputs. At a late
  minimum the Gaussian tail controls the remaining time. A second
  cut through the observation date converts that time into entropy.
tags: []
sources: []
created: 2026-12-23T00:38:12Z
updated: 2026-12-23T00:38:12Z
---

# theory/models_computation/tao_power_rate/L14317_entropy_at_the_harmonic_cutoff/_proof

***

Use the [statement and notation of L14317](_index.md). We use
the law of the first tilted minimum and the joint count of
strict arrivals. All logarithms are natural unless marked.
Call $\sum 1/x$ over a set of inputs its raw mass. The
normalizing constant is
$$
             Z_M=\sum_{1\le x\le M}1/x=cn+O_\xi(\sqrt n).
$$
The tilted values are at least $2^{i/128}$ at date $i$, so
the minimum exists and $h=h(X)\le128\log_2 X=O_\xi(n)$.
First count inputs on $B=\{h>n\}$. Their mass controls the
error of replacing the experiment on $B^c$ by sampling a
minimum site and date independently.

## 1. Strict arrivals and minimum sites

Put $\mathcal D=\{z\ge1\mid P(z)=z\}$. A strict arrival
at $v$ of duration $s$ has $T^s x=v$ and
$$
            T^i x>2^{(s-i)/128}v\qquad(0\le i<s).
$$
For $v\in\mathcal D$ this is equivalent to $P(x)=v$ and
$h(x)=s$. Later equality of tilted values is harmless.
Let $W_{v,s}(j)$ sum $v/x$ over strict arrivals with $j$ odd
departures. Include initial halvings and the empty path.
For $b_l(a)=2^{-l}\binom la$, taken as zero outside $[0,l]$,
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, Section 1]]
gives the strict integer count
$$
 W_{v,s}(j)=\sum_{0\le i\le t\le s}E_{v,i}(t)b_{s-t}(j-i),
 \qquad \sum_{t\ge R,\,i}|E_{v,i}(t)|\ll(1+R)^{-8}.          \tag{4}
$$
The coefficients are signed. The tail bound holds for $R\ge0$
uniformly over positive terminals $v$, including even and
periodic sites as in
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, Section 1]].
By (6) there, for $z\in\mathcal D$ their sum over $t,i$
is $cz\pi_z$, including zero if $3\mid z$.

For $s\ge0$ we have
$$
 \sum_j W_{v,s}(j)\ll1,\qquad
 \sum_j |j-s/2|W_{v,s}(j)\ll1+\sqrt s .                     \tag{5}
$$
Indeed the shifted binomial has center displaced by at most
$t/2$ and standard deviation at most $\sqrt s/2$. The absolute
first moment of $t$ in (4) is bounded. Multiplying the shortcut
steps gives
$$
 \ln x=\ln v+cs-(\ln3)(j-s/2)-\chi,\qquad 0\le\chi\le C_0,    \tag{6}
$$
where $\chi$ sums $\ln(1+1/(3T^i x))$ over the odd departures.
Strictness bounds it by $\sum_{r\ge1}2^{-r/128}/3$.

We record the elementary binomial estimates used below. For a
fair count $A$ on $l\ge1$ trials the probability of
$|A-l/2|\ge u$ is at most $2\exp(-2u^2/l)$ for $u\ge0$.
Apply the exponential moment bound
$\cosh(t/2)^l\le\exp(lt^2/8)$ at $t=\pm4u/l$.
Thus for $s\ge1$ and $r\ge0$,
$$
 \sum_{|j-s/2|\ge r} W_{v,s}(j)
       \ll (1+r)^{-8}+\exp(-a r^2/s)                          \tag{7}
$$
for an absolute $a>0$. Discard $t>r$ in (4) and require
a binomial deviation of at least $r/2$ in the other terms.

Write $\Phi$ for the standard normal distribution function.
Uniformly over real thresholds $u$,
$\Pr(A-l/2\ge u)=\Phi(-2u/\sqrt l)+O(l^{-1/2})$.
For completeness, at nonnegative centered lattice positions
$w$ the ratio of successive masses is $(1-v)/(1+v)$ with
$v=(2w+1)/(l+1)$. Its logarithm is $-2v+O(v^3)$ for $v\le1/2$.
Summing from the first position $0$ or $1/2$ and using symmetry
shows that for $|w|\le2\sqrt{l\ln l}$ the masses equal a common
factor times $\exp(-2w^2/l)(1+O((\ln l)^2/l))$. The binomial
tail outside is $O(l^{-8})$. On scaling by $2/\sqrt l$ the
Gaussian Riemann sum on any interval differs from its integral
by $O(l^{-1/2})$ by bounded variation, and the omitted Gaussian
tail is $O(l^{-8})$. Normalizing by the sum on the central
interval proves the estimate, including lattice rounding.

We will also use $\sum_{z\in\mathcal D,\,z\ge R}1/z\ll R^{-\eta}$
for some $\eta>0$. Here is the counting argument, also used
for finite minima in Section 4. In the octave $[2^q,2^{q+1})$,
suppose $1\le s\le q/2$ and $2^{i/128}T^i v\ge v$ through
date $s$. For large $q$ all these sites exceed 16 since
$T^i v\ge2^{-i}v$. If there are $j$ odd departures, then
$$
           2^{127s/128}\le 2^s T^s v/v\le (49/16)^j .
$$
Thus $j>3s/5$, since $(49/16)^3<30<2^{5-1/16}<2^{5\cdot127/128}$
by $(16/15)^{16}>2$. Each length $s$ parity word occurs once
per complete period modulo $2^s$. Indeed the two lifts of a
class modulo $2^i$ have representatives differing by $2^i$.
Each of the first $i$ steps divides the difference by two
and each odd step also triples it. Thus the first $i$ bits
agree and the next bits differ, proving the assertion by induction.
The octave consists of complete periods, so the binomial tail
bounds the reciprocal sum of the allowed $v$ by $O(e^{-s/50})$.
Taking $s=\lfloor q/2\rfloor$ and summing proves the power tail.

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]],
$\pi$ is supported on the heads $z\in\mathcal D$ prime to
three, with $\pi_z\asymp1/z$ there. Every head is odd since
halving beats the tilt. Each component has density equal to
its $\pi$ mass. That mass is positive since after the first
odd departure the orbit stays prime to three, and the minimum
of the remaining tilted path is a head in the same component.
The reciprocal tail implies $\sum_{z\in\mathcal D}(1+\ln z)/z<\infty$
and $H(p)\le H(\pi)<\infty$.

## 2. The time remaining to the minimum

For $z\in\mathcal D$, $k\ge1$ let $a_{z,k}$ be the raw mass
through $M$ at $P(x)=z$, $h(x)=s=n+k$. Set
$r=(\ln z+ck-\xi\sqrt n)/\ln 3$. By (6) the positive sums satisfy
$$
 \sum_{j-s/2\ge r}W_{z,s}(j)
 \le z a_{z,k}\le
 \sum_{j-s/2\ge r-C_0/\ln3}W_{z,s}(j).                       \tag{8}
$$
The integer cutoff is equivalent to $\ln x\le cn+\xi\sqrt n$.
Expand each whole tail separately using (4). The individual
signed terms need not satisfy a cutoff inequality.

For fixed $K$ and $k\le K\sqrt{n\ln n}$ this gives
$$
 a_{z,k}=c\pi_z\Phi\big((\xi-ck/\sqrt n)/\sigma\big)
       +O_{\xi,K}\left(\frac{1+\ln z+\ln n}{z\sqrt n}\right). \tag{9}
$$
Indeed discard $t>n/2$ at cost $O(n^{-8})$ before dividing
by $z$. For either endpoint $\chi_0=0,C_0$, the remaining
binomial tail equals $\Phi$ at
$$
 \frac{\xi\sqrt n-ck-\ln z+\chi_0+(\ln3)(i-t/2)}
      {\sigma\sqrt{n+k-t}}
$$
up to $O(n^{-1/2})$. Replacing the denominator's square root
for the first two terms by $\sqrt n$ costs
$O_\xi((\sqrt n+k)(k+t)n^{-3/2})$. The other terms cost
$O((1+\ln z+t)/\sqrt n)$. Use the bounded normal density,
$k^2/n\ll_K\ln n$ and the first absolute moment in (4), then
restore the full coefficient sum to get (9).

Always $a_{z,k}\ll1/z$. For $k\ge K_\xi\sqrt n$ with $K_\xi$
large, the lower threshold on the right of (8) is at least
$ck/(2\ln3)$. Since $s=O_\xi(n)$ whenever the mass is nonzero,
(7) gives
$$
       a_{z,k}\ll_\xi z^{-1}\big((1+k)^{-8}+e^{-a'k^2/n}\big)
$$
for some $a'>0$. Thus $\Pr(B)\ll_\xi n^{-1/2}$ by summation
over the heads and $k$, then division by $Z_M$.

Weight (9) by $ck/Z_M$. Choose $K$ sufficiently large depending
on $\xi$. The discarded range $k>K\sqrt{n\ln n}$ has probability
$O_\xi(n^{-2})$ by the last bound, and the corresponding weighted
normal tail costs $O_\xi(n^{-1})$. The summed error in (9)
is $O_\xi(n^{-1/2}(\ln n)^2)$ since
$\sum_{k\le K\sqrt{n\ln n}}k\ll_K n\ln n$. As $\sum_z\pi_z=1$, this proves
$$
 \begin{aligned}
 \mathbb E[c(h-n)_+]
 &= c\int_0^\infty u\Phi((\xi-cu)/\sigma)\,du
                     +O_\xi(n^{-1/2}(\ln n)^2)\\
 &= A(\xi)+O_\xi(n^{-1/2}(\ln n)^2).
 \end{aligned}                                                 \tag{10}
$$
Here $k/\sqrt n$ has mesh $1/\sqrt n$, the integrand has
integrable derivative and $c^2 n/Z_M=c+O_\xi(n^{-1/2})$.
For the integral, integrate $u$ from zero to
$(\xi+\sigma G)_+/c$ and take expectation.

## 3. Entropy at or after the minimum

For an event $E$ of positive probability write
$F_n(Y\mid E)=H(Y\mid E)+\mathbb E[\ln L_n(Y)\mid E]$.
On $B^c$ compare the law of $(P(X),n-h)$ with the product
law of $(Z,J)$. Before restricting $x$ to $[1,M]$, (4) gives
the raw mass at each $z\in\mathcal D$, $0\le h\le n$ as
$c\pi_z+O((1+h)^{-8}/z)$. The errors have bounded absolute
sum. The total is $cn+O(1)$, and the retained total is
$Z_M\Pr(B^c)=cn+O_\xi(\sqrt n)$. Restriction only deletes
positive mass. Omitting $h=0$ in the comparison costs $O(1)$
in raw mass and leaves $n-h=0,\ldots,n-1$. Thus the conditional
law and the product law differ in total variation by
$O_\xi(n^{-1/2})$.

Put $V=T^J Z$. Since $Y=T^{n-h}P(X)$ on $B^c$, we have
$$
        F_n(Y\mid B^c)=F_n(V)+O_\xi(n^{-1/2}\ln n).            \tag{11}
$$
To see this, append a fresh uniform index from one through
the return count in either experiment. The joint entropy is
the corresponding $F_n$. The head marginals are both $O_\xi(1/z)$
on $\mathcal D$ by (5) and the law of $Z$. Replace every output
from a head above $n^A$ by a special symbol, with fixed $A>2/\eta$.
If the tail probability is $\epsilon$, the entropy changes by
at most the binary entropy of this flag plus the tail sum of
$-p_z\ln p_z$ for the head marginal $(p_z)$ plus
$2\epsilon\ln(n+1)$. Indeed on the tail one can specify the
head, date and return index. By dyadic summation of the power
tail in Section 1 this bound is $O_\xi(n^{-1})$. The remaining
alphabet has at most $1+n^A(n+1)n$ symbols. Couple the two
input pairs to agree except with probability $O_\xi(n^{-1/2})$
and share the index draw when they agree. The entropy difference
on this alphabet is bounded by the entropy of the mismatch flag
plus the mismatch probability times the log alphabet size, by
conditioning each output on the other. This proves (11).

Write $C$ for the component of $Z$ and $m_y(z)$ for the number
of visits to $y$ among $z,Tz,\ldots,T^{n-1}z$. Conditional on
$Z=z$, the probability of $V=y$ is $m_y(z)/n$. Since $C$ is
known from either $Z$ or $V$, the chain rule gives
$$
 D_n=H(Z\mid C)-H(Z\mid V)
      +\sum_z\pi_z\sum_{m_y(z)>0}\frac{m_y(z)}n
                            \ln\frac{L_n(y)}{m_y(z)}.           \tag{12}
$$
The first difference is nonnegative. The sum is nonnegative
since the dates of visits after the first are return dates
relative to that visit.

Off cycles $m_y(z)=1$ at every visited site. On a cycle of
least period $\ell$ at most $\min(n,\ell)$ sites are visited,
each with $L_n(y)=\lceil n/\ell\rceil$. From
$u\ln(1/u)\le1/e$ on $(0,1]$ the inner sum is at most
$\min(n,\ell)\lceil n/\ell\rceil/(en)\le2/e$. For each fixed
eventually periodic path each cycle ratio tends to one. On
a path without a repeat the sum vanishes identically. Hence
its mean tends to zero.

For the first difference in (12), restrict the head to a
fixed finite list. Two heads $z,w$ in one component have
$T^r z=T^s w$ for fixed $r,s$. Matching the tails after
those dates gives distance $O_{z,w}(1/n)$ in total variation
between their uniform date laws. On the list, replace the
output law in each component by that from one of its listed
heads. The new output still determines $C$ and is independent
of $Z$ given $C$. A coupling with the same $Z$ has mismatch
probability tending to zero. Revealing the mismatch flag costs
at most its entropy in each conditional head entropy. On
agreement the two conditional entropies coincide, and on
mismatch each is at most the log list size. This proves
vanishing of the difference for the restricted law. For the
full law, revealing list membership costs at most the binary
entropy of that flag. The contribution outside the list is
bounded by the tail sum of $-\pi_z\ln\pi_z$. Since $H(\pi)$
is finite we can exhaust the heads. This proves $D_n\to0$.

In particular $F_n(V)=O(\ln n)$ for large $n$. Multiplying
(11) by $\Pr(B^c)$ therefore gives
$$
 \Pr(B^c)F_n(Y\mid B^c)
     =\ln n+H(p)+D_n+O_\xi(n^{-1/2}\ln n).                   \tag{13}
$$

## 4. Entropy before the minimum

On $B$ take the earliest tilted minimum **through date $n$**.
Let its date be $n-d$ and its site be $v$. The prefix arrives
strictly at $v$, and $v\le X\le M$. The next $d$ steps have
$2^{i/128}T^i v\ge v$ for $0\le i\le d$. A later strict drop
is necessary since the earliest global minimum is after $n$.
Thus $v>2^{d/128}$.

For prescribed $d=j$, the prefix to each $v$ has raw mass
$O(1/v)$ by (5) at duration $n-j$. Take $j$ large, absorbing
bounded $j$ into the constant. In every octave meeting
$2^{j/128}<v\le M$, use the test of Section 1 with
$s=\lfloor j/256\rfloor$. The octave exponent is at least
$\lfloor j/128\rfloor\ge2s$. Count both end octaves in full.
There are $O_\xi(n)$ octaves. Dividing the raw mass by $Z_M$
therefore gives, for some $a''>0$,
$$
 \Pr(B,d=j)\ll_\xi e^{-a''j},\qquad
 \mathbb E[\mathbf1_B d]\ll_\xi n^{-1/2}\ln n .              \tag{14}
$$
For the expectation split at a sufficiently large multiple
of $\ln n$ and use $\Pr(B)\ll_\xi n^{-1/2}$ below the split.

For $d=j$ and $Y=y$ there are at most $2^j$ possible $v$
since a site has at most two predecessors. Each $v\ge y/2^j$
because $Tx\le2x$. Using the same prefix estimate yields
$$
              \Pr(B,d=j,Y=y)\le C_\xi 4^j/(ny).               \tag{15}
$$
Put $\beta=\Pr(B)$. If $\beta>0$, take negative logarithms
of the conditional cell bound from (15) and average to get
$$
 \beta H(d,Y\mid B)\ge
 \mathbb E[\mathbf1_B\ln Y]+\beta\ln(n\beta/C_\xi)
                         -(\ln4)\mathbb E[\mathbf1_B d].
$$
Removing $d$ costs at most $\beta\ln(n+1)$. For the upper
bound compare the conditional law of $Y$ to probabilities
proportional to $1/y$ through $2^n M$. This covers the whole
support and the normalizing sum is $O_\xi(n)$. Nonnegativity
of relative entropy gives
$\beta H(Y\mid B)\le\mathbb E[\mathbf1_B\ln Y]+O_\xi(\beta\ln n)$.
As $\beta|\ln\beta|\ll_\xi n^{-1/2}\ln n$ and the return
index costs at most $\beta\ln n$, we obtain
$$
 \beta F_n(Y\mid B)=\mathbb E[\mathbf1_B\ln Y]
                                +O_\xi(n^{-1/2}\ln n).         \tag{16}
$$
The same estimate holds without the index and also at zero mass.

It remains to replace $\ln Y$ by $ck$ on $B$, where $k=h-n$.
Fix $z=P(X),k,d$. The suffix from $v$ is a strict arrival at
$z$ in $k+d$ steps. If it has $j$ odd departures, (6) and
$|\ln Y-\ln v|\le d\ln2$ give
$$
       |\ln Y-ck|\ll 1+\ln z+d+|j-(k+d)/2|.
$$
Each $v$ determines its suffix. The prefix mass is $O(1/v)$,
so summing this bound over all such strict suffixes by (5)
bounds the raw mass weighted by the absolute error by
$$
                 O\big((1+\ln z+d+\sqrt{k+d})/z\big).
$$
Restrict to $k\le K\sqrt{n\ln n}$ and $d\le A\ln n$ for fixed
sufficiently large $K,A$. Summing first over heads, then these
two ranges and dividing by $Z_M$, the cost is at most
$$
 O_\xi\left(
   \frac{\sqrt{n\ln n}\,\ln n}{n}
            \big(1+\ln n+(n\ln n)^{1/4}\big)\right)
       =O_\xi\big(n^{-1/4}(\ln n)^{7/4}\big).
$$
The excluded probability is $O_\xi(n^{-2})$ by Section 2 and
(14). Even pointwise the error is $O_\xi(n)$ since $Y\le2^n M$
and $h=O_\xi(n)$. Thus (10) and (16) give (2), with
$\beta F_n(Y\mid B)=A(\xi)+O_\xi(n^{-1/4}(\ln n)^2)$.
The cost of revealing $B$ is at most its binary entropy
$O_\xi(n^{-1/2}\ln n)$. Adding (13) proves (1).

## 5. The expected loss

Let $p_n(y)=\Pr(Y=y)$. For any probability vector $q_n$ on
these endpoints,
$$
 \mathbb E\ln\frac{L_n(Y)}{nq_n(Y)}
 =F_n(Y)-\ln n+\sum_{p_n(y)>0}p_n(y)\ln\frac{p_n(y)}{q_n(y)}.
$$
The last term is nonnegative and vanishes for $q_n=p_n$.
Thus (1) makes (3) equivalent to $H(p)=0$. Each component
has positive density by Section 1. There is only one component
exactly when every positive start reaches the cycle of one,
which proves the criterion.
