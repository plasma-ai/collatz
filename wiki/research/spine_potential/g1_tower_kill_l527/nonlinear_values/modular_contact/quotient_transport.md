---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/quotient_transport
title: Complete quotient transport and image guards
desc: Full evaluation-kernel updates repair scalar Hensel transport and preserve separate sign and literal-cost obligations.
tags: []
sources: []
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T16:40:00Z
---

# Complete quotient transport and image guards

***

Let p>=3 be odd, q=2/p, B_L=p^L sum_(i<=L) f_i q^i, and V0_L=p^L z-B_L. After the coefficient gcd h stabilizes, a degree-at-most-D correction E must satisfy

```text
E(eta)=-V0_L(eta)/2^J modulo 2^(nu-J),
E(1)=0 modulo h.
```

The [[theory/g1_tower/L3515_exact_correction_images/_index|exact image module]] and [[theory/g1_tower/L3516_controlled_correction_lift/_index|controlled source lift]] make this an actual-source question. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/paid_linear_images|cofinal cost construction]] supplies adaptive inexpensive images; its remaining integer-root obligation is separate.

## Complete kernel update

For L'>L, write

```text
w=B_L'-p^(L'-L)B_L,
Etr=p^(L'-L)E_L+w/2^J.
```

The constant w is divisible by 2^(L+1), and Etr meets the new target at the old precision. Before stabilization its odd class must also be carried; after stabilization h divides w/2^J. Restricting the next correction to Etr+2^(nu-J)Delta is valid but discards most of the old evaluation kernel.

[[theory/g1_tower/L3518_complete_evaluation_kernel_refinement/_index|L3518 gives the full update]]. For consistent residues, the old kernel maps onto the next s residual bits, with relative index 2^s. For one bit, if epsilon_i is the residual of a basis row and epsilon_p=1, replace the basis by 2B_p and B_i-epsilon_i B_p. The target correction uses the same pivot before reduction in the new kernel.

The exact window constant is not a lower bound on all target representatives. The retained comparisons at L0=120,L=240,nu0=228,nu=456,J=7,D=3,b=16 prove this directly:

| Word | Restricted cost bits, approximately | Reduced cost bits, approximately | Full gain floor |
| --- | --- | --- | --- |
| Strict Thue--Morse | 312.441 | 118.868 | 66 |
| Variable shallow filler | 349.821 | 118.000 | 65 |
| Critical floor | 368.714 | 119.485 | 66 |
| Critical ceiling | 384.233 | 119.064 | 46 |

Every reduced correction differs from Etr by an old evaluation-kernel element whose coefficients are not all multiples of the old modulus. The evidence retains both integer vectors and checks their congruences and exact norm comparison; decimal logarithms are descriptive only.

For any chosen basis C_i, rounding its real coordinates gives every coset a representative of norm at most one half of sum W_b(C_i). This is a proved sufficient covering condition, not a consequence of the index. In a fixed integer-bank kernel, many root directions can be short while the last independent direction is expensive. The exact target minimum in L3519 is stronger information about that particular coset.

## Evaluated sign and literal cost

For V=V0_L+2^J E,

```text
V(-Z)=-p^L(Z+F_L)+2^J E(-Z).
```

Thus 2^J W_b(E)<p^L(1+F_L) certifies a negative image on 1<=Z<=b. [[theory/g1_tower/L3517_fixed_support_image_guard/_index|L3517 pays the full literal lift independently]] and permits J=1. The literal correction need not tend to zero.

Three retained critical-word sources distinguish the tests. At L=240,nu=456,b=16, the critical-floor examples with J=7,15 have literal correction ratios about 186.4 and 6.86, but evaluated image ratios below 2^-256 and 2^-251, respectively. Their full gain floors are 66 and 70. The critical-ceiling example with J=7 has literal ratio about 17629.6, evaluated ratio below 2^-265 and full gain floor 50. All three images are negative on the tested negative integer interval. Failure of the sufficient literal guard is not failure of actual nonvanishing.

## Complete pd windows and controls

The variable-filler word is the product of blocks 1^(4s)0(10)^h_s, with h_s=2s+(popcount(s)^2 modulo (floor(s/2)+1)). Every filler is included. Its complete deep-to-deep stretch has length G=1+2h_s and odd count o=h_s; its exit clearance is Q_s=12s+10-4h_s>=2s+10. A pd position in a deep run with remaining depth v satisfies 5v>=Q_s, while the shallow anchors are not pd. Thus this is a formal H1 word, without an asserted integer realizer.

The critical floor and ceiling words have d_j=j+4 and g_j=floor(log2(3^d_j))-d_j, or one larger. Their clearance 3d_(j+1)-2g_j tends to infinity, and accumulated rounding error is O(sqrt L). They are formal H1 critical-growth tests.

At J=1,D=3,b=16,nu=floor(1.9L), the complete-window full gain floors are 40,76,115 on filler windows 129->172,221->279,343->412; 18,28,38 on floor windows 85->99,114->130,147->165; and 6,15,22 on the same ceiling windows. The evidence retains their full literal sources. Finite success does not provide an arbitrary-H1 estimate.

Moderate size is essential in converting a residue congruence to an integer equality. For the plus cycle, f=(1-x)/(1-2x), eta=-1, B_L=2*4^L-3^L, and V0_L(-1)=-2^(2L+1). At J=floor(L/4),nu=floor(1.9L), E=0 meets the target and the strong coefficient bound but does not exclude the cycle. Its critical-growth and moderate-size hypotheses fail. The corrected whole argument retains both.

A rational bank a/c with c odd also has a price: multiplying E(a/c)+N by c^D gives an integer. If c^D(W_b(E)+|N|)<2^(nu-J), the congruence forces exact equality and W_b(E)>=|N|. The fixed denominator cannot be ignored, and this equality does not identify a rational bank with a positive integer.

The complete affine pd map remains 2^K m_next=3^D m+A, with all shallow letters included in D,K,A. Starting A=0, an odd letter multiplies it by three and an even letter at position j adds 2^j. Pullback keeps the same original bank. A short good window supplies a ternary phase gap, not a small image or a root-separation theorem. Even elementary one-bit propagation can multiply a basis norm by two per bit; short-window length alone does not give the needed global bound.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/_index|portable evidence]] checks seventeen final kernel-window sources, four exact transport comparisons, three distinct sign-guard examples, and binary basis updates. All algebra also retains both offset signs and multiplier five. No volume argument, generic critical-growth series, or moving finite bank supplies H1 root escape.
