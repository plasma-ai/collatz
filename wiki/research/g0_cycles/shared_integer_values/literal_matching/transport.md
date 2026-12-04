---
name: research/g0_cycles/shared_integer_values/literal_matching/transport
desc: Exact source-dominance propagation and bounded ternary costs retain every integer successor; the uniform lower bound is open.
created: 2026-10-28T05:01:44Z
updated: 2026-12-04T02:12:50Z
---

# research/g0_cycles/shared_integer_values/literal_matching/transport

***

Use the mod-nine floor graph on odd integers at least five prime to
three. Its edges have 3n+1=2^e m+18t with
0<=t<=floor((2^e-1)/18). The open
[[theory/g0_cycles/L8667_capped_floor_descent/_index|R9 assertion]]
requires every positive-gap capped path to end below its source.
All bounds and transitions below preserve one complete integer path.

## Complete source bound in a fixed cell

For fixed K,E with D=2^E-3^K>0, put

$$
\bar C=\sum_{j<K}3^{K-1-j}2^{\lceil Ej/K\rceil},\qquad B=\bar C/D.
$$

For a capped path, composition gives
2^E m=3^K n_0+C_t, with C_t=C-18 sum_j W_j t_j<=C<=Cbar.
If m>=n_0, then D n_0<=C_t<=Cbar, so n_0<=B. Its endpoint
also satisfies m<=B: its multiplier a=3^K/2^E is less than one,
and C_t/2^E<=(1-a)B. This bounds both endpoints of every possible
nondecreasing counterexample, not a sampled set. Intermediate values
need no height cutoff.

At level j retain a state (n,s) for the current integer value and total
exponent so far, labeled by the smallest initial source reaching it
through the caps. Retain a reconstruction chain for that label.
Initialize all allowed n_0<=floor(B) at (n_0,0). Enumerate every
permitted successor using

$$
m=\lfloor(3n+1)/2^e\rfloor,\qquad
R=3n+1-2^e m,
$$

checking m odd, m>=5, m prime to three and R divisible by nine.
Keep a successor only if its exponent sum is at most ceil(Ej/K)
and leaves at least one exponent per remaining step. At the last
level require total exactly E.

Two paths reaching the same (n,s) have exactly the same possible
continuations and remaining caps. A smaller source makes a terminal
nondecrease easier, so discarding a larger source cannot discard the
last counterexample. This proves completeness of the minimum-source
recurrence. It does not furnish a formula for its labels uniformly
over all cells.

## Complete finite calibrations

The full evidence tests all possible sources and successor choices
in these eight cells. There is no nondecreasing capped path in any
of them. A last level smaller than K means the state set becomes
empty there.

| K | E | floor(B) | last level | nonliteral transitions considered |
| --- | --- | --- | --- | --- |
| 17 | 27 | 207 | 17 | 0 |
| 41 | 65 | 1705 | 41 | 22 |
| 94 | 149 | 4803 | 72 | 147 |
| 147 | 233 | 9678 | 74 | 278 |
| 200 | 317 | 18469 | 74 | 503 |
| 253 | 401 | 39062 | 78 | 853 |
| 306 | 485 | 143790 | 95 | 3066 |
| 971 | 1539 | 477000 | 129 | 11051 |

The last cell processes 985379 states across all levels, with at most
158999 active states. The last two cells contain the counterexamples
to the short-boundary estimate. Thus that failure does not refute
complete path matching: here the full paths cannot reach the required
length from a possible nondecreasing source.

A separate calculation follows the entire reachable graph from every
domain vertex below 2^20, including all nonliteral successors and
without a height cutoff. It contains 566621 vertices and 999977 edges,
reaches value 17494428437, and admits an audited longest-path rank
of maximum 242. For example the ranks of 443 and 41 are 40 and 39,
despite the reversed order of their ordinary stopping times. This is
a finite graph result only.

## The bounded cost that retains the matching

For a fixed word, set W_j=3^(K-1-j)2^S_j and C=sum_j W_j. By
[[theory/g0_cycles/L8662_matched_remainder_criteria/_index|L8662]], a
closed positive integer path is characterized by

$$
C_t=C-18\sum_j W_jt_j>0,\quad D\mid C_t,
\quad0\leq t_j\leq\left\lfloor\frac{2^{e_j}-1}{18}\right\rfloor,
$$

apart from excluding the trivial all-one values when defining the
graph. The full cyclic boxes for (2), 1^4 2^6, (1,1,1,4), the
17-row monotone-domination word and 1^16,11 have respectively
1, 1, 1, 4 and 114 choices. Only (2) gives a positive integral
solution. The last box has 110 positive rational choices, none integral.

For a fixed endpoint m>=5 odd and prime to three, the same theorem
instead characterizes exactly the allowable sources by

$$
N(t)=2^E m-C+18\sum_j W_jt_j>0,\qquad
v_3(N(t))=K,\qquad n_0=N(t)/3^K.
$$

This is a bounded positive-cost congruence modulo 3^K, with one
additional nonzero ternary digit. The first two ternary digits of N
are unaffected by the remainders when K>=2. Later digits can change,
as the greedy-deletion counterexample demonstrates.

Define lambda_e(m) as the least sum_j W_jt_j among feasible vectors,
or infinity when none exists. The precise proposed uniform supplier
is

$$
18\lambda_e(m)>C-Dm
$$

for all capped positive-gap words and all relevant endpoints m<=B.
For a feasible vector this is exactly n_0>m. Its ordered weights,
bounded coefficients and full ternary valuation must remain together;
unrestricted Bezout coefficients or independently integral rows do
not solve this problem. The t=0 branch retains the original unit
cycle difficulty.

The complete endpoint boxes for word (4,1,5) at m=41 and for word
1^16,11 at m=126113 have unique allowable sources 1573 and 131071,
respectively. Their final remainders are 18 and 900. Every intermediate
integer is reconstructed by the evidence. These first tests leave
the bounded-cost supplier live, but give no uniform lower bound.

## Remaining link and repair choices

The hardest target link is exclusion of the zero-remainder integer
closed branch, equivalent to the cycle target in these coordinates.
The stronger R9 supplier is open for both zero and nonzero remainders.
Attack the ordered minimum cost or its exact source labels; a full
matched counterexample would decide whether to restrict the supplier
back to closure. Any alternative smaller-component operation must
retain a literal integer unit cycle and a single controlled maximum.
The
[[research/g0_cycles/shared_integer_values/literal_matching/failures|local failures]]
do not provide such an operation and do not preclude one.
