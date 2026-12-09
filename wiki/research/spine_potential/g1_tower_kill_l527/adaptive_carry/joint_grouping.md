---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_grouping
desc: |
  Exact joint-lattice and endpoint-gain repairs keep primitive content and
  one integer; neither supplies the missing all-H1 arithmetic bound.
tags: []
sources: []
created: 2026-10-25T01:16:04Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_grouping

***

The target is the whole
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 tending-depth exclusion]].
H1 means depths tending to infinity along present-dominated times. It does
not require every run depth to tend to infinity. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters|whole-target sketch]]
retains that distinction, one positive integer M, and every additive carry.
The results below are author-recorded, tier 0.

## Joint odd and dyadic constraints

Let J be the actual integral affine carry image. In evaluation coordinates
`(e,u)=(UM+V,U)`, let it have basis `(h,a),(0,q)`, with h,q>0.
For `Lambda(I,R)={UR+V=0 mod I}` put

```
Delta=M-R, delta=gcd(I,q Delta), e=delta/gcd(delta,h-a Delta).
ev_M(J intersect Lambda)=he Z,
ker(ev_M on J intersect Lambda)=(qI/delta) Z(1,-M).
```

[[theory/g1_tower/L1462_joint_carry_evaluation/_index|L1462 proves the exact
intersection and its primitive normalization]]. The stronger claim that
`gcd(I,Delta)=1` always gives e=1 is false. The actual tape
`d=(1,1,1,3)`, all gaps 1, M=65 has banks `(65,49,37,7)` and
`I=25,R=19,h=512,q=10,e=5`. The joint basis is
`(35,285),(50,-3250)` with coefficient content 5. Division gives the
primitive form `(7,57)` and the exact finite bound M>=65. The correct
no-extra-factor condition also requires `gcd(q,I)=1`.

A universal odd affine modulus gives no additional prefix constraint after
content is accounted for: odd H divides `U(r+t2^s)+V` for every finite
realizer t>=0 exactly when H divides U and V. Two consecutive t values
prove this. On one infinite rank-two tape,
[[theory/g1_tower/L1455_growing_carry_image_index/_index|L1455 gives a fixed
finite-prefix constant C]] with `C Lambda_n` contained in J_n. Any
odd-normalized joint form lies in the full dyadic lattice; multiplication
by C returns it to J_n and preserves zeros. For independent-pair norm
bounds this loses at most C. This factor comparison does not apply directly
to the single-form expression `(2^K-|V|)/|U|`, whose constant term also
scales. For optimal root-checked single forms, the qualitative conclusion
instead follows from L1455's seed criterion: both the actual image and the
full lattice have unbounded bounds exactly when the seed is not a positive
integer. Thus adjoining universal odd moduli cannot create unbounded
root-aware bounds where the actual image has none. It may improve finite
constants. An M-dependent common factor is outside this statement, as are
nonlinear certificates.

The post-mortem is specific: dropping the kernel gcd was false, and
coefficient content repairs it without supplying an H1 norm estimate.
Repeating intersections of universal affine congruences cannot provide that
missing new arithmetic. This does not prohibit all cumulative saturation.

## Group gain depends on the actual endpoint

On g=1 compose k resets into

```
2^K m_k=3^D M+sum_(l<k)t_l,
t_l=3^alpha_l 2^beta_l.
```

For a partition with carry-only groups define
`I_*=gcd_(carry-only G) out(sum_(l in G)t_l)`, where out removes 2 and 3.
Then

```
out(gcd_G y_G)=gcd(m_k,I_*).
```

[[theory/g1_tower/L1463_actual_grouping_gain/_index|L1463 proves this exact
endpoint formula]], including prime powers. Even two carry-only groups do
not remove dependence on M. At constant depth 4 over four resets, paired
carry groups have I_*=113; the actual seeds 42799 and 169912111 give
gains 1 and 113. Every divisor of I_* is attainable among finite realizers
because their endpoints move by the unit `2*3^D` modulo I_*.

A bank group containing precisely the first b+1 carries is exactly a restart:
`B_prim(P)=beta_(b+1)+B_prim(P')` and `K=beta_(b+1)+K'`.
This is valid even when the original M is divisible by 3. The finite
classification and the restart identity do not control infinitely many
prefixes at the same M.

[[theory/g1_tower/L1459_primitive_grouped_budget/_index|L1459 supplies the
necessary primitive budget]]
`B_prim=B_raw-r log2 out(gcd_G y_G)`, with height `max y_G/gcd_G y_G`.
On a diffuse bounded-increment g=1 tape, fixed-r usefulness therefore
requires exponentially large endpoint/carry gcds and macroscopic spans in
every carry-only group. That necessity neither proves nor disproves their
supply by H1. [[theory/g1_tower/L1460_interleaved_grouping_counterexamples/_index|L1460's
actual interleaved family]] also forbids replacing global partitions by
restarts alone.

The post-mortem distinguishes a cap from a value: I_* depends only on the
tape, while the actual gain is its gcd with m_k. A cumulative repair must
retain this endpoint arithmetic and normalized height for one fixed M.
A finite census of different realizers gives no distribution or independence
law for an infinite orbit.

## Remaining link and a tested nonlinear alternative

The complete root-aware all-prefix supplier remains equivalent to L527,
without an independently confirmed weakening. Its tool is reduction of the explicit
growing affine image with a root check. Actual-chain linear term-count loss
U is another sufficient input by
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453's pd-exit mass
argument]]; its converse from L527 remains unresolved.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel|three-phase
Hankel construction]] tests a nonlinear replacement on an explicit residual
schedule. It has an exact valuation and nonvanishing theorem, polynomial
content bounds, and a precise primitive-size gap. It is not an all-H1
extension. The joint-image and early-bank first tests above are completed
finite tests, with the two overstrong clauses refuted and repaired.

Signed reset identities and actual cyclic controls are checked by the
[L1462 evidence](../../../../theory/g1_tower/L1462_joint_carry_evaluation/evidence/_index.md).
Positive offset is needed for positive-summand bounds; multiplier 3 enters
the mass and real-height comparisons. The common gcd and lattice algebra
alone cannot distinguish 3x+1 from the cyclic controls.
