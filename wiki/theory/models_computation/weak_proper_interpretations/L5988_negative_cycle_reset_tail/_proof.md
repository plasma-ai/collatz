---
name: theory/models_computation/weak_proper_interpretations/L5988_negative_cycle_reset_tail/_proof
desc: "Negative-cycle path potentials, literal high-prefix edges, and a quantitative tail descent."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L5988_negative_cycle_reset_tail/_proof

***

## 1. Finite reset

Let d be the dimension. Choose epsilon>0 so that adding epsilon to every
enabled edge still leaves every cycle negative. There are finitely many
simple cycles, so this is possible. Let u_i be the maximum weight of a
path starting at i for these increased weights, allowing the empty path.
Removing negative cycles shows that simple paths suffice and

    w_ij+u_j-u_i <= -epsilon.

For the original weights define q_i as the maximum of zero and all weights
of paths starting at i. Again paths of length at most d-1 suffice. Splitting
off the first edge shows q=max(0,Aq).

Expand G_0^k(x) along paths. Contributions terminating at a zero floor
are exactly the weights of paths of length less than k, including zero.
For k>=d their maximum is q. A contribution from a path of length k
terminating at the initial coordinate x_j is at most

    u_i+max_j(x_j-u_j)-k*epsilon.

For sufficiently large k every such contribution is at most q_i. Hence
G_0^k(x)=q for every sufficiently large k. In particular the fixed point
is unique. This proves finite reset, not just asymptotic contraction.

## 2. Actual tail comparisons

Put T(v)=v/2 for even v and (3v+1)/2 for odd v. Let Q(v) be obtained by
reading every binary digit of v from q. Leading zeros do nothing. Fix an
odd v>=1 and choose b large enough that there is no carry between the
displayed high and low parts and that the zero gaps reset p(3) and p(9).
Then the literal positive-integer edge

    n=3*2^b+v -> T(n)=9*2^(b-1)+(3v+1)/2

has tail states Q(v),Q(T(v)) and lengths L(T(n))=L(n)+1. Weakness gives

    phi(v)>=phi(T(v))+1,       phi(v)=Q(v)_0>=0.

The case v=1 uses a large source n, so excluding the terminal edge 1->2
from the original consumer does not remove this tail obligation.
If the zero readout contains a self edge of weight at least -1, then
Q(2v)_0>=Q(v)_0-1. This proves the claimed even inequality.

## 3. Strength of the interface

Suppose now just that a nonnegative function phi satisfies the two tail
inequalities. Before the orbit of n reaches {1,2}, let t be its elapsed
steps and o the number of odd steps. Summing the changes of phi gives

    2o-t <= phi(n).

Every odd source in this part is at least 3, so its multiplication factor
is at most 5/3, while an even step has factor 1/2. Therefore

    log n_t <= log n-t*log 2+o*log(10/3)
             <= log n+(phi(n)/2)*log(10/3)
                   -t*(log 2-(1/2)*log(10/3)).

The coefficient in the last parentheses is positive because 10/3<4.
Positivity of n_t bounds t. Thus every orbit reaches {1,2} and hence 1,
with t=O(log n+phi(n)). The value log_2 n+phi(n) is also weak on even
edges and drops by at least 1-log_2(5/3)>0 on odd edges n>=3.

For finitely many additive weights of absolute value at most B, each
digit changes the maximum coordinate by at most B upward. Thus
phi(n)<=max q+B*(1+L(n)), giving the asserted O(log n) bound.

## 4. Controls and limits

The high-prefix identity has analogous forms for odd multipliers 3 and 5
and increments +1 or -1. It must be evaluated with that map's actual
length gain. For 3x-1 the same +1/-1 tail costs would decrease phi by
one around its native cycle 5->7->10->5, which is impossible. This
excludes that stronger reset-tail certificate, not the bounded cycle.
For 5x+1 the native cycle 1->3->8->4->2->1 has two odd and three even
steps; these costs alone do not exclude it or prove divergence.
No random-word family or 2-adic tail substitutes for the single positive
integer used in Section 2.
