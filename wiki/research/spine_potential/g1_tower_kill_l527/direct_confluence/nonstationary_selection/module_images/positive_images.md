---
name: research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/positive_images
desc: Two coherent literal sources supply finite positive original images while fixed grade allowances fail for the tested candidate family.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/positive_images

***

[[theory/g1_tower/L12407_positive_literal_image_certificate/_index|L12407 proves the finite tail certificate, full image-content price and positive nonvanishing]]. The constructor receives only the literal source prefix and (n,N). It forms the full integer contact module, reduces a complete basis in the weighted coefficient-plus-original-image metric, keeps rows whose nonzero primitive images have a,b>=0 after a common sign change, and selects the largest certified M. Neither a seed nor a chosen binary class enters construction or selection.

For clarity, this is a finite candidate rule. It can select no row, and
its best margin can be negative. A contact with a large auxiliary norm
can still have a useful final primitive image; no implication from this
image price to the whole-class norm is assumed.

## Exact coherent sources

For the first source put epsilon_i=popcount(i) mod2,

    D_i=6i+8+i epsilon_i,
    L_i=floor(i/2) if epsilon_i=1, and i otherwise,
    stage_i=O^(D_i) E^(L_i+1) (OE)^(i-1)
            followed by EO if epsilon_i=1, and OE otherwise.

This is a formal H1 word. From a position of depth at most V in
stage i, the next deep block is at most V+3i+1 steps away and has
depth at least 6(i+1)+8. Its discounted depth 3D-2(wait) tends to
infinity, so every sufficiently late pd position has depth greater
than V. Future maxima are attained because depths grow linearly while
elapsed time grows quadratically. Its real source mass is finite:
even counts are at most i^2+O(i), while nonzero source indices in
stage i are at least (7/2)i^2+O(i). Thus the terms at 2/3 decay at
a negative quadratic exponential rate.

For the second source put

    D_i=8+bit_length(i+1)+(popcount(i) mod3),
    g_i=floor(D_i/3),
    e_i=floor(D_i/5) if popcount(i) is odd, and 0 otherwise,
    stage_i=O^(D_i) E^(e_i+1) (OE)^(g_i).

Here D_i tends to infinity and D_(i+1)>=D_i-2. The shallow gap is
at most (13/15)D_i+1. From depth at most V, the next deep block
has discounted depth at least (19/15)D_i-2V-8, which tends to
infinity. Future maxima are attained since elapsed time grows faster
than depth. This is another formal H1 word. Its real mass is finite:
per stage the even count is at most (8/15)D_i+1 and the odd count
at least (4/3)D_i-1, while 8/15-(4/3)log2(3/2)<0. Summing gives
negative exponents of order i log i, dominating the within-stage
O(log i) changes and number of source terms.

Neither formal argument supplies one infinite positive ordinary seed.
A single positive residue modulo 2^2500, for each source, replays all
its tested prefixes independently. This is a finite control only.

## Finite positive certificates

Each N is one past the indicated deep-block pulse. All table values
come from the original source and full image gcd. Here M uses integer
bit_length, so it is a conservative form of the logarithmic surplus.

| Source and stage | n,N | Full rank | Positive basis images | Certified M |
|---|---|---:|---:|---:|
| linear, 8 | 172,331 | 14 | 14 | 98 |
| linear, 10 | 252,478 | 27 | 27 | 210 |
| linear, 12 | 346,664 | 29 | 29 | 261 |
| slow, 8 | 69,125 | 14 | 7 | 77 |
| slow, 16 | 138,263 | 14 | 5 | 156 |
| slow, 32 | 285,557 | 14 | 8 | 322 |
| actual C=28 | 25,40 | 11 | 1 | 4 |

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/evidence/_index|evidence owner]] retains every winning coefficient vector, reconstructs all contacts and original images independently, and repeats construction and selection without a seed. It also checks residual-tail refinements through N,N+1,N+8,N+32. The cycle controls use Z=(m-2)x+s and evaluation 2/m. At (n,N)=(8,14), all contact images are root directions for the 3x+1 cycle on 1,2, the 3x-1 cycle on 5,7,10, and the 5x+1 cycle on 1,3,8,4,2. None yields a positive nonzero image.

## Exact finite failures and the remaining repair

On the linear source, choose n=floor(N/2)+d and measure the best
positive image among the same reduced basis rows. At stages 10,12,16,
d=4 gives margins -20,-173,-823; d=7 gives 119,81,-123. At stage16
the two grades are 574 and577, with N=1141. These
are complete searches of that basis-row candidate family, not bounds
on every positive image in the module. Increasing degree adaptively
passes the finite certificate at stages10 and12, as the table shows.

The complete-class alternative also needs adaptive selection. At
stage 8, (n,N,t)=(169,331,391), the exact full Theta is less than 1.
At n=170 its character certificate has log2 floor 44, and at n=172
it has floor 96. The latter exact full Theta has floor 97. Thus
neither a poor basis nor a determinant proxy explains the fixed-grade
failure. A fresh endpoint with the entire new metric paid repairs
these finite cases.

The next open link is source-conditioned selected-image height: on
one hypothetical actual H1 orbit, choose cofinal complete contacts
with positive primitive images and M tending to infinity. The finite
source-only construction and an adaptive degree choice are a tested
mechanism for attacking it. There is no proved universal degree rule,
positive-image existence theorem or asymptotic margin bound. The
larger wide-degree case (589,1141) on the linear source is unevaluated;
it is not a mathematical counterexample or a retained certificate.
