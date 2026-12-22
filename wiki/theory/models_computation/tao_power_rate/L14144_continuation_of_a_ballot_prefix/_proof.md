---
name: theory/models_computation/tao_power_rate/L14144_continuation_of_a_ballot_prefix/_proof
desc: |
  Bias the prefix at the ballot slope. Rotation keeps a polynomial
  fraction of the mass at the required count. Sum the profile
  estimate before conditioning and cancel the bias.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

***

For [[theory/models_computation/tao_power_rate/L14144_continuation_of_a_ballot_prefix/_index|L14144]]
use `thm_cont_profile` and `lem_ballot_words` in
`paper/parts/p03_long_parity_words/ballot_continuations.tex`.
We give the ballot specialization of `thm_cont_e3_clause1`.

## The measure on prefixes

Increasing $u$ by $2^j$ preserves the first $j$ letters and
increases $T^jx$ by $3^{K+J_j(x)}$. Indeed at each earlier
step the difference is even and the common branch multiplies
it by $1/2$ or $3/2$. Thus the two lifts of an index modulo
$2^j$ have opposite next letters. Induction gives a bijection
from the $2^m$ indices to words of length $m$. This is
`lemma_parity_bijection` in
`paper/parts/front_matter/conventions_and_engines.tex`, extending
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras's residue correspondence]]
by the odd step $3^K$. For the same reason $w_\ell(T^mx)=w$
specifies one residue $a_w$ of $T^mx$ modulo $2^\ell$.

Give each index with $k$ ones weight $\alpha^k(1-\alpha)^{m-k}$,
writing $P_\alpha$ for this probability. Now the prefix letters
are independent with bias $\alpha$. Put $k=\lceil\alpha m\rceil$.
The binomial mass at $k$ is $\gg m^{-1/2}$ by
`lem_binomial_estimates` (ii) in
`paper/parts/p07_machinery/probability_and_analysis.tex`.
The bias stays in a compact subset of $(0,1)$ and the count
differs from the mean by less than one.

Rotate each word of count $k$ to start at a minimum of
$J_j-kj/m$ over $0\le j<m$. The centered sum over a full
turn is zero. Every prefix of the rotation therefore has
count at least $kj/m\ge\alpha j$. There are at most $m$
preimages per rotation and all words of count $k$ have
equal weight. Thus $P_\alpha(B_\alpha)\gg m^{-3/2}$,
in particular at least $m^{-2}$ for large $m$.

## The profile bound

Take the whole prefix as the random interval and pair
$(0,1),(2,3),\ldots$ wherever both positions exist. Every
three successive positions contain a pair start. Thus the
parameters in `thm_cont_profile` are $\zeta=1$, $r=3$, $c=C$.
Each bias is $\alpha$. The event $B_\alpha$ imposes a set
of allowed counts at each time, with the singleton $\{k\}$
at $m$. Let $\Pi$ record the pair sums and any unpaired bit.

Put $b'=b(1,3)$ from that theorem. At $0\le\ell\le b'm$
the full interval $I=[0,1)$ has length at least $2^{\ell-b'm}$.
Use $a_w,I$ and error exponent $A+2$ in
`ballot_continuations_profiles`. It bounds the sum over $p$ of
$$
 \left|2^\ell P_\alpha(B_\alpha,\Pi=p,T^mx\equiv a_w\bmod 2^\ell)
             -P_\alpha(B_\alpha,\Pi=p)\right|
$$
by $O_{C,A}(m^{-A-2})$. Sum inside the absolute value and
divide by $P_\alpha(B_\alpha)$. The result is
$$
 \left|2^\ell P_\alpha(w_\ell(T^mx)=w\mid B_\alpha)-1\right|
       \ll_{C,A}m^{-A}.
$$
The bias gives the same weight to every index in $B_\alpha$,
so conditioning gives precisely the uniform conditional law.
The empty continuation has probability one.

## Uniformity in the step

In the proof of `thm_cont_profile` the moment bound
`lem_cont_cost` supplies $a_0>0$ depending only on the spacing.
If $a_1$ is the absolute exponent counting correction lists,
choose the number $l$ of windows so $a_0(l-1)>a_1+1$.
With $\theta=\log_2 3$ any
$$
 0<\beta<\min\{1/16,\theta/(320l),1/(640l)\}
$$
meets the frequency and exceptional probability restrictions.
Then `lem_cont_fourier` gives $b'=\beta/4$ independently of
$C,A$. In `lem_cont_separation` the bound $K\le Cm$ keeps
the logarithmic height $O_C(m)$. There the forms are coordinates
except for a sum replacing one coordinate at three. The remaining
nonzero coordinates have separated valuations at two in fixed
dimension along a subsequence. This is the use of `eng_separation`
(a),(b), proved from the finite-place Subspace Theorem in
`paper/parts/p07_machinery/separation_lemmas.tex`. The threshold
in that argument can depend on $C$.
