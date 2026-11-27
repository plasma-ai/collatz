---
name: theory/g0_cycles/L12360_binary_first_floor_coverage/_refutation
desc: "Exact complete-source counterexample to modulus-twelve first-floor coverage and its paid prefix repair."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:16:49Z
---

# theory/g0_cycles/L12360_binary_first_floor_coverage/_refutation

[[theory/g0_cycles/L12360_binary_first_floor_coverage/_index|The refuted universal statement]]

***

The literal word is retained in
`wiki/research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/assets/mod12_word.json`.
All numerical assertions below are checked by the owner's
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/_index|exact replay]].
Integer comparisons, not displayed decimal approximations, establish the
bounds. This is an author-recorded finite refutation.

## Source, quotient and all-pairs minimum

The word has $K=15601$, $A=24727$, with 6475 ones and 9126 twos.
Its full divisor $D=2^{24727}-3^{15601}$ is positive, has 24712 binary
digits, and $G=\gcd(N_0,D)=1$. All rotated numerators are distinct
positive odd integers greater than $D$. Thus the source is primitive,
has native forcing $c=D$, and satisfies all domain hypotheses. Its
primitive rank begins with $(E,b)=(9126,9126)$.

At zero-based cuts $i=15569$, $j=15549$, the common future is
$122212212222$, of length twelve and sum twenty-one. The previous
letters differ, and the next letters after this future differ. The
[[theory/g0_cycles/L12360_binary_first_floor_coverage/separation|complete binary transport]]
therefore gives the positive odd quotient

$$
U=\frac{N_{15549}-N_{15569}}{2^{22}}
 =\frac{N_{15561}-N_{15581}}{2\cdot3^{12}},\qquad G\mid U.
$$

It has $r_{12}=5$ and

$$
9.65882835<\frac UD<9.65882836,\qquad
1.93176567<\frac{U}{5D}<1.93176568.
$$

This $U$ minimizes both $U_{ij}/D$ and $U_{ij}/(r_{ij}D)$ over all
121687800 distinct phase pairs. In particular every first-floor ratio
exceeds one, which contradicts the universal statement.

The all-pairs audit computes $R=46$ by sorting successively doubled
rotation prefixes and then their common prefixes. By the separation
bound, a pair with

$$
|N_j-N_i|\ge192D(2\cdot4^{46})
$$

has $U_{ij}/(r_{ij}D)\ge16$, since $r_{ij}\le12$. Sorting the actual
numerators leaves 417595 pairs within this distance window. Direct
integer division and residue calculation checks all of them. The
minimum found is below sixteen, so the omitted pairs cannot change it.
The separate cyclic prefix-tree search gives exactly the same minimum.
Both are author implementations; neither confers independent standing.

The source also satisfies the existing strong one-cut and valley floors.
At each cut before a one, let $t_j$ be the following run of twos and put
$V_j=(N_j-D)/(2\cdot3^{t_{j-1}})$. Every numerator division is exact and
all coupled cyclic rows hold; in particular

$$
681.54251341<\min_j\frac{V_j}{D}<681.54251342.
$$

At a valley with a run of $r$ ones following $n$ twos,
$H=(N_i+D)/2^{r+1}$ and $T=(N_i-D)/(2\cdot3^n)$ obey
$2^rH-3^nT=D$ and the subsequent coupled valley row. Each $T\ge5D$;
each $H\ge5D$ for odd $r$, and $H\ge D$ for even $r$.
Adding these already available floors therefore does not repair the
rational coverage assertion.

## Exact scope and repair

The same quotient has $5<U/D<17$ and residue five modulo twelve.
It therefore lies in a translated interval containing no permitted
integer. The counterexample does not refute all modulus-twelve interval
methods. Arbitrary translated intervals chosen after knowing $U/D$
merely detect nonintegrality and do not prove a uniform selector.

There is also an actual source-paid prefix. Starting at $Y=U/G$ at the
unchanged forcing $c=D/G$, its first four exponents are $3,1,1,2$.
Write $\epsilon=Y_3-Y$. For the three-step word $311$ the full seam is

$$
5Y=49c-32\epsilon,\qquad 5U=49D-32G\epsilon.
$$

The error is even, and

$$
0.02205806<\frac\epsilon c<0.02205808,\qquad
\frac{\min(Y,Y_1,Y_2,Y_3)}c>3.74706063>1.
$$

If this complete source were ordinary, the actual forcing would be one;
the even sub-two error would vanish. This is precisely the
[[theory/g0_cycles/L12356_unit_near_transition_descent/_index|held near-return consumer]].
Its target counts are $(K_t,A_t,E_t,b_t)=(3,5,2,1)$, with original
charge $2<9126$. In this particular case $5Y=49$ is already impossible
for an integer $Y$. The five states of the four-step prefix lie in
$(c,10c]$, yielding the finite band used in
[[theory/g0_cycles/L12361_paid_orbit_band_descent/_index|the band descent]].

The native forcing-five cycle of word $311$ has phases $49,19,31$.
Although $5\mid D$ here, replacing the seed by $49c/5$ would spend a
factor of the forcing. It is not the unit-source proof above. No forcing
clearance, independent congruence choice or open integer path supplies
ordinarity.

## A smaller first-floor failure

The retained `mod6_word.json` gives a complete primitive source with
$K=306$, $A=485$, $G=1$ and all $N_i>D$. Exhaustive enumeration of
its 46665 pairs gives

$$
1.18077411<\min_{i\ne j}\frac{U_{ij}}{r_6D}<1.18077412.
$$

It defeats modulus-six first-floor coverage while satisfying the coupled
one-cut and valley floors. At cuts $274,221$ its normalized quotient
lies strictly between $1.26269759$ and $1.26269761$, with $r_{12}=7$;
modulus twelve repairs it. These finite failures do not constitute an
obstruction to arbitrarily deep or source-conditioned methods. Increasing
precision without a controlled selection theorem is not a proof of L526.
