---
name: theory/g0_cycles/nonlinear_supported_generation/L9127_residue_selected_binary_suppliers/_proof
desc: "Literal tables, all-prefix guards, conductor payment and positive whole-period occupation."
tags: []
sources: []
created: 2026-10-29T06:54:05Z
updated: 2026-10-29T06:54:05Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9127_residue_selected_binary_suppliers/_proof

***

For a word w=(a_0,...,a_{n-1}) of positive exponents, put

    A=sum(a_i), C_w=sum_i 3^(n-1-i) 2^(a_0+...+a_(i-1)),
    D_w=2^A-3^n, T_w(x)=(3^n x+C_w)/2^A.

A word is literal here: each exponent belongs to this exact recurrence, not merely to a valuation vector. If u,v have the same length and exponent sum, then

    T_v H=H T_u  iff  C_v=lambda C_u+mu D_u,
    H(x)=lambda x+mu.

Thus a common H on every block makes all endpoints, including the cyclic join, agree. The source is one actual ordinary integer cycle throughout.

## The two tables

The source parameters (length,sum,C,D) are

    U=(8,12,30815,-2465), V=(6,10,2855,295),
    W=2222111111.

All three source maps are identity modulo 5. Let r be their common boundary residue. Use the indicated table for the chosen two-type language.

| r | H(x) on U,V | U target | V target |
|---:|---|---|---|
| 0 | (859x-155)/960 | 31211211 | 311221 |
| 1 | (53x+27)/80 | 22111311 | 221131 |
| 2 | (1189x+2907)/2560 | 11212221 | 121321 |
| 3 | (2183x+3961)/2560 | 22121211 | 311311 |
| 4 | (29x-16)/45 | 22112211 | 221122 |

| r | H(x) on W,V | W target | V target |
|---:|---|---|---|
| 0 | (3127x+7625)/5120 | 1212112121 | 221221 |
| 1 | (53x+27)/80 | 2211122111 | 221131 |
| 2 | (3421x+10403)/5120 | 1211131121 | 311221 |
| 3 | (2861x+6867)/5120 | 1111232111 | 221131 |
| 4 | (29x-16)/45 | 2211221111 | 221122 |

Each target has the source block's clock. Substituting its C into the displayed identity proves literal affine conjugacy. Each coefficient denominator has exactly one factor 5 and otherwise only 2,3; its numerator has a unit x coefficient modulo 5 and vanishes exactly at r.

## Payment and exact ordinary acceptance

The resulting rational target is closed with the source's full clock (n,A). At a source integer boundary x the selected r pays5, so H(x) has denominator supported on 2,3. Its closed-word expression is C_target/(2^A-3^n), whose denominator is coprime to6. Hence H(x) is an integer.

For rotated words the conductors agree. The carry relation

    2^a C_next=3 C_current+D

and gcd(D,2)=1 propagate D|C_current to every rotated carry. Those quotients are odd since C_current and D are odd. The affine recurrences therefore give odd integer target states with exactly the indicated exponents. Positivity follows from the positive starting value and the positive-offset maps. This is value payment for one common closed target, including conductor resonance.

## Full maxima

Let P_i be a source prefix and Q_j a target prefix, with endpoints included. The retained guard index i for every j verifies

    slope(P_i-Q_j H)>=0,  (P_i-Q_j H)(17)>0.

Thus Q_j(H(x))<P_i(x)<=M for every actual source boundary x>=17. An endpoint P_i is the next actual source boundary and is allowed. These finite inequalities cover all target phases. Here are all the guard indices; they are also retained with the exact words in the evidence input.

| Language | r | First-type indices | V indices |
|---|---:|---|---|
| UV | 0 | 0,0,0,0,0,7,0,7,8 | 0,0,0,0,0,0,0 |
| UV | 1 | 0,0,0,0,0,8,0,0,8 | 0,0,0,0,0,0,0 |
| UV | 2 | 0,0,7,0,8,7,0,0,7 | 0,0,0,0,0,0,0 |
| UV | 3 | 0,0,0,0,0,7,0,7,8 | 0,0,0,0,0,0,0 |
| UV | 4 | 0,0,0,0,0,0,0,0,7 | 0,0,0,0,0,0,0 |
| WV | 0 | 0,7,0,7,0,8,9,8,9,8,9 | 0,0,0,0,0,0,0 |
| WV | 1 | 0,0,0,0,0,8,7,0,8,9,10 | 0,0,0,0,0,0,0 |
| WV | 2 | 0,7,0,8,9,10,7,8,9,9,10 | 0,0,0,0,0,0,0 |
| WV | 3 | 0,0,8,9,10,9,0,0,7,8,9 | 0,0,0,0,0,0,0 |
| WV | 4 | 0,0,0,0,0,0,0,0,7,8,9 | 0,0,0,0,0,0,0 |

## Nontriviality and positive occupation

For every map in both tables and every x>=17, direct affine inequalities give

    P_4(x)=(81x+175)/256 < H(x) < x,   H(x)>1.

The selected target is positive and not the unit cycle. Its boundary lies strictly between two actual source phases, hence in the relative interior of the full source hull.

Let g be the gcd of all source state differences. It is nonzero: the source has both exponents1 and2. If an odd prime p divided g, all source states would equal r modulo p. The recurrence at those two exponents would imply 2r=3r+1=4r, hence r=0 and then 1=0 modulo p. Thus g is a power of2. The affine lattice of the source states over Z[1/2] therefore contains every integer.

For completeness, lattice membership and strict interior give strictly positive dyadic weights on all source phases. Choose a strictly positive real representation with sum1 and the desired scalar moment. There is a dyadic solution to those two affine equations by lattice membership. Their kernel has a rational basis, which can be scaled to integral vectors, so its dyadic span is dense in the real kernel. Perturb the dyadic solution into the open positive region. The resulting dyadic weights have sum1 and scalar moment H(x).

Every full-period donor word has moment2^A and carry D*x_i at its source phase x_i. Weighted carries therefore give D*H(x)=C_target. These are accepted full-period packets with positive occupation. This conclusion does not supply every prescribed short dictionary, nor target factorization over frozen source primes.

Finally, every target odd phase is strictly below M. Primitive reduction cannot increase that maximum. If the original nontrivial source had globally least maximum, the resulting nontrivial ordinary target contradicts its choice. No assertion that every ordinary cycle has either source parse is used.

## Verification scope

Author-recorded. The exact checker reconstructs all twenty literal substitutions, all guards and payment roots. Five ordinary open U,V realizations test residues0 through4; separate closed native examples test closure and native value payment. The open paths do not close, and native offsets are not ordinary unit offsets. The algebra above, not those samples, proves the conditional ordinary construction.
