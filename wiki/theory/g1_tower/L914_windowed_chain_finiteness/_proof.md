---
name: theory/g1_tower/L914_windowed_chain_finiteness/_proof
title: Proof
desc: |
  The window identity with its carry expanded into even-step unit terms;
  primitivity, nondegeneracy and endpoint-only content; fixed-length
  Evertse finiteness; the distinct-values corollary; and the two-hop
  margin calculation with the certificate 2^4<3^3, extended to arbitrary
  windows of bounded even count by the first source's full pd inequality.
tags: []
sources: []
created: 2026-10-21T01:26:05Z
updated: 2026-10-21T01:26:05Z
---

# Proof

***

## The window identity

Write `y=x+1`. An odd step maps `y` to `3y/2` and an even step maps `y` to
`(y+1)/2`. Suppose that, after `u` steps of the window,

    2^u y_(e+u) = 3^(o) y_e + K_u,

where `o` is the number of odd steps among the first `u`. An odd next step
multiplies both sides by 3 after doubling the left side, so `K_(u+1)=3K_u`.
An even next step gives `2^(u+1) y_(e+u+1) = 3^o y_e + K_u + 2^u`. Starting
from `K_0=0`, each even position `u` therefore contributes `2^u`, multiplied
by 3 once for every later odd step of the window. After all `tau` steps,

    2^tau y_r' = 3^O y_e + sum_u 2^u 3^o(u).                 (1)

The exit value is `y_e=3^d m`, by the run law, and `y_r'=2^d' m'`. Substituting
these values in (1) gives the identity of (a). For consecutive anchors the window is
the all-even gap of length `g`, and (1) is the hop identity of
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] with carry
`2^g-1`. This is the window identity of the consumer route's two-place pin,
with its carry written term by term.

## Primitivity, nondegeneracy and content

The time `e` is the even exit, so `u=0` is an even position, contributing the
pure power `3^O`. The time `r'-1` is even because `r'` starts a maximal odd
run, so `u=tau-1` contributes `2^(tau-1)`. When `E=1` these coincide and the
single term is 1. In every case the gcd of the coordinates is 1.

The coordinate `2^P m'` is the only positive one. A proper nonempty subsum
containing it would vanish only if the complementary nonempty set of negative
coordinates summed to zero, which is impossible. A subsum without it is
negative. Hence no proper nonempty subsum vanishes, and the positive
coordinate is the maximum absolute value.

The unit terms have prime-to-6 part 1. The endpoint coordinates have
prime-to-6 parts `q_6(m')` and `q_6(m)`. This proves the content statement of
(a). Each unit term `2^u 3^o(u)` determines its position `u` and its count
`o(u)`. The largest position is `tau-1`, the even positions are known and all
other positions are odd. Hence the unit terms determine `w`.

## Finiteness at a fixed number of even steps

Fix `E` and `eta`. If `m m'^eta <= 2^((1-eta)P)`, then

    q_6(m) q_6(m') <= m m' <= (2^P m')^(1-eta).                (2)

This is condition (12) of
[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse (1984),
Corollary 1]], with `n=E+1` (so `E+2` coordinates), `S_0={2,3}`, `c=1` and
`d=1-eta`. Conditions (9)-(11) were proved above. The corollary leaves only
finitely many coordinate tuples. In a given tuple the positive coordinate is
`2^P m'`, and there are at most `E+1` ways to choose which negative
coordinate is `-3^R m`. Each choice leaves the unit terms, which determine
`w`; the positive coordinate then gives `P`, `m'` and `d'=P-tau`, and the
chosen coordinate gives `3^d m=3^(R-O)m` because `O` is known from `w`.
Only finitely many pairs `(d,m)` have a given product `3^d m`. Each tuple
therefore comes from finitely many `(w,d,m,d',m')`. This proves (b).

For (c), a tuple fixes the anchor value `2^d m-1`. On an orbit whose values
are pairwise distinct that value occurs at only one time, which fixes the
pair `r<r'`. Hence each of the finitely many tuples of (b) arises from at most
one anchor pair.

## Two gap-one hops

Consider consecutive anchors `r_(k-2)<r_(k-1)<r_k` joined by two gap-one hops.
The window from the exit of `r_(k-2)` to `r_k-1` is `0 1^(d_(k-1)) 0`, so
`E=2`, `O=d_(k-1)` and

    2^P m_k = 3^R m_(k-2) + 3^(d_(k-1)) + 2^(d_(k-1)+1),
    P = d_(k-1)+d_k+2,  R = d_(k-2)+d_(k-1).                    (3)

Suppose `m_k<=3^(d_(k-1))`. Since the carry in (3) is positive,
`m_(k-2) < 2^P m_k 3^(-R)`. Therefore

    m_(k-2) m_k^(1/9) < 2^P 3^(-R) m_k^(10/9)
                      <= 2^P 3^(-d_(k-2)+d_(k-1)/9).

The condition of (c) with `eta=1/9` follows from
`2^(P/9) 3^(d_(k-1)/9) <= 3^(d_(k-2))`, that is, from

    2^(9P) 3^(9d_(k-1)) <= 3^(81 d_(k-2)).                    (4)

Put `d=d_(k-2)>=1`. The two depth inequalities give
`d_(k-1)<=(5d+2)/3<=7d/3` and
`d_k<=(5d_(k-1)+2)/3<=(25d+16)/9`. Hence
`9P<=40d+40<=80d` and `9d_(k-1)<=21d`. The exact certificate `2^4<3^3`
gives `2^80<=3^60`, so the left side of (4) is at most
`2^(80d)3^(21d)<=3^(60d)3^(21d)=3^(81d)`. This proves (4), and (d) follows
from (c) with `E=2`.

At a pd anchor `r` with next anchor at gap `g` and depth `d'`, the clearance
satisfies `3d'-2g<=Q_r<=5d` by
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]. With `g=1`
this is the depth inequality at each source of (d).

## General windows

The same calculation applies to two consecutive pd intervals with arbitrary
windows. If the windows have `E_1` and `E_2` even steps, 2-adic demands `P_1`,
`P_2` and 3-adic masses `R_1`, `R_2`, a canonical landing `m_k<=3^(R_2)`
satisfies the condition of (c), with `E=E_1+E_2`, whenever

    eta (P_1+P_2) + eta log2(3) R_2 <= log2(3) R_1.

In the gap-one case the pd depth inequalities supply this margin with
`eta=1/9`. With a fixed bound on the total number of even steps, the
whole-future pd inequality supplies a smaller uniform margin even when
the intermediate anchors are not pd.

## A bounded number of even steps, with arbitrary intervening runs

Fix `E_0>=2` and put

    eta_E = 1 / (5(E_0+1)2^E_0).                              (5)

Let `r_0<r_1<r_2` be canonical anchors, with `r_0` pd and a canonical
passage from `r_1` to `r_2`: `m_2<=3^R_12`. Suppose the window from
the exit of `r_0` to `r_2` has at most `E_0` even steps. Put
`L=r_2-r_0` and `d=d_0`. No restriction on intervening odd steps or
on the pd status of the other anchors is imposed.

At every intervening anchor of elapsed time `t`, the record inequality
of L577 gives its depth at most `d+2t/3`. Define `A(t)=3d+2t`.
Across one complete odd run and the following even gap of length `g`,

    A(next) <= (5/3)A(current)+2g.

There are at most `E_0` such hops, and their gap lengths sum to at most
`E_0`. Iteration therefore gives

    3d+2L <= (5/3)^E_0(3d+2E_0)
           <= 3(E_0+1)2^E_0 d.                              (6)

For the merged window, `P_02=L-d+d_2<=5L/3`, again by the record
inequality. Also `R_12<=L`. Write `alpha=log2(3)<5/3`, using
`3^3<2^5`. It follows that

    P_02+alpha R_12 < (10/3)L
                     < 5(E_0+1)2^E_0 d.

Since `R_01>=d`, (5) implies
`eta_E(P_02+alpha R_12)<d<alpha R_01`. The canonical landing and the
positive carry in the merged identity give

    m_0 m_2^eta_E
      < 2^P_02 3^(-R_01) m_2^eta_E
      <= 2^P_02 3^(-R_01+eta_E R_12)
      <= 2^((1-eta_E)P_02).                                 (7)

Thus clause (c) applies at the fixed margin (5). The finite union over
the possible even counts `2,...,E_0` is still finite. A fixed merged
pair has finitely many choices for the middle anchor `r_1`. This proves
clause (e).

In particular, among consecutive pd triples on an orbit with distinct
values, canonical final passages cannot occur infinitely often with a
bounded total even count in the two windows. Along any infinite sequence
of such passages that count tends to infinity. There is no conclusion
about its rate, and TENDING does not give a bound on that count.

## Scope of the contribution

No H1 hypothesis is used, so the result overlaps the H2 horn. The number of
even steps is fixed in (b)-(c); it is not allowed to grow with the passage.
The consumer route computes the span such a certificate needs on free-hop
tails, where the source bank exceeds every fixed-span demand: on a gap-one
tail with polynomially growing depths, the span must grow linearly in the
source index. Clause (b) therefore says nothing on that face. Clause (e)
removes the separate margin obligation for canonical passages with a
bounded even count; it does not bound that count on a TENDING history.
