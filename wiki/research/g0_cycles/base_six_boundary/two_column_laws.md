---
name: research/g0_cycles/base_six_boundary/two_column_laws
desc: "The exact adjacent-column law space has zero quotient by constants and horizontal coboundaries; a positive dual also blocks strict unweighted local inequalities."
tags: []
sources: []
created: 2026-10-24T22:09:58Z
updated: 2026-10-24T22:09:58Z
---

# research/g0_cycles/base_six_boundary/two_column_laws

***

**Deciding question.** Does retaining two adjacent digits and their shared
carry produce a boundary observable that the single digit laws miss?
[[theory/g0_cycles/L1121_base_six_two_column_law_obstruction/_index|L1121 answers
no for the explicit class below]], at author standing. Its exact polynomial
rank certificate covers every positive geometric column weight. The quotient
by constant laws and horizontal coboundaries is zero. This refutes this
proposed supplier of arithmetic information for L526; it does not refute or
prove L526.

## Table, class and result

Set \(m_p=1+2p\), \(C_0=\{-1,0\}\), and
\(C_1=\{-1,0,1,2\}\). A tile
\(t=(p,q,a,b,k,l)\) obeys \(m_pa+k=2b+6l\). Its successor
\(u=(p,q,c,d,l,n)\) shares the same carry \(l\). There are 432
such pairs. Every pair occurs at two consecutive non-units columns of a finite
positive integer shortcut transition with the stated row parities. The
[constructive realization](../../../theory/g0_cycles/L1121_base_six_two_column_law_obstruction/_proof.md)
uses actual integer rows, literal units forcing and zero high carry. It does
not claim that independently selected pairs form an integer temporal cycle.

For a fixed \(\lambda>0\), take arbitrary densities \(F_p(a,c)\)
and arbitrary fluxes \(G_{pq}(t)\). The flux sees both carries and both
digits of its tile. The declared conservation equation is

\[
F_q(b,d)-F_p(a,c)=G_{pq}(t)-\lambda G_{pq}(u).     \tag{1}
\]

This gives 432 equations in 144 function values. Its complete solution is

\[
\begin{aligned}
F_p(a,c)&=A_p+h_p(a)-\lambda h_p(c),\\
G_{pq}(t)&=B_{pq}+h_q(b)-h_p(a),\\
A_q-A_p&=(1-\lambda)B_{pq}.
\end{aligned}                                                   \tag{2}
\]

The \(h\) terms are horizontal coboundaries: their sums reduce to end
digits. The \(A,B\) terms are constant laws. At weight one the full
space has dimension 15, and at every other positive weight dimension 12.
After quotienting by these stated trivial classes, neither case has a survivor.

The all-weight decision uses an exactly recomputed minor with determinant
\(\lambda^{38}(\lambda-1)^4\), supplemented by a rank-129 minor of
determinant one at \(\lambda=1\). Thus choosing an exceptional irrational
weight cannot evade this classification. The
[evidence](../../../theory/g0_cycles/L1121_base_six_two_column_law_obstruction/evidence/_index.md)
retains the selectors, reconstructs the whole table, and verifies the
determinants in exact arithmetic. No external automaton theorem is assumed.

## What the cycle sum detects

For temporally cyclic rows, weight the pair at column \(j\) by
\(\lambda^j\) and sum over \(j=0,\ldots,H-1\). The terminal flux
is evaluated on the additional tile at column \(H\). At each fixed column,
the \(h_q(b)-h_p(a)\) terms in (2) cancel around time. The resulting
boundary equation is

\[
(1-\lambda^H)\sum_i B_{p_i p_{i+1}}=0.           \tag{3}
\]

At weight one this is zero termwise. At any other weight (2) makes the sum of
the \(B\)'s telescope. Neither boundary's digits or carries are inspected.
In particular the laws do not observe the simultaneous extinction of an entire
carry vector. The
[finite-support argument](./_index.md) remains a real integrality restriction
on a globally matched rational cycle; (1) does not turn it into an obstruction.

The exact controls change hypotheses in the following ways.

| Control | Boundary or equation that differs | What the test finds |
| --- | --- | --- |
| Positive \(3x+1\) cycle \(1,2\) | Literal units carry \(p\), zero terminal tile | Every classified boundary sum is zero. |
| Negative \(3x+1\) cycles through \(-1,-5,-17\) | High digits are five; high carry is \(m_p-2\) | Same local table; the boundary sums still vanish. |
| Positive \(3x-1\) cycles through 5 and 17 | Odd units carry is \(-1\) | Same bulk table and zero high boundary; sums vanish. |
| Positive \(5x+1\) cycles through 13 and 17 | Odd digit multiplier is five | The formula (2) extends without reading carries and still gives identities. |
| Positive \(3x+5\) cycles through 187 and 347 | Odd units carry is five, with an enlarged reachable alphabet | The same carry-independent formula gives identities. |
| Positive rational \(3x+1\) cycles through \(187/5,347/5\) | Literal units rule, but no finite zero tail | They use the same compatible pairs; all boundary sums vanish. |

The last two multiplier and forcing comparisons extend the explicit formula
(2); they do not classify every law on the changed tables. The two rational
cycles are not integer counterexamples. Their role is to prevent an inference
from locally valid literal tiles to finite integer support.

## Inequality replacement tested

The immediate unweighted replacement asks for the residual of (1) to be
nonnegative on every compatible pair and strictly positive somewhere. This
also fails. Weight each pair by a positive function of its incoming carry:
three on the even branch, and \(1,2,2,1\) on odd carries
\(-1,0,1,2\). These weights annihilate the complete coefficient matrix
at \(\lambda=1\). Every input and output digit pair, for each fixed
\(p,q\), has total weight six, and the weighted incoming and outgoing
tile counts agree. Hence a sum of nonnegative residuals with these positive
weights is zero; every residual must vanish.

This is an exact first test of the inequality repair, not a numerical failure
to find a separator. Its scope is unweighted, universal, local inequalities
in the same density and flux class. Weighted inequalities and inequalities
conditioned on global realizability are outside it.

## Sketch and post-mortem

The boundary route now has the following standing.

1. **Held:** the literal digit table preserves the units forcing, sign-sensitive
   terminal boundary and finite positive integer support.
2. **Held:** adjacent pairs with a retained shared carry are individually
   realizable on finite positive integer transitions.
3. **False supplier:** a two-column conservation law in (1) survives modulo
   constants and horizontal coboundaries. L1121 gives the exact zero quotient.
4. **False immediate repair:** replace equality by an unweighted local
   inequality with strict slack on some allowed pair. The positive weighting
   above forces equality throughout the table.
5. **Open bridge:** a different quantity would have to exploit literal forcing
   and simultaneous global carry extinction, with a proved strictness or
   equality-case argument excluding every positive primitive cycle except
   \(1,2\). No such quantity or implication is supplied here.

Keeping the shared carry genuinely enlarges the ansatz: it allows a flux to
read a whole tile, and allows digit interactions in the density. The failure
is therefore not an appeal to the single digit theorem. Exact elimination
shows that the enlargement adds only coboundaries, whose end-digit effects
cancel around time. Changing the positive geometric weight cannot repair it;
the unweighted sign relaxation cannot repair it either.

The scoped decision is to reject this local supplier. There is no concrete
surviving candidate within the tested equality or inequality classes. A
replacement based on global boundary conditioning remains mathematically
possible, but its missing ingredient is a quantity and a proved bridge, not
finer solution of the finite systems already classified here.
