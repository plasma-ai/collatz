---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/quotient_returns
desc: Frozen original-floor residue ranks fail on exact selected returns; full affine quotient guards and two failed fixed-radix transfers locate the unpaid information.
tags: []
sources: []
created: 2026-10-21T11:17:55Z
updated: 2026-10-21T11:17:55Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/quotient_returns

## A finite-residue budget with the original floor retained

Fix the original odd floor $n_0\geq3$, and choose
$B=2^{h(n_0)+s}$, where $s\geq0$ and $h$ is binary height. Write each
selected endpoint as $x=r+Bq$, $0\leq r<B$, retaining the entire
nonnegative quotient $q$. A sufficient candidate was:

> Along the actual surviving trajectory, every return to a previously
> visited residue has strictly smaller quotient.

There are finitely many residues, and the quotients on the visits to any
one residue would form a strictly decreasing sequence of nonnegative
integers. Hence infinitely many surviving exits would be impossible.
Together with
[[theory/g0_cycles/L867_height_selected_word_exits/_index|L867's total
selector]], author tier 0 with its qualified L328 dependence, this would
prove the complete bounded-climb assertion. The construction would also
work with the total repetition-compressed selector described in
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/digit_regeneration|the
repetition-compression account]]. This is a proposed sufficient condition,
not a consequence of retaining the quotient.

The retained path $47\to91\to175$ immediately defeats the condition,
including $s=1$. The two selected words are respectively `1111010` and
`1101110`, each with one maximal copy, for both selectors. Every literal
value is at least 47, the maximum climb is four, and

$$
47\equiv175\pmod{128},\qquad q:0\longmapsto1.
\tag{1}
$$

The analogous $s=0$ failure on the path from 27 is the repeated residue
$175\equiv911\pmod{32}$ in
$27\to121\to175\to167\to911$. Every literal value stays at least
27 and the maximum climb is six. These are actual finite survivor
segments, not cycles. They reuse known trajectories to test a different
proposed budget; they supply no obstruction to every larger
floor-dependent precision.

**Post-mortem.** Fixing the original floor is necessary but does not make
its residue classes descending. The first witness is itself an expanding
return word. Its finite residue repetition must be charged using the
whole return and its future guard, not a monotone quotient alone.
No conclusion for all precision choices follows from (1).

## What the full quotient return actually says

Let $w$ be the actual word from $x$ to $y$, with affine data
$(p,Q,c)=(3^k,2^a,c)$, and suppose $x\equiv y\equiv r\pmod B$.
Define the translated carry

$$
\eta=\frac{(p-Q)r+c}{B},\qquad
q' =\frac{p q+\eta}{Q}.
\tag{2}
$$

The carry is an integer: the numerator equals
$Q(y-r)-p(x-r)$. The complete guard is
$p q+\eta\equiv0\pmod Q$, together with the required nonnegative
integer endpoint and floor inequalities. Since $p$ is odd, the
congruence is one exact class modulo $Q$. Its actual endpoint is odd
because $r$ is odd. Endpoint integrality then forces every literal
branch, by
[[theory/g0_cycles/L865_exact_repeated_word_exits/_index|L865's branch
integrality argument]], author tier 0.

Put $Z=(p-Q)q+\eta$, so $N_w(x)=BZ$. For $Z\ne0$, the first $t$
copies of $w$ have their endpoints in the same residue class modulo $B$
if and only if

$$
\nu_2(Z)\geq at.
\tag{3}
$$

Indeed $y_t-x=N_w(x)(p^t-Q^t)/((p-Q)Q^t)$ has valuation
$\nu_2(N_w(x))-at$, because $p^t-Q^t$ and $p-Q$ are odd.
The divisibility by $B$ also supplies odd integral endpoints and hence
all intermediate actual branches. Thus the maximal number of complete
copies returning to this residue is $\lfloor\nu_2(Z)/a\rfloor$.
This is distinct from L865's count with only an odd endpoint.
If $Z=0$, the word really closes; the positive contracting zero is still
an unresolved exception for arbitrary words.

In (1), the complete return is the primitive word used in L868, with

$$
(p,Q,c)=(59049,16384,91897),\quad r=47,
\quad\eta=16384,
\quad q'=\frac{59049q+16384}{16384}.
\tag{4}
$$

Starting at $q=0$ it returns to the residue once, at $q'=1$.
That quotient is not in the guard for a second copy. Formula (3)
records this exit, but supplies no payment for the next return word.

For a general endpoint residue $s$, replace the carry by
$(pr+c-Qs)/B$. Each literal prefix gives an affine lower bound on $q$
for staying above $n_0$. For a height-selected word with preceding raw
boundary $a_-$ and final boundary $a$, selection also imposes
$2^{a_-}\leq r+Bq<2^a$. Maximality adds the exact residual valuation
guard from L865. Thus each specified edge has exact integer congruences
and interval bounds. This is a usable guarded affine representation,
not a finite graph uniformly over all heights.

A cyclic composition must retain every signed carry in (2). Even when
its total slope is contracting, its fixed quotient may be nonnegative
and rational; excluding an integer one is additional mathematics.
Requiring all translated carries to have a convenient sign is not
justified by the positive original carry $c$. No strict cyclic inequality
has been obtained from (2), and it does not replace the older exact
switch telescope by a proved deficit.

## Why fixed-radix pumping does not yet supply that inequality

The comparison source is
[[../library/akiyama_frougny_sakarovitch_2008/_index|Akiyama, Frougny and
Sakarovitch's rational-base system]], specifically Lemma 8 (page 65),
Definition 16 (pages 70--71) and Proposition 26 (page 75). Its fixed
coprime base $p/q>1$ uses legal digits $0,\ldots,p-1$ and integer
paths from the root. The periodicity obstruction concerns those paths.
The printed local argument and statement were inspected; no independent
source verification or new source premise is claimed here.

Two direct transfers fail their hypotheses. At base $3/2$, an odd
shortcut step has digit 1, but an even step would require digit $-2n$,
outside the legal alphabet. Alternatively, if $E_t$ counts even steps
and $X_t=3^{E_t}n_t$, then

$$
2X_{t+1}=3X_t+d_t,\qquad
d_t=\begin{cases}3^{E_t}&n_t\text{ odd},\\0&n_t\text{ even}.
\end{cases}
\tag{5}
$$

These digits are unbounded. Already on $1\to2\to1$, the odd-step
digits are $1,3,9,\ldots$. A bounded alphabet normalization would need
a separate proof that it preserves the periodicity being consumed.
Neither (5) nor a bounded climb supplies that proof. Lemma 8's
same-word denominator loss is consistent with L865; it supplies no
missing price for changing words.

**Post-mortem.** Reject these two transfers, not all rational-base
methods. The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/radix_normalization|finite-word
normalization]] has a legal alphabet, exact halving carries and automatic
integer parity on closed paths by L869, author tier 0. Its periodic
word rewrites are still not the outward paths in the source theorem.
That remaining mismatch prevents the pumping conclusion. The explicit
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/greedy_radix_budget|variable-base
budget]] avoids assuming such a transfer and retains a precise open
history-dependent barrier. Its local proofs and passing controls do not
settle that barrier or advance L526 to a proved statement.

The [local evidence](evidence/main.py) reconstructs (1)--(4), distinguishes
the residue-return guard from mere odd-endpoint repetition, and checks
the literal trivial-cycle digits in (5). The infinite algebraic
arguments are given above; finite outputs are not their substitutes.
