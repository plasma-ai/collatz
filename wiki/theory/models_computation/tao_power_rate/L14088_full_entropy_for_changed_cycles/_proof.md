---
name: theory/models_computation/tao_power_rate/L14088_full_entropy_for_changed_cycles/_proof
desc: |
  Read ordinary parity words at forward minima.
  Close many words into cycles using a short circular past
  and disjoint inverse trees.
tags: []
sources: []
created: 2026-12-17T23:07:39Z
updated: 2026-12-17T23:07:39Z
---

# theory/models_computation/tao_power_rate/L14088_full_entropy_for_changed_cycles/_proof

[[theory/models_computation/tao_power_rate/L14088_full_entropy_for_changed_cycles/_index|..]]

***

Use the [[theory/models_computation/tao_power_rate/L14088_full_entropy_for_changed_cycles/_index|notation of the statement]] and binary
logarithms. An input is odd at a one and even at a zero. Write
$J_j$ for the number of ones in the first $j$ positions of a
word $w$ of length $l$. Its affine map is
$$
 A_w(x)=\frac{3^{J_l}x+B(w)}{2^l},\qquad
 B(w)=\sum_{0\le j<l,\ w_j=1} 2^j3^{J_l-J_j-1}.
$$
The additive term $A_w(0)$ is between zero and $(3/2)^l-1$.
The word specifies precisely one input class modulo $2^l$.
Indeed the first bit fixes the parity and each further lift
by $2^j$ changes the next input by an odd integer. Thus $B(w)$
is injective at fixed length and weight, since it determines
this input class by the affine formula.

## A divisibility consequence of equal meetings

Put $C'=|C|+3$. For sufficiently large $v$, if $k\ge1$ and
$z=T^k v\ge 2^{k+2C'}$, then
$$
                   2^k\mid\pi(v)-v.                            \tag{4}
$$
To prove this, take $1\le j\le k$, $w=T^j v$, $U=2^j w$.
Since $Tx+1\le(3/2)(x+1)$,
$$
     w+1\ge(2/3)^{k-j}(z+1),\qquad w\ge2^{j+2C'-1}.
$$
Here $w\to\infty$ and $(3/2)^j=o(w)$ uniformly as $v\to\infty$.
For bounded $k$ use $w\ge v/2^j$, and for growing $k$ use
the first bound.

The permutation maps the entire $j$-step inverse image of $w$
onto that of $w'=T^j\pi(U)$. Indeed for any $a$ use (1) on
$2a,2U$ at $j+1$ and then on $\pi(a),\pi(U)$ at $j$. Both
comparisons qualify by the bound on $U$ and $\pi(U)\sim U$.
This gives
$$
 T^j a=T^j U\quad\Longleftrightarrow\quad
 T^j\pi(a)=T^j\pi(U).
$$
The maximum of the first inverse image is $U$ by doubling,
and that of the second is $2^jw'$. Since $\max_{a\le U}\pi(a)\sim U$
and $\pi(U)\sim U$, we have $w'\sim w$ uniformly.
Compare the affine formulas from $v$ and $\pi(v)$. The additive
terms are $o(w)$, so the ratio of the two powers of three tends
to one uniformly. Hence the counts agree at every $j$ and
therefore all $k$ bits agree. This proves (4).

## Reading a forward minimum

Take $m$ counted in (2) with $b=\lfloor\log m\rfloor$ large.
Set
$$
 e_b=\sup_{u\ge2^{b-1}}|\log(\pi(u)/u)|=o(1),\qquad
 n=\left\lfloor\frac{b-2C'-4}{1+e_b}\right\rfloor .
$$
Simultaneously at every site $v=F^i m$, the first $l$ parities
under $F$ and $T$ agree for $1\le l\le n$. The first is automatic.
Given agreement for $l<n$, the log ratio of $T^l v$ and $F^l v$
has absolute value at most $le_b$. Indeed a common affine branch
cannot increase absolute log ratios and $T(F^a v)\ge m/2$.
Thus
$$
               T^l(Tv)\ge2^{b-le_b-1}\ge2^{l+2C'}.
$$
By (4), $Tv$ and $Fv$ have the same first $l$ ordinary bits.
The induction hypothesis at $Fv$ completes the next step.

In particular $T^n m\ge m2^{-ne_b}$ and the additive term
is negligible. The first $n$ bits have at least
$(\alpha-o(1))n$ ones. By the binomial estimate there are at
most $2^{(H+o(1))n}$ possible words. Each accounts for $2^{b-n}$
integers in the octave. Since $n\sim b$, summing the octaves
gives (2).

## Circular words

Fix $f,V$ as in the statement. For large integer $p$ set
$$
\begin{aligned}
 D&=\left\lceil p\max\left(p^{-1/4},
               4000\sup_{L\ge p/10} f(L)/L\right)\right\rceil,\\
 h&=\lfloor .8D\rfloor,\quad K=p-h,\quad b=K+.96D,\\
 m&=\lfloor(p-D)/\theta\rfloor,\qquad E=p-\theta m .
\end{aligned}
$$
Thus $p^{3/4}\le D=o(p)$, $E=D+O(1)$.
For a word $w$ of length $p$ and weight $m$, let
$R(w)=B(w)/2^p\bmod3^m$. We will select $2^{(H-o(1))p}$
words satisfying these three conditions.

* Every cyclic interval of length $j\le p$ containing $a$ ones
  satisfies $|\theta(a-jm/p)|\le .005D$.
* At every rotation $w$, $R(w)\ne B(v)/2^K\bmod3^m$ for
  every length-$K$ word $v$ of weight $m$.
* The residues $R$ for all rotations of all selected words
  are pairwise distinct, counting the $p$ positions separately.

For the first condition use independent bits with probability
$m/p$ of a one. A union bound on the exponential binomial tails
costs $O(p^2\exp(-cD^2/p))$ for an absolute $c>0$. Conditioning
on weight $m$ costs $O(\sqrt p)$ by Stirling. The first
condition therefore retains a proportion tending to one of
the $\binom p m=2^{(H+o(1))p}$ words.

Under this condition,
$$
 B(w)/3^m=\sum_{w_j=1}2^j3^{-1-J_j}\le p\,2^{E+.005D}.
$$
By injectivity each residue $R$ occurs for at most $2^{1.006D}$
words for all sufficiently large $p$. Thus the fraction excluded
by the second condition is at most
$$
       p\,2^{1.006D}\binom K m/\binom p m
         \le p\,2^{1.006D}(1-m/p)^h=o(1)
$$
since $.8\log(1/(1-\alpha))>1.14$.

For coincidences within one word compare rotations separated by
$d$ positions, $1\le d\le p/2$, using the shorter direction.
Moving the prefix $u$ of length $d$ to the end replaces $R$
by $A_u(R)\bmod3^m$. Indeed the two ways of applying the word
followed by $u$ agree, and the rotated full word has input
coefficient zero modulo $3^m$. If $u$ has $j>0$ ones, equality
determines $R$ uniquely by $(2^d-3^j)R=B(u)\bmod3^m$.
For an all-zero prefix equality is impossible. The last odd
term makes $R$ a unit and $0<2^d-1<3^m$.
Discard at most $p^2 2^{p/2+1.006D}$ words, negligible since
$H>1/2$. Finally select greedily, deleting after each choice
all words sharing a residue between two rotations. This costs
at most $p^2 2^{1.006D}$ words per choice and proves the claim.

## Closing the words

For each selected word with cyclic bits $a_i$, define positive
real numbers $X_i$ by
$$
         X_0=2^b,\qquad X_{i+1}=3^{a_i}2^{-1+E/p}X_i.
$$
These close at $X_p=X_0$ and $|\log X_i-b|\le.005D$.
Pick each positive integer $x_i$ close to $X_i$ with the next
$K+1$ shortcut parities prescribed by the word. For the preceding
$h$ bits $u$ with $l$ ones prescribe also
$x_i\equiv A_u(0)\bmod3^l$. The combined modulus has log
$K+1+\theta l\le K+1+.805D$. Thus the relative rounding
error can be taken $O(2^{-.14D})$.

Use the two roots
$$
                 z_i=T^K x_i,\qquad z'_i=T^K(Tx_{i-1}).
$$
Both are congruent modulo $3^m$ to $R$ of the rotation beginning
at $i-h$. For $z_i$ concatenate the past $h$ bits with the next
$K$ bits. The error in the past is multiplied by the power
of three for the next $K$ bits. For $z'_i$ the same argument
uses one extra bit at the beginning, whose effect vanishes
through the last $p$ bits modulo $3^m$.
Distinct pairs therefore have no common root.

We have $Tx_{i-1}/x_i=2^{-E/p}+O(2^{-.14D})<1$ for large $p$,
and both inputs have the same next $K$ bits. Hence $z'_i<z_i$.
By the first word condition the linear part through $K$ steps
from either input has log within $.011D$ of $b-EK/p$.
The additive term is at most $(3/2)^K$, exponentially smaller.
Since $b-EK/p=K-.04D+o(D)$, both roots lie in
$$
                        [2^{K-.06D},2^{K-.02D}].                \tag{5}
$$

Every inverse word of length $K$ at either root has fewer than
$m$ ones. Otherwise stop at the $m$th odd step going backwards
and prepend even departures to make length $K$, contradicting
the second word condition. Exchange the full $K$-step inverse
images of the roots by matching identical words. This is possible
because an odd inverse step $(2w-1)/3$ requires only one trit
and consumes it, and a doubling consumes none. All integral
inverse steps stay positive. A matched pair with $j<m$ odd
departures differs by $2^K(z_i-z'_i)/3^j$ in absolute value,
a multiple of three. Its relative change is $O(D/p)$ uniformly.
Indeed $z_i/z'_i=1+O(D/p)$ and subtracting the common additive
term before inverting the linear part preserves this estimate
by (5).

In particular the exchange sends $Tx_{i-1}$ to $x_i$.
These inputs differ at every step and all $x_i$ are distinct
by the root condition. Thus $F$ closes a primitive cycle.
All exchanged labels lie in $[2^{.3p},4^p]$ for large $p$
by (5) and the two extremal growth bounds.

## Combining all scales

Take a sufficiently large initial $p$ and successively use
$p'=p+10D(p)$. Then $p'/p\to1$ and $D(p')\le2D(p)$ by
monotonicity of the maximum in the definition of $D$.
Writing primes for the next scale, $K'-K\ge8D$. For any
two roots $z,z'$ at successive scales (5) gives
$$
                 z'+1>(3/2)^{K'-K}(z+1).
$$
This composes over all scales. No label can therefore be in
two of the exchanged fibers. Use all these transpositions and
fix every other label. This defines the required involution,
asymptotic to identity, fixing $[1,V]$ by choice of initial scale.
For every large $X$ use the last $p$ with $2^{p+2D(p)}\le X$.
Then $p\sim\log X$ and every cycle constructed at that scale
lies below $X$, giving the lower estimate in (3).

## All pairs

Compare the date-$t$ equality as we replace one ordinary
step at a time, starting at the beginning. After $k<t$ steps
of $F$, compare the two ordinary outputs of the next step
before and after applying $\pi$, leaving $s=t-k-1$ ordinary
steps. If an active exchange has $K\ge s$, its full date-$s$
equality class on either side is in the same fiber. Matching
the inverse words preserves and reflects date-$s$ equality
since the last $K-s$ letters specify the inverse path to
that date. Consequently any change of equality requires an
active $K<s$ and a common endpoint on one side.

That endpoint is at most $2^{s-.02D}$ by (5) and the bound
$Tv\le2v$. Take the initial scale large enough that
$Fv\ge v/3$ everywhere. The larger input gives the lower
bound $2^L3^{-k-1}2^{-s}$. Thus
$$
                 L\le2t-(2-\theta)(k+1)-.02D.                  \tag{6}
$$
This rules out failures through $L/2$. If there are failures
with $L\to\infty$ and $t\le L/2+f(L)$, then $t\sim L/2$
and $k=o(L)$. Using $Tv+1\le(3/2)(v+1)$ after reaching
the root bounds the endpoint plus one by
$(3/2)^{s-K}(2^{K-.02D}+1)$. This subtracts another
$(2-\theta)(s-K)$ from the right side of (6) up to $O(1)$.
Hence $s-K=o(L)$ and $p\sim L/2$. But then $2f(L)\le .002D$
by the choice of $D$, contradicting (6).
This proves (1) in the required range and completes (3) by (2).
