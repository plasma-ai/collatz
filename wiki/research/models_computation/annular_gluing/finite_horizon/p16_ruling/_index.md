---
name: research/models_computation/annular_gluing/finite_horizon/p16_ruling
title: "Logical strength of the coefficient-sixteen rank supplier"
desc: "A focused implication review: P16 implies Collatz directly; the converse remains an exact bounded-window question, with full-horizon integer controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T19:41:09Z
---

# Logical strength of the coefficient-sixteen rank supplier

[[research/models_computation/annular_gluing/finite_horizon/_index|..]]

[[research/models_computation/annular_gluing/finite_horizon/p16_ruling/evidence/_index|evidence/]]: Preserved corpus subjects, precise reading depth, and an independent full-horizon integer checker for the focused implication review.

***

**Ruling: at least as strong as Collatz; equivalence remains open.**
The universal ordinary-integer statement \(P_{16}\) implies that every
positive integer reaches 1, by well-founded descent of its own integer
rank. The implication needs no cumulative-cost estimate, word-counting
bound, residue exclusion, or separate infinite-climb hypothesis.
The converse has not been established. Consequently this supplier is
not a strictly weaker intermediate target. This conclusion does not
assert that it is strictly stronger, or that its finite-window formulation
cannot be useful.

This is a focused implication review conducted on 2026-10-26, separately
from construction and management of the proposed argument. The supplied
sketch was explicit review context. This is not a whole-statement tier
audit, proves no universal supplier, and changes no claim's tier.
The exact corpus subjects are retained in the
[evidence index](evidence/_index.md). The deciding tests are the rank
descent argument below and the missing bound on the first rank-drop time.

## The exact statements

Let \(C\) denote the assertion that every positive integer reaches 1
under the ordinary Collatz map. Equivalently, every positive odd integer
reaches 1 under

\[
S(n)=\frac{3n+1}{2^{a(n)}},\qquad a(n)=v_2(3n+1),\qquad S(1)=1.
\]

The equivalence here just removes the initial and intervening divisions
by 2; all hitting times below count odd-map steps.
For a positive integer coefficient \(c\), define

\[
A_s(n)=\sum_{i=0}^{s-1}a(S^i n),\qquad
H_c(n)=\lfloor c\log_2 n\rfloor,\qquad
J_c(n)=\max\{s\ge0:A_s(n)\le H_c(n)\},
\]
\[
\lambda_c(n)=\max_{0\le s\le J_c(n)}(19s-10A_s(n)),\qquad
R_c(n)=n^{10}2^{\lambda_c(n)},\qquad
T_c(n)=1+J_c(Sn).
\]

The subject, L5011, is exactly

\[
P_{16}:\quad
\forall m\in\mathbb Z_{>0}\text{ odd},\quad
m>1\Longrightarrow
\exists t\in\{1,\ldots,T_{16}(m)\}:
R_{16}(S^t m)<R_{16}(m).
\]

Every rank uses the full horizon starting at its own argument. In
particular, the horizon used to evaluate \(R_{16}(S^t m)\) is not
truncated at \(T_{16}(m)\). The statement quantifies over all original
positive odd integers, including those that converge. It is not restricted
to hypothetical counterexamples to \(C\), and the ruling is on this
integer form, not a relaxed rational word or formal-tape form.

These definitions need no convergence premise: \(A_s(n)\ge s\), so
\(J_c(n)\le H_c(n)<\infty\). The empty prefix makes
\(\lambda_c(n)\) a nonnegative integer. Hence
\(R_c(n)\in\mathbb Z_{>0}\), \(R_c(n)\ge n^{10}\), and \(R_c(1)=1\).

## Direct implication to convergence

Assume \(P_{16}\), and start from one positive odd integer \(m>1\).
At every jump start \(x>1\), choose the first permitted time of strict
rank decrease and follow that actual segment of the same orbit. If 1 is
encountered, convergence is established. Otherwise the next jump start
is another positive odd integer greater than 1, where \(P_{16}\)
applies again. An orbit avoiding 1 would therefore produce an infinite
strictly decreasing sequence

\[
R_{16}(x_0)>R_{16}(x_1)>R_{16}(x_2)>\cdots
\]

of positive integers. This is impossible. Equivalently, a last jump
endpoint greater than 1 would admit another jump. This proves
\(P_{16}\Rightarrow C\), including exclusion of nontrivial cycles and
unbounded orbits.

This uses only the subject's definitions and elementary integer descent.
The sketch's earlier accounting and arithmetic estimates are unnecessary
for this implication. They therefore do not make the remaining universal
supplier logically weaker than the win.

## The quantitative consumer checks out

Write \(\lambda=\lambda_{16}(m)\), and set

\[
N=m2^{\lceil\lambda/10\rceil},\qquad
q=\left\lfloor\frac{N-1}{2}\right\rfloor,\qquad
L=1+16\bigl(\operatorname{bitlength}(N)+1\bigr).
\]

Every jump start has rank at most \(R_{16}(m)\le N^{10}\), hence
address at most \(N\). Strictly decreasing ranks make these starts
distinct. There are exactly \(q\) positive odd integers greater than 1
at most \(N\), so there are at most \(q\) nonterminal jump starts.
At such a start \(x\), \(Sx<2x\le2N\), and

\[
T_{16}(x)\le1+H_{16}(Sx)\le L.
\]

Thus the first hitting time satisfies \(\tau(m)\le qL\).
Only jump starts are bounded by \(N\); intermediate orbit values and
intermediate ranks may be larger. The time bound uses the size of
\(Sx\) and \(J_{16}(Sx)\le H_{16}(Sx)\), not a bound on those
intermediate values. Every later rank is still evaluated completely.
This addresses the possible hidden escape or truncated-window failure.

Also \(19s-10A_s\le9s\), whence
\(\lambda_{16}(m)\le9H_{16}(m)\le144\log_2m\). Consequently

\[
N\le2m^{77/5}.
\]

For the cost claim, put \(\Lambda_c=\lambda_c/10\) and
\(X_c(n)=[19/10-a(n)+\Lambda_c(Sn)-\Lambda_c(n)]^+\).
The per-step bound in
[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007's finite-horizon accounting]]
can be checked directly. Along one orbit let
\(w_s=19s-10A_s\), \(K_t=A_t+H_c(n_t)\), and let \(\mu_t\)
be the maximum of \(w_s\) over \(t\le s\) with \(A_s\le K_t\).
Then \(10X_c(n_t)=(\mu_{t+1}-\mu_t)^+\).
For \(a(n_t)\ge2\), the next window is contained in the old one:

\[
K_{t+1}-K_t
\le a+\left\lceil c\bigl(\log_2(10/3)-a\bigr)\right\rceil\le0
\quad(c\ge8).
\]

The last inequality follows at \(c=8,a=2\) from
\(10^8<3^8 2^{14}\), and strengthens as either integer increases.
For \(a=1\), the horizon budget increases by at most \(c+1\),
admitting at most that many new indices; each scaled walk increment is
at most 9. Therefore \(0\le X_c\le9(c+1)/10\).
At 1 both local maxima vanish and \(X_c(1)=0\). It follows that

\[
\sum_{t\ge0}X_{16}(S^t m)\le\frac{153}{10}\tau(m)
\le\frac{153}{10}qL.
\]

The signed accounting identity also has the stated scope. With
\(V_c(n)=7(\log_2 n+\Lambda_c(n))\), before the first hit of 1,

\[
V_c(n_t)-V_c(n_{t+1})
=7\left(\frac{19}{10}-\log_2(3+1/n_t)\right)
-\frac7{10}(\mu_{t+1}-\mu_t).
\]

The first parenthesis exceeds \(1/7\) for odd \(n_t\ge3\), as
\(10^{70}<3^{70}2^{123}\). Replacing the signed increment by its
positive part gives the cumulative inequality, not an equality.
Adding seven times the remaining cost tail gives the claimed
nonnegative unit-descent potential. This is a valid consequence of
\(P_{16}\); it is not needed to prove its sufficiency.

## What convergence supplies to the converse

Define

\[
d_c(m)=\min\{t\ge1:R_c(S^t m)<R_c(m)\},
\]

with \(d_c(m)=\infty\) if the set is empty. For every fixed \(c\),

\[
C\quad\Longleftrightarrow\quad
\forall m>1\text{ positive odd},\ d_c(m)<\infty.
\]

The forward direction uses \(R_c(1)=1<R_c(m)\): a convergent start
has \(d_c(m)\le\tau(m)\). The reverse direction uses the same
integer-rank descent as above, with finite jumps of unrestricted length.
The universal quantifier is essential; one rank drop at one start does
not imply that start converges.

The additional assertion in \(P_{16}\) is the specific bound

\[
d_{16}(m)\le1+J_{16}(Sm)\qquad\text{for every positive odd }m>1.
\]

Neither eventual rank drop nor the finiteness of \(\tau(m)\) supplies
that inequality in the checked argument. The polynomial stopping bound
above is another conditional consequence; its existence is not a proof
of strict logical strength or of failure of the converse.

There is a precise sufficient horizon for each convergent start. If
\(H_c(m)\ge A_{\tau(m)}(m)\), the initial window contains every
walk maximum: after hitting 1, every valuation is 2, so \(w_s\)
decreases by 1 per step. The shifted maximum \(\mu_1\) cannot exceed
the original global maximum \(\mu_0\). The signed identity, or its
unscaled logarithmic form, then gives \(R_c(Sm)<R_c(m)\).
Thus convergence implies, for each \(m\), immediate rank descent for
all sufficiently large \(c\) depending on \(m\). Exchanging this
quantifier order for the fixed choice \(c=16\) is not justified.

The finite test at \(m=9,c=1\) shows why this distinction matters.
The orbit reaches 1 in six odd steps, but its shifted window has length
3 and visits \(7,11,17\), with ranks

\[
R_1(9)=892616806656,
\]
\[
R_1(7)=74049191673856,\quad
R_1(11)=13279961395712,\quad
R_1(17)=2015993900449.
\]

All three exceed the original rank. This refutes the parameter-free
pointwise inference from convergence to a fixed-window property. It
does not refute \(P_{16}\) or \(C\Rightarrow P_{16}\): at \(c=16\),
9 has \(T=22\) and immediate rank drop.

The first unresolved deciding test for equivalence is to derive the
displayed bound under \(C\), retaining the exact coefficient and every
future horizon. A stronger sufficient route would prove it for each
individual convergent integer. A finite falsification test instead needs
one positive odd integer whose complete \(P_{16}\) window has no lower
rank. If it also converges, that refutes the pointwise converse and
\(P_{16}\) itself. It does not by itself refute the global material
implication \(C\Rightarrow P_{16}\), since \(C\) quantifies over
all starts; with such a witness, that implication would amount to
\(\neg C\). No such coefficient-sixteen witness is supplied here.

## Controls with the same absolute unit and rank

For \(3n-1\) and \(5n+1\), replace only the affine numerator in
\(S\). Keep coefficient 16, slope \(19/10\), exponent 10, and each
state's own complete horizon. Every example is a single actual positive
integer orbit, and the additive term has absolute value 1. No scaling
or retuning of the slope is used.

| Map | Complete odd cycle | Minimum-rank state | \(H_{16}\) | \(\lambda_{16}\) | \(T_{16}\) |
| --- | --- | --- | --- | --- | --- |
| \(3n-1\) | \(5,7\) | 5 | 37 | 105 | 30 |
| \(3n-1\) | \(17,25,37,55,41,61,91\) | 17 | 65 | 159 | 48 |
| \(5n+1\) | \(13,33,83\) | 13 | 59 | 18 | 35 |
| \(5n+1\) | \(17,43,27\) | 27 | 76 | 0 | 29 |

At each listed minimum the smallest future rank in the complete shifted
window equals the starting rank. There is no strict drop at any later
time either, because the orbit is periodic. Thus both control analogues
of universal \(P_{16}\) and universal reaching 1 are false. The
qualitative rank proof still applies to these maps if its antecedent is
assumed; the controls violate that antecedent. The reverse implication
has a false global antecedent on both maps and gives no separation.
These are not witnesses of strict weakness in either direction.

Individual nonminimum states can pass a window while never reaching 1:
for example 7 descends in rank to 5 under \(3n-1\), and 5 fails the
supplier. Replacing the universal property by that single-state test
would change the question.
For \(5n+1\), the positive drift estimate used in the cost argument
also fails: \(19/10<\log_2 5\). This does not affect the abstract
integer-rank implication.

## Integrality, scope, and remaining question

The rank proof uses one coherent orbit in the positive odd integers,
not an ensemble of compatible words. Ordinary size defines its finite
horizons. Nonnegative integer exponents and integer states make its
ranks well-founded, while \(R(n)\ge n^{10}\) supplies the finite
address count. Positivity alone would not make an arbitrary real rank
well-founded.

The cost identity itself is algebraic and does not exclude rational
controls. On a rational orbit with fixed odd denominator and states at
least 1, a common denominator can also be cleared from the ranks, so
one should not claim that every extension of the order argument fails
for rationals. But the subject \(P_{16}\) makes no assertion on those
states. A generic 2-adic integer has no ordinary real size defining
\(H_c\). Neither changing the domain nor assigning a separate future
word at every window settles the integer predicate.

The direct descent proof, the quantitative consumer, and the relevant
finite-horizon accounting were checked. L5011 was inspected as an open
statement, not as a proved theorem. The word-information and relaxed
period-height results in the supplied sketch are not premises of this
ruling and were not independently verified here. The earlier failure of
G3 and the relaxed rational-word failures are therefore not used as
refutations of \(P_{16}\).

The retained independent evidence recomputes all four cycles, the short
horizon example, and nine named original integer windows, including
\(35140604398799008052524135\), whose first rank drop is at time 7
within its bound 822 and whose first hit of 1 is at time 899. It also
checks the sufficient start-dependent horizon on those nine examples.
These tests leave the universal coefficient-sixteen bound open.

The remaining question is exactly whether convergence of all integer
orbits forces that bound. The tested elementary descent and horizon
saturation arguments do not establish it. There is no independently
justified strict-weakness claim to attach to this stall step.
