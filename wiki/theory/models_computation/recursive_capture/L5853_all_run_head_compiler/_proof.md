---
name: theory/models_computation/recursive_capture/L5853_all_run_head_compiler/_proof
desc: "Exact argument and scope for L5853."
tags: []
sources: []
created: 2026-10-28T04:44:00Z
updated: 2026-10-28T04:44:00Z
---

# theory/models_computation/recursive_capture/L5853_all_run_head_compiler/_proof

***

## Counts and the finite pattern set

All affine words here act chronologically. They are evaluated at rational
companions without claiming that those companions are positive integer orbits.
Literal uses of the resulting words require the separate integer guards in
[[theory/models_computation/recursive_capture/L5854_guarded_run_interchange/_index|the guarded capture theorem]].

Write B(0)=c/2^{b_B}>0. Then

\[
 f_k(-2)=\frac{c2^{k+2}-3^{k+a_B}}{2^{k+b_B+2}}.
\]

Its numerator is odd. A word from -2 initially follows the literal integer
cycle -2,-3 until its first noninteger departure. After that departure its
reduced dyadic denominator grows by the binary cost: the numerator stays odd.
There are fewer than three initial binary units after removing whole ou loops,
and the first departure can save at most one binary unit. Thus every reduced
head has

\[
 a_h=k+\alpha,\quad b_h=k+\beta,\qquad
 b_B+2\leq\beta\leq b_B+5.
\]

This is a safe bound, not an assertion that every count occurs. The
[[theory/models_computation/L5843_affine_count_decoder/_index|fixed-count decoder]]
decides each finite remaining count exactly. The strict price condition gives

\[
 \alpha\leq\beta,\qquad
 2\beta-3\alpha<2b_B+4-3a_B.
\]

In particular \(\alpha\geq a_B+1\). The number of non-o letters is
bounded independently of k: if h has u_count u's and p_count p's, then
\(u_{\rm count}+2p_{\rm count}=\beta-\alpha\leq b_B-a_B+2\).
There are finitely many ordered non-o patterns \(e_1,\ldots,e_L\).

## Positive-offset separation

Fix such a pattern. Let j_i count the o letters before e_i, let u_i count
the u letters among e_1,...,e_i, and put

\[
 q=2/3,\quad K_i=4^{i-1}/3^{u_i}>0,\quad
 \gamma=\alpha-u_{\rm count}.
\]

Expanding every positive affine offset gives the exact equation

\[
 \sum_{i=1}^L K_iq^{j_i}=A+Cq^k,
 \qquad 0\leq j_1\leq\cdots\leq j_L\leq k+\gamma,
\]

where

\[
 A=2-3^{a_B-\alpha}2^{\beta-b_B-2},\qquad
 C=c2^{\beta-b_B}/3^\alpha>0.
\]

The following recursion is finite and exhaustive. At a positive residual A',
the least remaining exponent j satisfies
\(q^j\sum_{i\ {
m remaining}}K_i\geq A'\).
This bounds j above effectively. Enumerate all j between the preceding
exponent and this bound, subtract its summand, and remove that summand.
There are three possible residual signs:

- Positive: apply the same rule to one fewer term.
- Negative: positivity of the remaining sum forces
  \(Cq^k\geq-A'\), an effective finite upper bound on k.
- Zero: write each remaining exponent as k+v_i. Every summand
  \(K_iq^{v_i}\leq C\) bounds v_i below, and v_i<=gamma bounds it above.
  Enumerate this finite set, respecting order, and test
  \(\sum K_iq^{v_i}=C\) exactly.

Empty-term cases are checked directly. The recursion decreases the number of
terms. Negative residuals supply a finite union of bounded k ranges; solve
those queries by the complete count decoder. Zero residuals give finitely
many fixed prefixes followed by one variable odd run and a fixed suffix;
the ordering between the fixed and relative exponents gives the lower bound
on k. Families with initial ou may be reduced or discarded as redundant.
This proves termination and completeness for the stated query.

For each resulting family, coefficient comparison gives D(0)=B(0), after
absorbing initial zero o loops into the middle run. Put d=a_B-a_D. Its prefix
satisfies C_word(-2)=-3^t 2^{d-t-2} and s=d-t for an integer t>=0.
Indeed its dyadic numerator forces t>=0. This is the monomial interface;
it does not classify suppliers whose final companion is different.

## Complete monomial finishing

For a noninteger target -3^t 2^{d-t-2}, put
\(a_C=t+\alpha,b_C=t+\beta\). The same denominator bound and price test give

\[
 2-d\leq\beta\leq5-d,\qquad \alpha\leq\beta,
 \qquad 2\beta+2d-4-3\alpha<0.
\]

The positive-offset equation now is

\[
 \sum K_iq^{j_i}=2-2^{d+\beta-2}/3^\alpha.
\]

Every positive residual bounds its next exponent as above. A zero residual
with terms remaining is impossible. Each solution gives a fixed word C_0
followed by o^(t-t_0), with an explicit t_0>=0 ensuring a noninteger target
and a nonnegative final run length. Its full capture head is
C_0 o^(k+d-t_0) D; the split parameter t adds no new head.

For integer targets, a word from -2 that remains integer follows its
deterministic cycle. Once it leaves the integers, its denominator never
returns to one. The only integer monomials are -2 and -3 at (d,t)=(3,0)
and (3,1); their shared-reserve price is 2, so neither pays.

The finite recursion at d=-1,...,-8 gives:

| d | Number of reduced families | Best price |
| --- | --- | --- |
| -1 | 1 | 1/2 |
| -2 | 1 | 3/8 |
| -3 | 2 | 1/8 |
| -4 | 0 | none |
| -5 | 1 | 3/64 |
| -6 | 1 | 3/128 |
| -7 | 0 | none |
| -8 | 1 | 3/256 |

At d=-3 the prefixes are pou, price 1/8, and opoop, price 3/16.
Both are retained. The evidence executes the finite recursion without a t
cutoff and compares its entire outputs with separate finite word enumerations.

For d>=0, the inequalities also require beta>2d-4 and beta<=5-d;
hence d<3 for a noninteger target. For d=0,1,2 there are exactly 24
pattern/count cases. In each, the required right side exceeds sum K_i,
while q^{j_i}<=1. The evidence checks these rational inequalities exactly.
Together with the integer cases this excludes every d>=0.

## Scope and checks

The complete all-k computation gives one reduced family for B=p, none for
B=u, uu, uop, uou, uoop, uoou, and two for B=uoppu. Conservative finite
exception bounds are respectively 14,7,13,25,13,24,12,52; no extra
exceptional head occurs. The uoppu raw output contains an additional
initial-ou version of one family, removed in the reduced comparison.
The evidence compares 2048 complete fixed-count queries and 49 direct-word
queries; finishing uses 1288 fixed-count and 60 direct-word comparisons.
Each direct enumeration covers all 76459 reduced words of binary cost <=16.
These are checks of the implementation, not replacements for the finite
recursion proof. No efficiency bound for arbitrary B is asserted.
