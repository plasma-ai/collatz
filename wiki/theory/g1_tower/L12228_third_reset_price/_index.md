---
name: theory/g1_tower/L12228_third_reset_price
desc: "Exact full-image prices through the third reset of one integer source: a squared bank, a zero-conductor constant, and a paid affine primitive layer."
id: L12228
statement: |
  Fix the actual positive ternary shortcut source C=11417944065,
  x0=C-1, a=2^20 and ell=1021. Its literal series begins
  F=(a-1)+az+2az^4+28az^7+O(z^8).
  For five degree caps b=(b0,...,b4), let I(N,b) be the odd saturation
  of all original images 3^D S(2/3,-X), where S is integral,
  deg_Y S<=4, deg Q_j<=b_j, D=max b_j, and S(z,F)=O(z^N).
  Let 2^W Z be its evaluation ideal at C and mu its least original
  norm sum |[X^j]J| C^j among J(C)!=0.
  For (N,b)=(5,(2,1,1,1,1)), (8,(2,1,1,1,1)),
  (8,(3,2,2,2,2)), (8,(3,3,3,3,3)), respectively,
  (rank I,W,mu) equals
  (5,26,2^26 ell), (3,50,2^50 ell^2),
  (5,50,2^50 ell^2), (5,49,2^49).
  The last image is non-scalar but contains the constant 2^49.
  In that image, restricting to J(C)!=0 and v2(gcd(coeff J))<49
  gives exact minimum 3171541290844160, attained only at
  J=plus or minus 2^18(680525825-X).
  Its primitive H has norm 12098469890, |H(C)|=5*2^31,
  and remaining uniform conductor 31.
  After padding the four images to W=50, their sum has exact
  minimum 2^50. These are finite exact image and norm statements.
status: proved
tier: 0
depends_on: [L12222]
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:40:36Z
---

# theory/g1_tower/L12228_third_reset_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12228_third_reset_price/_proof|_proof]]: Complete finite contact-image reduction and exact norm certificates, including the positive-conductor affine congruence.

***

The [proof](_proof.md) gives the complete finite reduction, the exact affine
congruence for the positive-conductor layer, and its thirteen-point
enumeration. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/evidence/_index|replay]]
reconstructs the whole integral contact kernel, all original image
coefficients and odd-cleared integral lifts, before certifying any minimum.

**Dependency role.**
[[theory/g1_tower/L12222_primitive_original_image_price/_index|L12222 supplies the full content debit and the odd-saturated original price]].
The constant's content is $2^{49}$, so its primitive remaining conductor
is zero. It cannot be charged as a unit polynomial with 49 bits of precision.

**Standing.** Author-recorded, tier 0, with an exact finite computational
certificate. No independent or formal warrant. Here $W$ is the exact
uniform evaluation conductor of one specified image and one fixed integer.
It is not the nominal formal contact order $N$, and no cofinal H1 precision
estimate is asserted.

**Controls.** The source is an ordinary positive integer throughout all
four windows, including each shallow block. It is a finite control, not an
asserted divergent or H1 orbit. Non-scalarity alone does not prevent the
constant/value lower bound from being sharp.

## Roadmap

The finite prices are settled. The remaining
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/_index|source-conditioned selected-coset bound]]
must retain binary content and the actual-value guard through unboundedly
many complete resets.
