---
name: theory/models_computation/L7731_height_charge_envelope_obstruction/_proof
title: "Full-interval height charges cannot rank every unit edge: proof"
desc: "Author-recorded proof with its exact domain, integer guards and limitations."
tags: []
sources: []
created: "2026-10-28T04:00:00Z"
updated: "2026-10-28T04:00:00Z"
---

# Full-interval height charges cannot rank every unit edge: proof

***

This proves [[theory/models_computation/L7731_height_charge_envelope_obstruction/_index|the stated claim]] at author standing.


The interval $[3^kn,3^k(n+1)]$ consists of positive integers.
Its largest valuation is

\[
b_k(n)=\operatorname{bitlength}((3^kn-1)\mathbin{\mathrm{XOR}}3^k(n+1))-1.
\]

To see this, a multiple of $2^b$ lies in an integer interval $[l,h]$
exactly when $\lfloor h/2^b\rfloor>\lfloor(l-1)/2^b\rfloor$.
The largest such $b$ is the highest differing bit of $l-1,h$.
The first multiple at that exponent has valuation exactly $b$.

For a linear charge $\alpha<\log_2 3$, the interval length $3^k$
guarantees $b_k(n)\ge\lfloor k\log_2 3\rfloor$, so its charged
supremum is infinite. For $\alpha\ge\log_2 3$, the upper endpoint
bound gives $F_\alpha(7)=3$, attained at $k=0,p=1$. At eleven,
$3^6\cdot11+173=8192=2^{13}$, so
$F_\alpha(11)\ge13-6\alpha$. The actual unit edge $7\to11$
therefore fails for $\alpha\le5/3$, with strict increase below that
endpoint.

For $\alpha\ge5/3$, similarly $F_\alpha(31)=5$. The values
of $b_k(62)$ for $0\le k\le11$ are

```text
1, 2, 4, 5, 6, 8, 9, 11, 14, 14, 19, 19.
```

The largest $b_k(62)-5k/3$ on these indices is $7/3$.
For $k\ge12$, the inequalities
$63\cdot3^{12}<2^{25}$ and $27<32$ give

\[
63^3 27^k<2^{15}32^k.
\]

Since $2^{b_k(62)}\le63\cdot3^k$, this bounds
$b_k(62)-5k/3$ strictly below five. The strict gap is uniform in the
tail: the positive ratio $63^3 27^k/(2^{15}32^k)$ decreases with $k$
and is already strictly below one at twelve. Consequently
$F_\alpha(62)<5=F_\alpha(31)$. The halving edge $62\to31$ is
an increase. All four endpoints of these two edges are ternary units.
For every finite linear member there is an actual strict increase, so
appending lower-priority lexicographic coordinates cannot repair it.

Now let $H\colon\mathbb N\to\mathbb Z$, $H(0)=0$, and
$C=F_H(2)<\infty$. The interval lower bound implies

\[
H(k)\ge\lfloor\log_2(3^k)\rfloor-C.
\]

Every charged term at $n$ is therefore strictly below
$\log_2(n+1)+1+C$. Because the terms are integers, this proves

\[
1\le F_H(n)\le\lceil\log_2(n+1)\rceil+C,
\qquad F_H(2^r-1)\le r+C.
\]

The lower bound follows at $k=0$: one of $n,n+1$ is even.
The bounded integer supremum is attained and is an integer.
Choose an integer $s\ge\max(2,C+1)$, set $r=2^s$, and start
at $N=2^r-1$. Its first $r$ steps are odd, with exact values

\[
n_j=3^j2^{r-j}-1\quad(0\le j\le r).
\]

Factoring $3^{2^s}-1$ shows its valuation is $s+2$: the initial
factor $3^2-1$ contributes three, and each following
$3^{2^i}+1$ contributes one. Thus $s+2$ further halvings give an
odd endpoint greater than one. This known finite path has $r+s+2$
edges, too many strict integer decreases for the initial bound $r+C$.

For the unit-domain conclusion, discard the first edge. The new source
is $3\cdot2^{r-1}-1$, its rank is at most $r+1+C$, and all
$r+s+1$ remaining edges and endpoints are units. This again exceeds
the available rank. Unit invariance follows directly from the two
native formulas. No assertion about unknown later orbit behavior is used.

For primitive centres, restrict $p\not\equiv0\pmod3$ when $k>0$.
Write $q=3^k$. For $\lfloor\log_2q\rfloor\ge2$, divide
$[2q,3q]$ by $2^{\lfloor\log_2q\rfloor-2}$. The interval contains
at least four consecutive integers, one odd and coprime to three.
Its multiple gives a primitive label of valuation at least
$\lfloor\log_2q\rfloor-2$. The smaller cases are immediate.
Thus the lower bound loses at most two; the integer-charge proof works
with $C+2$ and $s>C+2$. Subcritical linear charges still diverge.
The primitive linear witnesses $p=173$ and the $k=0$ witnesses
remain, and restricting the set cannot weaken the upper bounds.

The theorem does not exclude fractional nonlinear charges, tuples whose
coordinates are not these failed linear members, selecting one admissible
label instead of a supremum, or sparse source-dependent carry languages.
The unit-decrease clock argument specifically uses integer-valued charges.
