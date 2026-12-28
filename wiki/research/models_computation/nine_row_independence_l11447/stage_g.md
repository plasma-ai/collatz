---
name: research/models_computation/nine_row_independence_l11447/stage_g
title: Eventual independence through six rows
desc: "Allowed rotations, Fourier tests, and certified pair costs for six and seven rows."
tags: []
sources: []
created: 2026-12-28T06:12:29Z
updated: 2026-12-28T06:12:29Z
---

# Eventual independence through six rows

[[research/models_computation/nine_row_independence_l11447/_index|..]]

***

Proposed computer-assisted proof for part of [[theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index|L11447]]. Self-checked, without external review or Lean verification. No priority claim.

## Result

Keep the hypotheses of [[research/models_computation/nine_row_independence_l11447/stage_f|stage F]]. In particular p > 3 is prime, q = 8/9 modulo p has multiplicative order R > 2n, and the row shifts come from one common binary tape. The strict bit condition is unnecessary.

For s = 5,6 define

    M₅ = 26,812,350
    M₆ = 3,190,574,317,950,312,750
    T_s = (s! · 9^(s M_s))^M_s.

**If n ≥ T_s, every s selected rows are independent.** Thus the smallest support of a nontrivial relation would have to be at least seven for n ≥ T₆. This is an enormous sufficient bound. No search up to it is intended. For smaller supports retain the sharper results of notes C and F.

There is also a seven-row restriction at the analogous T₇. Take M₇ from the recurrence below. Only a specific square-root exception survives, with 11 possible values for m. Each value can represent many configurations. No existence of a failure is asserted. The full rank problem and Collatz remain open in this work.

## 1. What is inherited

After reversal and scaling, the columns have coordinates y_{t+h_i}, t = 0,…,2n−2, where y_{u+1}/y_u = q^(u+x_u), x_u binary, and 0 = h₀ < ⋯ < h_{s−1} ≤ n−1. Work with a relation having exactly s nonzero coefficients. For s = 5,6,7 no proper nonempty subsum can vanish throughout nine consecutive columns. Otherwise either it or its complement contradicts [[research/models_computation/nine_row_independence_l11447/stage_c|stage C]] on at most three rows.

We use [[research/models_computation/nine_row_independence_l11447/stage_f|stage F]] §§1–3 only for the state and spacing reduction. In particular, the much more specialized four-row polynomial argument is unnecessary for a relation with support exactly s. With a = 2^s−1, set

    B₂ = 2, B₃ = 450,
    B_k = a^(k−1) ∏_{j=2}^{k−1} B_j,     4 ≤ k < s,
    M_s = Σ_{k=3}^{s−1} B_k.

For clarity, in F's rank-three encoding first apply E's five-row theorem on the full set, then project the rank-three space onto four coordinates. The projection preserves rank because every coordinate triple is independent on that space. E need not hold for just four rows.

For n ≥ 6M_s², F supplies a projective return of length d ≤ M_s and integer data

    h_i = g a_i,     0 = a₀ < ⋯ < a_{s−1} = A,     gcd_i a_i = 1,
    D | d,    gcd(D,V) = 1,    0 < VA < D/2,
    e = Dg − VR,     |e|A ≤ D/2.

Write C_i(t) for the first t bit counts of row i on the return, W_i = C_i(d), μ_i = W_i/d. The return equations in F give

    m = gcd(D,R) = gcd(D,e),     ℓ = D/m,     f = e/m,
    μ_i = μ₀ − f a_i/ℓ,    z = q^g,    z^ℓ = q^f ω,    ω = q^(VR/m).

Here ω has order m. If f ≠ 0 then gcd(f,ℓ) = 1 and 2|f|A ≤ ℓ. Otherwise ℓ = 1. Scaling the starting entries and removing the common multipliers shows that the following s by d matrix has rank below s modulo p at X = z.

    B(X)_{i,t} = X^(a_i t) q^C_i(t),     0 ≤ t < d.

If f < 0, reorder the rows with indices A−a_i, replace z by z⁻¹, ω by ω⁻¹ and f by −f. The change contributes only common column factors. Hence take f ≥ 0 below. We use the actual d columns even when D is smaller.

## 2. Which rotations are allowed

Now take q = 8/9 in the rationals. Let α be any complex root of the monic polynomial

    P(X) = q^(f φ(m)) Φ_m(X^ℓ / q^f).

It has the form q^(f/ℓ) exp(2π i k/D) with gcd(k,m) = 1. We may use any conjugate of α, but choosing an arbitrary root of P could move to the wrong rational factor.

Write χ(u) = +1 for u ≡ ±1 modulo 8 and −1 for u ≡ ±3. The orbit contains all rotations k' with gcd(k',m) = 1, subject only to the following exception.

**When ℓ is even and m ≡ 4 modulo 8, retain χ(k') = χ(k).**

Proof. In L = ℚ(ζ_lcm(D,8)), set r = q^(f/ℓ) positive. For ℓ > 1 the degree of r over L is ℓ if ℓ is odd and ℓ/2 otherwise. Indeed its conjugates over L differ by ℓ-th roots of unity. For degree b the constant term gives r^b ∈ L. A real radical of a positive rational in this abelian extension has rational square, since all its conjugates are real and have the same absolute value. The valuation of q at 2 is 3 and at 3 is −2, so ℓ divides 2b. The matching upper bound follows from √q = 2√2/3 ∈ L. The case ℓ = 1 is immediate.

Over L, rotations therefore allow increments m for odd ℓ or 2m for even ℓ. A cyclotomic automorphism u can be extended to the splitting field. For odd ℓ it gives k' ≡ uk modulo m. For even ℓ, f is odd and r^(ℓ/2) = (√q)^f changes sign according to χ(u). This gives

    k' ≡ uk + m [χ(u) = −1]    modulo 2m.

One can choose the odd part of u modulo the odd part of m freely among units and lift to a unit modulo lcm(D,8) by CRT. For even ℓ and m odd use χ(u) to choose the parity. For m twice an odd number choose u modulo 4 to match the target and lift with χ(u) = +1. For 8 | m the two lifts modulo 2m differing by m preserve χ and switch the output by m. Finally when m ≡ 4 modulo 8 the displayed map modulo 8 has image {k,−k}. This proves the orbit description.

## 3. A Fourier test on the whole return

At a conjugate with rotation k, multiply column t by q^(−μ₀t). The rows become

    exp(2π i k a_i t / D) w_i(t),      w_i(t) = q^(C_i(t) − μ_i t).

The positive weights extend periodically with period d since C_i(d) = μ_i d. Test each row against the s negative frequencies −k a_j/D and divide by the sum of its weights. The resulting square matrix has diagonal one. If singular, the trace bound |tr T| ≤ √rank(T) · ‖T‖_F forces the sum of squared off-diagonal magnitudes to be at least s/(s−1).

For x the distance of k(a_i−a_j)/D to the nearest integer, both directed off-diagonal magnitudes are at most

    h(x) = (πx/sin(πx))² · y²/(1+y²) · coth(πy/2),
    y = K/(2πx),    K = 0.060661,     0 < x ≤ 1/2.

At zero use 1. Define c(x) = min(3/5, h(x)²). A singular result requires

    Σ_{i<j} c(x_ij) ≥ min(3/5, s/(2(s−1))).

Indeed if any term was clipped it suffices by itself. Otherwise the trace estimate applies. Thus for s = 5,6 a mean pair cost strictly below 1/25 suffices, and for s = 7 the target is 1/36. We can average also over conjugates since one successful rotation suffices.

### Proof of the estimate

Linearly interpolate one periodic weight function. Its normalized continuous Fourier coefficient at frequency x equals its discrete one times (sin(πx)/(πx))² by integration against the unit tent. The period contains an integer number dx of frequency cycles. Fold by summing the translates onto one cycle. This preserves the normalized harmonic. Constant rows have zero nonzero harmonic. Otherwise put γ = log(9/8). Throughout each linear piece the logarithmic derivative lies between −a and b with

    a = exp(γ(1−μ))−1,    b = exp(γμ)−1.

This follows by dividing the increment by the smaller endpoint. The same inequalities hold after folding by summation. Between any two attained positive levels L < H the function traverses the band in both directions, occupying length at least (1/a+1/b) log(H/L). Thus its symmetric decreasing rearrangement has log slope in absolute value at most 2/(1/a+1/b) ≤ exp(γ/2)−1 < K in time units. For the first implication, the difference of the two superlevel lengths is at least the stated band length and each half of the rearrangement gets half that difference. Plateaus only add length. The second inequality is convexity of 1/(exp(t)−1) for t > 0.

Rotate the coefficient to be real. Centering each superlevel interval at the cosine maximum increases or preserves the integral against cosine, by integration over levels. On the half-circle 0 ≤ θ ≤ π the rearranged density divided by exp(−yθ) is nondecreasing. Thus its normalized cosine mean is at most the exponential model's, by the opposite monotonicities of this ratio and cosine under that model. Integrating the exponential gives y² coth(πy/2)/(1+y²). The same comparison shows the model mean increases with y. Undoing the tent factor proves the bound.

## 4. Certified pair costs

First average k over units modulo D in the allowed orbit. For a reduced difference u/N = |a_i−a_j|/D the phase is uniform over units modulo N. In the exceptional case with 8 | N it is uniform on the character side χ(k)χ(u). This follows by reduction of units and CRT. When 8 does not divide N the two character sides project equally.

The script six_cert.py uses a decreasing step majorant E for c on [0,1/2]. On each of 50,000 cells of width 1/100000 it takes the model at the left edge and the inverse tent factor at the right. It uses 3.14159 < π < 3.14160, the Taylor lower bound through degree seven for sinc and the first twelve positive terms for exp(K/(2x))−1 in the denominator of coth. The sinc polynomial is decreasing and positive on the required interval. It rounds up in units of 10⁻⁸, caps at 0.6 and takes backward maxima. Use the cap in the first cell. The integral over both halves is at most 0.01743439.

Here is why the calculation covers unbounded denominators. Suppose residues modulo N are restricted by coprimality to J | N, optionally also by one character side when 8 | N and 2 | J. Write ν(J) for the number of distinct prime factors. For any centered arc, inclusion-exclusion over divisors of J gives an ordinary counting error ≤ 2^ν(J) from the uniform proportion. Each progression differs by at most one. With the character restriction include only odd squarefree divisors and count two classes modulo 8 for each divisor, giving the same error bound. The eligible count is Nφ(J)/J, halved in the character case. Integrating superlevel arcs of the majorant gives mean cost at most

    0.01743439 + 1.2 · 2^ν(J) J / (N φ(J)).

This is below 0.024 when φ(N)/2^ν(N) ≥ 200, since the error is largest at J = N. All other N are ≤ 66,733. With at least seven distinct primes the product of (p−1)/2 over even the smallest seven already exceeds 200. With at most six, bound N/φ(N) by the product of p/(p−1) for the first six primes. Exactly 3,129 orders N ≥ 2 require enumeration.

The largest certified ordinary mean is 0.02743431 at N = 210, below 1/36. The exceptional means require a joint check.

## 5. Why the exceptional case still works for six

Let W(N) be the largest of the upper means at that order, using 0.024 outside the enumeration. The largest bound is 0.04794040. Suppose some five points have average actual pair cost at least 0.04 after rotation averaging. They contain four with the same lower bound, then three inside those four, by averaging subsets.

Each edge of that triangle must have W > 0.024 since twice the maximum plus 0.024 is below 0.12. For three rational differences the lcm of any two orders equals the lcm of all three. Also all three cannot have identical positive 2-adic valuation, by parity after clearing denominators. Only two unordered triples survive.

* 120, 168, 210
* 120, 240, 240

To extend r fixed points of joint denominator H to r+1, subtract the existing upper sum from the required total 0.04 · r(r+1)/2. The required new sum exceeds 0.024r at every extension used, checked explicitly. At least one new edge order t must reach the required new average. Thus the joint denominator becomes lcm(H,t), from a finite list. All other new orders divide it and must give that same joint denominator with H. The script checks all such choices with all triangle constraints, pruning by upper sums only.

Six labelled four-point patterns survive this relaxation. Five admit no fifth point of qualifying weight. The sixth has two disjoint pairs of order 120 and four cross edges of order 240. Translate one point to zero and multiply by 240. Within each pair the two residues differ by 2 modulo 4. All cross differences are odd. They cannot all have the same χ modulo 8. Indeed two residues of the same parity separated by ±2 modulo 8 have just one common neighbor at differences ±1, and likewise at differences ±3. The other pair has distinct residues. Thus one cross edge has the smaller character mean at most 0.00329480. The corrected four-point sum is at most 0.22461475 < 0.24. Ordinary means were already sufficient separately.

This proves the five-point bound. Averaging over the five-point subsets proves it for six as well.

## 6. How far seven goes

For seven, ordinary means already suffice. Even in the exceptional orbit a necessary condition is at least one reduced difference u/N with χ(k)χ(u) = +1 and

    N ∈ {72,96,112,120,136,144,152,160,168,176,184,192,200,208,
         216,240,264,280,288,312,360}.

Also u/N ≤ A/D ≤ 1/(2mf), so mf ≤ 180. Here f is positive and odd. A second averaging filter gives the following necessary conditions for an orbit on which all minors vanish.

| Orbit side | Remaining m |
| --- | --- |
| χ(k) = +1 | 4, 12, 20, 28, 36, 44, 52, 60, 84, 100, 108 |
| χ(k) = −1 | 4, 12, 20 |

For this filter allow **all** rotations coprime to m on the specified side. Reduction modulo N now imposes coprimality only to J = gcd(m,N). The discrepancy estimate of §4 still applies. At a tabulated N, seven.py groups residues by the resulting reduced order t | N. For r = N/t one needs gcd(r,m) = 1. The multiplicity is φ(t), or φ(t)/2 with side χ(k)χ(u)χ(r) if 8 | N. In that case r is odd. Order one contributes the cap even though the original gap was nonzero. For the upper bound we allow either numerator sign when u could exceed eight and otherwise check all coprime numerators up to N/(2m).

Use the edge bound directly if the maximum H is below 1/36. If H + 2 · 0.024 < 1/12 then a triangle of sum at least 1/12 would require two edges above 0.024. Enumerate both, then third orders dividing their lcm, observing N ≥ 2m. If only a third edge above 0.024 could qualify, just check that short list. Excluding all such triangles suffices by averaging. The remaining values in the table include cases where this test gives no decision.

A separate calculation in verify_g.py counts the eligible residues directly, including zero. For these m the script checks φ(J)/(J 2^ν(J)) ≥ 1/30, so N > 6000 needs no direct check. Both implementations give the same table. An early draft mishandled nonprimitive rotations at orders not divisible by eight. Both replay scripts here include the reduced orders.

## 7. Return to finite characteristic

The orbit proof is useful even though the successful minor may vary between orbits. The polynomial P is monic of degree ℓφ(m) ≤ D over ℤ[1/6]. Every monic irreducible rational factor has coefficients in the same ring by integral closure. Since P(z) vanishes modulo p, at least one such factor vanishes there. Choose α from that factor. Reduction α ↦ z gives a well-defined homomorphism on ℤ[1/6][α].

If any conjugate has full row rank, fix a nonzero s-column minor at that conjugate. The same polynomial evaluated at α is nonzero, since the coefficients are rational. It reduces to zero at z. For each entry, the exponent

    C_i(t) + f a_i t/ℓ

is between zero and W₀, because C_i(t) ≤ W_i and t ≤ d. Its complex absolute value as an exponentiated q term is at most one. Multiplication of the entry by 9^d makes it integral, as seen by raising to the ℓ-th power and using α^ℓ = q^f times a root of unity. Thus the determinant after multiplying each selected column by 9^d is a nonzero algebraic integer with conjugate magnitudes at most s! · 9^(ds). Its norm is divisible by p. Indeed the characteristic polynomial of multiplication by that integer has integral coefficients, and evaluating its root equation under the reduction sends the constant term to zero. Therefore

    p ≤ (s! · 9^(ds))^D ≤ T_s.

This contradicts p > R > 2n for n ≥ T_s, which also implies n ≥ 6M_s². This excludes exact supports five and six, and gives §6 for seven. Any smaller support is handled by C, F and the preceding cases since the cutoffs increase. These estimates prove no practical minimal threshold.

## Replay

Use the retained programs and inputs under this page's evidence folder. Run with Python 3.10 or later, assertions on, standard library only.

    python -B six_cert.py
    python -B seven.py
    python -B verify_g.py

A fresh run prints the six-row, seven-row and verify-G transcripts. The last script also recomputes the kernel with rational fractions, tests the modulo-eight rectangle argument and exercises 1,993 rotation cases through D = 320. Those bounded tests are regression checks. The all-orders argument rests on the proofs above. The notes and replay programs from C through F are retained with this research page.
