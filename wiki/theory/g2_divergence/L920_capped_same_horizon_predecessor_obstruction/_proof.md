---
name: theory/g2_divergence/L920_capped_same_horizon_predecessor_obstruction/_proof
desc: |
  A terminal-zero word has a unique maximal capped gain; an exact
  carry comparison excludes smaller predecessors, with integer
  power-of-two completions giving arbitrarily large whole survivors.
tags: []
sources: []
created: 2026-10-21T06:59:27Z
updated: 2026-10-21T06:59:27Z
---

# theory/g2_divergence/L920_capped_same_horizon_predecessor_obstruction/_proof

This proves [[theory/g2_divergence/L920_capped_same_horizon_predecessor_obstruction/_index|L920]] at author
standing. The statement is a scoped result in the SAT route,
not the bounded-depth divergence exclusion.

## The exact endpoint statement

Fix `B>=2`, `r>=1`, and set

\[
 P_B=1^B0,\quad w=P_B^r,\quad H=(B+1)r,\quad K=Br,
 \quad \lambda_B=3^B/2^{B+1}>1.
\]

For a parity word `v` of length `h` and weight `k`, write

\[
 F_v(x)=\frac{3^k x+c_v}{2^h}.
\]

Suppose `n>=6^H` has actual prefix `w`, and put `y=T^H(n)`.
Then every positive integer `m` that reaches `y` in at most `H`
steps along a word with no run of `B+1` odd steps satisfies `m>=n`.
Equality for a nonempty path occurs only for the same word `w`
and `m=n`. The zero-length path has `m=y>n`.

To prove this, the last odd step of `w` has output `2 modulo 3`,
and the final even step makes `y=1 modulo 3`. Any nonempty integer
path ending at `y` must therefore end in an even step: an odd
shortcut step always has output `2 modulo 3`.

A capped word of length `h` ending in zero has at most
`h-ceil(h/(B+1))` ones. Write `h=(B+1)s+t`, `0<=t<=B`.
If `t=0`, its multiplicative gain is at most `lambda_B^s`.
If `t>0`, its gain is at most

\[
 \lambda_B^s\frac{3^{t-1}}{2^t}
 \le\frac23\lambda_B^{s+1}\le\frac23\lambda_B^r.
\]

Consequently the unique gain maximum among these words of lengths
at most `H` is `3^K/2^H`, attained by `w` itself. Uniqueness follows
because a length-`H` word with `K` ones and a terminal zero has
exactly `r` zero-delimited runs, every one of length `B`.

For a different candidate word `v`, the positive integer

\[
 D=3^K2^h-3^k2^H
\]

is at least one. Its unique rational predecessor of `y` satisfies

\[
 m-n=\frac{Dn+2^h c_w-2^H c_v}{2^H3^k}.              \tag{I}
\]

The elementary carry recurrence gives `0<=c_v<=3^h-2^h<3^H`:
an even step keeps the carry, and an odd step at time `j` replaces
it by `3c+2^j`. Since `n>=6^H`, the numerator in (I) is strictly
positive. This proves the assertion even before requiring this
rational predecessor to be an integer. Integrality selects fewer
candidates; it cannot create a smaller one.

## The controls can have the cap on their entire futures

There are arbitrarily large `n` in the endpoint statement whose
whole future converges with depth ceiling `B`. In particular its
hypotheses do not secretly rely on freely chosen infinite words.

The carry `c_w` is a unit modulo `3^K`. The integer 2 generates
the units modulo `3^K`: the identity
`v_3(2^(2*3^j)-1)=j+1`, proved by induction using the binomial
expansion, gives order `2*3^(K-1)`, which is the number of units.
Choose `E>=2` satisfying

\[
 2^{H+E}=c_w\pmod{3^K},\qquad
 n=\frac{2^{H+E}-c_w}{3^K}.                          \tag{C}
\]

Adding multiples of `2*3^(K-1)` to `E` makes these positive
integers arbitrarily large. Their complete affine iterate is
`F_w(n)=2^E`. Integrality of this iterate forces every earlier
branch: reduction of its numerator modulo two gives the first
parity, and stripping that step repeats the argument. Thus `w`
is their **actual** prefix. Its odd runs all have length `B`
and end before the final even value. The endpoint `2^E` then
halves to one, followed by the cycle `1,2`; no depth exceeds `B`.

For the depth-two case this family can also be written

\[
 n=\frac{8^r(2^E+5)}{9^r}-5,
 \qquad 2^E=-5\pmod{9^r}.
\]

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|exact
controls]] check every capped terminal-zero word in several small
complete horizons, actual large positive cylinders, and whole
survivor completions at `B=2`, `r=1,2,3`. The proof above, rather
than extrapolation of those grids, establishes the parameterized
statement.
