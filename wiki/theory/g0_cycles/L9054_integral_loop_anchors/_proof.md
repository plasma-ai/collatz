---
name: theory/g0_cycles/L9054_integral_loop_anchors/_proof
desc: "Smooth affine loops on three elementary word families have forced integral anchors."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9054_integral_loop_anchors/_proof

***

Write D=2^A-3^K. The cycle point of a word is N/D; D is prime to 6.
An integral source point x maps under phi to a point in Z[1/6] whose
denominator also divides D. Its image is therefore an integer.

For u=1^j, the same counts force v=1^j, with fixed point -1.
For u=2^j the target has D>0, so its integral cycle is positive.
Multiplying its equations gives product_i(3+1/x_i)=4^j. Every positive
integer x_i is at least 1, so every factor is at most 4 and equality forces
all x_i=1. Thus phi(1)=1.

For u=(12)^j the target counts are K=2j,A=3j and D<0. Its integer
states are negative. Write them as -n_i with positive odd integers n_i.
They follow the native 3n-1 odd map and satisfy

$$\prod_i(3-1/n_i)=2^{3K/2}.$$

If all n_i>=7 then every factor is at least 20/7, whose square is
400/49>8, a contradiction. The cycle visits 1,3, or 5. Under the exact
odd 3n-1 map, 1 is fixed, 3 maps to 1, and 5 maps to 7 then back to 5,
with exponents 1,2. The fixed point 1 has A/K=1 and cannot occur in the
specified cell. Therefore the target is the -5,-7 cycle, with the stated
word and anchor. This needs no classification of other negative cycles.

The two anchors -1 and 1 force alpha=1. The anchors -1 and -5, with
images -1 and either -5 or -7, force alpha=1 or 3/2. The anchors 1 and
-5, with images 1 and either -5 or -7, force alpha=1 or 4/3. These are
all units of Z[1/6].

The theorem restricts smooth affine identities; it excludes no ordinary
source. The native negative cycle is essential to the conclusion, and
positive one is retained, including its repeated presentation 22.
