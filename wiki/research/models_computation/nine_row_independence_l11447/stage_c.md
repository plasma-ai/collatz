---
name: research/models_computation/nine_row_independence_l11447/stage_c
title: Sparse row relations at large multiplicative order
desc: "At large multiplicative order, every set of at most three rows is independent, and four-row relations are tightly constrained."
tags: []
sources: []
created: 2026-12-28T06:12:29Z
updated: 2026-12-28T06:12:29Z
---

# Sparse row relations at large multiplicative order

[[research/models_computation/nine_row_independence_l11447/_index|..]]

***

Scope limited to [[theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index|L11447]]. The proof uses small reproducible integer certificates. It has not been checked in Lean or independently reviewed.

## Conclusions

Assume n ≥ 2, p > 3 prime and R = ord_p(8/9) > 2n. The following statements hold without the strict bit condition.

1. **Every set of at most three rows is independent.** For n ≥ 5, any nine consecutive columns suffice for this conclusion, regardless of the row gaps.
2. **For n ≥ 129, any four rows including a neighbouring pair are independent.**
3. **For n ≥ 793, a dependent set of four rows must have all three successive gaps very close to multiples of R/d for one shared integer 7 ≤ d ≤ 1575.** In particular every gap is at least ceil(R/1576), and R ≤ 525n. The exact simultaneous test is in Section 5.

These statements constrain the support (number and positions of nonzero coefficients) of any putative relation. A dense relation can still satisfy these restrictions. This is a partial result on L11447.

## 1. Normalization and a clock from any pair of rows

The original matrix has entries q^U(i−k), where q = 8/9 in the field, U(h) = h(h−1)/2 + C_h − C₀, C_{h+1}−C_h = ε_h ∈ {0,1}, 1 ≤ i ≤ n, 2 ≤ k ≤ 2n. The bits run from 1−2n to n−3. The strict condition is ε_{−1} ≥ ε_{−2}.

Reverse the columns and index from zero. Write x_t = ε_{1−2n+t}. Removing a constant and the geometric progression q^((1−2n)t) from the states scales rows and columns by units. The resulting entries are a_{j+t}, with 0 ≤ j ≤ n−1, 0 ≤ t ≤ 2n−2 and

    a₀ = 1,    a_{t+1} = a_t q^(t+x_t).

Select rows j₀ < … < j_{s−1}. Let v_t be their column at t. Write [v_t] for the projective state, meaning the column up to a nonzero common multiplier. A relation with nonzero coefficients c_i is a fixed equation c · v_t = 0 for all relevant t.

For two rows at positions b and b+h, the ratio of the lower entry to the upper entry changes over d column steps by a factor q^E where

    E = d h + sum_{l=0}^{d−1} (x_{t+b+h+l} − x_{t+b+l}),
    |E − d h| ≤ min(d,h).

The second bound uses cancellation of the overlap between the two sums. This matters for neighbouring rows. For d ≥ 2 the exponent E is strictly positive. For one step it is in [0,n], and zero requires h = 1 and a drop 10. Two successive drops are impossible. Thus any two rows are independent on any three consecutive columns.

If [v_t] = [v_{t+d}], every successive row gap yields an exponent divisible by R. For s ≥ 3 a return after one step is impossible by considering the outer rows. For d ≥ 2 each successive gap contributes at least R. Their sum is the exponent for the outer rows, at most d n < d R/2. Hence

    d > 2(s−1).                                                     (1)

## 2. Three rows force a cycle with at most seven steps

Let n ≥ 5. Suppose a relation holds on nine consecutive columns for rows b,b+i,b+j, with 0 < i < j. We may take all three coefficients nonzero. Divide each column by its first entry, obtaining (1,U,V). The next state is (1,AU,BV), where

    A = q^(i+x),    B = q^(j+y),
    (x,y) = (x_{t+b+i}−x_{t+b}, x_{t+b+j}−x_{t+b}).

The letter (x,y) lies in the seven-element alphabet

    {(0,0), (1,0), (0,1), (1,1), (−1,0), (0,−1), (−1,−1)}.

Each letter determines the starting state under the fixed relation. Indeed the two equations on (1,U,V) have coefficient rows (c₀,c₁,c₂) and (c₀,c₁A,c₂B). They are independent since j ≥ 2 and 1 ≤ j+y ≤ n < R, so B ≠ 1. Their common null line determines the normalized state.

There are eight transitions. Choose a shortest repeat of a letter. The intervening block including its first occurrence and excluding the second consists of d distinct letters and returns to the same state. By (1), d ∈ {5,6,7}. The block can be rotated for the tests below because it closes. This needs no assertion that the original binary word continues periodically.

Let a,b' be the sums of the first and second components around the block. The two outer ratios relative to the first row give

    d i + a = u R,    d j + b' = v R,    1 ≤ u < v < d/2.          (2)

The strict ordering follows by applying the pair bound to the gap j−i. In particular d divides v a − u b'. The possibilities are tiny.

| d | (u,v) | (a,b') | Cycles up to rotation, per choice |
|---:|:---:|:---|---:|
| 5 | (1,2) | (0,0) | 72 |
| 5 | (1,2) | (1,2) or (−1,−2) | 24 each |
| 6 | (1,2) | (0,0) | 120 |
| 7 | (1,2), (1,3) or (2,3) | (0,0) | 720 each |

For d = 7 the full alphabet sums to zero. For d = 6 the sum is minus the omitted letter and 2a−b' vanishes only when the omitted letter is zero. For d = 5 the sum is minus two omitted letters. The values of 2x−y across the alphabet are 0, ±2 and two copies each of ±1. Any pair sums to a number of absolute value at most 3, so 2a−b' must vanish. Listing the opposite-value pairs gives the table. Both programs regenerate the cases.

## 3. All-prime certificate for the 2,400 cycles

If a = b' = 0, (2) implies d divides R because gcd(u,v) = 1. Put Z = q^(R/d), a primitive d-th root. If a ≠ 0 put Z = q^i, so Z⁵ = q^(−a) and j = 2i. In either case

    q^i = Z^u,    q^j = Z^v.

The defining polynomial f is respectively Φ_d(Z) or Z⁵−q^(−a) cleared of denominators. Its leading coefficient is a unit away from 2 and 3. For consecutive letters (x,y),(z,t) write A = Z^u q^x, B = Z^v q^y, A' = Z^u q^z, B' = Z^v q^t. Each cyclic adjacent pair must satisfy

    det [[1,1,1],[1,A,B],[1,AA',BB']] = 0.                         (3)

Indeed these are three consecutive states after dividing the last two coordinates by their initial values. The same applies across the closing edge by the return and the repeated first letter.

**First certificate.** For each pair, cycles3.py computes the determinant of multiplication by (3) in the power basis modulo f, with denominators cleared by units. Specifically T represents multiplication by lead(f) Z, and the polynomial in T is padded by lead(f)^(u+2v) and 8³9³. A common root mod p supplies a nonzero evaluation functional annihilating the multiplication matrix. Thus p divides every such determinant. Taking the absolute gcd around the cycle and removing 2 and 3 gives the following exact census.

| Gcd | Cases |
|---:|---:|
| 1 | 2,390 |
| 11 | 2 |
| 31 | 2 |
| 217 = 7 × 31 | 2 |
| 130321 = 19⁴ | 4 |

At p = 7,11,31 the orders are 3,10,3 respectively, excluded by R > 2n ≥ 10. At p = 19 the order is 18. Its four cases all have d = 5 and zero sums, contradicting 5 dividing R. This last order check is essential.

**Second certificate.** check3.py enumerates rotations using the largest letter first instead of the smallest, tests the two congruences of (2) directly, and uses states at offsets 0,1,k for 2 ≤ k < d. If S,T are cumulative letter sums through k steps, the polynomial tested is

    (Z^u q^x − 1)(Z^(kv) q^T − 1) − (Z^v q^y − 1)(Z^(ku) q^S − 1).

It reduces modulo f over rationals with denominators supported on 2 and 3, then uses integer polynomial pseudo-remainders. Each step multiplies by a leading coefficient and subtracts a polynomial multiple, with no division by a possibly nonunit content. Every common root survives each step, so a final nonzero constant must be divisible by p. The gcd of these constants gives a second necessary condition. The nonunit residuals are 11, 17, 217 and 130321. Their prime factors fail the order or congruence test. The two lists need not coincide since both give necessary conditions only.

For n = 2,3,4, check3.py goes straight to the original exponents, enumerates all 8 + 64 + 512 windows and takes gcds of maximal minors using signed permutation sums. It removes prime factors supported on 6 times the product of 9^k−8^k for k = 1,…,2n. The remaining gcd always reaches 1. This proves full rank in those sizes and completes the three-row claim.

## 4. Four rows containing neighbours

Suppose four rows have a dependence on the whole matrix. By the three-row conclusion all its coefficients are nonzero. Call a start t good if v_t,v_{t+1},v_{t+2} have rank three. Otherwise they have rank two since the first two columns are independent by the outer gap.

Label each step by the four current bits after subtracting the bit in a fixed reference row. There are 15 possible relative letters, as the two constant raw letters coincide. A code is two consecutive relative letters. It determines the rank of the triple. In fact, after scaling the last two columns by common units and dividing each row by its starting value, the triple has rows

    (1, A_i, A_i B_i),

where A_i and B_i are the two step multipliers relative to the reference row, fixed by the code and row positions. For a good triple the left nullspace has dimension one. It contains the vector with coordinates c_i times the starting entries, so the code determines [v_t].

Take a neighbouring pair at rows b,b+1. Their bits are successive entries of a common word w_t = x_{b+t} of length m = 2n−1. No good code can recur. A return after one step contradicts (1), and over any longer available distance d the pair exponent is in [d−1,d+1], positive and strictly below R.

**Drops.** Every triple of w containing 10 has a good start. Otherwise the two neighbouring rows would be independent on the three columns by Section 1 and hence form a basis of the row space of the triple. At a drop those two rows have proportional entries across the two corresponding columns (their ratio stays fixed). This would make the full two columns proportional, which is impossible. For each fixed three-bit pattern of w there are at most 16 codes, from two bits each in the other two rows.

At most 32 drops can have a following bit, using the patterns 100 and 101. At most 32 can have a preceding bit, using 010 and 110. There are at most 33 drops. If there are 33, both endpoints must be drops, so w starts in 1 and ends in 0. In that case there are 66 constant runs. With at most 32 drops there are also at most 66 runs, since rises are at most one more numerous.

**Constant runs.** In a run of four identical bits, the two successive triple starts cannot both have rank two. Otherwise the four columns lie in one plane because the shared two are independent. Normalize columns so that the first neighbouring row becomes constant 1. The other is proportional to q^t for t = 0,1,2,3. A third row would then have values z_t = C + D q^t with C,D both nonzero by pair independence. Its three successive ratios have the form K q^(y_t) for a fixed unit K and three bits y_t.

If two consecutive y bits agree, three successive values of z form a geometric progression, impossible since z_t z_{t+2} − z_{t+1}² = CD q^t (q−1)². Otherwise y alternates, so z₂/z₀ = z₃/z₁, also impossible since z₀z₃−z₁z₂ = CD(q−1)(q²−1). This proves the assertion.

Let r_c be the number of constant runs of bit c, and g_c the number of good constant triples of that bit. For a run of length L, its max(L−2,0) internal starts have no consecutive rank-two starts. Its length is thus at most 3 plus twice its good starts. If all its internal starts are good, the bound is 2 plus its good starts.

Using the earlier neighbour as reference, 000 and 111 yield 16 codes each with a single shared code, the all-zero relative code. This shared code is good by Vandermonde on the distinct q powers of the row indices. Thus g₀+g₁ ≤ 31. If both types have a rank-two constant triple, two different codes are unavailable for good starts, so g₀+g₁ ≤ 29. Then

    m ≤ 3(r₀+r₁) + 2(g₀+g₁) ≤ 3·66 + 2·29 = 256.

If one bit type has only good internal starts, use its stronger bound, with g_c ≤ 16 for each type. This gives m ≤ 3·66 + 16 + 2·16 = 246. Hence a dependence of this kind requires 2n−1 ≤ 256, or n ≤ 128.

## 5. Four arbitrary rows

Again suppose a dependence exists. In any nine consecutive columns the rank of the four rows is at least three by the three-row result. Thus among every seven successive triple starts there is a good one. Otherwise successive rank-two triples sharing two independent columns would put all nine columns in the same plane.

There are at most 15² = 225 codes. For n ≥ 793 there are at least 7·226 available triple starts since 2n−3 ≥ 1582. The first 226 good starts contain a repeated code. Consecutive good starts are spaced at most seven apart, so that repeat has distance d ≤ 225·7 = 1575. It gives a projective return, and (1) yields d ≥ 7.

Write the three successive row gaps as h₁,h₂,h₃. For the **same** d there must be positive integers k₁,k₂,k₃ such that

    |d h_i − k_i R| ≤ min(d,h_i)  for each i,
    |d sum(h_i) − R sum(k_i)| ≤ min(d,sum(h_i)),
    3 ≤ sum(k_i) < d/2.

The first two inequalities use the pair clock and the last uses the total span. In particular each gap is within one of k_i R/d and at least R/(d+1). Also 3R ≤ d n, proving R ≤ 525n. For a fixed R the number of candidate gap triples is bounded independently of n, because d and the k_i have absolute bounds and each gap has at most three possible integer values for those data. These are necessary conditions. Meeting them does not exhibit a dependence.

## 6. Verification and scope

Run from a working directory that holds the retained programs and inputs with Python 3.10 or later, assertions enabled. No third-party packages are needed.

    python -B cycles3.py
    python -B check3.py
    python -B four.py

The first two programs supply the two finite certificates in Section 3. The last checks the four-row counting constants and tests 15,232 local triples with a neighbouring pair as the first two selected rows. It includes 7,616 drop triples. These small tests supplement the proof and do not exhaust arbitrary row placements. For a genuine rank-two constant triple take p = 83, R = 82, zero-based rows 0,1,4,28, bits 111 at positions 0 through 2, 10 at 4,5 and 01 at 28,29. Holding the neighbouring bits constant, all four assignments at 6 and 30 give rank three on the next triple. The checker enforces overlaps of bits used by different rows. Omitting this constraint can produce spurious examples.

The chief limitation is the step from sparse dependencies to full rank. A general relation can have four widely spaced coefficients or five or more coefficients, and no argument here reduces an arbitrary dependence to three or four rows. The cutoff 129 is sufficient, with no claim of sharpness. These results do not extend the earlier finite full-rank check through n = 12. They apply at unbounded n with restrictions on which rows can participate in a relation.
