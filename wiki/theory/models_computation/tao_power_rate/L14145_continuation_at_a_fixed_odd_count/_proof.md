---
name: theory/models_computation/tao_power_rate/L14145_continuation_at_a_fixed_odd_count/_proof
desc: |
  Choose a bias whose mean is within one of the required count.
  Use the two-sided count of continuations on the progression
  and divide by the size of the whole slice.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

***

For [[theory/models_computation/tao_power_rate/L14145_continuation_at_a_fixed_odd_count/_index|L14145]]
we use `thm_rate_every` in
`paper/parts/p03_long_parity_words/stopping_times_rates.tex`
and derive part (3) of `thm_rate_e3_clauses23` there.
Write $\theta=\log_2 3$, $\lambda=1/\theta$, $d=28/87$ and
$H_2(p)=-p\log_2p-(1-p)\log_2(1-p)$.

## Counting on the progression

Fix $K_0\ge0$. For $m,x_0\ge1$ and $0\le K\le K_0$ integral,
put $x=x_0+3^Ku$ for integers $0\le u<2^m$.
By `lemma_parity_bijection` in
`paper/parts/front_matter/conventions_and_engines.tex` each
word of length $m$ occurs once. Indeed adding $2^j$ to $u$
preserves the first $j$ letters and changes $T^jx$ by the odd
integer $3^{K+J_j}$. Thus the two lifts to the next modulus
give the two possible next letters. This proves the odd-step
version of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras's parity correspondence]].

For any $\alpha\in[1/2,\lambda]$ and integer $k$ with
$|k-\alpha m|\le1$, write $A(k,w)$ for the number of indices
with $J_m(x)=k$ and $w_\ell(T^mx)=w$. Then `thm_rate_every` gives
$$
 \log_2 A(k,w)=mH_2(\alpha)-\ell+o(m)
$$
uniformly for these progressions and every word of integer
length $0\le\ell\le dm$. The error depends only on $K_0$.

## Why the length and step restrictions matter

For the upper bound, prescribing $w$ leaves $m$ random
letters. Since $K\le K_0m$, take $c=K_0$ in `prop_rate_upper`.
At bias $\alpha$ and $M=m$ this proposition
bounds the probability of the required zero high bits of the
index by $2^{-\ell+o(m)}$ for $0<\ell\le dm$. Its range uses
$2/(174/143)-1=56/87=2d$ from `lem_rate_replace` and the
finite bound `stopping_times_rates_certificate` checked in
`paper/checks/check_rates.py`. Each word of the required count
has biased mass $2^{-mH_2(\alpha)+O(1)}$, giving the upper
count. At $\ell=0$ the continuation is certain.

For the lower bound the proof of `thm_rate_every` uses
$\ell=\lfloor dm\rfloor$. Write $P=\sum_{a=1}^k 2^{i_a}3^{k-a}$
for the prefix numerator, where $i_a$ are the positions of its
ones starting at zero. Set $Q=3^{k+K}$ and $A_0=3^kx_0/2^m$.
Then
$$
 Y=T^mx=A_0+P2^{-m}+Qu2^{-m},
 \qquad 0\le P2^{-m}\le\frac{3^k}{2}\sum_{a=1}^k3^{-a}<Q/4.
$$
Thus $Y$ is the unique integer in
$[A_0+P2^{-m},A_0+P2^{-m}+Q)$ congruent to
$2^{-m}(3^kx_0+P)$ modulo $Q$. Let $a_w$ specify the residue
of $Y$ modulo $2^\ell$ for the desired word. With
$t_3=\lceil\ell/\theta\rceil+3$ and $q=Q/3^{t_3}$,
the real interval of $v$ for which
$A_0+Q/4\le a_w+2^\ell v<A_0+Q$ has length
$3Q/(4\cdot2^\ell)>2q$. Here $q$ is integral for large $m$
since $k\ge m/2-1$ and $t_3=dm/\theta+O(1)$.
There is a full cell $[lq,(l+1)q)$ inside this interval.
By uniqueness it suffices that
$$
 2^{-\ell}\big(2^{-m}(3^kx_0+P)-a_w\big)\pmod Q
$$
lie in that cell modulo $Q$, with powers of two inverted.

The reverse order of the blocks in `thm_rate_every` allows
`lem_rate_match` to prescribe this cell in two stages. Put
$t_1=\lfloor t_3/2\rfloor$ and $f_j=\lfloor(j+1)/\alpha\rfloor$.
The base length is $t=m-f_{t_3}$ and the first addition has
length $s=f_{t_3}-f_{t_3-t_1}$. The base count satisfies
$k-t_3-1=\alpha t+O(1)$ even at the rounded endpoints.
Since $\theta\alpha>3/4$, the two margins over $\theta t_1$
and $\theta t_3$ in `stopping_times_rates_weights`, divided
by $m$, are bounded below up to $O(1/m)$ by
$$
 \frac37(1-4d/3)-d/2=\frac{17}{203},\qquad
 \frac37(1-2d/3)-d=\frac3{203}.
$$
In each addition fixing a most likely string of the lowest
$K+1$ ternary digits increases sample probabilities by at
most $3^{K+1}$. The last geometric gap supplies the highest
digits with conditional probabilities bounded below by
$4^{-2\cdot3^{K_0+1}}$. Both bounds use the fixed $K_0$.
The matching estimate there gives mass at least
$3^{-t_3}2^{-o(m)}=2^{-\ell-o(m)}$ with the required count.
Dividing by the individual biased weight gives the lower
count. For a shorter word sum over all its extensions to
$\lfloor dm\rfloor$ letters, using uniformity of the error.

## Conditioning

Take $\alpha=\min(\lambda,\max(1/2,k/m))$. Then
$|k-\alpha m|\le1$ throughout
$\lfloor m/2\rfloor\le k\le\lceil\lambda m\rceil$.
Exactly $\binom mk$ indices have count $k$. By
`lem_binomial_estimates` (ii) in
`paper/parts/p07_machinery/probability_and_analysis.tex`,
the binomial mass at $k$ is comparable to $m^{-1/2}$,
uniformly since the bias is in a compact subinterval of
$(0,1)$ and the deviation is at most one. Therefore
$\log_2\binom mk=mH_2(\alpha)+O(\log_2 m)$.
Under the uniform law the desired probability is
$A(k,w)/\binom mk$. Its logarithm is $-\ell+o(m)$ with
both errors uniform for the fixed $K_0$, giving the claim.
