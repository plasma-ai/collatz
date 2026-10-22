---
name: theory/g2_divergence/L921_terminal_affine_prefix_rank_obstruction/_proof
desc: |
  Reconstruct 223 exact weak inequalities and replay a rational identity
  killing the binary charges, terminal slopes and left drops; affine
  storage reduces to the same cone by telescoping.
tags: []
sources: []
created: 2026-10-21T09:02:27Z
updated: 2026-10-21T09:02:27Z
---

# theory/g2_divergence/L921_terminal_affine_prefix_rank_obstruction/_proof

This proves [[theory/g2_divergence/L921_terminal_affine_prefix_rank_obstruction/_index|L921]]
at author standing. The mathematical objects are the exact positive
words of [[theory/g2_divergence/L917_positive_residue_rewrite_simulation/_index|L917]],
with `M=8`. Write `mu(q)=q` for `q>0` and `mu(0)=8`.

For digit costs and terminal charges set

\[
 c_s(p)=A_s p+C_s,\qquad H_q(p)=\alpha_q p+\beta_q,
 \qquad F(w)=\sum_i c_{s_i}(p_{i-1})+H_r(x).          \tag{1}
\]

Here `x` is the represented positive integer and `r=x modulo 8`.
No digit cost or terminal charge may be negative anywhere on its
positive residue class. Thus its slope and its value at `mu(q)`
are nonnegative. There are 80 digit-cost inequalities and 16
terminal-charge inequalities.

For an exchange, all costs outside its two digits cancel and the
terminal value is unchanged. For a left conversion the changed prefix
is exactly one, and the same cancellation holds. For a terminal rule
the prefix costs cancel, but the terminal charge changes. If its two
digit strings have values `a p+b` and `a' p+b'`, include

\[
 H_{a q+b}(a p+b)-H_{a'q+b'}(a'p+b')                 \tag{2}
\]

in the cost drop, reducing the subscripts modulo eight. In particular
the empty right side of an even rule contributes `H_q(p)`, not zero.

For every exchange or terminal rule the resulting drop is `u p+v`.
Weak decrease for all `p=mu(q)+8j`, `j>=0`, is exactly

\[
 u\ge0,\qquad \mu(q)u+v\ge0.                         \tag{3}
\]

The three left conversions each impose their drop at `p=1` as one
nonnegative linear form. Every positive incoming prefix occurs in a
valid binary representation, so these are necessary constraints on
the actual language. Their sufficiency follows from the cancellations
just given. There are 96 exchange rows, three left rows and 28 terminal
rule rows, hence 223 rows in the 96 coefficients of (1).

Let `r_i` denote these homogeneous forms. Define the target set `J`
to consist of the 32 nonnegativity rows for binary digit costs, the
eight terminal slopes, and the three left drops. The retained asset
`evidence/assets/terminal_affine_dual.json` specifies nonnegative
rational multipliers satisfying the identity of linear forms

\[
 \sum_{j\in J}r_j+\sum_i\lambda_i r_i=0.              \tag{4}
\]

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|checker]]
reconstructs every coefficient from the literal digit and rewrite
definitions, verifies that `J` is exactly this 43-row set, checks each
multiplier's sign, and verifies cancellation in all 96 columns using
rational arithmetic. It does not trust a feasibility solver's verdict.
Mutating a multiplier or deleting a target row fails the check.

All terms in (4) are nonnegative under the hypotheses, so every target
row is zero. Thus `A_s=0` and `mu(q)A_s+C_s=0` for every binary digit,
giving `C_s=0`; also every `alpha_q=0`, and all three left drops vanish.
On a binary word the entire sum in (1) is therefore `beta_r`. There
are only eight such constants. The rank cannot grow with the value or
binary length of the represented positive integer.

It would be incorrect to assert that every rule drop is zero in this
enlarged class. Set all digit costs and terminal slopes to zero, put
`beta_7=0` and put `beta_q=1` for `q!=7`. This is weakly nonincreasing:
auxiliary rules preserve the value, no dynamic rule leaves residue
seven, and every other dynamic step starts with charge one. For
example the permitted step `14 -> 7` has a strict drop. Such a drop
only detects exit from the full survivor class and gives no coercive
bound on that class.

## Signed charges with affine storage

Suppose the charges in (1) may be signed, but their positivity is
certified by the affine functions in the statement. Define

\[
 \widetilde c_s(p)=c_s(p)+\phi_r(ap+b)-\phi_q(p),
 \qquad \widetilde H_q(p)=H_q(p)-\phi_q(p).           \tag{5}
\]

These are affine on each prescribed residue and individually
nonnegative. Along a valid word their sum telescopes to

\[
 \widetilde F(w)=F(w)-\phi_1(1).                     \tag{6}
\]

The exact positive left boundary makes the subtracted quantity one
constant for all words. Every rule drop is unchanged. Apply the result
above to `F tilde`: its left drops vanish and its binary-word values
are bounded. Adding back the constant proves the same two conclusions
for the signed original. This does not characterize all possible
proofs of whole-word positivity; a nonlinear storage function or
another global argument is outside (5).
