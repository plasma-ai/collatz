---
name: theory/g0_cycles/L2362_all_repetition_pair_exchange/even_regrouping
desc: "Grouping an existing even repetition into two equal blocks preserves the exact mean clocks."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/g0_cycles/L2362_all_repetition_pair_exchange/even_regrouping

***

Author derivation. Exact denominator and root identities below are used at d>3, the stated domain of L2354. The original source remains one primitive positive
ordinary cycle. No repetition of its presentation or change of rank is
performed.

Suppose its normalized sum word is gamma^k, gamma primitive and k even.
Let beta=gamma^(k/2), of length n and total b. The existing sum word is
beta^2. Its literal source still has length 4n, not a newly enlarged
presentation. The complete sum recurrence has a unique beta-periodic
rational fixed point because its gain G=3^n/2^b is less than one.
Consequently its actual ordinary sum values obey S_(i+n)=S_i.

Compare the actual physical difference rows W_i and W_(i+n). They are
distinct at every phase. Equality, together with equal S, would repeat
the oriented ordinary pair. Depending on the two height orientations,
this repeats an original scalar phase after n or n+2n, both strictly
between zero and the original primitive length 4n. Determinism then
contradicts original primitivity. This argument uses the original literal
rank, not primitivity of beta. The common ordinary inverse grid also gives

    W_i = W_(i+n) modulo 4B,
    W_i+W_(i+n) = 2 modulo 4.

Thus their difference and sum are both nonzero. A turn through beta
swaps the two physical labels.

The total number of reversals in beta^2 is odd. Therefore the number
s of columns whose two flags differ is odd. Group from just after one
such column through the next. All interior flags agree, even when
both are reversals; the last flags differ. With group length N_j,
total A_j and actual first-row affine map eta_j*g_j*w+e_j, the second
map is its negative, where g_j=3^N_j/2^A_j. Hence

    Sigma_(j+1)=eta_j*g_j*Delta_j,
    Delta_(j+1)=eta_j*g_j*Sigma_j+2e_j.

Ordinary Sigma_(j+1) has valuation one, so

    nu2(Delta_j)=A_j+1,
    U_j=Delta_j/2^(A_j+1) is odd,
    V_j=Sigma_j/2 is odd.

Because the physical row swap negates Delta and keeps Sigma, the nonzero
product Delta*Sigma changes sign over a turn. An odd number of groups
are absolute-order exchanges. At every differing final letter alpha,
the next exact Delta spacing gives

    nu2(3V-C)=alpha+A_next>=2H+2,
    C=f(B-1),

with f=1 on the target. The retained proof of the exact incoming ternary
clock, common-mean denominator and Gaussian half-return root applies
verbatim to these equations: the skip-two graph is still one odd cycle.
In particular the actual mean denominator is the original d, not just
a freely selected divisor; d|B-1 and Q(d) holds on the forcing-one source.

At a normal absolute-order exchange (no common reversal in its interior),
the mean starts positive, crosses 0<3v<d and then follows the negative
normal path to the terminal event. The crossing cannot occur at the
terminal doubled valuation, since its numerator has magnitude below
d<2^H. This is the same ordinary seed-family argument as L2350; no
primitive-beta assumption enters it. A common-reversal group still has
the signed-path gap.

Therefore the local mean tools and their source-conditioned normal-core
exclusions extend to every even repetition k. The same two open suppliers
would handle all even k:

- exclude the required normal exchanges, using the actual d and Q(d);
- exclude or reduce the required common-reversal exchanges while keeping
  the two full ordinary rows.

This is a regrouping reduction, not a proof of either supplier. It does
not transfer the exact primitive-block count s of L2349 unchanged: the
new differing groups are in beta, and may have different counts and
lengths. Nor does it extend a bound quantified only over primitive beta
without the explicit derivation above.

The first test reconstructs 36 primitive complete changed-forcing sources
with H in {2,3,5,8} and k in {2,4,6,8,10}; 32 have nonprimitive beta.
It retains every positive odd inverse phase, checks the original literal
rank, exact group clocks, actual denominator/root identities, and odd
exchange parity. There are 36 exchanges, 20 normal. The other exchanges
contain common reversals. The test is even_regrouping.py.
