---
name: theory/models_computation/tao_power_rate/L14142_relative_counts_past_the_free_parities/_proof
desc: |
  Sum absolute errors over the final count of a biased prefix
  and the surviving suffixes. A separation bound turns the
  ballot inequalities into both tests on orbit size.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

***

For [[theory/models_computation/tao_power_rate/L14142_relative_counts_past_the_free_parities/_index|L14142]]
we derive the needed case of `prop_stop_parity_test` and the
comparison in `lem_stop_size_parity` in
`paper/parts/p03_long_parity_words/stopping_times_sharp.tex`.
Put $\lambda=\log_3 2$ and $v=\log_2 X$. Write $J_j(x)$
for the number of odd departures at times
$0,\ldots,j-1$ and $J_j(w)$ for the number of ones in a word's
first $j$ positions. Call a word passing if $J_j\ge\lambda j$
for each positive prefix length. Set
$$
 \eta=1+\lambda\log_2\lambda+(1-\lambda)\log_2(1-\lambda),
 \qquad r=(1-\lambda)/\lambda<1 .
$$

## A block of consecutive starts

Take a block $[x_0,x_0+2^m)$ with integral $x_0,m\ge1$.
By `lemma_parity_bijection` in
`paper/parts/front_matter/conventions_and_engines.tex` the
length $m$ words occur once each. Indeed the two lifts of
a residue modulo $2^j$ agree through $j$ letters and their
images at time $j$ differ by the odd number $3^{J_j}$.
Thus for $n\le m$ the fraction passing through $n$ is $q_n$.

Take $n=m+\ell$, $0<\ell\le b_0m$, using $b_0=b(1,3)$ from
`thm_cont_profile` in
`paper/parts/p03_long_parity_words/ballot_continuations.tex`.
Give the first $m$ letters independent bias $\lambda$, writing
$P_\lambda$ for the resulting law on the block and $P$ for
the uniform law. Let $B_k$ require a passing first word ending
at count $k$, and $W$ denote the next $\ell$ letters.

Apply `ballot_continuations_profiles` to $B_k$ with $K=c=0$,
all $m$ letters random and disjoint pairs $(0,1),(2,3),\ldots$
contained in the prefix. Every three successive positions contain a pair
start. Use the single residue of $T^mx$ specified by $W=w$
and the full interval of index fractions, of length
$1\ge2^{\ell-b_0m}$. Summing the absolute bounds over profiles
with exponent $A+4$ gives
$$
 P_\lambda(B_k,W=w)
   =2^{-\ell}\big(P_\lambda(B_k)+O_A(m^{-A-4})\big).
$$
This estimate holds however small $P_\lambda(B_k)$ is.

Retain the pairs with $k\ge\lceil\lambda m\rceil$ and
$k+J_i(w)\ge\lambda(m+i)$ for $1\le i\le\ell$.
Multiply by $R_k=2^{-m}/(\lambda^k(1-\lambda)^{m-k})$
to restore $P$. The main terms $2^{-\ell}P(B_k)$ sum to
$q_n$ by the independent fair word calculation. With
$p(w)=\lambda^{J_\ell(w)}(1-\lambda)^{\ell-J_\ell(w)}$,
the multiplier on the error satisfies
$$
 2^{-\ell}R_k=2^{-\eta n}r^{k+J_\ell(w)-\lambda n}p(w)
             \le 2^{-\eta n}p(w).
$$
For each of at most $m+1$ counts the retained weights $p(w)$
sum to at most one. Thus the total error is
$O_A(2^{-\eta n}m^{-A-3})$. By `lem_ballot_words` (2),
$q_n\gg n^{-3/2}2^{-\eta n}$ for $n\ge1$. This bound uses
rotation on the slice of $\lceil\lambda n\rceil$ ones.
Since $n\le(1+b_0)m$, the relative error is $O_A(m^{-A})$.

## A real cutoff

Put $L=\lfloor v\rfloor$, $b=\min(1/10,b_0/4)$ and
$m=\lfloor(1-b)L\rfloor$. Since $(1+b_0)(1-b)>1+b$,
eventually $(1+b)v\le(1+b_0)m$. Use full blocks of size
$2^m$ and extend the remainder to another full block. It
contributes at most $O(2^m q_n)$ passing starts. Rounding
$X$ down changes the predicted count by at most $q_n$.
Thus the passing count is $Xq_n(1+O_A(v^{-A}))$ since
$2^m/X\le 2^{-bL}$ and $m\asymp v$.

## The two size tests

For $j\ge1$, passing requires $3^{J_j(x)}>2^j$ since the
powers cannot be equal. The nonnegative affine offset in
`def_state_offset_correction` in the conventions file gives
$T^jx>x$. Conversely take $x\ge2^{L/2}$ with $T^ix\ge x$
through $n\le(1+b)v\le2L$ for large $L$. The multiplicative
correction to $3^{J_j(x)}2^{-j}$ in $T^jx/x$ is a product
of at most $2L$ factors $1+1/(3T^ix)$, hence
$1+O(L2^{-L/2})$. A failure at $j$ with $k=J_j(x)$ forces
$$
 2^{-j}\le 1-3^k2^{-j}\ll L2^{-L/2}.
$$

On any sequence of such failures with $L\to\infty$ we have
$j\to\infty$. For the integral vector $(2^j,3^k)$ use the
forms $z_1-z_2,z_2$ at infinity and the coordinates at
two and three. These are fixed bases, and the product of
their absolute values is $1-3^k2^{-j}$. The valuations
at two differ by $j$, excluding every recurring nonzero
rational relation. The maximum coordinate is at most $2^{2L}$.
Hence `eng_separation` (a),(b), proved from the finite-place
Subspace Theorem in `paper/parts/p07_machinery/separation_lemmas.tex`,
gives a lower bound $2^{-o(L)}$, a contradiction.

Both counts therefore differ from the passing count by at
most $2^{L/2}$. Since $1/2<\lambda<2/3$, binary entropy at
$\lambda$ exceeds $\log_2 3-2/3>5/6$, so $(1+b)\eta<1/2$.
For $n\ge1$ the lower bound
$Xq_n\gg v^{-3/2}X^{1-(1+b)\eta}$ absorbs this loss within
the relative error claimed. For $n=0$ both proportions are
$\lfloor X\rfloor/X=1+O(X^{-1})$.
