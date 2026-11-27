---
name: theory/g0_cycles/nonlinear_supported_generation/L12425_block_dip_conductor_charge/_proof
desc: "Complete author proof and exact scope of L12425."
tags: []
sources: []
created: "2026-10-29T13:26:56Z"
updated: 2026-10-29T13:44:39Z
---

# theory/g0_cycles/nonlinear_supported_generation/L12425_block_dip_conductor_charge/_proof

***

Write T_a(x)=(3x+1)/2^a for a positive integer letter. For a word w
of length N and sum A, write T_w(x)=(3^N x+C_w)/2^A,
D_w=2^A-3^N and q_w=C_w/D_w. A positive cyclic word has D_w>0.
Its reduced denominator is coprime to 6. Put R=Z[1/6].

Every nonconstant positive binary cycle has all its states above 1. Below
or at 1, both available maps are nondecreasing, and entering (1,infinity)
prevents return. Its minimum therefore follows a 2. It cannot follow a
single 2 preceded by 1, since T_12(x)=(9x+5)/8>x. Hence its minimum follows
at least two consecutive twos.

Write a minimum-phase word as W 2^k, where k>=2, W is nonempty, l=|W|,
B=sum(W), and C_W is its carry. Its rotation 2^k W has the same cancellation
divisor G. Make the literal positive-letter word

    V_k = 1^k (W with k added to its final letter).

Its clock remains (N,A). The exact carries are

    C_source = 3^k C_W + 2^B (4^k-3^k),
    C_rotated = 3^l (4^k-3^k) + 4^k C_W,
    C_V = 3^l (3^k-2^k) + 2^k C_W.

Since C_W>=3^l-2^l and B>=l,

    C_source-C_V
      = (3^k-2^k)(C_W-3^l) + 2^B(4^k-3^k)
      >= 2^l (4^k-2*3^k+2^k) > 0.

The last strict inequality follows by expanding (3+1)^k+(3-1)^k-2*3^k:
its even-degree terms beginning with degree 2 are positive. The target
phase is therefore positive and strictly below the source's global minimum,
independently of the source height. The target's own minimum can only help.

The entire remaining acceptance charge is

    J_k = 6^k+3^k-2*4^k,
    2^k C_V-C_rotated = 3^l J_k.

Because gcd(G,6)=1, the target denominator divides d **if and only if**
G divides J_k. Once it does, the affine converse in L12423 supplies a
free integer-coefficient closed intertwiner. Every target phase is integral
and literal on the native-d scale. In the ordinary case the condition is
the full D|J_k, not one prime at a time or membership in a support set.

This is an all-length conditional supplier, not a general payment theorem.
For example J_2=13, J_3=115 and J_4=865. The G=7 source
12121222 has a final two-run of length 3, so neither permissible k pays.
Thus automatic acceptance of the guaranteed dip is **false**, already on
that exact source. The useful separation is that real descent is now proved;
the remaining selection is an explicit congruence.

For an integral target fixed point, each rotated phase has both a power-of-two denominator (by iteration) and the odd denominator D (by the rotated carry formula), so it is integral. Every phase is odd: an even phase would give a nonintegral next phase. Positivity follows from the positive-letter cyclic formula. Thus all exponents are literal.
