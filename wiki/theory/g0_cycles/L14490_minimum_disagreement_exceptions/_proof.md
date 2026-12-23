---
name: theory/g0_cycles/L14490_minimum_disagreement_exceptions/_proof
desc: |
  Moving the start to another agreement preserves the number
  of disagreements. Apply the gap bound to these pairs alone,
  then test all pairs of each surviving word.
tags: []
sources: []
created: 2026-12-23T04:41:00Z
updated: 2026-12-23T04:41:00Z
---

# theory/g0_cycles/L14490_minimum_disagreement_exceptions/_proof

***

Use the [card](_index.md) notation. We adapt the
[[theory/g0_cycles/L10345_three_disagreement_pair_selector/_proof|gap proof of L10345]],
giving the reduction here. The only external estimate is
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]].

## Changing the cut

Rotation gives $3N_i+D=2^{e_i}N_{i+1}$ with each $N_i$ odd.
Thus $N_i$ determines $e_i$ and $N_{i+1}$. Distinct rotations
are equivalent to distinct numerators. Multiplying the equations
after division by $N_i$ gives $3^K<2^E<4^K$.

Suppose $r>\mu=m$. Choose two rotations attaining $m$ and denote
their prefix sums by $P_l,Q_l$, extending by $P_{l+K}=P_l+E$
and likewise for $Q$. Mark each cut where they differ. There
are $m$ marks per lap with $1\le m<K$. At any unmarked cut $a$
the new prefix sums subtract the same $P_a=Q_a$. Thus the
disagreements are precisely the same cyclic marks. The new pair
still attains $m$, so its numerator core is at least $D$.

Set $u_l=\min(P_l,Q_l)$, $v_l=\max(P_l,Q_l)$ and $\theta=\log_2 3$.
Translate the indices so a mark maximizing $v_l-\theta l$ in
one lap lies at zero. Keep the actual prefix values. Every
earlier mark $i\le0$ satisfies $v_i-\theta i\le v_0$ since
the score increases by $E-K\theta>0$ per lap.

## The finite bound

For consecutive marks $0\le s<t\le K$ let $j_s$ count completed
gaps of length at least two from zero to $s$. We claim
$$
                 D2^{t+j_s}<m2^E3^s.                         \tag{1}
$$
For a unit gap $m\ge2$, and $2^{s+j_s}\le2^{3s/2}\le3^s$.
For a longer gap the agreement at $s+1$ gives
$u_t\ge v_s+t-s$ and $v_t\ge u_t+1$. Thus $v_l-l-j_l$
is nondecreasing on the marks from zero to $K$, including
unit gaps. Since $j_i\le i/2$, every marked $0\le i\le s$
satisfies $v_i-\theta i\le v_s-s-j_s$. The choice of zero
extends this bound to all marked $i\le s$.

In the longer gap start at $s+1$. Divide the numerator difference
by $2^{u_t-P_{s+1}}$. The result has unchanged core and equals
$$
 Z=\sum_{l=t}^{s+K}3^{s+K-l}(2^{P_l-u_t}-2^{Q_l-u_t}).
$$
Replacing $l$ by $i+K$ in the nonzero terms gives
$$
 D\le |Z|<m2^{E-u_t}3^s2^{v_s-s-j_s}\le m2^E3^s2^{-t-j_s},
$$
as claimed.

Put $A=\log_2(m2^E/D)$. Iterating $t<A+\theta s$ from (1)
gives $K<A(1+\theta+\theta^2)<10A$. L328 at $E/K$
gives $z=E-K\theta>1/(360K^{133/10})$. By concavity up to
one and monotonicity thereafter,
$D/2^E=1-2^{-z}\ge\min(z,1)/2>1/(720K^{14})$.
Hence $K<10(13+14\log_2 K)$. For $2^a\le K<2^{a+1}$ with
$a\ge11$, $10(13+14(a+1))\le2^a$ by induction, so $K<2048$.

## Enumeration

The [program](evidence/main.py) takes $1\le m\le3$, $m<K<2048$
and $3^K<2^E<4^K$. Stop increasing $E$ when
$D2^{\lfloor K/10\rfloor}\ge m2^E$, since $D/2^E$ increases.
Take all sets of $m$ marks containing zero and satisfying (1)
including the gap ending at $K$. Interchanging the paths preserves
the inequalities, so take displacements $1\le h\le\lfloor K/2\rfloor$.

With the word indexed from the translated zero, the difference
$\delta_i=P_i-Q_i$ has increment $e_i-e_{i+h}$. Consecutive
unmarked cuts force these letters equal. Group them transitively.
Give each group of size $w$ a common value $1+a$ and enumerate
all nonnegative assignments with $\sum wa=E-K$. Starting from
zero difference at any unmarked cut, test the increment equation
around the lap for the prescribed set of nonzero differences.
Reduce each passing word to its least rotation.

| $m$ | Triples of length, total and marks | Passing assignments | Distinct classes before testing numerators |
| ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 0 |
| 2 | 8 | 28 | 14 |
| 3 | 70 | 1381 | 746 |

Compute every numerator by its sum. Require distinct values above
$D$, then compute every pair, requiring $\mu=m$ and minimum core
$C$ among pairs with $m$ disagreements at least $D$. The full list
in card order gives the following shortest successful pairs,
with indices starting at zero in each displayed word.

| Word | $D$ | $C$ | $r$ | Repair core | Pair |
| --- | ---: | ---: | ---: | ---: | --- |
| 11132 | 13 | 17 | 4 | 1 | $(1,4)$ |
| 11312 | 13 | 25 | 3 | 1 | $(1,3)$ |
| 1112111512 | 6487 | 7097 | 4 | 205 | $(0,4)$ |
| 1113114112 | 6487 | 8879 | 7 | 13 | $(1,4)$ |
| 1113121114 | 6487 | 7067 | 4 | 13 | $(1,6)$ |
| 11111151111611112 | 5077565 | 5266919 | 12 | 515749 | $(2,7)$ |

Every failure enters this enumeration, and the direct pair tests
certify the converse for each row.
