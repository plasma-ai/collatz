---
name: theory/g1_tower/L3187_cofinal_rank_two_returns/_proof
desc: Reduced two-row modules and overlapping rational approximants prove cofinal rank-two return.
tags: []
sources: []
created: 2026-10-26T18:10:00Z
updated: 2026-10-26T18:10:00Z
---

# theory/g1_tower/L3187_cofinal_rank_two_returns/_proof

***

Put $\mathcal M_N=\{(P,B):Pf-B\in q^N\mathbb Q[\![q]\!]\}$.
The degree of a row is the larger component degree. Its leading position
is the position of that leading term, with position two winning a tie.
There is a basis $r_1,r_2$ of this module with distinct leading positions,
degrees $\delta_1+\delta_2=N$, and determinant $Cq^N$, $C\ne0$.

Here is a construction including its justification. Start with $(1,0),(0,1)$
at $N=0$. Let $e_i=[P_i f-B_i]_N$. At least one discrepancy is nonzero:
otherwise every row in the module would have order $N+1$, whereas $(0,q^N)$
belongs to it. Among the nonzero discrepancies choose the pivot $p$ with
smallest ordered pair (degree, leading position). Replace its row by $qr_p$.
If the other discrepancy is nonzero replace the other row by
$e_pr_o-e_or_p$; otherwise retain it. A combination $A r_p+B r_o$ has
zero discrepancy precisely when $e_pA(0)+e_oB(0)=0$. This expresses it
as a polynomial combination of the two new rows, so they generate exactly
$\mathcal M_{N+1}$.

The nonpivot leading term cannot cancel: when its discrepancy is nonzero
the chosen pivot precedes it in the specified order; when zero its row is
unchanged. Thus the two leading positions stay distinct, the degree sum
increases by one, and the determinant is multiplied by $q$ and a nonzero
constant. Induction proves the assertions. Distinct leading positions also
give predictable degree:

$$\deg(A_1r_1+A_2r_2)=\max_i(\deg A_i+\delta_i)$$

for nonzero summands. If their degrees tie, the larger leading position
cannot cancel against the other row.

At $\theta\ne0$ the two row images are independent since their determinant
is $C\theta^N\ne0$. Consequently the degree-at-most-$n$ image has rank
two when both $\delta_i\le n$, and rank one when exactly one fits.
For large $n$, $N_n\le2n+1$, so at least one row fits. If rank two does
not occur cofinally, rank one therefore holds at every sufficiently large
level. Choose its smaller row $s_n=(P_n,B_n)$. Its degree satisfies

$$\deg s_n\le N_n-n-1.$$

The cross determinant $P_nB_{n+1}-P_{n+1}B_n$ is divisible by $q^{N_n}$,
because both pairs approximate $f$ to at least that order. But its degree
is at most $N_n+N_{n+1}-2n-3<N_n$, so it is zero. A nonzero such row
has $P_n\ne0$, since otherwise $B_n$ would have degree at least $N_n$.
All ratios $B_n/P_n$ are consequently one fixed rational function $R$.
It is regular at zero: the agreement $P_nf-B_n=O(q^{N_n})$, with
$\deg P_n<N_n$, rules out a pole after cancellation. Furthermore,

$$\operatorname{ord}_0(f-R)\ge N_n-\operatorname{ord}_0P_n\ge n+1.$$

Letting $n$ increase proves $f=R$, the required contradiction.

For the stated carry series, each run of $d$ ones gives at least $d-1$
consecutive zero coefficients. Infinitely many separating zeros give
infinitely many later positive coefficients. If this series were rational,
its coefficients would satisfy a homogeneous recurrence of fixed finite
order beyond a fixed index: multiply by a polynomial denominator with
nonzero constant term. A sufficiently late zero block at least that long
forces every subsequent coefficient to be zero. A denominator of degree
zero instead makes the series a polynomial. Both conclusions contradict
the carry coefficients. This proves the application.

This argument only gives occurrence. The cycle controls have bounded odd
runs and rational carry series, so they fail its nonrationality hypothesis.
No integer height estimate follows from the module degrees.
