---
name: theory/g0_cycles/shifted_gcd/L10116_centered_boundary_descent/_proof
title: "Centered boundary descent"
desc: "Constant forcing, the finite endpoint table and the ordinary periodic consequence."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T12:14:26Z
---

# Centered boundary descent

***

Work in the ordinary (3,5) cell, with physical numerator n=14U-5 and
permitted exponent e=1+3k. Write

    F_k(U) = (3/2^(1+3k))U + (5/14)(1-8^(-k)).

Set s=5/21, h=5/42 and v=U-s. Every branch has the same forcing:

    v' = m_k v + h,        m_k=3/2^(1+3k).

This is an exact change of variables, not an assumption about the integer
lattice. The ordinary input is still U, not v.

For S(l,a), retain the original slope ordering throughout the excursion:
U_H=8^l u-a. Put alpha=a/8^l and beta=alpha-s+s/8^l. Then

    v_H = 8^l(v-beta).

Let an equal-clock word of positive length end at S(j,b), and suppose
its signed level after every row is at least one. Let A be the product
of low multipliers, P_i the low multiplier product strictly after row i,
and l_(i+1) its level. Define

    C = h sum_i P_i,
    Delta = h sum_i 8^(-l_(i+1)) P_i.

The composed rows give

    beta_e = A beta_0 + C - Delta,
    0 < Delta <= C/8.

Indeed the high multiplier after row i divided by 8^j equals
P_i/8^l_(i+1). This proves the identity by direct composition. In
unshifted coordinates write u_e=A u+c. Then C=c+s(A-1), so

    p A + (7/8)c <= q,
    p = alpha_0 + s/8^l - s/8,
    q = alpha_e + s/8^j - s/8.                       (1)

The positive constant forcing gives this bound directly. No hypothesis
alpha_0>=5/24 is needed for this identity;
division by p below does require p>0.

## Boundary descent

Let B consist of (8,6400640) and (8,10394775). Let H be B together with
the twelve internal states of L10115. Every permitted positive ordinary
excursion of positive length from B to H whose signed levels remain at
least one strictly decreases R=2^l u. A first-return assumption is not
needed.

For the two sources, respectively,

    p = 17703955/50331648,  3710795/6291456.

If a low reset occurs, c>=5/16: the last low reset contributes at least
5/16 and all following low rows have multiplier 3/2. From (1),

    R_e-R <= (2^j q/p-2^l)u + 2^j c(1-7u/(8p)).

For u>=4 the coefficient of c is negative, so substituting c=5/16
gives a valid upper bound. For all 28 source-target pairs the resulting
coefficient of u is negative, and its value at u=4 is strictly negative.
The complete rational table is `evidence/assets/case_table.json`. The least
negative value at four is the B1-to-B2 value

    -81312464/3540791 < 0.

Thus all u>=4 decrease, uniformly in word length and intermediate levels.

If no low reset occurs, c=0 and A=(3/2)^n. Equation (1) gives
A<=q/p. The largest q/p over all targets is respectively

    14004224/3540791 < 81/16,
    1750528/742159 < 81/16.

Hence n<=3. The complete low-one coast for those three possible rows
has successive signatures

    B1: (8,9600960), (8,14401440), (8,21602160),
    B2: (7,1949020), (7,2923530), (7,4385295).

None is in H. These are forced on the relevant cylinders; u=0 modulo
eight supplies all three rows at once for the replay. The shorter
prefixes depend on fewer bits, so this does not omit any shorter coast.

Finally u=1 and u=3 have forbidden first low exponents 5 and 2. At u=2
the low path is 2->3 and rejects on its next row. Its sole permitted
pair row has the first coast signature above, outside H. Thus no return
was lost by checking rejection after one further row.

This establishes the claimed excursion theorem. Integrality enters at
u>=4 or u in {1,2,3}; the affine inequality itself is real-variable.

## Periodic consumer and its exact remaining input

Combine the theorem with the twenty internal rank inequalities and full
internal covers of L10115. Two distinct phases of an ordinary primitive
cycle have a periodic equal-clock pair path. It cannot enter a state
where two infinite permitted positive ordinary paths must coalesce.
If every boundary excursion preserved strictly positive signed level,
its successive H visits would strictly decrease a positive integer R.
Periodicity rules this out.

Consequently a primitive ordinary cycle meeting H must have a boundary
excursion that reaches signed level zero or becomes negative, reversing
the slope ordering. This is a necessary condition, not an exclusion of
such excursions. The same holds for the S(4,0) source after its held
reduction to B1.

The unrestricted finite-return continuation is false: see
[[theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/_index|the increasing original-source return]]. A cycle-conditioned
closing constraint remains open; the present theorem does not supply it.

## Exact failure of a further unguarded extension

At S(1,7) with ordinary u=2, the inputs are U_L=2,U_H=9. Their
physical numerators 23 and 121 take exponents 1 and 4 and give U_L'=3,
U_H'=2. The signed level reaches zero. Here C=Delta=h, so Delta<=C/8
is false. Both rows are positive and ordinary. This refutes only the
unguarded level-zero version of the estimate, not the present signed-level theorem or the shifted-gcd target.

The natural repair is to retain the actual crossing offset and source
cylinder and use its complete positive ordinary consumer. The nine
complete tests in [[theory/g0_cycles/shifted_gcd/L10118_crossing_component_covers/_index|the complete crossing covers]] support this repair at
their stated finite collection of offsets. There is no theorem covering
every reachable offset.

## A reusable self-return consequence

For a same-state return S(l,a)->S(l,a) with signed levels at least one,
(1) gives p(1-A)>=(7/8)c. A nonempty low word without a reset would have
A>1, impossible when p>0. Hence c>0 and every input u>8p/7 strictly
decreases. For example S(3,2160) has 8p/7<5, whereas positivity requires
u>=5. Thus its positive ordinary self-returns in this level regime all
decrease. This does not control its exits to other states or its
crossings. Its complete finite-component exits are retained with [[theory/g0_cycles/shifted_gcd/L10118_crossing_component_covers/_index|the crossing-component reduction]].

## Controls

The denominator-13 rational pair at S(0,-25), with low input 80/13 and
high input 405/13, takes exponents (1,4) into S(1,40), with low input
80/13. It lies on the held rational cycle. It survives the new complete
cover: the consumer's descent uses its ordinary input cylinder and does
not apply to that rational fixed point. The held literal controls,
including q5, q47 and the offset-five/59 clearings, are not altered.

The positive-forcing comparison uses the actual offset +5 and multiplier
3. Negating the offset changes the sign of h; it does not preserve the
positive weighted-kick inequality. Changing multiplier requires a new
normalization and case table. No sign- or multiplier-independent cycle
exclusion is inferred.
