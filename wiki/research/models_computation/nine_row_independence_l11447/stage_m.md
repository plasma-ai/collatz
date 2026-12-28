---
name: research/models_computation/nine_row_independence_l11447/stage_m
title: Eventual independence through nine rows
desc: "A common rotation law that excludes the last exceptional families and gives nine-row independence above an explicit cutoff."
tags: []
sources: []
created: 2026-12-28T06:12:29Z
updated: 2026-12-28T06:12:29Z
---

# Eventual independence through nine rows

[[research/models_computation/nine_row_independence_l11447/_index|..]]

***

Proposed computer-assisted proof for part of [[theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index|L11447]]. This is a locally checked argument using the earlier notes on this research page. It has no outside mathematical review or Lean verification.

## Result and limits

For a prime p > 3 let q = 8/9 in the prime field and assume its multiplicative order R is greater than 2n. Take the binary tape ε of the problem, with C₀ = 0 and C_(h+1) − C_h = ε_h. Use the matrix

    A[i,k] = q^(binom(i−k,2) + C_(i−k) − C₀),     1 ≤ i ≤ n,   2 ≤ k ≤ 2n.

**Claim. At the cutoff of J §1, every nine selected rows are independent.** Thus a nonzero row relation in this range would need at least ten terms. With W = W₆ and M = M* from H §7 at support nine, the sufficient lower bound on n is

    max(T₈, U₆, 6M², M(M³+W+10), (9! · 9^(9M³))^M).

T₈ is defined in I and U₆ in H. This bound is far too large to bridge by a practical exhaustive scan. The claim leaves the smaller sizes and arbitrary larger supports unresolved. It does not establish full row rank for L11447 or resolve Collatz.

### The exceptional rotation bound

K handled the ordinary rotations. The three remaining parameter pairs are (4,1), (4,3), (12,1). For the exceptional rotations, one can choose probabilities that make **every allowable individual gap** cheap enough, including the gaps that earlier averages made expensive. One common distribution works for all 36 pairs on any given grid. This bypasses the need to place the triples and mandatory gaps of L simultaneously.

The new numerical core is a bound of **0.777559 per pair**, strictly below 7/9. It uses four distributions and a degree-512 trigonometric upper bound. Only 15,474 small rational gaps need direct testing after the Fourier estimates. All calculations needed for the new bound can be reproduced with Python's standard library.

## 1. Reduction to a rotation inequality

We use the following inputs from the earlier argument.

1. I excludes smaller supports in this range. The state, overlap and lifting arguments of F–J reduce a nine-term relation to distinct rational points z_i = a_i/D. K excludes ordinary orbits. J leaves the three exceptional (m,f) pairs above, where m = gcd(D,R), and bounds the diameter by 1/(2mf). Here 8 divides D. Use the weaker width 1/(2m) for both values of f when m = 4.
2. By G §2, one character side is fixed. Use either s = 1 or s = 3, with k ≡ s modulo 8, according to that side. All k with this residue and gcd(k,m) = 1 are allowed. It suffices to use one residue of the chosen side.
3. For x the distance to the nearest integer define the pair cost C(x) by C(0) = 28 and C(x) = min(15,E(x)) when x > 0. E is the upper step function E₀ of J, indexed by floor(80000x). We reuse the letter C for the cost only from here onward. K §§1–2 and L §1 show that at every allowed rotation a failure entails

       Σ_{i<j} C(‖k(z_i−z_j)‖) ≥ 28.                                     (1)

   A collision gives the bound by itself. In the absence of collisions K's window proof uses the positive rotated gaps and the periodic carrier relation, even if k is a nonunit modulo D.

The new result uses the cost and the large-prime argument of L. It does not require L's enumeration of the small-prime configurations or its lower bound on d. The rest of this note proves a numerical contradiction to (1).

## 2. A common law for the entire configuration

Fix m and s. Put B = 100800 for m = 4, or B = 10080 for m = 12. Write P = {11,13,17,19,23} and L₀ = B · ∏_{r in P} r. The prime divisors of L₀ are exactly the primes at most 23.

* Choose k modulo B using w{m}-{s}.txt in increasing order of residues s+8i below B. Entries are nonnegative integers, normalized by their sum. For m = 12 the entries on multiples of 3 vanish.
* Independently choose k modulo each r in P using r{m}-{s}-{r}.txt in residue order starting at zero. The first r in this filename is a literal letter. Normalize each file separately.
* Take uniform lifts to higher powers of these primes. Independently choose uniform units at all prime powers in D with prime ≥ 29.

The Chinese remainder theorem gives this law modulo lcm(D,L₀). Reduction modulo D gives allowed rotations. There is no choice depending on the pair being tested. In particular the distribution used for (4,1) works unchanged for (4,3).

The probabilities were found by iteratively decreasing weights on residues with expensive gaps. The base law incorporates correlations at 7. A first product trial for m = 4, s = 1 exceeded the target at 3/154 and 19/154. Reweighting the base fixed these two tests. The submitted weights are the certificate. Their discovery procedure and floating-point optimization are unnecessary for the proof.

### Large primes and uniform lifts

For a positive reduced gap u/N with a prime factor ≥ 29 in N, L §2 bounds the expected cost by 0.741 even conditional on all other prime components. Briefly, varying that prime power supplies a translate of a uniform lattice restricted to units. The full lattice with the noncollision envelope costs at most 0.715131 for sizes 29 through 154 and at most 0.595 + 15/155 thereafter. The restriction costs a factor at most 29/28. The rotated gap cannot vanish.

Now let N have only primes at most 23. Set d = gcd(N,L₀) and t = N/d. Conditional on k modulo L₀ the rotated gap runs over a translate of the uniform t-point lattice, since the step uL₀/N has order t. For t ≥ 62 we use the unrestricted shift estimate of L, including possible collisions. In this replay kernM.py checks the slightly looser upper bound 0.777371 through t = 250. It subdivides the shift y in (i+y)/t over [0,1/2] after reflection and uses the nearer endpoint for each term, adding 13 to the sum in the subinterval containing zero. The integral bound of 0.595 plus centered-arc discrepancy 28/t suffices for t > 250. It remains to consider t ≤ 61. This is a bound on the lift order, not on N.

## 3. A trigonometric majorant

Let C* be the same function as the cost but with value 15 at zero. Let S = 10⁹ and let a₀,…,a₅₁₂ be the integers in poly.txt. The verified inequality on the entire circle is

    C(‖x‖) ≤ [a₀ + Σ_{h=1}^{512} a_h cos(2πhx)]/S + 13 · 1_{x ∈ ℤ}.      (2)

The constant term is 0.602652954. For an explanation of how to find a similar bound, the coefficients started as a cosine approximation to the step envelope with a raised region near the transition at 0.0069. Damping the high frequencies and lifting the constant term gave a candidate. Only the saved integers and the following inequalities are used.

At each node i/80000 on the half circle, polyM.py checks against the larger adjacent step value of C*. The monotonicity check in kernM.py makes this the previous cell, using cell zero at the origin. The smallest certified excess at a node is 500,001 in billionths. On every interval the linear interpolation error in billionths is at most

    (2π/80000)² · Σ h² |a_h| / 8 < 25,000.

This follows from the second derivative bound. Thus the continuous polynomial dominates the whole step function including the endpoint conventions. A collision requires the additional 13 in (2).

## 4. Bounding all numerators of an order at once

For each divisor e of L₀ define two upper bounds

    H(e) ≥ max_{gcd(v,e)=1} |E exp(2πi v k/e)|,
    Z(e) ≥ Pr[e divides k].

The expectation uses the same product law. At e = 1 use H = Z = 1. For e dividing B, obtain H by grouping the Fourier coefficients of the weight vector modulo B by exact character order B/gcd(B,j). Obtain Z by summing the entries on multiples of e. For the other five prime components do the same separately. For coprime components in different factors of the product law multiply their bounds, rounding upwards. This is valid because a primitive character of the product decomposes into primitive characters on the factors and the components are independent. No independence between prime factors within B is used.

For the gap u/N the order of the character at harmonic h is N/gcd(N,h). The uniform lifts annihilate the harmonic unless t divides h. When h = tj its order is e = d/gcd(d,j), independently of u. The probability of a collision is at most Z(d)/t, since the t-point lift hits zero only if d divides the starting residue and then exactly once. In particular, uniformly over all reduced numerators the expected cost is at most

    [a₀ + Σ_{1 ≤ j ≤ 512/t} |a_(tj)| H(d/gcd(d,j))]/S + 13 Z(d)/t.       (3)

This bound discards the phases. It can be too large at small orders. For every order where the rounded bound is not strictly below 7/9 we revert to the original cost.

### Complete enumeration

Enumerate all d dividing L₀ and 1 ≤ t ≤ 61 with every prime of t dividing d and gcd(t,L₀/d) = 1. These are exactly the required pairs. Indeed N = dt then has gcd(N,L₀) = d. Conversely the primes of N all divide L₀, so any prime of t occurs in d with its full L₀ exponent. The independent audit also builds N directly by appending prime powers and counting only the part beyond the corresponding power in L₀ against the limit of 61.

For an order requiring a direct test, take every coprime 1 ≤ u ≤ floor(N/(2m)). Project the base weights to gcd(N,B), repeat uniformly to N, and multiply by the independent residue weights for every r in P dividing N. Normalize by the sum. This constructs precisely the marginal distribution modulo N. Use the original integer cost on u k modulo N with cost 28 at zero. The direct calculation uses the same law as (3).

| m | s | Orders checked | Orders sent to direct test | Largest such order | Direct gaps | Largest direct upper mean |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 38,560 | 283 | 3,960 | 6,398 | 0.776899 |
| 4 | 3 | 38,560 | 296 | 4,032 | 6,856 | 0.777354 |
| 12 | 1 | 24,512 | 214 | 3,360 | 1,102 | 0.777470 |
| 12 | 3 | 24,512 | 218 | 3,360 | 1,118 | 0.777172 |

Counts include the harmless order 1 and orders with no eligible positive gap. The total 126,144 counts an order separately in each law. Of these, 125,133 pass by (3), whose largest accepted rounded bound is 0.777558036 at order 285 for m = 4, s = 1. The direct tests cover the other 1,011 entries.

Combining the four estimates gives a uniform upper mean below 0.777559. Therefore the expected sum of the 36 costs is below **27.992124**, contradicting (1). Some single allowed rotation has sum below 28. This excludes all three exceptional parameter pairs. Together with K and the earlier reductions this proves the proposed nine-row claim.

## 5. Arithmetic details and independent checks

The main checker uses integers throughout, with rational comparisons for a few constants. The approximation used to propose the polynomial and the probability weights is outside the trusted calculation.

* **Roots of unity.** With Q = 10¹², fourM.py bounds π by Machin's formula and alternating arctangent sums between 3.141592653589793 and that number plus 10⁻¹⁵. It evaluates the degree-24 cosine polynomial on the half circle at the lower π value and floors after scaling by Q. The first omitted absolute term is below 10⁻¹³. Including the angle and floor errors, each real component has error below 2/Q. Reflection and a quarter turn give the other components. Each complex root error is below 3/Q.
* **Polynomial evaluations.** The sum of absolute coefficients is below 19S. Thus the total cosine table error in a grid evaluation is less than one billionth. polyM.py floors the sum and subtracts one in these units before comparing it with the step cost. It checks the curvature bound by integer comparison using 2π < 6.2832.
* **Transform recursion.** The unnormalized input is each weight times S. At a recursion node of length n = r l, split the subsequences by index modulo r. For frequency j add the child values at j modulo l times the appropriate positive-exponent roots. If the children have total error budget E and the node has unscaled mass V, the sum of magnitudes of the approximate child inputs is at most SV + E. An error budget for the parent is therefore

      E + 2 + ceil(3(SV+E)/Q).

  The 2 covers flooring the two components after combining. Leaves are exact. At the root the script checks that the error is less than the mass of the whole file. Dividing by that mass and flooring the two coordinates again leaves complex error less than 3 in units of 1/S. Taking the integer square root of the squared magnitude and adding 4 bounds the scaled modulus from above. The exact bound S is always available as well.

* **Independent calculations.** auditM.py enumerates orders by prime exponents, combines the certified local bounds by exact products, and evaluates the direct cases by pulling residues back by the inverse of each numerator. It reproduces all four counts and direct maxima. A separate floating-point transform with the opposite recursion order also checks every stored transform entry numerically. Only the integer transform is used as a certificate. These replays share the submitted laws, kernel and polynomial. They are local cross-checks, not an outside review of the mathematical argument.

## 6. Reproduction

From the repository root, run the evidence entry point.

    uv run --no-sync python wiki/research/models_computation/nine_row_independence_l11447/evidence/main.py

The runner copies the necessary inputs into a temporary directory, regenerates the kernel bounds and transforms, checks the polynomial, enumerates all orders, verifies the residual numerators, and runs the audit. The trusted path uses the standard library. The certificate consists of the 24 small integer weight files, poly.txt, the verifier code and the earlier cost generator. The earlier stage notes and their verification programs are retained with this research page.

For a review of the full implication, start with the return and field-lifting arguments of F–J, then check the signed test in K, especially the use of the same window on all terms and the no-collision extension in L. The Stage M runner tests the new numerical argument. It does not mechanically verify those earlier reductions or prove the original conjecture.
