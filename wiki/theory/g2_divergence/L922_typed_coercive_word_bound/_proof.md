---
name: theory/g2_divergence/L922_typed_coercive_word_bound/_proof
desc: |
  Compatible outgoing residues make local weak inequalities survive
  contexts; auxiliary normalization and binary growth bound actual
  integer values without strict termination.
tags: []
sources: []
created: 2026-10-21T09:02:27Z
updated: 2026-10-21T09:02:27Z
---

# theory/g2_divergence/L922_typed_coercive_word_bound/_proof

This proves [[theory/g2_divergence/L922_typed_coercive_word_bound/_index|L922]]
at author standing. All numerical words start at the exact positive
integer one, as in
[[theory/g2_divergence/L917_positive_residue_rewrite_simulation/_index|L917]].

## The typed terminal boundary

For a digit word `w=s_1...s_k` starting in residue `q`, let
`out(w,q)` be the residue obtained by numerical digit evaluation.
The interpretation uses the opposite composition order:

\[
 F_w=F_{s_1}\circ\cdots\circ F_{s_k},\qquad
 R(w)=e_d^T F_w(r_{\operatorname{out}(w,1)}).         \tag{1}
\]

The right vector is selected by the actual outgoing state. It is not
an independent choice on each rewrite. Equivalently one can annotate
the right boundary by that state: an even rule is
`f_q R_(2q) -> R_q`, and an allowed odd rule is
`t_q R_(2q+1) -> 2_q R_(3q+2)`. This decoration is uniquely determined
on the valid language and erases to precisely L917's dynamics.

Nonnegative natural matrices are monotone for componentwise order.
An exchange has the same outgoing state on both sides. Its matrix
and constant inequalities therefore apply to the same interpreted
suffix vector, and every compatible prefix preserves the comparison.
A left conversion has no prefix; only the selected last coordinate
needs to be compared, again at the same suffix vector. A terminal
rule has no suffix. Its two right vectors can differ, but its stated
vector inequality is exactly the one needed before a compatible
prefix is applied. Thus every valid rewrite weakly decreases (1).

## Coercivity on canonical words is sufficient

Every valid word has a finite auxiliary reduction to its canonical
binary representation. If a trit has a binary digit before it, an
exchange is available; otherwise the first symbol is a trit and a
left conversion is available. These moves decrease L917's
lexicographic pair (trit count, binary-before-trit inversions), so
they stop with no trits. Value preservation and the exact leading
one give the unique binary representation. Hence

\[
 R(\operatorname{binary}(x))\le R(w)
 \quad\text{whenever }w\text{ represents }x.          \tag{2}
\]

For each binary digit the coefficient conditions imply
`(F_s(z))_d >= z_d+1` on all `z in N^d`. Iterating through a binary
word of length `ell`, from its nonnegative right vector, gives

\[
 R(\operatorname{binary}(x))\ge\ell
 =\lfloor\log_2 x\rfloor.                           \tag{3}
\]

Start at the binary word for `n`, perform one guarded terminal step,
and normalize to binary again. L917 identifies the represented
values with the actual shortcut orbit, so (1)--(3) give
`floor(log_2 x_t)<=K(n)` at every time before one is reached or the
depth guard fails. Consequently `x_t<=2^(K(n)+1)-1` there. On a
whole capped orbit the guard never fails. If one is reached, the
ordinary map thereafter stays in `{1,2}`. This proves the bound in
the statement, including `n=1`. No strict rule, termination conclusion,
growth-rate assumption or recurrence hypothesis is used.

## The scalar depth-one certificate

Take `d=1`, set each binary map to `z+1`, each ternary map to `z+2`,
and set `r_q=q modulo 2`. Then

\[
 R(w)=b(w)+2a(w)+(x\bmod2),                           \tag{4}
\]

where `b,a` count binary and ternary digits and `x` is the value.
Exchanges preserve both counts and the value. A left conversion
of ternary zero has drop one; the other two have drop zero. The
even terminal drop is `1-(q modulo 2)>=0`. At depth one, allowed
odd rules have even `q`; their left value is odd, their right value
even, and their exact rank drop is `1+1-2=0`. All maps have
coefficient one, and binary constants equal one, proving (3).

This same formula fails at depth two: the allowed rule
`t_1 R_3 -> 2_1 R_5` has rank `2 -> 3`. This is the actual positive
step `3 -> 5`, not a spurious state path. The failure of (4) does
not refute the conditional criterion or general coupled matrices.
