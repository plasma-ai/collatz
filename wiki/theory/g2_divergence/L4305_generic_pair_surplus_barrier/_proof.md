---
name: theory/g2_divergence/L4305_generic_pair_surplus_barrier/_proof
title: Proof of L4305
desc: |
  Complete author argument for L4305, with its scope and controls.
tags: []
sources: []
created: 2026-10-26T14:51:00Z
updated: 2026-10-26T14:51:00Z
---

# Proof of L4305

***

**Verification.** Author-recorded; no independent review is claimed.


Use $F_1(z)=3z/2$, $F_0(z)=(z+1)/2$ and write
$P_t=3^{O_t}/2^t$, $R_t=E_t/2^t$, $C_t=E_t/3^{O_t}$.
The word content is $g_w=\gcd(3^{O_w}-2^{|w|},E_w)$.
The complete pulled-back return has coefficient pair

\[
2^s(P_s-P_t,R_s-R_t)
\]

and odd content $g_w3^c$. To see the content directly, set
$a_w=3^{O_w}$, $b_w=2^{|w|}$, $k=(a_w-b_w)/g_w$ and
$n=E_w/g_w$. The pair after dividing by $g_w$ is
$(k3^{O_t},kE_t+2^tn)$. Since $\gcd(k,n)=1$ and $k$ is odd,
the second entry is coprime to $k$; its remaining common divisor is
exactly $3^{\min(O_t,v_3(2^s(R_s-R_t)))}$. Here $3\nmid g_w$,
because $O_w\ge1$.

Each infinite tape has its unique two-adic source from its nested
parity cylinders. If two shifted tails first differ at offset $v$,
their source difference has valuation $v$: through matching bits the
difference is multiplied by an odd number and divided by two at every
step, and at the mismatch it is odd. The raw evaluation therefore has
valuation $s+v$, unchanged by the odd content division. Its normalized
surplus is the $S$ in the statement. These are formal prefix data; no
positive real trajectory is asserted to have the tape as its admissible
parity history.

## Growth and shallow present-dominated cuts

The strong law gives $O_t=\rho t+o(t)$ and hence
$P_t=2^{\gamma t+o(t)}$. The increment of $C_t$ at a zero bit is
$2^t/3^{O_t}=1/P_t$, and its increment at a one is zero. Thus
$C_t\uparrow C_\infty<\infty$ and
$Y_t=(1+C_t)P_t$. The stated growth and reciprocal summability follow.

Fix a sufficiently large integer $d$. Condition on $d$ leading ones
followed by zero. At offsets $0\le j\le d$, depth is $d-j$, which
satisfies the present-domination inequality. Beyond that fixed prefix,
the chance that depth at $j$ exceeds $d+2j/3$ is at most
$\rho^{d+2j/3}$. The union bound is at most
$\rho^d/(1-\rho^{2/3})<1$ for large $d$. Consequently a depth-$d$
present-dominated cut has positive probability. The Bernoulli shift is
ergodic, so these cuts occur with positive frequency, in particular
cofinally. This proves formal H2, without a global depth bound.

## Uniform contact bounds

Let $\theta=\rho$ and $\kappa=1/(2-\rho)$; both are below one.
For the common forward contact at two distinct starts,

\[
\Pr(v\ge m)\le\rho^m.
\]

Reveal coordinates chronologically: each required equality fixes the
new bit from an earlier bit, even when the two blocks overlap.

For backward contact, extend the tape independently to the past.
At a cut let $a_0,a_1,\ldots$ be the zero-run lengths between successive
past ones. They are independent with
$\Pr(a_k=l)=\rho(1-\rho)^l$. In $\mathbb Z_3$ define

\[
\widehat R=\sum_{k\ge0}3^k2^{-e_k}(1-2^{-a_k}),
\qquad e_k=a_0+\cdots+a_{k-1}+k.
\]

Conditional on the previous complete run lengths, the next base-three
digit of a prescribed residue permits at most one parity of $a_k$:
$1-2^{-a_k}$ is $0$ or $2$ modulo three. The larger parity
probability is $\kappa$. Induction gives

\[
\sup_x\Pr(\widehat R\equiv x\pmod{3^m})\le\kappa^m. \tag{1}
\]

The induction conditions on full lengths, so dependence of later
coefficients on those lengths does not require independent digits.
If $O_t\ge m$, the stationary deposit agrees with $R_t$ modulo
$3^m$: the contribution before time zero is multiplied by $3^{O_t}$.
For $O_w\ge1$, $P_w-1$ is a three-adic unit, and $c\ge m$
requires

\[
R_t\equiv-\frac{R_w}{P_w-1}\pmod{3^m}.
\]

The target is determined by the future window, independently of the
extended past. Equation (1) bounds its probability by $\kappa^m$.
If $O_t<m$, the contact event is empty. Union over the $s$ possible
left endpoints, choosing thresholds $3\log s/\log(1/\rho)$ and
$3\log s/\log(1/\kappa)$, gives summable failure bounds. Hence
uniformly over all pairs ending at $s$, $v,c=O(\log s)$ almost surely.
The same forward estimate also shows that no two infinite tails agree.

## Full height and all-prime content

Choose $\log2/\log3<\rho'<\rho$. The exponential Markov bound
on $e^{-aO_w}$, with a sufficiently small $a>0$, gives
$\Pr(O_w<\rho'|w|)\le e^{-b|w|}$ for some $b>0$.
A union bound and Borel--Cantelli therefore ensure that, eventually,
every window ending at $s$ of length at least $C\log s$ has
$O_w\ge\rho'|w|$. Its multiplier is at least two, and
$K\ge(P_w-1)P_t\ge P_s/2$.

For a shorter window of length $l$, the nonzero integer
$3^{O_w}-2^l$ gives $|P_w-1|\ge2^{-l}$. Since
$P_t\ge P_s(2/3)^l$, we have $K\ge P_s3^{-l}$. Together,

\[
\log_2K\ge\gamma s-o(s)
\]

uniformly in the left endpoint. Finally
[[theory/g2_divergence/L4304_random_word_content_tail/_index|L4304 supplies the all-window bound]]
$\log_2g_w=o(s)$. Substitution proves the upper limit
$\max S/s\le-\gamma+o(1)$. For the lower limit choose $t=0$.
Eventually $P_s>1$, so $K(0,s)=Y_s-1$ has logarithm
$\gamma s+o(s)$, while $v$ and $\log_2g_w$ are nonnegative.
This proves the asserted limit.

## Exact scope

Formal H2, growth and reciprocal summability therefore do not force a
useful late **individual pair form**. They do not exclude the countable
positive-integer family from a probability-zero exceptional set. Almost
every tape has an irrational two-adic source, since a rational source
determines at most one tape and each tape has measure zero. General
linear forms on such sources can still have useful precision-height
ratios; no obstruction to all multiple-form suppliers is asserted.

The proof's content lemma works for the signed and quinary controls.
The signed periodic zero forms are special measure-zero tapes, and
the quinary positive source has its own shifted lattice and drift
$\rho\log_2 5-1$. A formal probability-one argument supplies no
integer nonvanishing in any of these maps.
