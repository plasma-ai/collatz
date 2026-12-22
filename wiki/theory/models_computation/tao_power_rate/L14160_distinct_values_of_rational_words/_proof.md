---
name: theory/models_computation/tao_power_rate/L14160_distinct_values_of_rational_words/_proof
desc: |
  Separate words with a large homogeneous term by their
  counts. For a small term compare paths with a common
  random input. Sum failures of agreement in order of
  adjusted count and apply the fair binomial estimates.
tags: []
sources: []
created: 2026-12-22T05:53:13Z
updated: 2026-12-22T05:53:13Z
---

# theory/models_computation/tao_power_rate/L14160_distinct_values_of_rational_words/_proof

***

For [[theory/models_computation/tao_power_rate/L14160_distinct_values_of_rational_words/_index|L14160]]
we derive the distinct count by the argument of
`word_value_bounds` in `paper/parts/p02_two_starts/word_values.tex`.
We use the upper bound for two paths with a common random input
and the normal and point estimates for a fair binomial count.

## Words and offsets

On integers use $T(2x)=x$, $T(2x+1)=3x+2$. Write $w_t(x)$
for the parities of $T^i x$ at $0\le i<t$ and $J_t(x)$ for
their sum. On changing $x$ to $x+2^t u$ with $u\in\mathbb Z$,
the change at time $i\le t$ is $2^{t-i}3^{J_i(x)}u$. Indeed
this is even for $i<t$, so the common branch multiplies it by
$1/2$ or $3/2$. Thus $w_t$ depends only on the residue modulo
$2^t$. The two lifts from modulus $2^t$ to modulus $2^{t+1}$
give opposite parities at time $t$ by taking $u=1$. Induction
from the empty word gives a bijection between residues and
words.

For a free word $w$ of length $t$ with $q$ ones set
$$
 U(w)=2^{-t}N(w),\qquad G(w)=|b|3^q2^{-t}.
$$
Each one adds $1/2$, multiplied by the slopes
of the later letters. Summing gives $w(b)=3^q2^{-t}b+U(w)$
with the numerator on the card. For $w=w_t(x)$ integrality
gives $x\equiv-3^{-q}N(w)\pmod{2^t}$. Thus at fixed $t,q$
the offset determines the word. These are the integer cases
of `lemma_parity_bijection` and `lem_word_numerator` in
`paper/parts/front_matter/conventions_and_engines.tex`.

Let $W_t$ consist of the first $t$ independent fair bits.
As in `word_value_offset`, the last bit $e$ gives
$2U(W_{t+1})=3^e U(W_t)+e$. By subadditivity of the square
root and independence,
$$
 \mathbb E\sqrt{U(W_{t+1})}
 \le\frac{1+\sqrt3}{2\sqrt2}\,\mathbb E\sqrt{U(W_t)}
      +\frac1{2\sqrt2}.
$$
The coefficient is less than one and $U(W_0)=0$, so these
expectations are bounded by an absolute constant.

## Large homogeneous terms

Write $G_t=G(W_t)$. For $D\ge1$ discard words with
$U(W_n)>D/4$, a fraction $O(D^{-1/2})$ by the preceding bound.
Among those left, any word with $G_n>D$ has a different value
from every other remaining word. At equal counts this follows
from the offset. At unequal counts the homogeneous terms have
the same sign and their magnitudes differ by a factor of at
least three. Their difference in absolute value exceeds $2D/3$,
while the offsets differ by at most $D/4$. This works for both
signs, and no such word exists at zero. Counting these distinct
values gives
$$
 \rho_n(b)\ge\Pr(G_n>D)-O(D^{-1/2}).
$$

## Small homogeneous terms

Fix an integer $1\le d\le n$ and put $\ell=n-d$. Let $\mathcal B$
consist of the final values attained by words whose prefix of
length $\ell$ has $G\le1$. We show that
$$
 2^{-n}\#\mathcal B\ll d^{-1/2}.
$$
Choose one such word for each value in $\mathcal B$. Take $X$
uniform on $\{0,\ldots,2^n-1\}$. For any positive integer $M$
use the starts and adjusted counts
$$
 X_i=b+3^i(X-b),\qquad p_i(t)=i+J_t(X_i),\qquad 0\le i<M .
$$
Each $X_i$ is uniform modulo $2^n$ by its odd slope. Write
$w_{i,t}=w_t(X_i)$. The affine formula gives
$$
 T^tX_i=w_{i,t}(b)+3^{p_i(t)}2^{-t}(X-b).
$$
Keep the indices with $G(w_{i,\ell})\le1$. Let $Q$ count
distinct pairs $(p_i(n),T^nX_i)$ among them. Each occurrence
of a chosen word contributes a different pair. Indeed the pair
and $X$ recover the value at $b$, which fixes the chosen word.
Repeating that word at different indices gives different
adjusted counts. Each index has a uniform word, so
$$
 \mathbb E Q\ge M2^{-n}\#\mathcal B.
$$

## Neighboring counts

We need only the upper bound of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]],
the integer case of `eng_pair_lemma` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`,
equation `two_paths_common_bits_upper`. For integers $a\ge0$,
$I\in\mathbb Z$, $(a,I)\ne(0,0)$, let $z$ be uniform on a
block of $2^d$ consecutive integers where $z$ and $y=3^az+I$
are positive. Then
$$
 \Pr\bigl((T^dz,J_d(z))\ne(T^dy,a+J_d(y))\bigr)
 \ll\frac{1+a+\sqrt{\ln(2+|I|/(1+3^a))}}{\sqrt d}.
$$
For $(a,I)=(0,0)$ the probability is zero. The same bound
holds for any $z$ uniform modulo $2^d$, even for signed starts.
Replacing $z$ by $z+2^d u$ preserves both words and changes
the final sites by $3^{J_d(z)}u$ and $3^{a+J_d(y)}u$.
If the counts agree after adjustment the increments agree.
Otherwise the test already fails. Thus we may lift each residue
to its representative in a block far enough to the right for
both starts to be positive.

Condition on $X\bmod 2^\ell$. This fixes all length $\ell$
prefixes and the kept indices. Order these indices by
$p_i(\ell)$, breaking ties by $i$. For neighbors $i,i'$ set
$$
 a=p_{i'}(\ell)-p_i(\ell),\qquad z=T^\ell X_i,\qquad y=T^\ell X_{i'}.
$$
The common term cancels in
$$
 I=y-3^az=w_{i',\ell}(b)-3^aw_{i,\ell}(b).
$$
The left expression is integral and the right is fixed by the
conditioning. Write $U_i=U(w_{i,\ell})$. The restriction on
the two prefixes gives
$$
 |I|/(1+3^a)\le 1+U_i+U_{i'} .
$$
The unread quotient $\lfloor X/2^\ell\rfloor$ is uniform on
$\{0,\ldots,2^d-1\}$, and $z$ is affine in this quotient
with odd slope $3^{p_i(\ell)}$. Thus $z$ is conditionally
uniform modulo $2^d$. The final pairs agree exactly when
$(T^dz,J_d(z))=(T^dy,a+J_d(y))$. Thus the conditional
probability $P$ of failure satisfies
$$
 P\ll\frac{1+a+\sqrt{\ln(3+U_i+U_{i'})}}{\sqrt d}
   \ll\frac{1+a+\sqrt{U_i}+\sqrt{U_{i'}}}{\sqrt d}.
$$

The number $Q$ is at most one plus the number of failed
neighbor comparisons, even if the list is empty. The gaps
$a$ sum to at most $M-1+\ell$ since $0\le p_i(\ell)\le M-1+\ell$.
Each index has at most two neighbors. Bound the sum of the offset
terms by twice the sum over all $M$ indices before taking
expectations. Their individual uniform laws and the square
root bound give
$$
 M2^{-n}\#\mathcal B\le\mathbb E Q\le1+O((M+\ell)/\sqrt d).
$$
This includes $\ell=0$ with all offsets zero. Divide by $M$
and let $M\to\infty$ for fixed $b,n,d$ to obtain the bound
on $\mathcal B$.

## The transition

Each letter multiplies $G$ by at least $1/2$. Thus $G_n\le2^{-d}$
implies $G_\ell\le1$, so the corresponding values are in
$\mathcal B$. Count the other words individually for the upper
bound and take $D=n^2$ in the lower bound. This gives
$$
 \Pr(G_n>n^2)-O(n^{-1})\le\rho_n(b)
   \le\Pr(G_n>2^{-d})+O(d^{-1/2}).
$$
For $b=0$ both probabilities vanish and $d=n$ gives
$0\le\rho_n(0)\ll n^{-1/2}$.

For $b\ne0$ let $J$ count the ones in $W_n$. We use
`lem_binomial_estimates` (ii) in
`paper/parts/p07_machinery/probability_and_analysis.tex`.
For $J$ binomial with parameters $n,1/2$, $n\ge1$,
$$
 \max_j\Pr(J=j)\ll n^{-1/2},\qquad
 \sup_s\left|\Pr\left(\frac{2J-n}{\sqrt n}\le s\right)
               -\Phi(s)\right|\ll n^{-1/2}.
$$
Since
$$
 \log_2 G_n=\log_2|b|-\gamma n+\theta(J-n/2),
$$
symmetry under $J\mapsto n-J$ gives
$\Pr(G_n\ge1)=F_n(b)+O(n^{-1/2})$, including equality.
Both probabilities in the bounds for $\rho_n(b)$ differ
from $\Pr(G_n\ge1)$ by at most the mass of
$2^{-d}<G_n\le n^2$. This interval contains
$O(d+\log_2(2n))$ possible counts, since successive values
of $\log_2 G_n$ are spaced by $\theta$. Hence
$$
 |\rho_n(b)-F_n(b)|
   \ll d^{-1/2}+\frac{d+\log_2(2n)}{\sqrt n}.
$$
Taking $d=\lceil n^{1/3}\rceil$ proves the uniform bound.
