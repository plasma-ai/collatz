---
name: theory/g1_tower/L3474_binary_paid_volume
desc: A uniform volume bound for the fully paid binary contact lattice leaves a positive quadratic precision surplus; specified-class access remains open.
tags: []
sources: []
id: L3474
statement: |
  Use h_k, w_j and D_k of L3473 at m=4n. Set
       b(k)=29 binom(k,2)+32k+2D_(k+1)+2,
       c_j=v2(w_j), W_j=2^c_j 3^b(m-1-j), and let Lambda_n be
       the saturated integer kernel of sum_j W_j h_(m+r-j)u_j=0,
       0<=r<n. Put Delta_n=covol_2(diag(W)Lambda_n),
       M_n=Delta_n^(1/(n+1)), and R_n=log2(n!)+log2(binomial(2n+1,n))/2.
       For every binary tape and every n>=1,
       log2 Delta_n <= 72n^3+74n^2+2n
         +log2(3)(1189n^3/6+225n^2-205n/6-1)+R_n.
       The corresponding integral P,Q have full coefficient norm at most
       (5/4)sum_j W_j|u_j|. If 0<=v2(u_(2n))<=14 their nonzero
       dyadic error has exact valuation 414n^2-10n+3D_(3n)+v2(u_(2n)).
       Consequently the precision minus log2(M_n) is at least
       [342-(1189/6)log2(3)]n^2-O(n), uniformly in the tape.
       This is a volume estimate, not a specified-class price bound.
       [map: shortcut T]
status: proved
tier: 0
depends_on: [L3473]
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:31:09Z
---

# theory/g1_tower/L3474_binary_paid_volume

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3474_binary_paid_volume/_proof|_proof]]: Primitive weighted minors and exact local valuations prove the uniform binary volume bound; a dyadic dichotomy isolates a sufficient open price.

[[theory/g1_tower/L3474_binary_paid_volume/evidence/_index|evidence/]]: Exact volume sums, exhaustive paid binary classes through order four and a raw dual/content certificate.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g1_tower/L3474_binary_paid_volume/_proof|written proof]] establishes the stated all-order result.
The [[theory/g1_tower/L3474_binary_paid_volume/evidence/_index|exact executable evidence]] checks the finite
instances and formulas stated there. It is not independent verification.

**Significance.** The coordinate denominators are paid before taking volume. A primitive-minor product formula gives an explicit positive margin without identifying volume with a shortest vector.

**Remaining gap.** A cofinal short representative in the guarded class is still needed. The sufficient bad-class bound in the proof is open, and even its success would not supply arbitrary H1.

**How to verify.** Run
`uv run --no-sync python wiki/theory/g1_tower/L3474_binary_paid_volume/evidence/main.py`.

## Roadmap

The statement is proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/paid_class_geometry|paid-class research argument]] keeps the
conditional consumer, its missing price, and arbitrary-H1 selection separate.
