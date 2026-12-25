---
name: theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts/_proof
desc: |
  Append whole blocks of odd moves. Keep the histories
  in the signed estimate and move the root before summing
  over the possible totals.
tags: []
sources: []
created: 2026-12-25T01:52:17Z
updated: 2026-12-25T01:52:17Z
---

# theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts/_proof

***

For [[theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts/_index|L15075]]
## Comparing a block of counts

Use $E(m)=\exp(-c\ln^2(m+2))$, decreasing $c>0$ as
needed. Under independent trials with odd probability $p$
write $M_s$ for the count through $s$ and $s_1,\dots,s_j$
for the positions of the first $j$ ones. On words with at
least $j$ ones put
$$
 H_j=3^j{\bf1}\left\{y\equiv
             \sum_{i=1}^j3^{i-1}2^{-s_i}\pmod{3^j}\right\}.
$$
Then $H_0=1$ and the density of $A_m^y$ relative to the
trials is $H_{M_m}$. Indeed solving the affine formula gives
exactly this congruence for legality, with all earlier
conditions following by reduction. The trial probability
of an individual word is $q^m3^{-M_m}$.

When $B\mid m$, compare $A_{m+B}^y$ with $A_m^y$ continued by
$B$ independent trials. Subtracting their densities gives
$$
       \sum_{j=0}^{m+B-1}
          {\bf1}_{M_m\le j<M_{m+B}}(H_{j+1}-H_j).
$$
The stated input bounds the average of each summand
times any sign on $V_{m+B}$ by $O(E(m))$, uniformly
in the root and sign. We absorb the polynomial number
of terms in $E$. Choosing the sign separately at each
record bounds the sum of absolute errors on histories.
For any $m$ remove the initial $m\bmod B$ moves. Their
total mass is at most $(2q)^B$. Condition on each legal
prefix and use the comparison from its endpoint, which
can be divisible by three. The recorded counts for
the complete path are determined by the prefix and
the shifted count history on the remainder. All these
finite tests depend on finitely many trits of the root.
Thus the integer input suffices even at ternary roots.

## The terminal test

Put $D=B\lceil d/B\rceil$. Iterating the comparison gives
summed error $O(E(m))$ for $D$ additional steps since
$\sum_{l\ge0} E(m+lB)\ll E(m)$ with a smaller exponent
constant on the right. Every appended block preserves
the history of earlier counts. The event of $D$ ones is
measurable from the counts. In the actual tree these
steps are legal precisely when $e\equiv-1\bmod3^D$,
as the resulting site is $(2/3)^D(e+1)-1$. The two
measures of each prefix history with this continuation
are therefore
$$
 q^D A_m^y(V_m=v,e\equiv-1\bmod3^D),
 \qquad p^D A_m^y(V_m=v).
$$
Divide the estimate by $p^D$.

For a given total $i$ change the root to
$y+3^i2^{-m}(-1-u)$. Legality through $m$ is unchanged
on the words of that total, while the endpoint changes
by $-1-u$. Thus we have the estimate for any one
residue at precision $D$, losing a factor $m+1$ by
summing over totals. This factor is absorbed in $E(m)$.
Average over the lifts at precision $D$ and use
$4^D\le4^{B}4^d$.
