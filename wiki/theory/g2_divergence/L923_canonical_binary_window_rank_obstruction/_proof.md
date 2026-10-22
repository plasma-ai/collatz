---
name: theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/_proof
desc: |
  Two rational identities on exact positive steps force a nonpositive
  zero-loop cost; reduction modulo smaller powers and the binary
  expansions of powers of two finish the obstruction.
tags: []
sources: []
created: 2026-10-21T09:02:27Z
updated: 2026-10-21T09:02:27Z
---

# theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/_proof

Use the binary reading convention of
[[theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/_index|L923]].
Let `P_K(n)` be the vector of digit-transition counts and one terminal
state indicator. It is computed from the literal binary expansion,
so `R(n)` is its scalar product with the vector of charges. Write
`D_n=R(n)-R(T(n))`.

At `K=3` direct counting gives the identity of linear forms

\[
 2D_2+4D_6+D_{11}+2D_{25}+D_{33}+D_{43}+D_{49}
       +2D_{59}+2D_{73}=-c_{0,0}.                    \tag{1}
\]

Every start is positive, exceeds one, and avoids residue seven
modulo eight. Its successor is calculated with the ordinary shortcut
map. Thus every left-hand term is nonnegative under the hypothesis,
and `c_(0,0)<=0`. There is no assumption that these nine steps belong
to one orbit or that any one of their orbits diverges: the hypothesis
requires the rank inequality on each actual allowed step.

For `K=4`, the 25 nonnegative integer multipliers in
`evidence/assets/window_four.json` give the same identity

\[
 \sum_n \lambda_n\bigl(P_4(n)-P_4(T(n))\bigr)
       =-e_{c_{0,0}}.                              \tag{2}
\]

The largest start is 397. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|checker]]
reconstructs every profile, verifies the guard and all multiplier
signs, and checks every coefficient, including every terminal charge.
It also replays (1) and rejects a changed multiplier. This exact
identity is the certificate; a solver verdict is not a premise.

For `K<4`, lift any proposed charges to memory four by
`c'_(q,b)=c_(q mod 2^K,b)` and `h'_q=h_(q mod 2^K)`.
Binary transitions commute with the state reduction, so the lifted
rank has exactly the same value on every positive integer. Apply (2)
to obtain `c_(0,0)<=0` at the original memory size.

Finally, the binary expansion of `2^r` is one followed by `r` zeroes.
After at most `K` zeroes its state is zero, and every further digit
uses the self-loop with cost `c_(0,0)`. Its terminal state is also
zero. Hence for `r>=K`,

\[
 R(2^r)=C_K+(r-K)c_{0,0}.                            \tag{3}
\]

The right side cannot tend to positive infinity. This defeats
coercivity on all canonical positive integers, even if charges are
signed. Every step in the witnesses has odd depth at most two, so
the same argument applies to a hypothesis imposing weak decrease
at any larger finite cap. Nothing in the identities supplies an
infinite positive orbit or addresses maxima of several word costs.
