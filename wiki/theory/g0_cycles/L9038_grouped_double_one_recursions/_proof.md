---
name: theory/g0_cycles/L9038_grouped_double_one_recursions/_proof
desc: "Full-group descents for short-run clusters and the complete short alphabet."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9038_grouped_double_one_recursions/_proof

***

## Arbitrarily many S_1 before a long run

For G_(a,n)=S_1^a S_n, a>=0,n>=3, define

    T_(0,n)=131 2^(n-3)12,
    T_(1,n)=111411 2^(n-3)12,
    T_(a,n)=1113 (121)^(a-2)12211 2^(n-3)12 (a>=2).

The separate totals are K=3a+n+2,A=4a+2n+2. The saving is two
blocks at a=1 and one otherwise. Geometric summation gives

    N(G)=4*16^a*4^n+(171*27^a-160*16^a)3^n/11,
    D(G)=4*16^a*4^n-9*27^a*3^n,
    N(T)=7*16^a*4^n+(729*27^a-740*16^a)3^(n-1)/11.

For the third target case use V((121)^j)=V(121)(16^j-27^j)/(16-27),
with prefix 1113 and suffix 12211 2^(n-3)12. The first two cases follow
by the same fixed-word composition. Substitution proves
24N(T)=37N(G)+5D(G) for all a,n. A positive cyclic source in this
language contains a long run and hence parses cyclically into these groups.

## Every prefix on S_1,S_2 before S_3

For a word P on U=S_1,V=S_2 define T(P S_3) explicitly. If P is empty,
use 31121. Otherwise start with 411 if its first letter is U, and 3122
if it is V. Replace each remaining U by 211 and each remaining V by
1122; append 11121. The first replacement adds two divisions, the last
saves two, and every odd count agrees. The whole target has the original
K,A. It saves two blocks if P starts with U, one if P starts with V,
and one if P is empty.

Let F_w(x)=(3^K x+N(w))/2^A and
H_o(x)=(31x-61)/12,H_i(x)=(31x-73)/48. Direct substitution verifies
F_target H_start=H_end F_source in these six cases:

| Start | Source | Target | End | A change |
| --- | --- | --- | --- | --- |
| o | 112 | 411 | i | +2 |
| o | 1122 | 3122 | i | +2 |
| i | 112 | 211 | i | 0 |
| i | 1122 | 1122 | i | 0 |
| i | 11222 | 11121 | o | -2 |
| o | 11222 | 31121 | o | 0 |

The first equality is (279x-193)/256 on either side; the terminal one
is (7533x-6843)/3072. Composing along the prescribed target cancels
the division debt and yields 12N(T(P S_3))=31N(P S_3)-61D(P S_3).
This verifies an explicit recursion; it assumes no phase-graph completeness.
Since S_1 and S_2 have negative conductors, a positive cyclic word on
this alphabet contains S_3 and parses into the required groups.

## Complete-source consequence

For each language the fixed coefficients transport through all groups by
concatenation. Positive literal words and D>0 give positive target states.
The denominators 24,12 are units modulo the full D. Thus D|N transfers
to the complete target and every rotation. Fewer presented blocks give
smaller primitive rank for a primitive ordinary source. For repetitions,
construct on the primitive root and repeat. The exact gcd formula in the
[[research/g0_cycles/recursive_denominator_targets/algebra|algebra account]]
gives the claimed factors.

The naive first-group extension to S_2 S_3 fails: it demands numerator
54583 in cell (9,14), D=-3299. Its first forced valuations are 1,6,2;
six remaining positive exponents would exceed the division budget.
This is a failure of that extension, not an ordinary counterexample.
Neither language may be freely united with a different coefficient family.
