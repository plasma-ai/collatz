---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/inverse_efficiency
desc: |
  Exact inverse efficiency and shortest-word normalization on one
  positive source. Finite real completion bounds every efficient join.
  Expanding periodic controls have eventually constant shortening,
  including an all-order family with none. The fixed-source supplier
  remains open; local repairs must change an early source bit.
tags: []
sources: []
created: 2026-10-21T15:12:42Z
updated: 2026-10-26T08:06:28Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/inverse_efficiency

This is an author-recorded normalization attempt by Plasma AI on the whole
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|PF-H2-minus
residual]]. The exact consumer and the scoped failures below are proved here
at author standing. No full-H2 forcing step or positive divergent orbit is
constructed. In particular, a shortest-word reformulation does not itself
advance the missing source supplier.

## Efficiency at the original source

Use the chronological conventions of the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/_index|inverse-join
sketch]]. A source prefix `w` has length `N`, odd count `O`, carry
`C_w`, and actual endpoint `x_N=T^N(n)`. Write

\[
 A_N=3^O/2^N,\qquad L_N=x_N/A_N=n+C_w/3^O.
\]

Under Div and `(F)`, the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/real_completion_payment|real
completion]] gives `L_N` increasing to a finite `L>n` and `A_N` tending
to infinity. Let a candidate word `v` have length `M`, count `P`, and
carry `C_v`. Its integer predecessor at `x_N` exists exactly when

\[
 3^P\mid 2^M x_N-C_v.                                      \tag{1}
\]

As in the sketch, this full endpoint condition forces every intermediate
integer and parity. An integer predecessor of a positive endpoint is
positive, since the nonpositive integers are forward invariant.

For that predecessor `y`, define its efficiency relative to the source by

\[
 \Theta=2^{N-M}3^{P-O}.
\]

The two endpoint equations give the exact bound

\[
 \Theta y
 =L_N-\frac{2^{N-M}C_v}{3^O}\leq L_N\leq L.                \tag{2}
\]

The first inequality is strict when `P>0`. Thus unbounded efficiency on
one fixed source is impossible under `(F)`. Constructing such words would
exclude that source; (2) does not construct them. For a least seed `n` in
the full invariant residual, the weaker condition `Theta>L/n` already
gives `0<y<n` and the required contradiction.

There is another exact choice of representative. For any positive seed
`a` in the same tail-equivalence class, let `L(a)` denote its real
completion. All these completions exist and `L(a)>a`. The set of seeds
with `L(a)<=L(n)` is nonempty and finite, since each such seed is a
positive integer below `L(n)`. It therefore has a minimum completion,
which is also the minimum over the whole class. Call its seed `n_*`.
At a join with source clock `A_N` and candidate clock `3^P/2^M`, taking
the limit along the common tail gives

\[
 L(y)=L(n_*)/\Theta.                                       \tag{3}
\]

Hence every positive integer join to `n_*` has `Theta<=1`. In particular
`A_N>=1` at every source time: the empty word at `x_N` has
`Theta=1/A_N`. Div, NT, `(F)` and the **whole future** H2 condition are
preserved by this change of representative, as proved on the sketch.
This normalization replaces the least-seed contradiction by the demand
for one strict efficiency gain. It supplies no new gain.

## The exact shortest-word problem

For a word of count `O`, put

\[
 q_w=2^{-|w|}C_w\pmod {3^O},\qquad 0\leq q_w<3^O.
\]

Let `ell_O(q)` be the minimum length of a binary word with count `O`
and normalized carry `q`. A residue actually supplied by a source word
always has such a minimum. At a source prefix define

\[
 D_N=N-\ell_{O_N}(q_w)\geq0.                               \tag{4}
\]

Appending the same source symbol to any shorter representative preserves
its normalized-carry equality, with the modulus enlarged by three if
the symbol is one. Thus `D_(N+1)>=D_N`. A minimizing word has the same
complete endpoint conductor as `w`, so it gives an actual positive join
with `Theta=2^{D_N}`. Equation (2) proves

\[
 2^{D_N}\leq L.                                           \tag{5}
\]

The nondecreasing integer sequence `D_N` therefore stabilizes under
`(F)`. For the minimum-completion representative it is identically zero.
Excluding such a geodesic source would suffice; calling it geodesic
does not prove that exclusion.

This minimum is a finite exact problem at each prefix. Leading zeros can
be removed without changing `q`. If a word ends with one followed by `e`
zeros, its preceding residue is

\[
 q'=\frac{(2^{e+1}q-1)\bmod 3^O}{3}.                       \tag{6}
\]

The numerator must be divisible by three; for `O>1`, `q'` must be a
unit modulo three. Minimize `1+e+ell_(O-1)(q')`, with `ell_0(0)=0`.
Searching for a word no longer than the supplied prefix needs at most
its `N-O` zeros in total, so (6) is a finite recursion. The evidence
compares this recursion with exhaustive word enumeration, rather than
assuming its minimum from a returned witness alone.

For the retained 39-symbol source

```text
110110110110110110110110101010110110101
```

the exact minimum length at count 25 is 34. One minimizing word is

```text
1111111111111111111101011000100100
```

Its carry is `850533952163`, and

\[
 C_w-32C_v=-27\,3^{25}.
\]

At the actual source `n=1065252552699`, it gives
`y=(n-27)/32=33289142271`, and both words reach `1641776823974`.
This is a finite gain on that source, not an H2 availability theorem.

## The natural lift and the incoming prefix

The least representative `q_w` eventually equals the actual endpoint
`x_N` for **every** fixed positive integer source, without `(F)`.
Indeed the maximal carry at length `N` and count `O>=1` places all
ones last, giving

\[
 \frac{x_N}{3^O}
 \leq \frac{n}{2^N}+2^{-O}-3^{-O}
 \leq \frac{n}{2^N}+\frac16.
\]

Once `2^N>6n/5` this is below one, and the endpoint equation gives
`x_N=q_w`. A positive integer orbit has at least one odd step and
infinitely many thereafter. The additional useful information under
`(F)` is the uniform height bound

\[
 2^Nq_w/3^O=L_N\leq L,                                    \tag{7}
\]

not the natural-lift identification by itself.

A local shortening also needs the entire incoming prefix. Suppose a
local source word of count `O` shortens by `r` with
`C_w-2^r C_v=3^O d`. Prepending a word `a` of length `h`, count `Q`
and carry `C_a` changes the full guard to

\[
 3^Q\mid (1-2^r)C_a+2^h d.                                \tag{8}
\]

This follows by expanding the carry of `aw` and `av`; the local guard
does not imply (8). Equivalently, a replacement local seed `z` after
that unchanged prefix must satisfy `z=x_h (mod 3^Q)`.

There is a stronger binary statement independent of count and time:
two integer sources with the same first `h` parity symbols are equal
modulo `2^h`. For `2^h>=n` no positive integer below `n` has that prefix.
Thus a successful late repair must propagate to an early source bit.
This does not obstruct an arbitrary word changing the head.

## What the published period reduction does

Write the zero gaps as `(alpha_0,...,alpha_O)`, with `alpha_i` after
the `i`th one and `alpha_0` before the first. The reduction that zeroes
`alpha_0` and replaces `alpha_i` by its residue modulo `2*3^{i-1}`
for `i>=1` is Wirsching's small-sequence reduction, Lemma 2.1 in
[[../library/wirsching_1996_predecessor_sets_combinatorial_structure/_index|the
1996 predecessor-set paper]], printed pages 272--274. It preserves
admissibility at the endpoint. Lemma 1.6 and Corollary 1.7 on pages
271--272 identify admissibility with the full integer endpoint guard.
Those statements and the proof of Lemma 2.1 were read against the
print; the whole paper is not asserted to have been proof-verified.

Here is the residue argument in the current convention. In `a0^g b`,
let the head `a` contain `i` ones and the whole word contain `O`.
Removing `r` zeros leaves the suffix contribution to normalized carry
unchanged and multiplies the head contribution, which already contains
`3^{O-i}`, by `2^r`. For `r=2*3^{i-1}`, the elementary order of two
modulo `3^i` gives equality modulo `3^O`. Removing leading zeros
also preserves the normalized carry.

This is a valid global reduction, but it fixes every word starting with
one whose zero gaps are all at most one. It therefore fixes the entire
isolated-zero family, including the 39-symbol word above, although that
word has a strictly shorter representative. The small-sequence reduction
is not a shortest-word algorithm and supplies no improvement on that
family. A larger search over its period additions does not change this
fact. This comparison imports no predecessor-density or averaging claim.

The [source comparison](wirsching_optimality_comparison.md) matches the
inverse coefficient and full conductor to Wirsching's counting notation.
Its checked conditional density criterion concerns a different coefficient
range from strict efficiency; the book's global-optimality definitions and
proof remain uninspected and supply no imported exclusion.

## An all-order zero-saving control

For every `d>=2` and `j>=1`, the word `(1^d0)^j` is geodesic at its
count `dj`: no word with the same normalized carry and count is shorter.
Set

\[
 a=3^d-2^d,\qquad b=3^d-2^{d+1}>0.
\]

The negative rational plus-map cycle has value `-a/b` at block
endpoints. Its positive numerator `a` lies on a cycle of the integer map

\[
 U_b(z)=\begin{cases}(3z-b)/2,&z\text{ odd},\\z/2,&z\text{ even}.
 \end{cases}
\]

First, `a` is the smallest positive integer in its entire `U_b` basin.
The half-line `z<=b` is forward invariant. For `b<z<a`, put
`h=z-b`, so `0<h<2^d`, and write `h=2^k u` with `u` odd. Here
`k<=d-1`. The next `k` odd steps multiply `h` by `(3/2)^k`, reaching
`3^k u<2*3^{d-1}<3^d`. The following even step changes it to
`(3^k u-b)/2<2^d`. During an intervening odd step it cannot hit
`2^d`, since the result has a factor three. Repeating this argument,
or entering the invariant half-line, prevents a hit at `a`.

Every state on any path ending at `a` is consequently at least `a`.
An odd step multiplies `h` by `3/2`. At an even step the incoming
`z` is at least `2a`, so `h>=2a-b=3^d` and

\[
 \frac{h_{\rm next}}h=\frac{h-b}{2h}\geq(2/3)^d.
\]

If this path has `O` odd steps and `Z` even steps, its initial `h`
is at least its final value `a-b=2^d`. Therefore

\[
 1\geq h_{\rm end}/h_{\rm start}\geq(3/2)^{O-dZ},
 \qquad Z\geq O/d.                                        \tag{9}
\]

Any candidate word `v` of count `O=dj` with the source's normalized
carry gives the positive integer predecessor

\[
 z_v=(a2^{|v|}+bC_v)/3^O
\]

of `a` under `U_b`. Integrality follows from the complete residue
equality; the endpoint equation forces each parity because `b` is odd.
Applying (9) gives `|v|>=dj+j`, as required. Monotonicity of `D_N`
then proves zero saving at every prefix of `(1^d0)^infinity`.

For `d=3`, the real remainders are
`19/11,23/11,29/11,38/11`, with rounding defects `2,-1,1,-1`.
Every step has a nonzero defect, yet no prefix has a saving. The formal
word has full H2 with `V=3`, an expanding clock and summable reciprocal
clock. It has no positive integer plus-map realizer. Thus these formal
properties cannot by themselves force even one Bellman increment.

## Every expanding periodic control eventually stabilizes

More generally let a finite word `u` contain both symbols, have length
`N_0`, count `O_0`, and satisfy `3^{O_0}>2^{N_0}`. The savings along
`u^infinity` are bounded, and hence eventually constant. This includes
the periodic repetitions of `(110)^5 10` and `(110)^6 10`; it asserts
neither zero saving for them nor a bound for arbitrary concatenations.

Put `a=C_u`, `b=3^{O_0}-2^{N_0}>0` and `rho=N_0/O_0`.
The numerator `a` is periodic under `U_b`, and `a>b`: the smallest
carry at that count is `3^{O_0}-2^{O_0}>b`. Every ancestor of this
cycle has `h=z-b>0`. Choose

\[
 \frac{\rho-1}{\log(3/2)}<\kappa<\frac1{\log2}.
\]

Give an odd step cost `1-rho` and an even step cost one, and add the
potential change `kappa*log(h_next/h)`. The resulting charges are

\[
 \begin{aligned}
 \text{odd}:&\quad 1-\rho+\kappa\log(3/2)>0,\\
 \text{even}:&\quad 1-\kappa\log2+\kappa\log(1-b/h).
 \end{aligned}                                             \tag{10}
\]

Every even step on such a path has `h>b`. Its charge is nonnegative
above a fixed finite integer threshold `H`. Let `B` be the sum of
the negative parts of its charge over integers `b<h<H`; this is finite.
From a joining path remove every complete repeated cycle. Determinism
implies that these cycles contain `a`; their length/count ratio is
`rho`, even if `u` is a repetition of the primitive cycle. They have
zero total cost and zero potential change. The remaining path visits
each integer `h` at most once, so its total augmented charge is at least
`-B`.

A word `v` of count `jO_0` with the normalized carry of `u^j`
gives the integer predecessor `(a2^{|v|}+bC_v)/3^{jO_0}` of `a`.
If its saving is `D=jN_0-|v|`, telescoping (10) gives

\[
 -D+\kappa\log\frac{a-b}{h_{\rm start}}\geq-B,
 \qquad D\leq B+\kappa\log(a-b).                           \tag{11}
\]

The last step uses `h_start>=1`. The bound is independent of `j`.
Block endpoints are cofinal and `D_N` is nondecreasing, proving the
statement for every prefix.

These controls miss the fixed-source height (7) decisively. At block
endpoints their residue is `q_j=-a/b (mod 3^{jO_0})`. For large `j`,
`bq_j+a` is a positive multiple of `3^{jO_0}`, whence

\[
 q_j\geq(3^{jO_0}-a)/b,\qquad
 2^{jN_0}q_j/3^{jO_0}\geq2^{jN_0}/(2b)\longrightarrow\infty.
\]

The theorem is a limitation of a word-uniform supplier, not a
counterexample to the actual positive-source target.

## Post-mortem and remaining obligation

The attempted argument sought strict shortening from bounded-depth H2
structure and rounded defects. The periodic proofs refute that
word-uniform step, not merely its first few test cases. Trying to carry
a local shortening back through the source loses the full guard (8),
and a sufficiently late unchanged head rules out original-seed descent.
The published period reduction is valid but fixes the isolated-zero
family where the new return was needed.

The minimum-completion representative and (7) keep the missing arithmetic
visible: one fixed positive source must force a word with `Theta>1`,
changing its early prefix and meeting its whole ternary conductor.
The periodic potential does not supply this. On the actual plus map,
`h=x+1` has even transition `(h+1)/2`; its telescoping boundary grows
with the endpoint, and H2 bounds `v_2(h)`, not `log h`. There need not
be a uniform subcritical ratio `rho` on a general NT source either.

The separate
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/rounded_shadow_join|rounded-shadow
splice]] attacks an actual head change and fails at a quantified height
bound. A renewed inverse approach must give a different signed return
construction using (7), or a weighted count/time improvement with all
branch guards. A larger periodic or shortest-word census would supply
neither. The full fixed-source forcing link remains open.

## Evidence and standing

The [local evidence](evidence/_index.md) checks the exact finite recursion
against complete small-word enumeration, its full conductor and prefix
guards, the 39-symbol minimum and actual join, period reduction, and
finite members of the all-order control. The displayed proofs carry the
infinite conclusions. No independent review, novelty claim, or standing
promotion is asserted. Wirsching's small-sequence reduction is source
mathematics; its current-convention proof above makes the narrow use
self-contained without changing the source card's read status.
