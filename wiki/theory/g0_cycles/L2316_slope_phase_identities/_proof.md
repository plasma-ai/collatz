---
name: theory/g0_cycles/L2316_slope_phase_identities/_proof
desc: "Exact canonical slope factorization and logarithmic phase locking give finite support-height candidates."
tags: []
sources: []
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T14:23:44Z
---

# theory/g0_cycles/L2316_slope_phase_identities/_proof

Use the literal-source, norm, and original-coefficient conventions in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/_index|the block-completion formulation]].

## Slope factorization and its algorithmic limit

For distinct heights and sigma_t=(x_t-x_j)/(l_t-l_j), the determinant and primitive gcd give exactly

```text
N(T_ijk)=Phi(alpha,beta) N(sigma_k-sigma_i),
Phi=strip23(2^alpha-1) strip23(2^beta-1)
    /strip23(2^gcd(alpha,beta)-1).
```

Phi is a positive integer because its denominator divides either numerator factor. Phi=1 precisely when alpha,beta both belong to {1,2}. For n>=3, 2^n-1 is 7 modulo 8, while powers of three are 1 or 3 modulo 8. Thus its prime-to-six part exceeds one. This also gives Phi>=5 otherwise. Collinear slopes remain zeros; equal-height cases remain separate.

A exact replay checks 32 applicable triangles from all length-four words over {1,2,3,4}, and 1600 Phi cases. This checks the algebra, not independent verification.

The claim that comparable real slopes leave O(1) partners per label is not supplied by the annulus. The primitive positive balanced word

```text
a_i=floor((i+1)*485/306)-floor(i*485/306)
```

has 265 states at height 16 and 41 at height 17; its minimum is between 72058 and 72059. At anchor 5, 164 other slopes lie within a factor two of one another. Balanced near-critical words of unbounded length similarly occupy at most three height bins, by [[theory/g0_cycles/L2316_slope_phase_identities/_index|the phase-lock identity]], so occupancy is not uniformly bounded.

This does not prove a fast sweep impossible. It refutes the constant-neighbour justification. A valid sweep needs actual occupancy bounds or a range-query certificate and a bound on unresolved pairs. Real dominance gives |sigma_i-sigma_j|>=|sigma_i|/2 when |sigma_i|>=2|sigma_j|; the factor one half is required. The proposed O(K^2 log K) complete certificate is therefore a design, not an established algorithmic result.

## Phase locking and finite height candidates

For a positive literal 3x+1 cycle put alpha=log2(3), Lambda=E-K*alpha>0, s_i=sum_{t<i}a_t and t=log2(x_0). The rows give

```text
log2(x_i)=t+i*alpha-s_i+epsilon_i,
epsilon_i=sum_{t<i}log2(1+1/(3*x_t)),
0<=epsilon_i<=Lambda.
```

The complete correction sum is Lambda. Equivalently,

```text
1 <= x_i*2^s_i/(3^i*x_0) <= 2^E/3^K.
```

The fractional logarithms follow a rotation with a bounded error. Random exponent counts contribute integer shifts, so Random-mantissa equidistribution does not follow.

The broad assertion that interior heights change only by small affine corrections is false. The words

```text
1^50,1^20,2^20,1^57,2^159
1^50,2^20,1^20,1^57,2^159
```

both have K=306,E=485. Their heights at label 70 are 51 and 31, while heights at the permuted block's endpoints 50 and 90 agree, at 40 and 43. This does not refute permutations between specified support endpoints that preserve all relevant prefix sums.

The valid finite-pattern statement is to fix the support of C labels, cut at one of them, and fix the exponent sums on the arcs between them. If Lambda<1 and H0=floor(log2 x_0), then

```text
h_i-H0 is in {k_i-s_i,k_i-s_i+1,k_i-s_i+2},
k_i=floor(i*alpha).
```

This follows from 0<=fractional_part(t)<1 and 0<=epsilon_i<1. There are at most 3^(C-1) relative-height vectors. The original coefficient recipes are invariant under common height shifts. Including finitely many literal orders for the equal-height fallback still leaves only a constant number of candidate primitive vectors for fixed C and multiplier bound.

Thus one can fix arc sums and union over finitely many coefficient candidates, without conditioning on an entire realized height vector. Every actual gcd and zero entry is retained. This applies to the original relative-height recipes, not arbitrary functions of absolute height.

For an arc-sum event B, the elementary bound is P(A|B)<=P(A)/P(B). A constant-density estimate for the proposed sum, bottom and excursion conditioning has not been established. Its exact mass or a sharper bridge estimate remains an input. The phase identity and candidate-height inclusion were checked on all 612 rows of the two words above.

## Verification and controls

This is a complete author-recorded argument for the stated restricted claim. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/_index|shared replay]] specifies each finite test, retains its input words, and checks the four literal integer controls. No finite sample is used as an induction or a global exclusion.
