---
name: theory/g2_divergence/pole_excursions/L4646_full_depth_charge_counterexamples/_proof
title: "Full-depth lower bounds and aggregate-charge counterexamples: proof"
desc: "Exact argument, ordinary guards, controls and scope."
tags: []
sources: []
created: "2026-10-27T18:57:00Z"
updated: 2026-10-31T21:28:12Z
---

# Full-depth lower bounds and aggregate-charge counterexamples: proof

***

## Definitions and ordinary full-depth certificates

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/notation|the original pair and clock conventions]], with fixed n,m, t=s+36 and J=25+O_m(s)-O_n(t). Put d(z)=v2(z+1) and D(z)=max_(r>=0)(3d(T^r(z))-2r). Every z here is a positive integer.

For its orbit z_r, the quantity (z_r+1)^3/4^r is nonincreasing. The odd-step ratio is 27/32, and for an even z>=2 the ratio is (z/2+1)^3/[4(z+1)^3]<1. Since 2^d(z_r)<=z_r+1,

    3d(z_r)-2r <= 3log2(z_r+1)-2r <= 3log2(z_0+1).   (1)

In particular D(z_0) is finite and at most 3log2(z_0+1). A finite certificate for its exact value is also available. After observing a prefix through R, let M=max_(0<=r<=R)(3d(z_r)-2r). If

    (z_R+1)^3 <= 2^(2R+M),                           (2)

then monotonicity bounds every later witness by M, proving D(z_0)=M. Reaching 1 is another valid cutoff because D(1)=3. To certify a displayed prefix, apply this test to its terminal value and then propagate

    D_s = max(3d_s,D_(s+1)-2)

backwards. No assertion about convergence is used. This is the full-future certificate in the retained checker.

## A surviving lower bound and exact depth charges

Write Psi_lambda=log2(P_n)-lambda*J-D_m/3. By [[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924's finite completion on a divergent ordinary companion]], applied at each companion state u=T^s(m), where u+1<=kappa(u)=P_m(s)*kappa(m), K_m<=kappa(m). The original relation P_m=3^J*P_n/(206*gamma) and (1) give

    Psi_lambda >= log2(206*gamma)-log2(kappa(m))
                        -(log2(3)+lambda)*J.         (3)

For lambda>=0 this is a uniform lower bound at J<=0, without bounded roots or completion matching. [[theory/g2_divergence/pole_excursions/L4644_normalized_root_ledger/_index|The exact original ledger]] supplies the J and multiplier increments; it does not eliminate the new full-future term.

Set R_s=D_s+2-D_(s+1). The depth recurrence gives R_s>=0. If D_s is controlled by a future witness then R_s=0. Otherwise D_s=3d_s. At an odd state d_(s+1)=d_s-1, so D_(s+1)>=3d_s-3, giving R_s<=5. At an even state d_s=0 and R_s<=2; if D_s>0, the future controls it and R_s=0. Thus always 0<=R_s<=5, and

    Delta Psi_lambda = e*(log2(3)+lambda)-5/3-lambda*f+R_s/3.  (4)

For an entire odd run of length h, followed by an even state of full depth D_end, the witnesses within that run attain their maximum at its start. Therefore

    D_start = max(3h,D_end-2h),
    sum_(run) R_s = D_start+2h-D_end = max(5h-D_end,0).         (5)

These are exact accounting identities. They do not bound the cumulative positive run charges against intervening costs.

The arbitrarily deep Q117 returns of [[theory/g2_divergence/pole_excursions/L4645_deep_complete_returns/_index|L4645]] have Delta D_m=2688 and zero total R. Hence their Psi increment is 848log2(3)-2240<0: the negative depth correction passes that mandatory control. This does not imply monotonicity on other actual words.

## A complete two-burst interval with positive charge

Begin at (J,c)=(0,-208) after the original prefix and R0. Use Q72, then output 1^589 0^338 to pole 707, then output 1^258 0^251 to pole -197. At this last pole append the signed -197 shadow for h+1 bits with h=200, flip the next bit and append one. Because x+197=206(y+1), this forces the next actual output odd run to have length exactly 200. Choose the unique positive lift of the full input binary word in the original class n=6 modulo 103 as specified in the evidence.

The retained pair has initial padding p=1277 and source bit length 17710. Its output entrance is s_0=15183. The four displayed boundaries have the following *full* depths, certified by (2).

| s-s_0 | c | J | D_n(s+36) | D_m(s) |
| --- | --- | --- | --- | --- |
| 0 | -208 | 0 | 0 | 69 |
| 849 | -208 | 0 | 0 | 1767 |
| 1776 | 707 | 0 | 6 | 774 |
| 2285 | -197 | 0 | 6 | 600 |

Between offsets 849 and 2285, L=1436, O_n=847, the minimum full output depth is 60 and the maximum full input depth is 24. J has equal endpoints, so for every lambda

    Delta Psi_lambda = 847log2(3)-1047 > 295.          (6)

The sign and margin follow from 3^847>2^1342. The original n,m stay unchanged, with 0<m<n, every displayed input prefix paid and K_m<(n+1)/10 at the cleared boundaries. Monotonicity of K_m also pays the intervening cuts. The later 200-run is the actual guarded future of this pair; it is not substituted into another original's future.

The preceding Q pump must not be discarded in a general cumulative argument: over offsets 0 through 2285 the increment is 1380log2(3)-2462<0. Thus (6) refutes two-burst grouping, not every larger aggregation.

## Successive full-depth minima and incompatible coefficients

A full-depth minimum is a cut s with D_s<=D_(s-1) and D_s<D_(s+1), selecting the last point of a possible plateau. Start with Q72 and the two bursts above. At pole -197 use a third actual burst/clearing, followed by a fourth burst with length ceil((2N+98)/3), where N is the third clearing's zero length. The same shadow/flip construction supplies the fourth guard. Two exact original pairs give the following intervals between *successive* minima:

| Third/fourth lengths | Padding | Output clocks a,b | L,O_n | J_a,J_b | D_m(a),D_m(b) | D_n(a+36),D_n(b+36) |
| --- | --- | --- | --- | --- | --- | --- |
| 1269,638 | 3034 | 35526,38044 | 2518,1533 | 59,455 | 1269,60 | 3,7 |
| 201,134 | 1658 | 20793,21388 | 595,336 | 193,114 | 60,61 | 4,1 |

The source bit lengths are 39654 and 22192, respectively. The third clearings reach poles -191 and -187. Every cut of either displayed interval has D_m>=60 and D_n<=24. The evidence checks the minimum definition at each endpoint and excludes any intervening minimum. It certifies full future depths by (2), without a convergence claim, and checks all original guards and prices.

Nonincrease of Psi_lambda on the first interval requires

    lambda >= A = (1533log2(3)-2115)/396,

whereas the second requires

    lambda <= B = (1786-1008log2(3))/237.

Clearing positive denominators, A>B is exactly 3^84721>2^134279, checked by integer comparison. The decimal values, approximately 0.79481695 and 0.79475865, are illustrative only. Hence no real constant lambda makes this potential nonincreasing on every such interval. The coefficient of D_m is fixed at -1/3 in this claim. Other depth coefficients, different stopping rules and cumulative estimates with positive intermediate increments are outside it.

## Reproducibility, controls and the remaining link

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/witness_charges/evidence/_index|The retained evidence]] owns the exact three source/companion pairs for (6) and the coefficient incompatibility. It rebuilds their words and original integers, verifies every literal bit and prefix multiplier, checks the original cap, and computes the certified full-depth arrays. A finite discovery search is not a premise. The replay may stop far above 1 after the exact height inequality succeeds.

The bound 2^d<=z+1 uses ordinary positive integrality. For 5x+1 the limiting odd cubic factor is 125/32>1; for the signed odd fixed-point coordinate z-1, the positive fixed point 1 has zero coordinate and no finite such valuation bound. The specific Q words fail the unchanged cousin coefficient identities as checked in the evidence. A formal transport analogue does not prove a cousin exclusion.

To use (3) against an infinite no-exit tail still requires actual cofinal cuts where J is bounded above and a cumulative negative charge with unbounded total. Neither is proved or refuted by these finite examples. The target gives only cofinal shallow input cuts, not the all-time depth bound 24 used on these finite test intervals. Original acquisition under a strict common cap is a separate unsupplied input.
