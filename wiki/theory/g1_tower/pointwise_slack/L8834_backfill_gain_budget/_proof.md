---
name: theory/g1_tower/pointwise_slack/L8834_backfill_gain_budget/_proof
desc: |
  Complete author-recorded argument for L8834.
tags: []
sources: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T02:39:59Z
---

# theory/g1_tower/pointwise_slack/L8834_backfill_gain_budget/_proof

***

All logarithms are base two. For a source-chain node, denote its source
child by A, the remaining children by B_1,...,B_(r-1), and their sum by P.
Put a_0=out(A), b_l=out(B_l), p=out(P), and d=out(gcd(A,B_1,...)).
Let j and t be the first omitted toll indices of A and P; use n for a
complete prefix. Let s and q be their largest leaf indices, with leaf
zero denoting the original source.

The complete prefix through leaf j equals
2^B_j 3^(E_n-E_j)m_j. All other included tolls have strictly larger
binary exponents. Thus v2(A)=B_j and v2(P)=B_t. In a subset the
largest leaf has the unique least ternary exponent, so
v3(A)=E_n-E_s and v3(P)=E_n-E_q. It follows that

```text
sm(P/g)=2^(B_t-B_j),
P/A=2^(B_t-B_j) 3^(-(E_q-E_s)) p/a_0,
Psi=log(P/A)+log(3)(E_q-E_s)-tau,
tau=log(p/d)+sum_l log(b_l/d) >= 0.                 (1)
```

Every quotient in tau is a positive integer: d is prime to six,
divides every child subtotal, and divides P. Ordinary integrality is
essential to its being at least one. All outside gcd factors are retained.

At a backfill node q=s. Equation (1) gives Psi<=log(P/A). Positivity
gives P>A, and H=P/g>=r>=2; hence for delta>=0 the positive part of
Psi-delta log H is also at most log(P/A). The ratios P/A over the
entire source chain telescope to X/x_0. Every ratio exceeds one, so
the subproduct over backfills is at most X/x_0. This proves the tree bound.

Set u_j=2^B_j m_j/3^E_j. The edge relation gives

```text
u_(j+1)/u_j=1/(1-alpha_j),
alpha_j=C_j/(2^K_j m_(j+1)).
```

Since m_(j+1)>=1 and the toll floor holds,
0<alpha_j<=2^(-49K_j/1000)<1. Also u_0=M and X/x_0=u_n/M.
Taking logarithms and summing proves the displayed upper bound.
If K_j tends to infinity, its summands tend to zero, so their sum is
o(n) by Cesaro convergence. Neither monotonicity of the clocks nor
summability is assumed. Since B_n/n tends to infinity, the budget is
also o(B_n).

A source join with t=j has no binary excess and Psi<=0. Thus the
only possible linear contribution is from joins advancing both t and q.
The argument establishes no bound on those record joins. It requires
positive ordinary integer subtotals; signed tolls remove the positivity
argument. Replacing three by five gives the same bookkeeping with
log(5)(E_q-E_s), not an exclusion of five-multiplier paths.

**Verification record.** Complete author argument. Exact finite checks
are supplemental; no independent review or formalization is asserted.
