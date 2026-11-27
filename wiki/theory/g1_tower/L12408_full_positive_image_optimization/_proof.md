---
name: theory/g1_tower/L12408_full_positive_image_optimization/_proof
desc: Odd saturation and a complete positive lattice minimum give the exact fully normalized original-image optimum at every raw-tail endpoint.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12408_full_positive_image_optimization/_proof

***

## Complete objects and the value certificate

All coefficients and all old source terms remain in F. The map I_n is integral because multiplication by 3^n clears every evaluation denominator. The contact equation determines R=[QF]_<n, so Q=0 implies R=0. The raw tail bound in [[theory/g1_tower/L12407_positive_literal_image_certificate/_index|L12407 prices the literal-source value and its complete content]]. Its elementary tail proof also holds for every integral F in this statement: each omitted term q_j c_k w^(j+k), k>=N-j, has binary order at least v2(q_j)+alpha_j. Thus for C=-F(w) in Z_2, every U in K_t has v2(I_n(U)(C))>=t. No assertion of ordinary realization is made for a formal F.

The exact optimization below is a lattice statement. It does not charge the coefficient-vector norm of a contact to an affine image; a weighted-class conclusion would require its own full metric argument.

## Every content factor

For I=(A,B) in P_t with A,B>=0 and A+B>0, write g=gcd(A,B)=2^s h, h odd. Then J=I/h lies in P_t^odd and

```text
t-v2(g)-log2((A+B)/g)=t-log2(J_1+J_2).
```

This is at most t-log2 H_+(P_t^odd). Conversely choose a positive vector J of minimum height in P_t^odd. It has no odd common divisor: division by such a divisor remains in the odd saturation and decreases the height. Thus gcd(J)=2^s. Some positive odd h clears J into P_t. The image hJ has gcd h2^s and gives equality, and membership in P_t gives a full integral contact lift. The minimum exists whenever the positive set is nonempty, since its heights are positive integers.

The bit-length version follows from bit_length(2^s m)=s+bit_length(m). A minimum-height vector attains that optimum too, though other larger heights can have the same bit length.

## Odd saturation without factorization

Suppose P has rank two and row HNF (A,B),(0,D), with A,D>0 and 0<=B<D. Write A=2^a u and D=2^d v, where u,v are odd. Then P^odd has row basis

```text
(2^a, B u^(-1) mod2^d), (0,2^d).                    (1)
```

Call the displayed lattice L. The first row of P is in L since u times the second coordinate in (1) agrees with B modulo 2^d, and its second row is in L. Their indices in Z^2 give [L:P]=uv, odd. Therefore the odd integer uv takes every vector of L into P. Conversely Z^2/L is a finite 2-group, so hv in L for odd h implies v in L. These inclusions prove L=P^odd and provide one odd multiplier that clears every saturated vector. The image HNF's unimodular row transformation supplies its exact original contact lift.

For rank one, take its generator J=g(a,b), with gcd(a,b)=1 and a fixed common sign. Odd saturation replaces g by 2^v2(g). The positive set is empty when a,b have opposite signs; otherwise its minimum is the height of that saturated positive generator. Rank zero is empty. No rank-two assumption is hidden in the optimization identity.

## Exact positive minimum

For an HNF lattice with rows (A,B),(0,D), the number of nonnegative points of l1 height at most H is

```text
sum_(k=0..floor(H/A))
 [floor((H-(A+B)k)/D)+floor(Bk/D)+1].                (2)
```

The first coordinate is Ak and the second Bk+Dl. Counting the integers l for which 0<=Bk+Dl<=H-Ak gives the bracket. It is nonnegative even when that interval contains no multiple. The origin is counted once. A nonzero positive point therefore exists below H exactly when (2)>1.

Each sum of floors is evaluated by the Euclidean algorithm: remove the integer parts of the slope and intercept, count the same integer points after interchanging the remaining slope and modulus, and repeat with a smaller modulus. The signed initial slopes are handled by Euclidean division before that recursion. Binary search on 1<=H<=min(D,A+B), followed by a search on k, gives the minimum and a vector attaining it. In particular every smaller positive vector has been excluded; searching a few reduced-basis combinations is unnecessary.

The executable check compares 16,500 signed floor sums with direct sums and all 2,400 HNF lattices 1<=A<=8, 1<=D<=24, 0<=B<D with exhaustive positive minima and nearby point counts. It separately checks rank-one signs and contents.

## All levels at a fixed endpoint

The active positions are those j for which some contact has q_j nonzero. For a nonzero Q, divide its coefficients by their common power 2^ell. Since R=[QF]_<n, R divides by the same power. The quotient pair is still an integral contact. This division changes T_N and v2 of the complete image gcd by the same ell and leaves the primitive image unchanged. Hence it leaves the certificate unchanged.

The divided Q has an odd coefficient, giving

```text
alpha_min <= T_N(Q) <= alpha_max.
```

Its exact T_N is an integer in the finite range. The fixed-level optimum bounds its certificate from above. Conversely the attaining lift at any level has actual T_N at least that level, so its actual certificate is no smaller. Both directions prove equality with the finite maximum. If every positive set is empty, both sides are minus infinity. If K=0 there is no supplier and no active range to define.

For t>=alpha_max, membership in K_(t+1) makes every active Q coefficient even. Dividing by 2 gives an integral contact in K_t, and multiplication by 2 gives the converse. Thus K_(t+1)=2K_t; no additional primitive gain follows from increasing t beyond that endpoint range.

## Completeness of the computation

Starting with an entire integer basis of K, impose each coordinate divisibility by a unimodular gcd transformation of its full coefficient column. If the modulus is m and the transformed pivot is d, multiply that row by m/gcd(m,d). This is exactly the congruence preimage, including the kernel directions. Project only after intersection and compute the whole image HNF together with its unimodular transform. Formula (1), formula (2), and the transform then reconstruct every winning original pair.

All actual value checks use an independently evaluated source residue. The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/finite_cases|finite cases distinguish full endpoint scans from exact single-level optima]]. At the retained linear cut (574,1141), the exact t=1364 optimum gives certificate 682, despite the negative basis-row result at that same cut. This repairs finite extraction; it proves no cofinal estimate from actual H1.

## Standing and controls

This is an author proof, not independent verification. Positivity gives nonvanishing only at positive C. At an ordinary C>=1 the final certificate is at most log2 C. Mixed-sign root lines of the retained signed and quinary cycles contain no positive image and remain allowed. No arbitrary-forcing determinant estimate or whole L527 proof is inferred.
