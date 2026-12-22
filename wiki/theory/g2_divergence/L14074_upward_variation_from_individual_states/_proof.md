---
name: theory/g2_divergence/L14074_upward_variation_from_individual_states/_proof
desc: |
  Choose the odd parent whenever possible. Compare the two
  clipped sums and decode the past from ternary digits.
tags: []
sources: []
created: 2026-12-17T19:45:00Z
updated: 2026-12-17T19:45:00Z
---

# theory/g2_divergence/L14074_upward_variation_from_individual_states/_proof

***

We prove the [[theory/g2_divergence/L14074_upward_variation_from_individual_states/_index|variation comparison and equivalences]].

## Maximal histories

Use the notation of the statement. Summing
$w_{i-1}-a=s_i-s_{i-1}+u_i-l_i$ over an interval shows that
its score is at most the upper loss there. Conversely, between
successive visits of the buffer to zero, keep the interval up
to and including the last positive upper loss if there is one.
Do the same for the unfinished part. Each kept interval starts
with buffer zero, ends with buffer one and has no lower loss.
Its score equals the upper loss there. This proves the formula
for $P$.

First take suprema for $S,W$, allowing the value zero. Write
$[z]=\min(1,\max(0,z))$. The recursion is
$$
 p(y)=\begin{cases}(2y-1)/3&y\equiv2\pmod3,\\
                    2y&\text{otherwise},\end{cases}
 \quad v=S(p(y))+(p(y)\bmod2)-a,\quad
 S(y)=[v],\quad W(y)=(v-1)_+ .
$$
An odd parent's raw value is at least $r$, an even parent's
at most $r$. Both output functions are continuous and increasing
in the weak sense. Thus the same choice maximizes both. Starting
from zero after taking $h$ parents and playing forward gives the
maxima at depth $h$. This procedure depends only on $y\bmod3^h$
since each odd parent costs one trit and doubling costs none.

For exact $S(y)$ put $m=\lceil\log_2(3y)\rceil$, $h=2m+1$.
Take $y_i=p^i(y)$ and play the $h$ steps from $y_h$ to $y$.
The image of the initial buffer interval $[0,1]$ contains $S(y)$.
If the image is a point we are done. Otherwise throughout the
pass the two extreme buffers stay distinct, so the lower one
never clips above and the upper one never clips below. Every
contiguous sum of increments is then strictly between $-1$ and
one, by comparison with the changes in the two buffers.

Write $e_i=J_i-ai$ where $J_i$ counts odd steps from $y_i$ to $y$,
including $e_0=0$. The range of the $e_i$ is less than one, so
$J_i=\lfloor ia+z\rfloor$ for $z=\max e_i\in[0,1)$.
The reverse word therefore has at most $m+1$ factors of length
$m$, since varying the initial phase gives just $m$ floor
breakpoints. Reversing preserves this count. Also
$y\ge3^{e_i}y_i$ implies $0<y_i<3y\le2^m$.
Among $y_m,\ldots,y_h$ two have equal forward words of length
$m$. Equal words imply equality modulo $2^m$ by subtraction
of the affine iterates, hence equality of these two states.
Advancing by the smaller index gives $y_d=y$ for their index
difference $d>0$.

On this final lap $e_d<0$ since a positive cycle has a positive
affine correction. The buffer map $f$ of the lap is translation
by $e_d$ clipped to $[f(0),f(1)]$, by composition of clipped
translations. Its only fixed point is $f(0)$, so $S(y)=f(0)$
by the recursion. The entire interval $[0,S(y)]$ maps to $S(y)$.
The first $h-d$ steps from zero start the final lap with buffer
at most $S(y)$, proving exactness also in this case.
To compute $W(y)$ use the same procedure for $S(p(y))$ and append
the last step. This proves attainment and the parent step bound.

## Sharp bounds

For $y=Tx$, $w=x\bmod2$, define
$$
 H(x)=S(y)+W(y)-S(x)-w+a.
$$
We claim
$$
            0\le cH(x)\le (a-w-S(x))_+.                      \tag{2}
$$
For $x=p(y)$ this follows since $H$ itself equals the right side.
Otherwise $x=2y$, $q=(2y-1)/3$ is the odd parent and
$H(x)=1+S(q)-S(x)$. Here $x\equiv1\bmod3$ has only an even
parent, so $S(x)\le r$. If $q\not\equiv2\bmod3$, also $S(q)\le r$,
and $c(1+r-z)\le a-z$ for $0\le z\le r$ by equality at $r$.
Otherwise $y\equiv8\bmod9$ and $4y\equiv5\bmod9$.
The odd parent of $4y$ is divisible by three, with buffer zero
since it has only even ancestors. Thus $S(4y)=r$, $S(x)=0$ and
$cH(x)\le2c<a$ since $a<2/3$.

Every actual $u_i$ is at most $W(x_i)$ and $d_i=S(x_i)-s_i\ge0$.
By (2), $cH(x_{i-1})\le l_i$. Consequently
$$
 Q-P=S(x_0)-d_N+\sum_{i<N} H(x_i)-L
     \le 1+(1/c-1)L.
$$
This proves (1) since $1-c=2r$.

For the equality words in the statement, each specified parity
word determines one binary class, as adding $2^i$ preserves the
first $i$ parities and toggles the next. The extra condition
modulo 27 is compatible. Every $u\equiv-1\bmod27$ has $S(u)=1$
by three odd parents and $3r>1$. Each triple of ones starts at
$-1\bmod3$ and ends at $z\equiv-1\bmod81$ since
$Tx+1=3(x+1)/2$ for odd $x$. When two zeros follow put
$y=z/4$ and $q=(2y-1)/3$. Then $y\equiv-1\bmod3$,
$2q=(z-2)/3\equiv-1\bmod27$ and $q\equiv2y\equiv1\bmod3$.
Thus $S(q)=S(2y)=r$. The actual buffer reaches one after
each triple and zero after the two zeros. Only the second
zero contributes to $H$ and the lower loss, giving one and $c$
respectively. Since $S(x_0)=1$ and $d_N=0$, we obtain
$L=Rc$ and $Q-P=1+2rR$. This forces the additive constant at
$R=0$ and the coefficient of $L$ as $R$ grows. Arbitrarily long
all-odd segments have $L=0$, $P$ unbounded and $P\le Q\le P+1$,
so both coefficients of $P$ are sharp.

## From losses to counts

Assume now that the positive states are distinct and $x_0$ is
fixed. The product identity gives
$$
 P-L+s_N=\log_3(x_N/x_0)-
 \sum_{i<N:w_i=1}\log_3(1+1/(3x_i)).
$$
The last sum is $O(\log(2N))$ by comparison with the harmonic
sum. Hence $L\le P+O_{x_0}(\log(2N))$ and (1) proves the first
two conditions equivalent.

A positive $W$ forces $S=1$. For consecutive such dates $i<j$
we have
$$
 \|(j-i)a\|_{\mathbb R/\mathbb Z}
 \le \sum_{t=i+1}^j \big(W(x_t)+H(x_{t-1})\big)
$$
by telescoping the definition of $H$. Thus for each integer $q\ge1$
$$
 F\le1+\frac{N}{q+1}
       +\frac{Q+L/c}{\min_{1\le k\le q}\|ka\|_{\mathbb R/\mathbb Z}}.
$$
The denominator is positive by irrationality. If $P=o(N)$,
divide by $N$ and take the upper limit first with $q$ fixed,
then let $q$ grow. Conversely $Q\le rF$.

Let $A$ be the maximum in condition 4. Fix an integer $M\ge1$
and let $\epsilon_M=\min_{1\le h\le M}(\lceil ah\rceil-ah)>0$.
An interval of length $h$ violates the ceiling if $J>\lceil ah\rceil$.
Let $B_M$ be the largest disjoint count of such intervals with
$h\le M$. Then
$$
 P\le N/M+M B_M,\qquad
 B_M\le A+O_M(1),\qquad A\le N/M+P/\epsilon_M+O_M(1).
$$
Indeed split each scoring interval into pieces of length $M$ and
a possible remainder. A piece contributes $J-ah$ below one unless
it violates the ceiling. Subtracting one per scoring interval
leaves at most its length divided by $M$ plus $M$ per violation.
A violation has multiplier above three and more than triples the state.
Only boundedly many start before $M^{7/2}$. Conversely at most
$N/M$ selected intervals have length above $M$. One of length at most $M$
violating the ceiling pays at least $\epsilon_M$ in $P$. Without
a violation its multiplier is strictly below three, so tripling
requires a bounded starting state by the finitely many affine
formulas. Distinctness bounds this count. As before let $M$ grow
after taking the upper limit. This proves the fourth equivalence.

## Rotation and joint residues

Assume $P=o(N)$. By (1) and (2) the total error in
$$
 S(x_{i+1})=S(x_i)+w_i-a+H(x_i)-W(x_{i+1})
$$
is $o(N)$ in absolute sum. Thus $S(x_i)$ is uniformly distributed
on the circle along these deadlines. Indeed the average at each
nonzero integer Fourier frequency $d$ is unchanged up to $o(1)$
when multiplied by $\exp(-2\pi\mathrm i da)$, by shifting one
step and using the Lipschitz bound for the exponential. This
factor differs from one, so the average tends to zero.

For a fixed window length $f$ and fixed $\epsilon>0$, all but
$o(N)$ windows have total absolute error below $\epsilon$, by
counting each term at most $f$ times. Unless $S(x_i)$ lies within
$\epsilon$ on the circle of some $\{ja\}$, $0\le j\le f$, the
first $j$ parities from $i$ have sum $\lceil ja-S(x_i)\rceil$
for every $j\le f$, since the buffer stays in $[0,1]$. Letting
$\epsilon$ decrease gives the word law with uniform phase.
In particular the past $b=\lceil\ell/a\rceil$ bits give the
support in condition 5, ignoring $O(b)$ boundary dates.

Fix $k\ge0$ and take $b$ past bits and $k$ future bits. On such
rotation words there is no $00$ and at least $\ell$ past ones.
The ternary residue recovers the last $\ell$ odd positions.
Indeed at a current site $y$ the preceding odd departure was
$g=1$ or $2$ steps earlier. Exactly one choice has
$2^g y\equiv1\bmod3$, and $(2^g y-1)/3$ recovers the preceding
odd site at the cost of one trit. Conversely these positions
fix the residue by composing the branches from the earliest one.

These positions are equivalent to the last $b-1$ past bits.
Since $\ell-1<(b-1)a<\ell$, those bits have either $\ell-1$
or $\ell$ ones. In the first case the dropped bit must be one.
In the second it cannot affect the last $\ell$ positions.
Conversely all ones of the shortened past are on this list.
The binary class is equivalent to the next $k$ bits by parity
lifting, also for $k=0$. Thus the joint class corresponds
bijectively to the shortened word of length $D-1=b-1+k$.
Every such rotation word has a left extension by translating
an interior phase back one step, avoiding finitely many cuts.
The $D$ phase intervals give different words since crossing any
interior breakpoint changes a prefix count monotonically.
Their lengths give the claimed masses.

## Ternary support alone suffices

Assume condition 5. For fixed $M\ge1$, take $\ell=M$ so
$b\ge M+1$. On each class in $\mathcal R_M$, the depth $M$
greedy computation from zero gives last upper loss zero.
Indeed realize the defining length $b$ word by parity lifting.
Its last $M$ steps use greedy parents. An odd step always does,
and each even step there follows an odd step. Its endpoint $y$
therefore satisfies $4y\equiv1\bmod3$ and has no odd parent.
Every subinterval of the word has odd count at most the ceiling
at its length, by subtraction of prefix counts. The score formula
gives zero loss. The computation uses only these $M$ trits.

Every violating interval of length at most $M$, played from zero,
has a positive upper loss at some step. Prepend enough even
parents to make the history through that step have length $M$.
Its last upper loss is positive, so the maximal loss at that depth
is positive too. The endpoint must lie outside $\mathcal R_M$.
Disjoint intervals supply different dates. Thus $B_M=o(N)$ for
every fixed $M$. The bound for $P$ proves condition 1.
