---
name: theory/models_computation/tao_power_rate/L13854_delayed_binary_reading/_proof
desc: |
  Use uniform digits on selected blocks. For two
  residues with equal low bits, compare their
  difference with the span of the digit differences.
  The binary cost of the delay cancels at infinity.
tags: []
sources: []
created: 2026-12-13T23:54:25Z
updated: 2026-12-13T23:54:25Z
---

# theory/models_computation/tao_power_rate/L13854_delayed_binary_reading/_proof

[[theory/models_computation/tao_power_rate/L13854_delayed_binary_reading/_index|..]]

***

Use the notation of the statement. We apply the
[[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_index|block replacement inequality]]
and the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
with a fixed number $K$ of blocks. Write $\theta=\log 3$.

## 1. Reducing the modulus

Write $D_0$ for the relative entropy in the statement.
An event of product probability at most $2^{-cn}$
has probability at most $(D_0+1)/(cn)$ under the
word law, by passing to its indicator. Apply this
to binomial tails at each fixed positive tolerance
on $m/n$. This gives $\mathbb E|m-pn|=o(n)$.
Expanding the relative entropy now gives
$H(W)=hn+o(n)$. This and the number of possible
readings give the upper bound.

Put $Q_0=3^m M$ and $Z_0=[2^{-n-u}v P]_{Q_0}$. Then
$$
         Z=F Z_0+[b_m]_{Q_0}+kQ_0,\qquad -F\le k<E .
$$
The congruence holds modulo $Q_0$ and the bounds
follow from the ranges of the representatives.
Given $m,k$, the low $L$ bits of $Z$ determine those
of $Z_0$ since $F$ is odd. These two labels cost at
most $\log(n+1)+\log(E+F)=o(n)$ bits. It suffices
to prove the lower bound for $Z_0$.

## 2. Selecting digits

At each count use the function
$$
            f(x)=\bigl[ [2^{-n-u}v x]_{Q_0} \bigr]_{2^L}.
$$
For a fixed translation of $x$ the inner residue changes
by a known amount with at most one wrap. Thus $f(x)$
leaves at most two choices for the translated reading.
Apply [[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_index|L13839 (2)]]
to the word law with probability $\lambda=h/a$.
This is the allowed endpoint since $a\ge1$.

Divide the word into $K$ consecutive blocks of lengths
differing by at most one. Number them from the end.
Write $d_i,m_i$ for length and count and $s_i,r_i$
for their partial sums with $s_0=r_0=0$. The
coefficient of block $i$ in $P$ is $2^{n-s_i}3^{r_{i-1}}$.
Let $I$ include each block with probability $\lambda$,
with all choices independent of each other and of
the word. Given the counts and $I$, take independent
uniform integers $B_i$ in $[0,3^{m_i})$ for $i\in I$
and set all others to zero.
The replacement gives
$$
 \begin{aligned}
 z&=\left[v\sum_i 2^{-u-s_i}3^{r_{i-1}}B_i\right]_{Q_0},\\
 H([Z_0]_{2^L})&\ge H([z]_{2^L}\mid (m_i)_i,I)-o_K(n).
 \end{aligned}                                                \tag{2}
$$
Here $o_K$ takes $n$ to infinity for fixed $K$.

Put $c(J)=\theta\sum_{i\in J}m_i$. Fix $\epsilon>0$.
If $L\ge\epsilon n$, remove indices from $I$ in a
fixed order until the remaining set $J$ satisfies
$c(J)\le L-\epsilon n$. Otherwise take $J$ empty.
In either case
$$
       c(J)\ge\min(c(I),L)-\epsilon n-\theta\lceil n/K\rceil .
$$
Give also the digits on $I\setminus J$ in (2).
The remaining list has entropy $c(J)$ at these data.
We show that the reading determines this list for all
sufficiently large $n$.

## 3. Comparing two lists

Take two different lists with the same reading and
the same given data. Put
$$
 \begin{aligned}
 D&=z-z',\qquad Y=D/v,\qquad
 X_i=2^{-u-s_i}3^{r_{i-1}}(B_i-B_i')\quad(i\in J),\\
 R&=Y-\sum_{i\in J} X_i\in 2^{-n-u}(Q_0/v)\mathbb Z .
 \end{aligned}
$$
The membership follows by clearing the powers of
two in the congruence. If $D=0$, reduce the congruence
modulo $3^{r_i}$ at the first differing index $i$.
All later terms vanish there. Since $3\nmid v$,
$3^{m_i}$ divides $B_i-B_i'$, impossible. Thus
$0<|D|<Q_0$, and equality of the low bits gives
$|Y|_2\le 2^{-L}$.

Suppose such collisions occur for infinitely many
$n$. Keep $J$ fixed and choose a rational subspace
of least dimension containing infinitely many of
the vectors $(Y,(X_i)_{i\in J})$. Restrict to those
vectors and regard the coordinates as forms on that
space. Choose a basis $(X_i)_{i\in A}$ of the span
of the $X_i$. Use $|q|_q=q^{-1}$ at finite primes.
For each digit difference,
$$
  |X_i|_2\le 2^{u+s_i},\qquad
  |X_i|\prod_{q\in\mathcal P}|X_i|_q
                    \le 2^{-u-s_i}3^{m_i}.
$$
Indeed the factor $3^{r_{i-1}}$ cancels at three.
The extra division by $2^u$ thus pays for its full
cost at two whenever the same digit is used everywhere.

**If $Y$ is outside the span**, use the chosen digits
at every place. Complete them by $Y$ at infinity and
two, and by $R$ at all primes in $\mathcal P$. These
are bases since $R-Y$ is in the span. The product of
the absolute values over all these forms and places
is at most
$$
  2^{c(A)}\frac{|D|}{v}\,2^{-L}\frac{v}{Q_0}
       =2^{c(A)-L}\frac{|D|}{Q_0}\le 2^{-\epsilon n}.          \tag{3}
$$
Here $\prod_{q\in\mathcal P}|R|_q\le v/Q_0$ by the
displayed membership. Since $A\subseteq J$, the
factor $2^{c(A)}/Q_0$ saves all of $M$ and at least
$\sum_{i\notin J}m_i$ powers of three.
In dimension $d$ exactly $d-1$ digits contribute the
opposite powers of two.

**If $Y$ belongs to the span**, the chosen digits
already form a basis. At two replace one $X_j$ by
$Y$, choosing a nonzero coefficient of $Y$ in this
basis. This is possible since $Y$ is a nonzero form.
Keep the basis elsewhere. For the omitted factor
at two we still have the full saving $2^{-u-s_j}$
from the other places. The product is at most
$$
                  2^{c(A)-L-u-s_j}\le 2^{-\epsilon n}.        \tag{4}
$$

Use a fixed coordinate basis on the rational subspace
as parameters. Multiply the parameters by $2^{n+u}v$
to obtain integer vectors of sup norm at most $2^{Cn}$
for a fixed $C>0$. This leaves the product unchanged
since all prime factors of the scalar occur among
the places. The forms are fixed and rational. In
particular the variable multiplier enters only through
the coordinates. Either bound is at most the sup norm
to the power $-\epsilon/C$. The Subspace Theorem
gives a proper rational subspace containing infinitely
many terms, contrary to minimality. In dimension one
the product formula gives a fixed positive lower bound.
This proves the asserted recovery.

## 4. Averaging

Conditional on the counts, $c(I)$ has mean
$\lambda\theta m$ and variance at most
$\theta^2\sum_i m_i^2\le\theta^2 n\lceil n/K\rceil$.
Since $\lambda a=h$, Section 1 gives
$$
             \mathbb E|c(I)-hn|=O(n/\sqrt K)+o_K(n).
$$
Consequently (2) and recovery after giving the omitted
digits yield
$$
 H([Z_0]_{2^L})\ge\mathbb E c(J)-o_K(n)
       \ge\min(L,hn)-\epsilon n-O(n/\sqrt K)-o_K(n).
$$
Let $n$ tend to infinity first, then $K$ to infinity
and $\epsilon$ to zero. Section 1 gives (1).
