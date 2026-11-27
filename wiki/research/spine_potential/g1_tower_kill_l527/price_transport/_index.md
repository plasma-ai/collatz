---
name: research/spine_potential/g1_tower_kill_l527/price_transport
desc: A signed all-run binary-energy telescope for L527, with exact local counterexamples and open finiteness and paid-renewal inputs.
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-27T03:30:17Z
---

# research/spine_potential/g1_tower_kill_l527/price_transport

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/_index|phase_capacity/]]: Finite weighted signed transport, uniform phase localization, and exact failures of unpaid coherent or soft phase comparisons.

[[research/spine_potential/g1_tower_kill_l527/price_transport/ranked_birth_capacity/_index|ranked_birth_capacity/]]: Diffuse birth mass defeats a lossless fixed-rank resource and leaves compatible-source capacity as the missing ingredient.

***

The target is
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 with depths tending to infinity along pd times]].
Let T be the positive shortcut 3x+1 map. At time t set
a_t=v2(T^t(n)+1); t is pd if 3a_t-2t is the maximum of all future
scores. H1 means that every fixed depth bound is exceeded at every
sufficiently late pd time. The target remains open.

For fixed s>=1 put

```text
E_s(z) = sum over all maximal binary one-runs R of (length(R)-s)_+,
Phi_q(M) = sup_(a>=0) [E_s(3^a M-1)-qa].
```

Counting every run retains energy that can move between separated binary
blocks. It is different from selecting a fixed number of largest runs.
The fixed-dimensional input behind
[[theory/g1_tower/L3580_priced_resonance_resource/_index|finite priced single-offset records]]
does not prove finiteness when the number of selected runs can grow.
That result is a comparison, not a premise of the transport proof.

## Complete conditional argument

Fix p=1/100, beta=8/5, lambda=161/100 and alpha=log2(3).
Assume for contradiction that one positive integer has an H1 orbit.
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies recurrent pd anchors and late positive clearance]].
For successive late pd anchors c_i of depths d_i, put e_i=c_i+d_i and
B_i=T^(e_i)(n)+1. Each B_i is a positive odd exit bank of this same orbit.
Write m_i=(T^(c_i)(n)+1)/2^d_i, G_i=c_i-e_(i-1), and o_i for the
odd count in that entire intervening stretch. Shallow runs are included.

The exact positive stretch law and toll estimate are

```text
2^(G_i+d_i)m_i = 3^o_i B_(i-1)+A_i,
A_i>0 odd,  log2(A_i/2^G_i) <= (alpha-1)o_i.           (1)
```

[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 supplies this elementary stretch law and toll bound]].
Only those elementary parts are used, not its imported S-unit estimate:
in y=x+1 coordinates, odd steps send y to 3y/2 and even steps to
(y+1)/2. The stretch starts with an even step, whose contribution to
A_i is positive and odd, while later contributions are even. Starting
these affine maps at zero gives the stated bound by keeping each even
image at most max(y,1) and charging a factor 3/2 per odd step.

[[theory/g1_tower/L3584_signed_binary_energy_transport/_index|L3584 proves the signed price transport]]
with

```text
R_i = Phi_p(B_i)-p*d_i-Phi_lambda(m_i)
    = sup_(b>=d_i) [E_s(3^b m_i-1)-p*b]-Phi_lambda(m_i).
```

The high-price term is finite elementarily. When the low terms are finite,
the one-step inequality is

```text
Phi_p(B_i)-Phi_p(B_(i-1))
 <= -(1-p)d_i+(alpha-1+p)o_i+s+2+R_i.                 (2)
```

Choose the initial anchor far enough out that all d_i>=s. Let
N_j=e_j-e_0 and F_j=sum_(i=1..j)d_i. Then
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 gives F_j>2N_j/5 at exit endpoints]].
Also j=o(N_j), since d_i tends to infinity, the complete runs are disjoint,
and F_j<=N_j. Summing (2), with sum o_i<=N_j-F_j, gives

```text
Phi_p(B_j)-Phi_p(B_0)
 <= -delta*N_j+(s+2)j+sum_(i=1..j)R_i,
delta = 1-(3/5)alpha-p > 3/100.                      (3)
```

There are two missing arithmetic inputs:

- [GAP 1: finiteness] Choose a fixed s and one late initial bank with
  Phi_p(B_0)<infinity, and obtain finite residuals R_i at the later banks.
  Universal finiteness for every positive odd M would suffice, but is stronger
  than this application needs and is not proved.
- [GAP 2: signed renewal] On this same orbit and fixed initial bank, prove
  liminf_j (sum_(i=1..j)R_i)/N_j < delta.

These inputs contradict (3), since Phi_p(B_j)>=0 and the right side
tends to minus infinity along a subsequence. This is a cofinal signed
condition; it needs neither nonnegative losses nor a limsup estimate.
It is not permissible to choose a new initial integer as j grows.

The complete H1-restricted supplier is equivalent to L527: it implies the
target by this contradiction, and L527 implies it vacuously because no
positive integer H1 orbit exists. The latter fact uses
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601's equivalence of the integer H1 formulation with L527]].
The individual inputs are not shown equivalent to L527, and no strictly
weaker keystone is established. The tools proposed on the equivalent form
are a weighted multiplication transducer for energy growth, and a coherent
carry estimate for the signed loss, retaining its original integer prefix.

## Repairs that fail at a specified step

Replacing R_i by the unrestricted spread
W_beta(m_i)=Phi_p(m_i)-Phi_lambda(m_i) loses the consumption restriction
b>=d_i. A uniform bound on this spread is false under the proposed
low-price finiteness premise. Fix h>=1 and take L through multiples of
2*3^(h-1), with M=(2^L-1)/3^h. The candidate a=h gives
Phi_p(M)>=L-1-s-ph. For a>=h, the bit-length bound gives

```text
E_s(3^a M-1)-lambda*a <= L-lambda*h-(lambda-alpha)(a-h).
```

For each of the finitely many a<h, the binary expansion of
(2^L-1)/3^(h-a) repeats a fixed rational period, with a bounded boundary
change. That period contains a zero, so its energy is at most
(1-epsilon_h)L+O_h(1) for some epsilon_h>0. Subtracting one has a
bounded effect here because this quotient is odd. Thus, for sufficiently
large L at each fixed h,
Phi_lambda(M)<=L-lambda*h and W_beta(M)>=beta*h-s-1.
This excludes a pointwise uniform spread bound, not an H1 aggregate bound.

A bare price ramp p_i=p_(i-1)+beta removes the spread but gives

```text
Phi_(p_i)(B_i)-Phi_(p_(i-1))(B_(i-1))
 <= (p_i-1)d_i+(alpha-1+p_(i-1))o_i+s+2.
```

Already p_1=161/100>1, so this bit-length bridge loses its favorable
depth coefficient. This kills that price-ramp proof, not every possible
sharper subtraction theorem.

Let a_lambda(B) be the least high-price maximizing exponent. For any
finite-valued nonnegative H on the nonnegative integers define

```text
Q(B) = Phi_p(B)+H(a_lambda(B)),
eta_i = R_i-H(a_lambda(B_(i-1)))+H(a_lambda(B_i)).      (4)
```

The same telescope holds for Q with eta_i replacing R_i. Every upward
phase change increases the charge when H is nondecreasing.
[[theory/g1_tower/L3583_monotone_high_price_phase/_index|L3583 refutes monotonicity of the high-price phase on actual deep pd intervals]].
Its minimum-depth-13 witness has phase 0 to 128, R>=2048/5, and
eta>=3072/5 for H(a)=(8/5)a. The triangular correction is still worse
there. A second minimum-depth-52 witness refutes R<=N/25 despite its
decreasing phase. These examples do not refute an unspecified C_s or an
H1-specific accumulated estimate.

## The remaining link and its tests

[GAP 3: paid phase renewal] A useful corrected form of GAP 2 must prove
cofinal subcritical accumulated eta while charging every phase renewal,
or use a fuller price profile instead of a single optimizing exponent.
It cannot use phase monotonicity. Low-price finiteness in GAP 1 remains a
separate obligation.

The proposed next test uses actual common carry ancestry: compare the
signed losses over successive complete intervals after pulling all offsets
back to the one initial bank, rather than fitting a pointwise function of
the current depth and phase. The CRT witnesses are mandatory local controls
for any claimed estimate. A weighted multiplication transducer can separately
test whether its all-run growth bound stays below the required low price.
Neither tool currently supplies the missing H1 theorem.

The post-mortem is specific. A pointwise scalar phase is insufficient on
complete integer pd intervals. Increasing its penalty makes the exhibited
renewal more expensive. Keeping all binary runs removes a selected-run
accounting loss, but creates a genuinely unproved growing-support
finiteness requirement. The repair must control the coupled arithmetic
profile across time; more isolated depth/phase samples cannot prove it.

## Standing, integrality, and controls

The transport proof and finite refutations have author standing. No
independent tier or whole-target proof is asserted. The initial integer
and every actual stretch coefficient in (1) remain fixed coherently.
Varying integer witnesses and compatible 2-adic words are not replacements
for that one-integer condition.

Positivity of A_i is used by the subtraction argument. In the corresponding
bank coordinate for 3x-1 the toll has the opposite sign, so this proof does
not transport to it. With multiplier 5 the analogue of delta is negative;
the state congruence of that map must also be kept. The seed-seven
determinant check remains Delta(u)=9(u-7)/4096, with its admissible root 7.

## Finite rank-weighted replacement

The [[research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/_index|vanishing-rank signed transport sketch]] uses
L3600 to prove finiteness and L3585 to localize maximizing phases
uniformly in the bank height. It retains an exact signed reset and the
cofinal loss obligation. The all-run endpoint above remains open.
The [[research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/affine_descent|source-descent alternative]] records
the original-source guard left by fixed and bounded-offset affine filters.
