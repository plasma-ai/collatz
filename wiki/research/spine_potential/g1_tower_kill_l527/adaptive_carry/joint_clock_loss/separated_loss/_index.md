---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss
desc: Paid separation reduces the H1 closing argument to one uniform generalized-cycle loss bound; that bound remains open.
tags: []
sources: []
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T21:24:56Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/controls|controls]]: Forced normalization controls, bounded moving-form tests, terminating deep runs, and exact limits of the local recurrence inference.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/evidence/_index|evidence/]]: Replayable exact integer controls for L3786-L3791 and finite searches testing the open separated cycle-loss bound.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/_index|finite_history/]]: Finite arithmetic horizons and continuous blends fail; complete-history tree prices and the uniform cycle estimate remain open.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/_index|pointwise_paths/]]: Pointwise loss survives normalization and compactness; infinite-path exclusion and arithmetic upper charges remain open.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/potential|potential]]: Source-one and closing-edge reductions, an exact finite potential certificate, and the remaining unbounded-bank estimate.

***

The target is L527, exclusion of a divergent positive shortcut orbit whose
depths tend to infinity along present-dominated times. The complete actual
word admits a paid separated representation. The resulting arithmetic
supplier is equivalent to a uniform mean bound on positive generalized
integer cycles. This equivalence does not supply the bound.

## Complete-word input and positive margin

Let c_i be successive late selected pd anchors, d_i=v2(x_(c_i)+1),
and m_i=(x_(c_i)+1)/2^d_i. The complete stretch after the depth-d_i
odd run has length G_i, odd count o_i and positive odd toll A_i.
Write D_i=d_i+o_i, K_i=G_i+d_(i+1), K=sum K_i and D=sum D_i.
With M=m_0, elimination retains every shallow letter:

```text
X_raw=2^K m_k=3^D M+sum_(i<k)2^beta_i 3^alpha_i A_i,
beta_i=sum_(j<i)K_j, alpha_i=sum_(j>i)D_j.
```

[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies
G_i<3d_(i+1)/2 and F=sum_(i=1..k)d_i>2K/5]] on the required H1 tail.
The stronger integer clearance is 3d_(i+1)-2G_i>=1. The complete
stretch begins with an even letter, so o_i<=G_i-1. With a=log_2(3),
its toll bound A_i<3^o_i 2^(G_i-o_i) yields

```text
K_i-log_2 A_i > ((5-3a)/2)d_(i+1)+(3/2)(a-1).
```

The leading coefficient is positive because 27<32. The complete positive
path also gives log_2 X_raw<=a(K+d_0)+log_2 M and
sum log_2 A_i<a(K-F)<3aK/5. For epsilon=1/100, therefore,

```text
R_raw=K-log_2 M-sum log_2 A_i-epsilon log_2 X_raw
     > delta K-C(M,d_0),
delta=1-61a/100>0,
C(M,d_0)=(101/100)log_2 M+(a/100)d_0.               (1)
```

For the strict sign, 3^5=243<256=2^8 gives a<8/5 and delta>3/125.
This is a lower bound with one fixed original source. It is not an upper
loss estimate, nor an exclusion of that source.

## A fixed separation costs a vanishing fraction

Fix any integer h>=1, put z=h-1, and retain one original anchor after
all later depths are at least max(2,h). The actual depths tend to infinity,
so k=o(K). [[theory/g1_tower/L3786_paid_h_separated_normal_form/_index|L3786
pays the full h-separated normalization]], including forced merges and
source absorption. Its output, after removing clock q, is

```text
X=2^N m_k=3^p_0 C_0+sum_(j=1..t)2^b_j 3^p_j C_j,
N=K-q, q=O(1), t<=k,
C_j positive and prime to 6, C_0 bounded,
p_(j-1)-p_j>=h, b_1=0,
b_(j+1)-b_j>=h, b_(t+1)=N,
v2(tau_0+...+tau_j)=b_(j+1).
```

For depths at least s with gamma=a-1-az/s>0 the explicit charges are

```text
gamma q<=log_2 out(M),
product_(j=0..t) C_j<=out(M) B_s^k 3^(zk) product_i A_i,
B_s=(1-2(2/3)^s)^(-1).
```

For a tail starting below that threshold, a fixed finite exceptional prefix
still gives q=O(1), C_0=O(1) and the same O_h(k)+O(1) logarithmic overhead.
No new starting bank is selected at each endpoint. Thus

```text
R_sep=N-sum_(j=0..t)log_2 C_j-epsilon log_2 X
     >=R_raw-o(K)>delta K-o(K).                     (2)
```

The uncharged h=1 coefficient estimate cannot simply be reused for h>1;
the [forced near-drop control](controls.md) demonstrates why the factor
3^(zk) is needed.

## Exact arithmetic supplier

Removing a final common ternary power increases R_sep. Each complete
prefix then determines a positive integer bank prime to 6, and the row is
equivalent to a generalized chain

```text
2^K_i m_(i+1)=3^D_i m_i+C_i,
D_i,K_i>=h, gcd(m_i,6)=gcd(C_i,6)=1, C_i>0.
```

These generalized edges need not be complete Collatz stretches. For this
class [[theory/g1_tower/L3787_separated_loss_cycle_equivalence/_index|L3787
proves the equivalence]] of a source-one path bound, a uniform bound for
all source coefficients, a uniform mean bound for cycles, and a finite
nonnegative arithmetic potential. A single paid entry reaches any source;
a single paid closing edge returns any endpoint to one. Source dependence
and unbounded transient paths are therefore not separate obligations.

The exact missing statement is
[[theory/g1_tower/L3789_uniform_separated_cycle_loss/_index|L3789]]:
for at least one fixed h there is a finite A bounding

```text
[(99/100)sum K_i-sum log_2 C_i]/t
```

over every positive generalized cycle, uniformly in banks, exponents,
coefficients and period. It is open. L3787 would give R_sep<=At+B
with one B for all sources. Since t<=k=o(K), this contradicts (2).
No growth estimate for A as h varies is needed. The implication to L527
is conditional; neither equivalence to L527 nor a strictly weaker
keystone classification is asserted.

## What the tests decide

[[theory/g1_tower/L3790_positive_generalized_cycle_loss/_index|A seven-edge
cycle based at one]] forces A>8.8 for h<=10; repetition pays no new
source. It does not refute a finite unspecified A. Conversely an
[exact finite potential](potential.md) gives A=10 with banks at most 511
and K_i<=128. It gives no bound outside that box.
[[theory/g1_tower/L3791_residue_log_potential_obstruction/_index|L3791
rules out a logarithmic potential with finitely many residue-dependent
slopes]], while leaving an oscillatory arithmetic potential open.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/_index|exact arithmetic-horizon tests]]
construct a 17-edge source-one cycle with mean above 109/10 at h=2,
so the finite A=10 certificate cannot extend unchanged. They also prove
that every fixed return or access horizon, and every continuous asymptotic
blend of finitely many such horizons, fails as a potential. A penalized
unbounded-horizon value remains unrefuted; its finiteness needs a new
uniform estimate. The alternative
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/trees|coherent packet-tree construction]]
retains all original leaves but still lacks its cofinal weighted price.
No cycle family with unbounded mean or uniform upper bound is obtained.

The other live supplier is the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/rational_centers|fully primitive rational-center residual]]. It asks for
center height eta=o(K) and log_2 out(R/g)<=sum log_2 A_i+o(K)
cofinally on the actual H1 source. L3784 supplies the opposing lower
charge. The [bounded signed and interleaved tests](controls.md) do not
settle this construction.

Positive tolls and positive ordinary banks enter L3786 essentially.
The multiplier-three closing coefficient in (1) changes sign at multiplier
five. The signed 3x-1 controls and seed seven's admissible root remain;
none of the generalized-cycle examples is claimed as an actual orbit.
