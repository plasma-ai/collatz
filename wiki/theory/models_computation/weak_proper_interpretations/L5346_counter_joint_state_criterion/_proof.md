---
name: theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/_proof
desc: "Author argument with exact hypotheses, positive-integer comparisons, and explicit scope."
tags: []
sources: []
created: 2026-10-27T03:07:43Z
updated: 2026-10-27T03:07:43Z
---

# theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/_proof

***

## Definition of the proposed value

Fix h>=1, p(1)>=0, and digit maps G_0,G_1:[0,infinity)^h->[0,infinity)^h.
Define p(2m)=G_0(p(m)), p(2m+1)=G_1(p(m)) and W(n)=L(n)+p_0(n).
Suppose (G_0(p))_0>=p_0-1 for every p>=0. Then W(n)>=L(n)
is uniformly proper and W(2m)>=W(m) follows immediately.

One explicit class has

    (G_b(p))_i=max(0, op_bi(w_bi0,p_0+w_bi1,...,p_(h-1)+w_bih)),

where each op is min or max; the constant argument may be omitted in
specified rows. Taking op_00=max and w_001>=-1 supplies the even
hypothesis for all states. These are finite piecewise-affine maps.

## The four length-control states are exact

Set

    delta(m)=(L(3m)-L(m), L(3m+1)-L(m), L(3m+2)-L(m)).

For m>=2 all three differences are between 1 and 2: 2m<=3m and
3m+2<=4m, with the boundary lengths interpreted literally. Monotonicity
orders the three entries. The direct case m=1 gives (1,2,2).
Consequently the only possible states are 111,112,122,222. They are
all attained, first at m=4,2,1,3 respectively. From
L(2n)=L(2n+1)=L(n)+1 for n>=1,

    D_0(a,b,c)=(a,a,b),     D_1(a,b,c)=(b,c,c).

These identities prove the length-control recurrence for every integer,
without a statistical or finite-fit premise.

## Actual counter comparison states

Keep q(m)=(p(m),p(3m),p(3m+1),p(3m+2))=(a,b,c,d). Its updates are

    H_0(a,b,c,d)=(G_0(a),G_0(b),G_1(b),G_0(c)),
    H_1(a,b,c,d)=(G_1(a),G_1(c),G_0(d),G_1(d)).

The remaining odd slack is exactly

    W(2m+1)-W(3m+2)=1-delta_2(m)+(G_1(a))_0-d_0.

Choose four sets I_delta in ([0,infinity)^h)^4 such that:

1. q(1) is in I_122, with every row evaluated from the same p(1),G_0,G_1.
2. H_b(I_delta) is contained in I_(D_b(delta)), for b=0,1.
3. 1-delta_2+(G_1(a))_0-d_0>=0 throughout I_delta.

Induction on the actual binary word of m proves membership of every
q(m) in its stated set. The slack identity then proves every odd weak
comparison. Thus these conditions, together with the structural even
hypothesis, suffice for a proper weak canonical value. The four finite
length states do not make the counter-state sets finite.

For rational piecewise-affine G and explicitly given finite unions of
rational polyhedra I_delta, each containment and slack inequality can
be reduced to finitely many linear-region checks. A description of such
sets is an additional certificate, not a consequence of having finitely
many length states. No maps and sets satisfying all these conditions are
constructed here.

## Integrality and controls

The induction encodes one positive integer m and its three actual affine
companions, with the initial tuple determined by their actual leading
digits. A freely chosen quadruple is only an overapproximation and must
contain those reachable tuples. The boundedness consumer follows the
finite canonical numeral of each orbit; finite growth of a family of
starts is insufficient for divergence of any control map. In particular
bounded 3x-1 cycles are allowed. No 5x+1 divergence claim follows.
