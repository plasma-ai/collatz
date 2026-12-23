---
name: theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_proof
desc: |
  Cancel the odd residue bias before a possible entry.
  Sum the difference of parent and child weights first
  by level and then by size. Condition on the binary
  prefix to recover the remaining classes.
tags: []
sources:
  - "E. Sultanow, Same Shadows, Different Forests, version 4, Conjecture 2 (2026)"
  - "H. Nashida, A power saving in natural density for generalized Collatz maps, r5, Theorem 1.1 (2026)"
created: 2026-12-22T21:35:59Z
updated: 2026-12-22T21:35:59Z
---

# theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_proof

***

For [[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183]]
we give the summation argument using the estimates proved
in `paper/parts/p01_one_random_start/entrance_rates.tex`.
All the dates below refer to $T_c$.

## Cancellation and density

Put $M=\max A$. For an odd modulus $q$ let $g=\gcd(c,q)$
and set
$$
 w(x)=1_{\{x\equiv a\bmod q\}}-(g/q)1_{\{x\equiv a\bmod g\}} .
$$
On any interval in $[N,2N)$, $N=2^s$, partition by label and
date, with one part for misses. For $1\le m\le s$ and
$N/2^m>M$ the sum over parts of the absolute sums of $w$ is
$O_{c,q,P}(Nm^{-P}+2^m)$ for each $P>1$.

Indeed on each class modulo $|c|$ write $x=cu+2^m b$ for
a fixed $b$ and a positive consecutive range of $u$, in
reverse order if $c=-1$. Shifting $b$ by a multiple of $c$
allows positivity. Then
$$
 T_c^m x=cT^m u+3^{J_m(u)} b
$$
where $T=T_1$ and $J_m$ counts odd inputs. Each step retains at least
half the input, so this state determines membership in
the partition. On each contributing class $w$ now subtracts
the mean of a single residue test modulo $q/g$. Apply
`eng_residue_lemma` of the paper to the joint state of
$T^m u,J_m(u)$ when the range has length at least $2^m$,
and count shorter pieces trivially. Partial summation with
$m=\lfloor s/2\rfloor$ gives an error summable in $s$ for
reciprocal weights, also on partial octaves.

For a label set $B$ let $N_B(X)$ count starts up to $X$.
Membership is invariant off the targets. Counting parents
with the cancellation estimate modulo three gives
$$
 N_B(X)=N_B(X/2)+\tfrac13N_B(3X/2)+O_{c,P}(X(\ln X)^{-P})
$$
for large $X\ge M^{1+1/32}$ as in `entrance_level_density`.
The renewal estimate `entrance_renewal` applied to the normalized
count on the logarithmic scale proves convergence.

## Two ways of summing

For $v\in B_y$ subtract $1/v$ from the sum of reciprocal
weights of its parents. The result is
$$
 \phi(v)=\frac{3\,1_{\{2v\equiv c\bmod3\}}-1}{2v}+O_c(v^{-2}).
$$
Grouped by octave and first-entry date the sums are absolutely
summable over these two indices by cancellation. At fixed
date $t$ their sum is $R_{t+1}-R_t$ plus the weight of
parents in $A$ whose images have date $t$ and label $y$.
Only finitely many dates have a correction. Thus $R_t$ has
finite variation and a limit.

Sum instead over $v\le Y$ and restore the weight at date zero
while subtracting the finite corrections. The limit is now
$$
 \lim_{Y\to\infty}\sum_{x\in B_y}
             \frac{1_{\{T_cx\le Y\}}-1_{\{x\le Y\}}}{x}.
$$
The partial octave causes no difficulty by the interval
estimate. The even starts in $B_y$ have density $\delta_y/2$
by the even branch, so the same holds for the odd starts.
Sum over the even starts in $(Y,2Y]$ and subtract the odd
starts in $((2Y-c)/3,Y]$. Partial summation gives
$\delta_y(\ln 2-\ln(3/2))/2$.

## Rotation of the classes

Write $q=2^d q'$ with $q'$ odd. On a fixed class the first
$d$ parities are prescribed, say with $i$ odd steps. The
images after $d$ steps fill a class modulo $3^i q'$ apart
from finitely many values. The inverse weight at $v$ is
$3^i/(2^dv)+O_{c,d}(v^{-2})$. Apply odd cancellation with
modulus $3^i q'$. For $t\ge d$ this gives
$$
 R_t(a;q)=(g/q)R_{t-d}(2^{-d}3^i a;g)+e_t
$$
with absolutely summable errors. Take $q=2g$ and sum the two
parities of a fixed residue modulo $g$. For
$P_t(b)=R_t(2^t b;g)$ this gives
$$
 P_t(b)=\tfrac12(P_{t-1}(b)+P_{t-1}(3b))+e'_t(b).
$$
On $H$ this average strictly contracts mean-zero vectors in
Euclidean norm, since multiplication by three is one cycle.
The vector is supported on $H$ by the forward rule and has
sum $R_t$. Summing the geometric bound against the errors
and using the finite variation of $R_t$ proves the formula.

For $c=13$ the bound `entrance_level_tight` in the paper
makes the density of misses of $A=[1,M]$ less than $12/13$
at large $M$. Thus a label prime to $13$ has positive density,
since unit starts stay units. Its orbit is $y\{1,3,9\}$
modulo $13$. The first three positive powers of two lie
outside the subgroup and the fourth is congruent to three,
so the four successive supports are disjoint.
