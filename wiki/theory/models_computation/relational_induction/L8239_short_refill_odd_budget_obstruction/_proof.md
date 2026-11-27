---
name: theory/models_computation/relational_induction/L8239_short_refill_odd_budget_obstruction/_proof
desc: "Author proof of L8239, including its exact arithmetic scope."
created: 2026-10-27T21:58:31Z
updated: 2026-10-27T21:58:31Z
---

# theory/models_computation/relational_induction/L8239_short_refill_odd_budget_obstruction/_proof

***

Put C_n=2^(11r+3)/3 and gamma_r=3^(7r+1)/2^(11r+3).
The proof first bounds the incoming leading coefficient and then the full
carry. Its only finite certificate is reconstructed by `util/phase.py` in
the linked evidence. No conjecture about all signed-map trajectories is used.

## A corrected integer phase

For p>=2 define

    F(p)=floor(4 log_(3/2)(p-1)),       G(p)=F(p)+delta(p),

where delta(2)=6, delta(3)=delta(4)=3, delta(p)=1 on
{6,8,9,11,13,14,16,18,19,28}, and delta=0 otherwise. Work on
D={2,3,...} minus {5,7,10}. For every native inverse edge in D,

    G(2p)-G(p)<=7,
    G((2p+1)/3)-G(p)<=-4.                         (1)

For the odd edge, subtracting 1 multiplies the argument of F by 2/3,
so its uncorrected difference is exactly -4. For an even edge with
p>=33,

    (2p-1)/(p-1)<=65/32,       (65/32)^4<(3/2)^7,

so its F difference is at most 7. The finite corrections and smaller
edges are checked by inspecting every predecessor q with 2<=q<100
whose q and S(q) lie in D. This range includes every edge affected by
delta and every even edge with p<33. All larger edges have zero
corrections and are covered by the two exact inequalities above.

Thus a path with k odd inverse letters and E doublings satisfies

    G(p_end)-G(p_start)<=7E-4k.                    (2)

A non-cycle starting anchor cannot enter a signed cycle in the inverse
direction: reversing such a path would make the forward cycle leave itself.
Consequently the excluded cycle {5,7,10} and anchor 1 cannot reappear
from any of the first-layer anchors below.

## Clearing the first thirteen denominator bits

At y the signed anchor is 97711/2^13. At a state N/2^b,
N odd and b>0, inverse E gives N/2^(b-1). Inverse O is permitted
in the formal budget exactly when 3 divides N+2^(b-1), and then gives
(N+2^(b-1))/[3*2^(b-1)]. The coefficient still has a factor 3
through this layer since K+8>=114. These rules completely generate
267 tree nodes and 73 integer leaves (p,q), with q the odd inverse
count. None of the leaves is 1,5,7 or 10. Its physical state is

    3^g w-p,       g=7r+9-q.

Exact checks on all earlier nodes show C_h/C_n >= (3/2)gamma_r.
For a leaf divisible by 3, only doublings remain within the odd budget:
2p+1 cannot be divisible by 3, and doublings preserve divisibility by 3.
The minimum coefficient ratio of these leaves is gamma_r, attained at
(p,q)=(6,9). All these checks are finite inequalities independent of w;
their dependence on r is the factor (2187/2048)^(r-15).

For the other leaves, a lower bound on G at a specified remaining odd
depth is necessary. Using merely G>=0 would allow unreachable small
terminal anchors and is too weak.

## The finite depth certificate and its infinite reduction

For each starting integer h0=2,...,100000, excluding 5,7,10, follow
S until 1 or its first repeated state. The retained computation rejects
an unresolved trace or an unrecognized cycle. The only repeated cycles
are {5,7,10} and

    17,25,37,55,82,41,61,91,136,68,34.

Record, for each leaf p encountered, its first-visit odd count k and
G(h0). If p is outside the 17-cycle, no later visit is possible on
this finite resolved trajectory. For a phase on that cycle, further
visits add 7 odd letters. Starting anchors above 100000 have
G>=F(100001)=113, whether or not their trajectories ever meet p.
This gives a rigorous lower bound G_min(p,k') at every required depth.

From a leaf let k'=g-t be the remaining odd count, 0<=t<=g.
Equation (2) gives

    E>=max(0,ceil((4k'+G_min(p,k')-G(p))/7)),
    C_h/C_n >= 3^(t+1)*2^(k'+E)/2^(11r+3).          (3)

The checker verifies two finite sets of inequalities, each with lower
bound 9/8:

1. At r=15 and every nondivisible leaf, all k'=0,...,114-q use
   the exact depth bound just described.
2. For each nondivisible leaf and t0=0,...,6, use the union of
   possible depths k'=7r+9-q-t0 over r>=15. For a non-cycle leaf
   retain recorded k>=114-q-t0 of that residue modulo 7. For a
   cycle leaf retain every recorded k of that residue, since sufficiently
   many cycles can reach an allowed depth. The minimum of their G values
   and 113 is a valid uniform lower bound. At r=15 the expression for E
   is nonnegative. Raising r by 1 at fixed t0 raises k' by 7 and E
   by 4, so (3) is unchanged.

These cover every r,t. Write t=t0+7a and decrease (r,t) together
by (1,7) until t=t0 or r=15. The remaining k' is unchanged;
the ratio in (3) increases by 3^7/2^11>1 in the forward direction.
Thus set2 covers the first endpoint and set1 the second. This boundary
check is essential; checking seven residues only at r=15 would not suffice.

The whole coefficient bound is therefore

    C_h/C_n >= min(gamma_r,9/8) >= gamma_15 > 501/500.

No even-letter cutoff enters this argument. Each finite trajectory and
inequality above is recomputed by the default evidence entry point, including
both depth sets. The --quick option explicitly omits this certificate.

## The full carry

Let the whole incoming word have k<=K+8 odd letters, total length L,
and positive carry c_Q. Expanding the affine recurrence and placing the
odd letters last gives

    0<=c_Q<=2^(L-k)(3^k-2^k).

With a=97711/8192 and C_y=3^(K+8)/8192 this yields

    h >= C_h*(w-epsilon_K),
    epsilon_K=[(a-1)+(3/2)^(K+8)]/C_y
             =(97711-8192)/3^(K+8)+2^(5-K)<1/1000.

The last inequality holds at K=106 by exact arithmetic and improves
thereafter. Since the actual source parameter is an ordinary integer w>=1,

    h>(501/500)C_n*(w-1/1000)>C_n*w>n.

This is a whole-value obstruction within the specified formal odd budget.
The native word from n to y has K+9 odd letters, one more than that
budget. Incoming words using it or further ternary refinements are not
excluded. Nor is a later meeting after y excluded.
