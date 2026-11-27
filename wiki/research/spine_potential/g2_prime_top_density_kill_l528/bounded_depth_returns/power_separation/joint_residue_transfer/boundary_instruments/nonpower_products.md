---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/nonpower_products
title: "All-precision product obstructions without the power equation"
desc: "Exact weighted lattice certificates and a fair-cylinder measure argument produce ordinary near-power controls with no linear product saving at any funded precision."
tags: []
sources: []
created: 2026-10-27T14:50:51Z
updated: 2026-10-27T14:50:51Z
---

# All-precision product obstructions without the power equation

***

**Standing.** Author-recorded exact finite certificates and an elementary
existence argument. They refute only the product-saving premise with the
literal power equation removed. The exact-power CUSP input in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/weighted_saving|the weighted separation route]] remains open.
Use [[theory/g2_divergence/L4760_weighted_cut_lattice/_index|L4760's gcd/precision classification]] when applying
these bounds to weighted actual-cut combinations.

For the two retained ordinary nonpowers, the every-precision statements are

| input | k scale | largest precision M | D | conclusion for every 1<=m<=M |
| --- | ---: | ---: | ---: | --- |
| weak_fake.json | 3020 | 4789 | 302 | A*U+B=0 mod 2^m and A*B!=0 imply abs(A*B)>2^(m-D) |
| strong_fake.json | 122420 | 163227 | 12242 | the same conclusion |

There is no coefficient cutoff and no change of U between precisions.
Thus common-factor removal cannot supply CUSP with delta=1/10 on these
ordinary words. This does not refute CUSP under the exact equation U=3^k. Precision beyond that
funded by the cut horizon is also outside this certificate.

The finite certificate covers all aspect ratios. For an even spacing h,
choose a grid integer j within h/2 of log2(abs(B/A)). Then

```text
2^j*A^2+2^(-j)*B^2
 <= (2^(h/2)+2^(-h/2))*abs(A*B).
```

If abs(A*B)<=2^(m-D), its aspect ratio lies in the interval
[-(m-D),m-D]. The tested grid covers that entire interval. In the integer
norm 2^(2 max(j,0))*A^2+2^(2 max(-j,0))*B^2, every shortest vector exceeds
2^(m-D+abs(j)+h/2+1). This contradicts the displayed upper bound for any
putative small-product vector. For m<D the product bound is below one.

Gauss reduction is a certificate, not a floating-point heuristic. Its basis
has norm(u)^2<=norm(v)^2 and abs(<u,v>)<=norm(u)^2/2. Orthogonal projection
proves that coefficients of v with absolute value at least two give norm
squared at least 3*norm(u)^2; coefficients zero or plus/minus one give no
shorter vector either. The code checks this against exhaustive weighted
enumeration in 665 small cases. It separately checks 7,569 primitive-pair
lifts in 120 formal mixed words.

The weak input uses 37 weights of spacing 256 and 83,112 weighted-precision
checks; its minimum certified margin is 156 bits. The strong input uses 39
weights of spacing 8192 and 2,932,274 checks; its minimum margin is 8127
bits. Two extreme strong-input weights have no relevant precisions and are
not credited as checks. Exact-integer GMP arithmetic makes the full strong
certificate run in about four minutes on a typical development host.

At the full precision alone, a continued-fraction certificate gives the
stronger lower bounds 2^4775 and 2^163208, respectively, on every nonzero
product. Put r=U modulo 2^M and B=A*r-2^M*b. A product below 2^(M-1)
makes b/A approximate r/2^M within 1/(2A^2). After reducing b/A,
Legendre's criterion puts it among the continued-fraction convergents.
Their errors are the signed Euclidean remainders, so checking every
convergent yields a lower bound without a coefficient cutoff. Products
outside this range are already larger than the stated bounds. There are
2,728 and 95,110 nonzero convergent products, respectively. This certificate
does not replace the every-precision argument, which pays the gcd loss.

## An elementary counterfamily, including every precision

The following argument gives an asymptotic statement separately from the finite certificates. Let X be the 2-adic P5 attractor and put
P=1+(22/7)*z for z in X. Give the two inverse choices independent fair
weights. A word of length ell and time T has mass 2^(-ell).

The inverse maps have contraction factors 2^(-3),2^(-4); two words first
differing after time T have z-distance 2^(-T-2), hence P-distance
2^(-T-3). A ball modulo 2^m that meets the support is therefore one word
cylinder, with its stopping time between m-3 and m. For nested balls of
precisions l<=m the two stopping times differ by at least m-l-3. Since
each new letter costs at most four units of time, their conditional masses
satisfy

```text
mu(B_m)/mu(B_l) <= 2*2^(-(m-l)/4).                  (8)
```

This includes initial precisions below three, where the coarser ball has
mass one. The bound is deliberately nonoptimal.

Fix integers D>=4 and M>=D. First consider a primitive pair at positive
precision; its A and B are odd. Put 2^i<=A<2^(i+1) and
2^j<=abs(B)<2^(j+1), after changing
the common sign if needed. Distinct rationals -B/A in one such bin cannot
belong to the same ball of precision l=i+j+3: the numerator of their
difference is a nonzero integer of absolute value less than 2^l, so is not
divisible by 2^l. There is at most one target rational per coarse ball.

At precision m, the product condition abs(A*B)<=2^(m-D) has i+j<=m-D.
Summing (8) over the disjoint coarse balls costs at most
4*2^(-D/4) for each bin. There are at most (m+1)(m+2)/2 bins. Summing
over all m<=M gives the finite bound

```text
mu{some 1<=m<=M and A*B!=0:
      A*P+B=0 mod 2^m, abs(A*B)<=2^(m-D)}
 <= 4*binomial(M+3,3)*2^(-D/4).                    (9)
```

Removing a nonprimitive gcd does not create an omitted case. A violating
pair cannot have a factor 2^r with r>=m, since its nonzero product would
be at least 2^(2m). With r<m, division by the full gcd lowers precision
by r and product by at least 2^(2r), and therefore gives an even stronger
primitive violation at the smaller positive precision.

For any fixed delta>0, let a tend to infinity through admissible values,
k=3a+2, M=4a+8 and D=floor(delta*k). For large a, D>=4. If D>M
avoidance is trivial; otherwise
(9) is less than one for all sufficiently large a. Choose a surviving
residue P modulo 2^M. By the Chinese remainder theorem choose an ordinary
integer U in that residue, U=1 modulo 11, strictly below 3^k and within
22*2^M of it. For large a it lies strictly between 3^(k-1) and 3^k.
Then z=7(U-1)/22 is a positive ordinary integer and a nonpower control.

Its z-residue agrees with an infinite P5 word through precision M-1. The
first cut crossing time 4a is at most 4a+3; even its terminal depth is
determined by this precision. Thus this single ordinary z has accepted
future at least 4a. At every precision supplied by those cuts its nonzero
products exceed 2^(m-D), which is at least 2^(m-delta*k); thus it avoids
the delta*k product saving. Also U/3^k tends to one. Thus ordinary
integrality, the finite future horizon and the original height scale do
not suffice for the word-only claim. These controls do not retain the
literal power equation or its prescribed complete past.

No infinite ordinary P5 orbit is constructed. The measure lives on X, and
the ordinary lifting only preserves a finite horizon. The same cylinder
argument works for the signed and quinary inverse systems, as a language
statement should. It does not exclude their ordinary orbits.

First tests: 125,823 exact conditional-mass checks on 512 leaves through
precision 30, across 3x+1, 3x-1 and 5x+1; 992 rational-separation checks.
A constructed ordinary witness uses a=1006,k=3020, has accepted future
exactly 4024, U of 4787 bits, and 3^k-U of 4036 bits. Its entire precision
range through 4032 avoids saving D=302. The exact integer U and its construction parameters are retained in evidence/assets/near_power_nonpower.json; the evidence independently checks its defining properties. This witness does not have the exact-power family's literal past.

**Exact failure.** A universal common-factor saving under the weakened hypotheses is false, even when every funded precision is allowed. An estimate
that uses the exact power remains open. The classification does not prohibit
marked, nonlinear, phase-sensitive or power-height constructions. It says
precisely why a further generic lattice reduction cannot supply their missing
arithmetic input.

## Evidence and retained inputs

Run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/evidence/_index|the evidence entry point]] for the complete
weighted norm certificates at every precision. The weak and strong inputs
are the retained ordinary integers of
[[theory/g2_divergence/L4051_rational_boundary_countermodels/_index|L4051's controls without the exact power equation]].
The third exact input is stored beside this evidence. No saved success
log is an input. The proof of the finite grid reduction is above; the
measure argument is separate and constructs finite ordinary horizons,
not an infinite ordinary P5 orbit.
