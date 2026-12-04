---
name: theory/spine_potential/L10497_ge_small_centered_arc/_proof
title: "A smaller centered arc excludes rational-power orbits: proof"
desc: "An elementary eight-pattern exclusion for a smaller centered arc."
tags: []
sources: []
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T16:55:00Z
---

# A smaller centered arc excludes rational-power orbits: proof

Use $p=243,q=128,\rho=p/q,\sigma=q/p$. First suppose
$\|\eta\rho^n\|<1/p$ at every index. Write
$\eta\rho^n=M_n+\theta_n$ with $M_n\in\mathbb Z$ and
$|\theta_n|<1/p$. Then
$$d_n=qM_{n+1}-pM_n=p\theta_n-q\theta_{n+1}\in\{-1,0,1\}.$$
If $d_n=1$, then $\theta_n>(1-q/p)/p>0$; if $d_n=-1$, the sign
is negative. Between nonzero $d$'s the relation is
$\theta_n=\sigma\theta_{n+1}$. Two successive nonzero $d$'s with the
same sign would therefore force $|\theta_n|>1/p$ at the first one.
Consequently their signs alternate. There are binary digits with
$d_n=\epsilon_{n+1}-\epsilon_n$. Put $y_n=qM_n-\epsilon_n$; then
$$qy_{n+1}=py_n+R\epsilon_n.$$
If its source were 0 or $-1$, integrality would force the constant
digit control, hence $M_n=0$ and $\eta=0$. Thus for $\eta\ne0$ the
[[research/spine_potential/ge_bin_source_forms/dictionary|ordinary-integer aperiodicity argument]]
applies (positivity is unnecessary for that particular assertion).

Conversely an infinite ordinary survivor outside $\{0,-1\}$ has
$C\ne0$, and $M_n=(y_n+\epsilon_n)/q$ is integral because its legal
residues are 0 and $-1$. With $\eta=C/q$ one has
$\theta_n=(\phi_n-\epsilon_n)/q$, and
$$p|\theta_n|=(1-\sigma)\sum_{j\ge1}
  {\bf1}_{\epsilon_{n+j}\ne\epsilon_n}\sigma^{j-1}<1.$$
The strict inequality follows from aperiodicity. Reflection supplies
a positive survivor from a negative one. This is the all-coset
equivalence at halfwidth $1/p$, not an equivalence for coset 106 alone.

Now suppose $|\theta_n|\le4/(5p)$ at every index. The following four
words and their complements are forbidden, since even their truncated
contributions to the last series exceed $4/5$:

| Word | Truncated contribution |
| --- | --- |
| 0111 | $12251755/14348907$ |
| 011011 | $701671107235/847288609443$ |
| 0110101 | $166956020152505/205891132094649$ |
| 01101001 | $40115905357141915/50031545098999707$ |

If there are finitely many changes, the word is eventually constant.
Otherwise, after its initial run, all run lengths are 1 or 2, by the
first forbidden word and its complement. A run of length 2 cannot be
followed by one of length 1: the next run of length 2 gives 011011
(up to complement); if the next run has length 1, a following run of
length 1 gives 0110101, while a following run of length 2 gives
01101001. In the latter two cases include the first bit of the next
run. Thus runs are eventually all of length 1 or all of length 2.
The word is eventually constant, alternating, or periodic 0011 up
to phase and complement, contradicting ordinary-integer aperiodicity.

There is therefore at least one index with distance greater than
$4/(5p)$. Apply the same argument to each nonzero $\eta\rho^m$ to
obtain infinitely many indices.

The gap to $1/p$ is substantive. At normalized halfwidth 1 the
displayed series permits every formal binary word. Even the class
with neither 000 nor 111 has positive entropy and obeys
$$p|\theta_n|\le\frac{1+\sigma}{1+\sigma+\sigma^2}
 =\frac{90153}{106537}<0.847,$$
by grouping future positions into triples, each containing at most
two symbols opposite to $\epsilon_n$. These are formal error words,
not constructions of ordinary integer orbits or nonzero real $\eta$
whose nearest integers realize those words.


## Verification record

Author-recorded complete argument. The linked finite evidence checks the stated examples and algebraic specializations. It supplies no independent review of the general proof and no standing for GE_bin. No external theorem is imported as an unproved arithmetic stopping premise.
