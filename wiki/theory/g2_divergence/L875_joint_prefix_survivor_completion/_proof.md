---
name: theory/g2_divergence/L875_joint_prefix_survivor_completion/_proof
desc: |
  An explicit depth-one inverse chain has irrationally rotating leading
  phases. Attaching a capped parity cylinder to suitable even multiples
  of its points gives joint leading/parity prefix realizability with
  convergence and the full depth cap preserved.
tags: []
sources: []
created: 2026-10-21T00:13:12Z
updated: 2026-12-09T08:21:53Z
---

# theory/g2_divergence/L875_joint_prefix_survivor_completion/_proof

This proves [[theory/g2_divergence/L875_joint_prefix_survivor_completion/_index|L875]],
at author standing, tier 0. Write `alpha=log_2 3` and
`e(t)=exp(2 pi i t)`.

## The inverse chain exists and stays in S_1

Suppose `y` is positive, odd, and prime to three. If `y=1 (mod 3)`,
the exponents `4,6,8` all give `2^v y=1 (mod 3)`; if `y=2 (mod 3)`,
the exponents `3,5,7` do. In either list their residues `2^v y`
modulo nine are exactly `1,4,7`, so two choices avoid one modulo nine.
The prescribed least exponent therefore exists.

For that exponent, `x=(2^v y-1)/3` is a positive odd integer,
`x!=0 (mod 3)`, and `x=1 (mod 4)` because `v>=3`. Thus
`v_2(x+1)=1`. Its next odd value is exactly `y`, since
`3x+1=2^v y` and `y` is odd. Also

\[
 x\ge\frac{8y-1}{3}\ge\frac73y.
\]

Induction from `y_0=1` proves all these properties of the chain.
Every `y_j` reaches `y_(j-1),...,y_0` as its successive odd values,
then remains in the cycle through one. All those odd values have
depth one, so the whole future cap holds, not merely a checked
prefix. Notice that increasing `j` runs backward, not forward.

## The leading phases cover the circle

The inverse recurrence gives

\[
 \log_2 y_{j+1}=\log_2 y_j+v_j-\alpha+\eta_j,
 \qquad
 \eta_j=\log_2\left(1-\frac1{2^{v_j}y_j}\right).
\]

Since `v_j>=3` and `y_j>=(7/3)^j`, the series `sum |eta_j|`
converges. For example, `-ln(1-t)<=t/(1-t)` for `0<=t<1` bounds
`|eta_j|` by `1/(7 y_j ln 2)`. Put
`beta=sum_(j>=0) eta_j`. Modulo one,

\[
 \{\log_2 y_j\}=\beta-j\alpha-\sum_{h\ge j}\eta_h
 \pmod1.
\]

The last term tends to zero. For each nonzero integer `k`, the
geometric sum of `e(k(beta-j alpha))` over any `N` consecutive indices
has modulus at most `2/|1-e(-k alpha)|`. Irrationality of `alpha`
follows from unique factorization. The average difference between
these exponentials and `e(k log_2 y_j)` tends to zero uniformly over
moving windows: bound any fixed initial segment by its length divided
by `N`, and use uniform smallness of the tail error on the rest.
Thus every nonzero Fourier mean tends uniformly to zero. The
[[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_proof|continuous
approximation argument in L874, section 2]], proves uniform interval
frequencies.

A leading binary word interpreted as `2^(h-1)<=a<2^h` corresponds to
the nonempty phase interval
`[log_2(a/2^(h-1)),log_2((a+1)/2^(h-1)))`. Its interior has positive
length. The distribution statement and `y_j->infinity` therefore
give infinitely many realizers of every fixed leading word. This
proves (a).

## Attaching a prescribed parity prefix

Fix a capped word `u=(u_0,...,u_(m-1))`, write `q=sum u_i`, and set

\[
 c=\sum_{i:u_i=1}3^{\sum_{h>i}u_h}2^i.
\]

For `q>=1`,
[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|L582(i)--(ii)]]
give `gcd(c,3)=1` and that two generates the units modulo `3^q`.
Since each `y_j` is also a unit modulo `3^q`, there is an exponent
`a_j>=2` such that

\[
 2^{m+a_j}y_j=c\pmod{3^q},\qquad 2^{m+a_j}y_j>c.
\]

Choose the least such exponent and define

\[
 n_j=\frac{2^{m+a_j}y_j-c}{3^q}.
\]

It is a positive integer. We verify its actual itinerary, rather
than assuming that a formal endpoint guarantees it.

The map from residues modulo `2^m` to length-`m` parity words is a
bijection. Equal residues give equal words by induction: a shared
first parity `b` gives next-value difference `3^b(x-y)/2`, divisible
by `2^(m-1)`. Conversely, equal first parity and equal remaining
words force divisibility of that difference by `2^(m-1)`; oddness
of `3^b` then gives `2^m | x-y`. There are equally many residues
and words, so injectivity gives the bijection. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

The realizer class for `u` satisfies
`3^q x+c=0 (mod 2^m)` by the exact affine composition of its branches.
That congruence has only one class because `3^q` is odd. Thus it is
exactly the realizer class, and `n_j` lies in it. Its actual endpoint
is `T^m(n_j)=2^(a_j)y_j`.

The full parity word is consequently `u`, then `a_j` zeros, then
the convergent depth-one orbit from `y_j`. The intervening zeros
separate the runs. An odd depth equals the length of the subsequent
run of odd shortcut steps: `T(x)+1=3(x+1)/2` while that run lasts.
Hence avoidance of `1^(B+1)` in this entire word is equivalent to
the required full depth bound, which the construction preserves.
It reaches one.

## Attaching the leading word at the same time

For fixed `u`, the correction in

\[
 \log_2 n_j
 =m+a_j+\log_2 y_j-q\alpha
   +\log_2\left(1-\frac{c}{2^{m+a_j}y_j}\right)
\]

tends to zero as `j` grows, since `a_j>=2` and `y_j->infinity`.
Also `n_j->infinity`. The phases of `n_j` are therefore uniformly
distributed, by the same geometric-sum and small-error argument as
in the previous section, shifted by the constant `-q alpha`.
In particular infinitely many `n_j` have any prescribed fixed
leading word. They include infinitely many distinct integers
because `n_j->infinity`. If `u` begins with one, their first parity
makes them odd, so they belong to `S_B`.

If `q=0` and `m>0`, take `n_j=2^(m+2)y_j`. Its initial parities
are all zero, its leading phase equals that of `y_j`, and its tail
still reaches one through `S_1`. If `u` is empty, take `n_j=y_j`,
which also gives the promised odd realizers. These handle the
boundary cases and prove (b).

## A bounded continuous correction cannot give universal descent

Suppose the function and threshold in (c) existed. Put
`p=(110)^inf` and `g=log_2(9/8)>0`. For any phase `theta`, clause (b)
supplies convergent capped integers `n_j->infinity` with
`w(n_j)->p` and `{log_2 n_j}->theta`: prescribe successively longer
prefixes of `p` and successively smaller leading cylinders
approaching `theta`, and choose a sufficiently large realizer at
each stage. The cylinders may approach the phase endpoint zero
from above, so this also works at the circle seam.

For large `j`, the first three parities are `110`, and hence

\[
 T^3(n_j)=\frac{9n_j+5}{8}.
\]

Each of the first four values tends to infinity and has full depth
cap `B`. Sum the three assumed descent inequalities and take the
limit. The shifted parity words still tend to `p`, the phase after
three steps tends to `theta+g`, and the logarithmic height gain
tends to `g`. Continuity gives

\[
 g+f(p,\theta+g)-f(p,\theta)\le0
 \qquad\text{for every }\theta.
\]

Iterate this inequality around the circle to get
`qg+f(p,theta+qg)-f(p,theta)<=0` for every positive integer `q`.
The space `K_B` is closed in the compact binary sequence space;
thus `K_B` times the circle is compact and continuous `f` is
bounded. Letting `q` grow contradicts `g>0`. This proves (c).

The domain in (c) includes convergent survivors. Its failure does
not refute a conditional descent estimate that additionally uses
divergence, a global future floor, or an unbounded positional term.

## An unbounded zero-count correction also fails

Let `E=10+54r`. Since `2^54=1 (mod 81)` and `2^10=133 (mod 81)`,
the number `n_r=(2^E-133)/81` is a positive odd integer. The word
`u=1101001` has length seven, four odd letters, and carry
`27+18+24+64=133`. The parity-cylinder argument above gives this
actual prefix and endpoint `T^7(n_r)=2^(E-7)`. Appending the even
tail and the cycle at one shows `n_r` belongs to `S_2`. Its three-step
value is

\[
 m_r=\frac{9n_r+5}{8}=\frac{2^{E-3}-11}{9}>n_r.
\]

It is odd and lies on that same capped convergent orbit.

Here is an exact digit count valid for the whole infinite family.
For `d=81` or `9` put `C_d=(2^54-1)/d`. Since `2^27=-1 (mod d)`,
write `A_d=(2^27+1)/d`. Then

\[
 C_d=(A_d-1)2^{27}+(2^{27}-A_d).
\]

The two 27-bit halves are complementary, so `s_2(C_d)=27`.
Direct inequalities `2^47<C_81<2^48` and `2^50<C_9<2^51`
give their bit lengths 48 and 51. The expansions

\[
 n_r=11+2^{10}C_{81}\sum_{j=0}^{r-1}2^{54j},\qquad
 m_r=13+2^7C_9\sum_{j=0}^{r-1}2^{54j}
\]

are disjoint concatenations of 54-bit blocks and a fixed lower
block; no carries occur between them. Both fixed lower numbers
have popcount three. For `r>=1`, the respective top bit positions
give lengths `10+54(r-1)+48=4+54r` and
`7+54(r-1)+51=4+54r`; the same formulas hold at `r=0` directly.
Thus both popcounts are `3+27r` and both zero counts are `1+27r`.

For any function `G`, its corrections at `n_r` and `m_r` cancel.
The net corrected-height increment over these three steps is
`log_2(m_r/n_r)>0`. All intermediate values tend to infinity and
belong to the capped orbit, so at least one step violates any
proposed eventual universal nonincrease. This proves (d). The
family is convergent and has no global future floor proportional
to `n_r`; it does not refute an inequality using that extra premise.

## Quantifiers and limitation

Both prescribed words are fixed before the unbounded sequence of
realizers is chosen. This is not a simultaneous realization of an
infinite word, an upper bound on the smallest realizer, or a result
at a moving prefix length comparable to the bit length of that
realizer. In particular it supplies no bounded-depth divergent
positive orbit and does not refute SAT.
