---
name: theory/models_computation/source_elimination/L10056_one_even_original_price/_proof
desc: "The complete one-even inverse minimum pays a continuing boundary at its own rank but cannot newly beat a fixed original price during persistent two-block continuation."
tags: []
sources: []
created: 2026-10-28T20:13:47Z
updated: 2026-10-28T20:13:47Z
---

# theory/models_computation/source_elimination/L10056_one_even_original_price/_proof

***

Write Ebar(z)=2z and Obar(z)=(2z-1)/3, the latter permitted only at
z=2 modulo 3. Let F_d(z) minimize h+1 over positive odd heads obtained
by inverse words using at most d Ebar letters. Their total lengths and
numbers of Obar letters are unrestricted. An empty minimum is infinity.

For completeness, the elementary recurrence from
[[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_index|L5268]]
can be re-derived by splitting at the first Ebar. If v=v3(z+1), its
initial Obar chain is

\[
q_j=\frac{2^j(z+1)}{3^j}-1,\qquad 0\le j\le v.
\]

Let B(z)=min{q_j+1:q_j odd}. Then

\[
F_0(z)=B(z),\qquad
F_d(z)=\min\left(B(z),\min_{0\le j\le v}F_{d-1}(2q_j)\right).
\]

Every partial Obar run is included. Finiteness follows from strict
lexicographic descent in (remaining even allowance, current positive
integer). Appending all legal Obar letters to an odd terminal head lowers
h+1 until 3 does not divide h+1, with no new even cost. Therefore the
minimum is attained at a canonical head and equals its full rank. This
terminal normalization does not permit pruning partial Obar runs before
an Ebar.

For d=1, if j<v then 2q_j is even and 1 modulo 3; it cannot reach an
odd head without a second Ebar. Only j=v can improve B. With q=q_v
and s=v3(2q+1),

\[
F_1(z)=\min(B(z),C(q)),\qquad
C(q)=\begin{cases}2^s(2q+1)/3^s&s\ge1,\\+\infty&s=0.\end{cases}
\]

For a canonical odd q>1, s=1 gives C(q)-(q+1)=(q-1)/3>0,
whereas s>=2 gives C(q)<=4(2q+1)/9<q+1. The improving condition
is exactly q=4 modulo 9.

For odd x=4 modulo 9, q=x and s>=2. The inverse word Ebar followed
by Obar^s gives the canonical head h=2^s(2x+1)/3^s-1. It is positive,
its increment is 3-free, and the reversed native word O^s E reaches x.
The raw head m=(4x-1)/3 has word OE and the same canonical rank.
For example x=679 is met by m=905 of rank 604 and by canonical head
603, whereas rho(679)=680. This pays x at its own price only.

## Earlier original price

For the exact seven-letter source maps, an odd endpoint y satisfies

\[
A:\quad 2y+1=\frac{27(9n+13)}{64},\qquad
B:\quad 2y+1=\frac{9(27n+35)}{64}.
\]

The displayed residual numerators are nonzero modulo 3, so the valuations
are exactly 3 and 2. Both endpoints are 4 modulo 9. Substitution into
the complete minimum yields

\[
F_1(y)=\frac{9n+13}{8}\ (A),\qquad
F_1(y)=\frac{27n+35}{16}\ (B).
\]

Both exceed n+1>=rho(n). Thus a strict reduction from the later boundary's
rank is not necessarily payment of the earlier original.

For the all-phase statement, an infinite {A,B} word consists of odd runs
of lengths r=2 or 3 separated by single E letters. Let a be the first odd
value of such a run. Since the next value after that E is odd, write

\[
a+1=2^r3^b u,\qquad \gcd(u,6)=1.
\]

The even endpoint after the r O letters is 3^(r+b)u-1 and the next odd
value y=(3^(r+b)u-1)/2. The increment y+1 is 2 modulo 3. Consequently

\[
\rho(a)=2^{r+b}u,\quad
\rho(y)=y+1=\frac{3^{r+b}u+1}{2}>\rho(a),\quad
2y+1=3^{r+b}u.
\]

The strict inequality uses r+b>=2. The F_1 formula gives
F_1(y)=rho(a). During the preceding O run, including its final even
value, removing the full initial Obar chain always yields the same
canonical q, so both B and C, and hence F_1, stay unchanged. Starting
from F_1(n)>=R and iterating this decomposition proves F_1(T^t(n))>=R
at every physical clock.

The hypothesis that each separating E is followed by an odd value matters.
For a finite prefix an unseen extra E can make the even endpoint's odd-part
rank lower before the first visibly mismatching parity letter. No barrier
for such an unknown final continuation is claimed. The finite evidence
includes one extra whole block and checks 28151 source clocks, besides
replaying full inverse words in the budget-six general-entry census.
