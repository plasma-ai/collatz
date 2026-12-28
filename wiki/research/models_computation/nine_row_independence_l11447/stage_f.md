---
name: research/models_computation/nine_row_independence_l11447/stage_f
title: Exact spacing and eventual independence on four rows
desc: "Exact grid spacing and an eventual four-row independence cutoff."
tags: []
sources: []
created: 2026-12-28T06:12:29Z
updated: 2026-12-28T06:12:29Z
---

# Exact spacing and eventual independence on four rows

[[research/models_computation/nine_row_independence_l11447/_index|..]]

***

A proposed computer-assisted argument for part of [[theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index|L11447]]. Not checked in Lean or independently reviewed. No priority claim. Earlier inputs and all finite certificates are included.

## Results and scope

Let p > 3 be prime and R the multiplicative order of q = 8/9 modulo p. Assume R > 2n throughout.

* **Every four rows are independent if n ≥ 12,754,584^219.** This upper cutoff has 1,557 decimal digits. It leaves a finite but impractical range to investigate. A fallback proof with fewer finite checks uses exponent 1575 instead of 219.
* **Exact grid.** For four rows, already at n ≥ 2,480,625 any dependence requires offsets 0, ga, gb, gA with integers 0 < a < b < A ≤ 787. Sections 2–3 give the corresponding bounded-index grid for any fixed support of four through seven rows, and a conditional extension.
* Neither conclusion uses the strict bit condition. The argument leaves open four-row cases below the cutoff as well as dependencies involving more rows. L11447 asks for full rank.

The main change from [[research/models_computation/nine_row_independence_l11447/stage_e|stage E]] is the cancellation in Section 2 when we read the same bits in two different orders. It lets us replace approximate spacing by exact integer proportionality. Sections 5–6 then give a bound on the prime itself.

## 1. Columns and their projective states

In the original matrix the entry is q^U(i−k) with U(h) = h(h−1)/2 + C_h − C₀, C_{h+1}−C_h = ε_h binary, 1 ≤ i ≤ n and 2 ≤ k ≤ 2n. Reverse columns, use zero-based indices and recenter at the first selected row. Removing a constant and a geometric progression from the states scales rows and columns by units. The selected entries have the form y_{t+h}, where h ranges over the selected offsets from 0 to H ≤ n−1, and t = 0,…,2n−2. Write x for the recentered bits. Then

    y₀ = 1,    y_{t+1}/y_t = q^(t+x_t),
    y_{t+h}/y_t = q^(ht + binom(h,2) + S_h(t)),
    S_h(t) = sum_{i=0}^{h−1} x_{t+i}.

A projective state is a column up to a common nonzero multiplier. Over l steps the change of a ratio at gap h has exponent lh + S_h(t+l)−S_h(t), with correction bounded by min(l,h) by cancellation in overlapping sums. The same formula applies at any base. Two rows are independent on three consecutive columns since a one-step exponent can vanish only for neighbours at a 10 drop and these drops cannot occur consecutively. A projective return on four rows has length at least seven. Length one is impossible by the outer gap. Over l ≥ 2 steps each successive gap contributes a positive multiple of R, with total at most ln < lR/2.

Suppose four rows are dependent. By the nine-column theorem of [[research/models_computation/nine_row_independence_l11447/stage_c|stage C]], every three rows are independent on nine consecutive columns. All four coefficients of the relation are nonzero. A triple of successive columns is called good if it has rank three. Every seven successive starts contain a good triple, since otherwise the triples share independent pairs and the nine columns are in one plane.

A step has diagonal multipliers q^(h+x_{t+h}) up to a common scalar. There are at most 15 projective step patterns, or letters, since the two constant masks coincide. For a good triple the two letters determine its starting state. Divide the rows by their first entries. The unique left null line of this normalized triple gives the starting entries multiplied by the fixed relation coefficients, up to scale.

For a bad triple the preceding column is uniquely determined projectively by the following pair within their plane. Two possible predecessors would differ by ratios in a common multiple of {1,q,1/q}. Some two ratios coincide. Projection of the plane on these two coordinates is injective by pair independence on three columns. Thus by recording the next good pair of letters and the distance to it, at most six, **the starts 0,…,2n−10 occupy at most M = 7·15² = 1575 projective states.**

## 2. The overlap argument

This section applies whenever there are at most M states on the stated starts, n ≥ M² and that interval includes both 0,…,H and 0,…,M. Choose a shortest return among the first M+1 states, beginning at u and of length d ≤ M. Its first d states are distinct. Define

    dh + S_h(u+d) − S_h(u) = b_h R,    e_h = dh − b_h R.

Then b₀=e₀=0, b_h strictly increases on the selected offsets, b_H < d/2 and |e_h−e_j| ≤ min(d,|h−j|). Put

    F_h(t) = e_h t + d S_h(t).

Equal states give equal residues of each F_h modulo R. On an observed step, each F_h and each difference F_h−F_j changes by at most 2d. Indeed S_h(t+1)−S_h(t) = x_{t+h}−x_t and the common x_t cancels in differences.

**Integer lift.** Make a graph with the observed states as vertices and one edge per transition. Choose a spanning tree of the underlying undirected graph, assigning the F_h values at time 0 to its root and lifting along edges by their actual signed increments. Every extra edge closes a walk of length at most M with the tree. Its total increment is divisible by R and has size at most 2dM < R. Hence it is zero. These lifted values agree exactly with the actual F_h at every visit.

The common tape gives

    S_j(h) − S_j(0) = S_h(j) − S_h(0).

Consequently

    F_j(h) − F_j(0) − F_h(j) + F_h(0) = R (j b_h − h b_j).

The two tree paths from the root to the states at h and j have at most M−1 edges in their union. Shared edges contribute a difference of increments, still bounded by 2d. Thus the left side has magnitude at most 2d(M−1) < R. **We obtain j b_h = h b_j for every pair of offsets.**

Write h_i = g a_i, where g is the positive gcd of the offsets, and A = max a_i. By Bézout, b_{h_i} = v a_i for a positive integer v. Cancel gcd(d,v) from d,v to obtain coprime D,V. Write e = Dg−VR. Then

    D ≤ d ≤ M,     VA < D/2,     |e| A ≤ D.

The substantive restriction is A < M/2. The original cycle length is still d.

For n ≥ 6M² we also have |e| A ≤ D/2. Compare F_H at 0 and 2n−10 along the tree and divide by gcd(d,v). Since 0 ≤ S_H ≤ H,

    |e| A (2n−10) ≤ D (H + 2(M−1)).

After division by 2n−10 this is at most D/2 + D(2M+2)/(2n−10), strictly below D/2 + 1/2. Use integrality.

**Control without overlap.** At p=229, R=228, take independent seven-bit repeating tracks of weights 0,4,1,5 at offsets 0,32,65,97. Then 7h plus the weight equals 0,228,456,684. The ratios return in seven steps but 65 ≠ 2·32. This illustrates the failure of the grid argument for unrelated tracks, without claiming a rank defect. The check also tests all 128 shared seven-bit periodic inputs at the same offsets.

## 3. Extension to more rows

This section is independent of the four-row theorem. Fix a relation c on s ≥ 5 rows, all coefficients nonzero. Suppose no nonempty proper subset of its terms sums to zero on any nine consecutive columns. This holds automatically for s ≤ 7 by [[research/models_computation/nine_row_independence_l11447/stage_c|stage C]], since a zero subsum or its complement would have size at most three.

Take a = 2^s−1, B₂ = 2, B₃ = 450 and

    B_k = a^(k−1) product_{r=2}^{k−1} B_r     (4 ≤ k ≤ s−1),
    M_s = sum_{k=3}^{s−1} B_k.

Section 2 applies with M_s. To prove the state count, consider the column span on each suffix with at least nine columns. These spaces are nested, so only one space of each dimension occurs. Their dimensions are 3 through s−1 or a subset thereof. A diagonal automorphism of any such space is scalar. Otherwise interpolation in its distinct diagonal values projects onto separate classes, so c gives a prohibited zero subsum. This works on every interval of length at least nine and survives fixed diagonal scaling.

For a fixed rank-k span, encode an ordered basis by scanning from an endpoint and taking the first column outside the growing span. A description determining the basis projectively after scaling each initial entry to one determines the starting state, since matching descriptions give a diagonal automorphism of the fixed span. Retain all s coordinates.

At rank three, when all coordinate triples are independent on the span, project onto four coordinates. One of the first two column triples is independent by [[research/models_computation/nine_row_independence_l11447/stage_e|stage E]]'s five-by-four result. Its state follows from one of 225 letter pairs. If needed recover a preceding point by the plane argument. A rank-three interval of length three starts with an independent triple. This works also in reverse.

At larger ranks the first pivot step costs at most a. At growing rank r the last point before the next exit has at most B_r possibilities. For rank two a wait has at most one intermediate step by the five-by-four theorem and the point is forced if present. For r ≥ 3 use the rank-r description in reverse on the prefix if its span has only scalar diagonal automorphisms and all coordinate triples are independent. Otherwise the prefix has length at most eight. In this case, as in [[research/models_computation/nine_row_independence_l11447/stage_e|stage E]], there are at most (9−r)^r possibilities for r ≤ 8 from recording the gap and bit counts on r determining coordinates. Indeed, a gap g to the exit costs g^r−(g−1)^r possibilities after subtracting the minimum count, and g ≤ 9−r. This is covered by B_r. The short case is impossible for r > 8. The test depends only on the known growing space. One more letter gives the next pivot. Induction gives the recursion, and summing over the suffix spaces gives M_s. At s ≥ 8 this argument is conditional on the no-subsum hypothesis.

## 4. Shortening the return length

For the sharper cutoff assume p > 2^750. We reduce d to at most 253, or 219 when the d letters avoid the constant mask. This section may be omitted for the fallback bound.

### No five-column rank-two chain on four rows at these primes

Retain observed bad pairs of letters. Both letters have four distinct diagonal entries by pair independence on three columns. We may join such pairs along matching letters, since normalizing a starting column to all ones preserves the triple rank test. Consecutive triples of rank two sharing an independent pair lie in one plane. Even on such artificial chains any two columns up to four steps apart are independent. Each step's distinct exponents are strictly increasing integers between 0 and n. The three successive row gaps would have to contribute at least 3R > 4n for proportionality. Moreover any two row coordinates project the plane injectively, by distinct multipliers.

Consider a four-column rank-two chain and write a normalized row as (1,A,AB,ABC). As in [[research/models_computation/nine_row_independence_l11447/stage_e|stage E]], AB=αA+β and BC=γB+δ with nonzero common coefficients. For r=B/A and s=C/B each of r,s,rs takes any particular value at most twice. Indeed B is a nonconstant affine function of 1/A and C of 1/B. Equating any of the ratios to a constant gives a nonzero equation of degree at most two on distinct entries. Put b=B/α, E=γ/α. For nonzero common D₀,F₀ we have

    b²−b = r D₀,    s b²−E b = F₀.

For equal r, two distinct b entries sum to 1. For equal s they sum to E/s.

Encode each row's three step bits as a binary integer, most significant bit first, and sort the four integers. Among 43 multisets satisfying the multiplicity tests, line_cert.py leaves just 1235, 1346 and 2456. It finds six inconsistent linear systems, 18 cases forcing 1 to vanish and 16 forcing D₀ to vanish. The only overlap of two remaining patterns is 1346 followed by 1346, appending bits (1,0,1,0) in the first pattern's row order.

In that extension the third normalized multiplier is c_i=s_i b_i, and the fourth is c_i/r_i. The first and last rows have r_i=1. Hence the coefficient of c in the relation for these multipliers equals c₀+c₃ by distinctness. All four values c_i(c_i/r_i−c₀−c₃) must coincide. Adding these equations forces 1 to vanish. This excludes the five-column chain.

Here is how the certificates transfer to large primes. Eliminate the linear equations over the rationals. The product of nonzero pivot numerators, including the inconsistency numerator where applicable, and the denominator factors used for clearing are below 2^50 in the script. Eliminate D₀,F₀ by equality across rows. Multiply the remaining quadratics by the monomials through degree two. Compare coefficient vectors through degree four. After clearing denominators the matrices including the tested target have at most 35 columns and absolute entries below 2^15. Every nonzero minor stays nonzero for p > 2^750 by 35^35 · 2^(15·35) < 2^750. The rational row-span tests therefore apply. A second implementation, line_check.py, checks the exclusions directly in five variables without first eliminating the linear constraints. The size bound uses the first implementation.

### Counting internal transitions

Draw A → B for each observed bad pair on the alphabet of projective letters. There is at most one such successor for any letter. With the first two columns fixed, the third must be in their plane. Two possible third columns would have a repeated coordinate ratio, forcing proportionality. Reversal gives at most one predecessor. A directed walk with three edges would give the excluded five-column chain. Hence the graph consists of paths on at most three vertices.

Assign values −1,0,1 on each three-vertex path, −1,0 on a two-vertex path and 0 on a singleton. Give each transition weight 1+value(A)−value(B). Bad pairs have weight zero. Over an alphabet of size k the sum over all ordered pairs is k². The only negative weights are −1 from value −1 to 1. For i three-vertex and j two-vertex paths there are i(i+j) such pairs. With 3i+2j ≤ k this gives a positive-weight sum at most 250 for k=15 and 216 for k=14.

Among the d letters of the shortest return, the d−1 internal pairs cannot repeat a good ordered pair because it determines the state. Telescoping gives d−1 ≤ 250+2, or d−1 ≤ 216+2 without the constant mask. The graph in the latter case uses only these 14 letters. This argument does not require the artificial closing pair to obey any overlap rule.

## 5. Algebraic lifting on the exact grid

Assume n ≥ 6·1575², so Section 2 applies with the sharper slope bound. Write the four indices as 0,a,b,A. Put

    m = gcd(D,R) = gcd(D,e),    l = D/m,    f = e/m,
    z = q^g,    w = q^(V R/m).

Then w has order m and z^l = q^f w. We have D > 2A. If e ≠ 0 then gcd(l,f)=1 and 2|f|A ≤ l. If e=0 then m=D and l=1.

Repeat the d projective steps cyclically for this calculation. The columns return up to scale, so every projective column obtained is an original state in the same dependent span. For cyclic start t write C_i(t,j) for the number of ones in row i over the next j letters. The normalized determinant

    det [ X^(a_i j) q^C_i(t,j) ],    a_i in (0,a,b,A),   j = 0,1,2,3,

vanishes modulo p at X=z. Indeed we have only rescaled the starting entries and removed the time-dependent common multipliers.

The X exponents range from K=2a+b to K+Δ, where Δ=3A+b−a < 4A. The endpoints are unique by strict rearrangement. The sums of bit counts in the determinant terms have spread at most four. For any two assignments the increase is bounded by the sum of positive increases of the assigned column indices, at most (3+2)−(0+1)=4. Divide by X^K and the smallest power of q occurring among the terms. Call the polynomial P_t(X).

We prove that for a suitable t this polynomial does not vanish at **any** complex pair

    ω primitive of order m,     X=α,     α^l = q^f ω,

where q now denotes the rational 8/9. The same t must work at all the pairs.

### Zero drift

If e=0 every row has the same weight W over the original d steps, by the return equations. Fix a primitive D-th root α. In the determinant before division replace q by a variable Y, holding α fixed, to obtain B_t(Y). At Y=1 this is the same nonzero Vandermonde V₀ for every t, since the indices are distinct modulo D.

Suppose every B_t(q) vanishes. Let i,j be the lowest and highest degrees with nonzero coefficients for one such polynomial. Clearing denominators at the two ends shows that the low coefficient is divisible by 8 and the high coefficient by 9 in the ring of algebraic integers. For example, after dividing by q^i and clearing powers of 9 all terms except the first are divisible by 8, and 9 is a unit modulo 8. A nonzero algebraic integer has a conjugate of modulus at least one by its nonzero integer norm. Each coefficient is a sum of signed roots of unity. Therefore at least 8 and 9 terms occur at these respective degrees.

For all 4096 possible four-row, three-step bit tables, these multiplicities at two increasing degrees force j=i+1. Both grid_cert.py and grid_check.py check the term counts before cancellation. Thus B_t(Y)=V₀ Y^i (9Y−8) and B'_t(1)/V₀ = i+9 ≥ 9.

But summing the derivatives over the d rotations gives exactly 6W V₀. In a determinant permutation, assignment to column j contributes jW to the sum of the counts over rotations, and 0+1+2+3=6. This would give 9d ≤ 6W although W ≤ d. Thus for some t the determinant is nonzero, and cyclotomic conjugacy gives the same assertion at all primitive D-th roots.

### Nonzero drift and field degree

Let K₀ = ℚ(ω), contained in ℚ(α). The degree u of α over K₀ is either l or l/2. Indeed the constant term of its monic minimal polynomial is a root of unity times the positive real q^(fu/l), since each conjugate over K₀ differs from α by an l-th root of unity. Thus that positive radical lies in a cyclotomic extension. Its field over ℚ is normal since the cyclotomic Galois group is abelian. It is real, so its conjugates are real solutions of one power equation and have the same square. Hence q^(2fu/l) is rational. The coprime valuations 3 and −2 of q and gcd(l,f)=1 force l to divide 2u.

In the half-degree case l is even and f odd. That constant term is √2 times a nonzero rational times a root of unity ξ. Thus ξ² lies in K₀. This is impossible for m = 1,2,3,6. For those m the field is rational or ℚ(√−3), whose roots of unity have orders dividing 6. Thus ξ lies in ℚ(ζ₁₂), whose real subfield ℚ(√3) does not contain √2.

If φ(m) ≥ 4, the absolute degree uφ(m) is at least 2l, greater than Δ. The same holds for m = 3,6 since u=l. The cases remaining are m = 1,2,4. In these cases the absolute degree is at least l. Only |f|=1 can matter since Δ < 4A ≤ 2l/|f|. For all nonzero drift cases we may take f positive by inverting α, reversing the grid indices to A−a_i and reordering the rows. This rescales the columns and inverts ω. Apply the same transformation at z,w modulo p. The nonzero-drift argument works at every t.

### Orders m=1 or 2

Here ω is a sign and u=l. If P_t vanished at α, reducing powers modulo X^l=qω would give zero in every residue class of exponents. Each class contains at most twelve terms. Swapping the rows assigned to columns 0 and 1 pairs the permutations and changes the exponent by a nonzero number of absolute value at most A < l.

Each reduced coefficient is a sum of at most twelve signed powers of q. To vanish at 8/9 it must vanish identically as a polynomial in q. Otherwise the surviving endpoints require at least 8+9 terms by the same divisibility argument as before. So the reductions still vanish when q is replaced by 1. Evaluating at a primitive D-th root whose l-th power is ω would then give zero for a Vandermonde on distinct grid indices. This is impossible.

### Order m=4

Only u=l/2 needs attention. Put L=l/2 and Y=α^L. Then A ≤ L and Y²=±i q where i²=−1. Thus Y is one of (±2±2i)/3, belongs to K₀=ℚ(i), and satisfies Re(Y³)=−q Re(Y). The powers α⁰ through α^(L−1) are independent over K₀.

If P_t(α)=0, collect the terms whose exponents after subtracting K are divisible by L. Since Δ < 4L they give

    P₀ + Y P₁ + Y² P₂ + Y³ P₃ = 0,

where P_j here denotes the signed sum of powers of q at exponent jL. The unique minimum gives a single signed power P₀. Taking real parts requires (P₁−qP₃)/P₀ = ±3/2.

The finite geometric check below proves that P₁−qP₃ has at most four terms or seven terms all of the same sign. Neither can give the required value after dividing by P₀. Combine equal powers of q and discard zero coefficients. Each remaining integer coefficient has magnitude at most seven, so its 2-adic valuation is between 0 and 2. The lowest power has strictly least valuation since q has valuation 3. To attain valuation −1 the lowest power must be −1 with coefficient ±4. This alone has magnitude 9/2. In the four-term case no terms remain, and in the seven-term case all signs agree.

For the finite check let τ assign the four column positions to the rows in increasing grid order, indexed from zero. Put h=(τ₁−2,τ₂−1,τ₃). The exponent above the minimum is the dot product of h with (a,b,A). For x=(a,b,A)/L the terms of interest correspond to points p=3h or p=h with p · x=3, taking the permutation sign in the first case and its opposite in the second. Discarding h=0 leaves 46 points with multiplicity. No line contains more than four of them. Thus five or more hits determine a plane from three noncollinear hits. Since the plane does not contain the origin, the three equations determine x. Enumerating triples subject to 0 < x₁ < x₂ < x₃ ≤ 1 gives only (1/3,2/3,1), with seven equal signs.

The first program uses cross products and integer dot products. The second verifies the same assertion by scanning 1,032,838 primitive triples with A ≤ 196, sufficient even for the fallback since 8L = D ≤ 1575. It tests every L that could produce a hit. This finishes complex nonvanishing.

## 6. Bounding p

Use the free algebra over ℤ[1/6] given by two monic equations

    Φ_m(W) = 0,       X^l = q^f W.

Its rank is lφ(m) ≤ D. Over the complex numbers it splits into evaluations at the pairs of Section 5. The determinant of multiplication by P_t for the successful t is nonzero. Modulo p, evaluation at w,z is a nonzero functional annihilating that multiplication map, since the cyclic column states satisfy the relation. Here p does not divide m since m divides R.

We need an integer determinant, not just a nonzero rational. Let b be the spread of the bit exponents. At each complex pair |P_t(α)| ≤ 24 since f ≥ 0 and we have normalized the exponents to be nonnegative. For nonzero drift the values 9² α^k for 0 ≤ k ≤ Δ are algebraic integers. Their l-th powers are 9^(2l−fk) 8^(fk) ω^k with 2l−fk ≥ 0. Therefore 9^(b+2) P_t(α) is an algebraic integer. For zero drift 9^b suffices since α is a root of unity. In each case the product of these scaled values is both rational and an algebraic integer, hence an integer. It is the scaled multiplication determinant, so still vanishes modulo p. This proof clears denominators of the norm without assuming that reducing P_t alone clears all multiplication-matrix entries.

* Without Section 4, b ≤ 4 and D ≤ 1575 give p ≤ (24 · 9^6)^1575.
* For the sharper bound assume p > 2^750. If the cycle avoids the constant letter then D ≤ 219, giving p ≤ (24 · 9^6)^219.
* If it contains the constant letter and f ≠ 0, choose the cyclic start that puts this letter in the middle of the three steps. Its bit is common to all rows, so the contribution from that step is fixed across permutations. The two outer steps each contribute variation at most one, giving b ≤ 2. Thus p ≤ (24 · 9^4)^253. For f=0 retain the successful t from the derivative argument and use the root-of-unity clearing factor with b ≤ 4, giving the same bound.

Since (24 · 9^4)^253 < (24 · 9^6)^219, a dependence at n ≥ (24 · 9^6)^219 would contradict p > R > 2n. This n also exceeds 6·1575² and 2^750. This completes the proposed four-row result.

## 7. Reproduction and limits

Run in the extracted folder with Python 3.10 or later and assertions enabled. All dependencies are in the standard library.

    python -B grid_cert.py
    python -B grid_check.py
    python -B line_cert.py
    python -B line_check.py

The grid scripts cross-check the two finite term counts. The line scripts address the optional length bound. The earlier notes and their replay files are included. In particular cycles3.py and check3.py supply the nine-column input. The scripts check the stated finite calculations, not the validity of the mathematical deductions linking them.

The first unresolved practical range remains enormous. The grid argument applies to fixed small supports and the norm argument is specific to four rows. A dependence could use five or more rows. This is not a proof of L11447 or of Collatz.
