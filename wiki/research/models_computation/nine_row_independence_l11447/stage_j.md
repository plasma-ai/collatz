---
name: research/models_computation/nine_row_independence_l11447/stage_j
title: Nine-row restrictions from two separated returns
desc: "A nine-row reduction that leaves three exceptional rotation families open."
tags: []
sources: []
created: 2026-12-28T06:12:29Z
updated: 2026-12-28T06:12:29Z
---

# Nine-row restrictions from two separated returns

[[research/models_computation/nine_row_independence_l11447/_index|..]]

***

Partial results for [[theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index|L11447]]. This note does **not** prove nine-row independence. It uses the earlier proposed results C–I. The numerical bounds were checked locally. The proofs have no external review or Lean verification.

## Summary

Keep the prime, matrix and common binary tape of I, with p > 3 and R = ordₚ(8/9) > 2n. Under the large cutoff in §1, suppose nine rows are dependent. Use the exact grid of F and the algebraic lift of G. Let D be the grid denominator, m = gcd(D,R), ℓ = D/m and f = |Dg−VR|/m as below. Let L be φ(m) in an ordinary orbit and φ(m)/2 in the exceptional orbit of G §2.

**For nonzero drift the proposed necessary condition is fL ≤ 3.** The remaining parameter pairs are as follows. Orbit type matters even for the same m.

| Orbit | m | possible positive f |
|---|---|---|
| Ordinary | 1, 2 | 1, 2, 3 |
| Ordinary | 3, 4, 6 | 1 |
| Exceptional | 4 | 1, 3 |
| Exceptional | 12 | 1 |

In an ordinary orbit, **D must have at least three distinct prime factors** and be divisible by an integer on the appropriate list printed by divisors9.py. For zero drift D divides R, so the 49-entry list for zero drift also restricts R. It is a list of necessary divisors. Infinitely many possible denominators remain. When f is positive the restriction on D does not imply the same restriction on R.

## 1. Setup and simultaneous returns

Let W = W₆ and M = M* from H §7 at s = 9. For definiteness take n at least

    max(T₈, U₆, 6M², M(M³+W+10), (9! · 9^(9M³))^M).

The constants T₈ and U₆ are from I and H respectively. The bound is deliberately loose. By I the relation has nine nonzero terms. H §7 and F §2 give at most M column states up to scale at starts 0 through 2n−1−W, and the following grid.

    h_i = g a_i,      0 = a₀ < ⋯ < a₈ = A,      gcd_i a_i = 1,
    H = gA ≤ n−1,    gcd(D,V) = 1,     VA < D/2,     D ≤ M,
    e = Dg−VR,        m = gcd(D,R),    ℓ = D/m,    f = |e|/m,
    2fA ≤ ℓ.

Use the original increasing offsets throughout the tape argument. For any projective return of length d between eligible starts, let W_i be the bit counts on its nine tracks. The integer lift in F §2 gives

    W_i − W₀ = −d e a_i/D.

Indeed the lifted functions there take equal values at both visits. This identity holds for any such return. It implies D divides d, since d h_i + W_i − W₀ = dVR a_i/D is a multiple of R and the a_i have gcd one.

Write B = a₇. Record the triple of projective states at starts

    t,   t+H,   t+H+gB,       for 0 ≤ t ≤ M³.

These are eligible because 2H−(H+gB) ≥ g and g ≥ R/D−1 > 2n/M−1. Two triples agree. This gives three synchronized returns of the same length d ≤ M³. Their starting times have exactly the indicated separations. Track A of the first is track zero of the middle and track B of the middle is track zero of the last. Thus for **every** track i the bit proportions μ_i on the first and last returns differ in absolute value by

    s = f(A+B)/ℓ.

Within either return they are affine in a_i, with total spread fA/ℓ. Therefore s + fA/ℓ ≤ 1 and s ≤ 2/3. These are exact comparisons on the common tape.

Apply G §§1,2,7 to both endpoint returns, with the same rational factor reducing at the same multiplier. Reverse the grid in both matrices if needed for the sign of e. The same rotations are available in both. Every conjugate of both matrices must have rank below nine. Otherwise the scaled nonzero minor has norm divisible by p and at most (9! · 9^(9M³))^M, a contradiction.

For positive f the first nine columns give a determinant polynomial with unique extreme terms. Its width in the grid variable is

    Δ = 8A + 6B + 4a₆ + 2a₅ − 2a₃ − 4a₂ − 6a₁
      ≤ 10(A+B) − 30.

The lost 30 follows from distinct integer offsets. The degree of the chosen root is at least Lℓ, by counting the rotations in G §2. Hence

    Lℓ ≤ Δ,     s ≥ fL/10 + 3f/ℓ,     fL ≤ 6.                 (1)

The exceptional orbit requires m ≡ 4 modulo 8 and ℓ even, so f is odd there. The aim below is to remove fL = 4, 5, 6.

## 2. A different inequality at the Fourier test

Use I §§2–3 with nine rows. For a unit right null vector let v_i be the nonnegative coordinate magnitudes and t_ij = 2v_i v_j. If h_ij bounds the mean magnitude of the two directed off-diagonal entries, singularity implies Σ h_ij t_ij ≥ 1 over unordered pairs.

The following inequality avoids choosing a fixed power for the pair costs.

    Σ t_ij²/(2−t_ij) ≤ 1.

Put u_i = v_i². Each term is 2u_i u_j/(1−√(u_i u_j)). Replace the geometric mean by the arithmetic mean and apply convexity of 1/(1−x) to bound the term by u_i u_j [1/(1−u_i)+1/(1−u_j)]. Summing gives one. A vector supported on a single coordinate satisfies the inequality directly.

For b = 2/5 the supremum of ht − b t²/(2−t) over 0 ≤ t < 2 is 2(√(h+b)−√b)² by differentiation. Consequently singularity requires a total pair cost of at least 28 with

    G(h) = (280/3) (√(h+2/5)−√(2/5))²,
    cost = min(28,G(h)).

Indeed Σ G(h_ij) ≥ 28 and a single capped term suffices. The uncapped G is increasing and convex.

For x the distance of the rotated gap to the nearest integer, the derivation of I §3 before replacing the weight factors by the gap bound yields

    h ≤ (πx/sin(πx))² · [F(y)(1−P/(1+y²)) + ε],
    F(y) = y² coth(πy/2)/(1+y²),   y = 0.058892/(2πx),   ε = 0.000326,
    P = ((2μ_i−1)²+(2μ_j−1)²)/2.

Use 28 for x = 0. Take upper step envelopes E₀ and E₁ of the costs at P = 0 and 1. Where E₀ hits the cap we set **both** envelopes to 28. Else convexity of the uncapped G gives upper cost (1−P)E₀ + P E₁. In particular there is no assumption of convexity after clipping.

Average the two endpoint tests at the same rotation. The four numbers 2μ−1 at the two rows and two times form an additive rectangle with side differences of magnitudes 2s and 2δ, where δ = mf|a_i−a_j|/D. Their mean square is their squared mean plus s²+δ². Hence we can use the common lower bound

    P_average ≥ s² + δ² ≥ (fL/10)² + δ².                      (2)

For f = 0 use zero. This step uses neither equality of null vectors nor equality of starting columns.

means9.py uses the Taylor bounds from I with 40,000 half-circle cells and integer square roots. The step functions are stored in millionths, with two-sided integrals below 0.702 and 0.307 after the cap adjustment. check9.py tests the cell inequalities by squaring exact fractions. The kernels and all graph thresholds below are upper bounds.

## 3. Ordinary rotations

Let N be the reduced denominator of |a_i−a_j|/D. Average over units modulo D, giving the primitive distribution modulo N. As in I §4 the two upper means are at most their integral bounds plus 28·2^ν(N)/φ(N), by counting on centered arcs. For φ(N) ≥ 610·2^ν(N) this gives a combined bound below 0.685 at P = 0.16. All remaining N are bounded using the first six primes since seven primes already give φ(N)/2^ν(N) ≥ 720. The sieve has 10,731 exceptions. means9.json stores both upper means in millionths.

Suppose fL ≥ 4. Discard δ² for this search and use P = 0.16. The combined upper weight is indexed by N only. The total over nine points must reach 28. Successive deletion by averaging would give a chain of subsets of size k with weight at least 28·binom(k,2)/36.

orders9.py enumerates arrays of pair orders, not point coordinates. For a surviving (k−1)-array of weight V, some new order must have weight at least

    (28·binom(k,2)/36 − V)/(k−1).

At each size the program checks this is above 0.685, using upward rounding of the required total to an integer in millionths. Choose a heaviest new edge. The other new orders divide the lcm of that edge and the respective old edges by the triangle identity. In every triangle any two orders must have the same lcm as all three. The positive 2-adic valuations cannot all coincide. Likewise on four points all six 3-adic valuations cannot be the same positive number. To see both restrictions, clear the common denominator. The points would have to be pairwise distinct modulo 2 or modulo 3 respectively. These tests need only be necessary. Sorting vertices by the lists of incident orders can leave duplicates in ties and does not erase distinct unlabeled patterns.

| Size | Arrays retained |
|---:|---:|
| 2 | 10 |
| 3 | 38 |
| 4 | 143 |
| 5 | 210 |
| 6 | 230 |
| 7 | 61 |
| 8 | 29 |
| 9 | 39 |

All 39 final arrays have joint order 1260. This is D because the reduced offsets have gcd one and include zero. As fm ≥ fL ≥ 4, (1) gives s ≥ 0.4 + 12/1260. Thus P_average ≥ 0.167. Repricing every edge at this weaker rounded lower bound gives maximum total **27.926007**, below 28. This rules out ordinary fL ≥ 4.

### A restriction even when drift vanishes

For fL = 0,1,2,3 reprice at (fL/10)², using zero in the zero-drift case. The tail bound is below 0.748. At least one order has weight at least 28/36. First collect such orders having three or more distinct prime factors. If none divides D, remove every multiple of those orders. The remaining maximum plus twice 0.748 is strictly below 28/12, so a triangle reaching the required mean needs two edges above 0.748. Enumerate these pairs and the third orders dividing their lcm. Every qualifying triangle has joint order divisible by a previously collected order. Thus in this alternative no triangle can reach the required mean, contradicting averaging. divisors9.py verifies the inequalities and lists the divisibility-minimal entries.

| fL | Single-edge candidates | Minimal required divisors, one of which must divide D |
|---:|---:|---:|
| 0 | 71 | 49 |
| 1 | 69 | 48 |
| 2 | 49 | 37 |
| 3 | 26 | 21 |

For f = 0 the 49 integers are

    90 114 120 126 130 132 138 140 150 154 156 165 168 170 174 182 186
    190 195 198 204 210 220 222 230 231 234 238 246 255 258 266 273
    282 285 286 290 294 306 310 315 322 345 350 357 385 399 429 455

A diagnostic in check9.py shows the limit of the uniform average. Take the grid (0,4,7,10,14,92,95,99,102)/840. Its average total upper score over units is 5784.235934/192, above 28. But rotation 23 alone gives 3.412690. This grid is a test of the bound, not a counterexample. A method choosing the rotation from the actual configuration could recover information lost by averaging.

## 4. Exceptional rotations

From (1), the odd f, m ≡ 4 modulo 8 and L = φ(m)/2, the pairs with 4 ≤ fL ≤ 6 are (4,5), (12,3), (20,1), (28,1) and (36,1). Every point lies in an interval of width at most (1−fL/10)/(mf) by §1. The following distributions choose k uniformly in the indicated classes modulo b with the given relative weights. Both signs refer to χ of G §2. The class for m = 28 additionally excludes multiples of 7. All classes lift to the allowed rotations because b divides D. The cases (12,3) and (36,1) have the same mf, fL and coprimality restrictions.

| (m,f) | b | positive residues and weights | negative residues and weights |
|---|---:|---|---|
| (4,5) | 8 | 1 (1) | 3 (1) |
| (12,3), (36,1) | 24 | 1 (1), 7 (3) | 5 (1), 11 (1) |
| (20,1) | 40 | 1 (3), 7 (7), 9 (5), 17 (5) | 3 (4), 11 (5), 13 (4), 19 (7) |
| (28,1) | 8 | 1 (1) | 3 (1) |

For a gap u/N, reduction of a component a modulo b gives a uniform phase numerator in the class au modulo g = gcd(N,b). Exclude multiples of 7 if required and 7 divides N. These assertions follow by equal lift counts. The discrepancy is at most g/N without exclusion, or 2g·7/(6N) with it. Use both endpoint means and (2) with δ = mfu/N. At discrepancy at most 1/q₀, the integral bound plus 28/q₀ gives the indicated upper tail.

| fL | q₀ | Tail |
|---:|---:|---:|
| 4 | 550 | 0.691 |
| 5 | 320 | 0.694 |
| 6 | 200 | 0.700 |

Above that discrepancy threshold enumerate all numerators within the width limit, grouping by residue modulo g. Equivalently enumerate orders through q₀g, or 2q₀g·7/6 with the exclusion active. Use the same nested-subset argument as §3, now extending actual positions from a known gap in both directions as in H. Round the component means upward before mixing and the final edge scores upward. Exact fractions are used for the gaps. sides9.py verifies strictly positive extension margins at every attempted size.

| (m,f) | side | pairs | three | four | five | six | seven |
|---|---|---:|---:|---:|---:|---:|---:|
| (4,5) | + | 24 | 130 | 56 | 0 | — | — |
| (4,5) | − | 11 | 0 | — | — | — | — |
| (12,3), (36,1) | + | 8 | 21 | 1 | 0 | — | — |
| (12,3), (36,1) | − | 1 | 0 | — | — | — | — |
| (20,1) | + | 44 | 500 | 1027 | 227 | 12 | 0 |
| (20,1) | − | 33 | 132 | 29 | 0 | — | — |
| (28,1) | + | 8 | 19 | 9 | 0 | — | — |
| (28,1) | − | 2 | 0 | — | — | — | — |

No chain reaches nine. Together with §3 this proves the proposed restriction on fL.

## 5. Reproduction and remaining work

Use the retained programs and inputs under this page's evidence folder. The J scripts need only the standard library. Run them from a working directory that holds those programs and inputs.

    python -B means9.py
    python -B orders9.py
    python -B divisors9.py
    python -B sides9.py
    python -B check9.py

The matching logs are included, as is the means table. check9.py verifies the kernel inequalities, checks the entire sieve by trial factorization and recomputes 3,218 pairs of means using inclusion-exclusion. It does not provide a second implementation of the two configuration searches. The argument depends on earlier results and has not been formally checked.

This stage changes the necessary conditions on a nine-row failure at large n. It leaves the ordinary and exceptional low-drift cases and the zero-drift branch open. It also does not resolve the enormous range below the cutoff or arbitrary larger supports.
