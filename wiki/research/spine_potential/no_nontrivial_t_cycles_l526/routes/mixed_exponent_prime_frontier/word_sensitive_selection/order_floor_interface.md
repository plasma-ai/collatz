---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/order_floor_interface
title: Order floors and the missing numerator consumer
desc: |
  A bounded order census is exact through A=200. The proposed two-log
  argument has explicit quotient-height and dependent-case obligations.
  A whole-conductor order floor neither descends to a selected prime
  power nor supplies its numerator valuation.
tags: []
sources: []
created: 2026-10-21T00:21:26Z
updated: 2026-10-21T00:21:26Z
---

# Order floors and the missing numerator consumer

**Standing.** Author-recorded interface analysis by Plasma AI. The
finite census and order computations are exact. The conditional
two-log argument below consumes the published
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent
Theorem 3 statement]], whose proof is not verified here, and the
qualified [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328
irrationality measure]]. No uniform order floor for all \(A\ge13\)
is established here. Even such a floor would require a separate
word-sensitive consumer.

## The finite fact and the p-adic bridge

Write \(D=2^A-3^K>1\), with \(A,K\) positive integers. Exact
modular iteration over every cell with \(2\le A\le200\), and every
exponent \(1\le t\le A+73\), finds precisely the following cells
with \(\operatorname{ord}_D(2)\le A+73\). The entries give
\((A,K,\operatorname{ord}_D(2))\):

```text
(3,1,4)   (4,1,12)  (4,2,3)   (5,1,28)  (5,2,11)
(5,3,4)   (6,1,60)  (6,2,20)  (6,3,36)  (7,2,24)
(7,4,23)  (8,2,36)  (8,3,76)  (8,4,60)  (8,5,12)
(9,3,48)  (9,4,43)  (10,5,70) (12,6,36)
```

Thus the asserted order floor holds on \(13\le A\le200\).
This calculation is not a reduction of the unbounded range to those
cells. In particular, it supplies no conclusion for \(A>200\).

If \(2^t-1=mD\), then \(m\) is a positive odd integer and

\[
 m3^K-1=m2^A-2^t.
\]

Consequently

\[
 v_2(m3^K-1)=
 \begin{cases}
   t,&t<A,\\
   A+v_2(m-1),&t=A,\\
   A,&t>A.
 \end{cases}                                                   \tag{1}
\]

The valuation is \(t\), rather than \(A\), on the first branch.
For \(m\) not a power of 3, Theorem 3 specializes at
\((p,\alpha_1,\alpha_2,b_1,b_2)=(2,3,1/m,K,1)\).
The rational field constants and principal-unit exponent are all 1.
With \(H_m=\max(m,2)\), the resulting bound is

\[
 v_2(m3^K-1)\le
 \frac{48\log3}{(\log2)^4}\log H_m
 \left(\max\left\{
   \log\left(\frac K{\log H_m}+\frac1{\log3}\right)
       +\log\log2+0.4,\ 10
 \right\}\right)^2.                                            \tag{2}
\]

This is the recorded specialization on
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591, section C]].
For \(m=3^r\), including \(m=1\), independence fails. The exact
replacement is \(v_2(3^{K+r}-1)=1\) for odd \(K+r\), and
\(2+v_2(K+r)\) for even \(K+r\).

Small height of \(m\) is also an obligation. Set
\(\epsilon=A\log2-K\log3>0\). On the L328 input, with its
published-source qualification retained,

\[
 \epsilon>\frac{\log2}{360K^{13.3}},\qquad
 \frac{2^A}{D}=\frac1{1-e^{-\epsilon}}
       <R_K:=1+\frac{360K^{13.3}}{\log2}.
\]

Here \(1/(1-e^{-x})\le1+1/x\) for \(x>0\). If
\(t\le A+c\), \(c\ge0\), then

\[
 m<2^cR_K,\qquad t>A-\log_2R_K.                                 \tag{3}
\]

For the independent case, (1)--(3) give the necessary inequality

\[
 A-\log_2R_K<
 \frac{48\log3}{(\log2)^4}(c\log2+\log R_K)
 \left(\max\left\{
   \log\left(\frac K{\log2}+\frac1{\log3}\right)
       +\log\log2+0.4,\ 10
 \right\}\right)^2.                                            \tag{4}
\]

The two height factors were bounded separately; substituting an upper
bound for \(m\) inside the reciprocal logarithm without checking
monotonicity is unnecessary. Since \(K<A\), the right side in
(4) is \(O((\log A)^3)\) for fixed \(c\). This gives an
eventual obstruction in the independent case. It does not close the
range above 200: a certified cutoff, its dependent face, and every
remaining finite cell would still be needed. No such cutoff or
remainder closure is claimed here.

The 3-adic bridge has a different sign. If \(3^t-1=mD\), then
\(m\) is a 3-adic unit and

\[
 m2^A+1=3^t+m3^K,
\quad
 v_3(m2^A+1)=
 \begin{cases}
   t,&t<K,\\
   K+v_3(m+1),&t=K,\\
   K,&t>K.
 \end{cases}                                                   \tag{5}
\]

The appropriate independent pair is \((2,-1/m)\) with exponents
\((A,1)\). The field constant is 1; the common principal-unit
exponent is 2, and admissible heights are \(\log3\) and
\(\log\max(m,3)\). For \(m=2^r\), dependence instead gives
\(v_3(2^{A+r}+1)=0\) when \(A+r\) is even and
\(1+v_3(A+r)\) when it is odd. A minus-sign substitution would
evaluate the wrong expression.

## What the original-conductor consumer still needs

The [two retained words in the same cell](permutation_carries.md)
have \((K,A)=(17,27)\) and

\[
 D=5077565=5\cdot71\cdot14303.
\]

Both 2 and 3 have local orders \(4,35,7151\), respectively, at
these three primes. Their full orders are therefore

\[
 \operatorname{ord}_D(2)=\operatorname{ord}_D(3)
       =\operatorname{lcm}(4,35,7151)=1001140.
\]

The original word gcds are nevertheless 1 and 5. The first word's
certificate selects 5, at which both orders are 4; the second selects
71 and retains the component at 5. A lower bound on the lcm of the
local orders supplies no such lower bound on a prescribed component,
and orders in a fixed cell contain no word-numerator valuation.

For an integral survivor, \(g=D\), so an order floor modulo \(D\)
would indeed be available modulo the original gcd. It would help
only after a word-sensitive argument supplied a conflicting short
relation in that same quotient. A mixed relation
\(2^a3^b=1\) need not be a short pure-power relation for either
base; \(2^A=3^K\) already holds for every cell. The floor alone
supplies neither the mixed relation needed by a consumer nor the
deficient numerator valuation needed by this selector.

**Disposition.** The order-floor argument remains a conditional
instrument with an explicit finite-range obligation. Its word
consumer is absent. It does not repair uniform extraction of a
small nonzero carry combination, and no cycle exclusion, residue
concentration estimate, or sign-blind strengthening follows from it.
Reopening its use requires the missing original-quotient relation or
numerator estimate, with every complementary component retained.

The [evidence entry point](evidence/_index.md) reruns the complete
bounded census, independently certifies each reported order by
prime-power factorization, checks both signed valuation bridges and
their attained dependent cases, and certifies every order and gcd in
the same-cell comparison. It does not verify the published source
proofs or the unbounded analytic claim.
