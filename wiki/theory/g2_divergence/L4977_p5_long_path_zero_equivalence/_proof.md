---
name: theory/g2_divergence/L4977_p5_long_path_zero_equivalence/_proof
title: "Long refinement paths and the actual zero-pair mass - proof"
desc: |
  Long refinement paths and the actual zero-pair mass.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# Long refinement paths and the actual zero-pair mass - proof

***

This proves [[theory/g2_divergence/L4977_p5_long_path_zero_equivalence/_index|L4977 at its stated scope]].

Use the original complete starred sets of L4971 at b>=12. In the coordinate
z=x+1, put D={z>=4:v2(z) in {2,3}}, X=2^b and
f_d(z)=(3^d z+2^d)/2^(d+1). The future first crosses binary cost b+1
and ends in D. The backward word first crosses odd cost
K_b=min{k:3^k>2X}, with a positive oldest endpoint of exact depth two or
three. Terminal two is owned only when its oldest endpoint is not divisible
by three. F_b* restricts the source to [17X/16,31X/16]; P_b* restricts its
oldest endpoint to the common interval of its complete depth counts.
These are literal integer sets, with all real and endpoint guards.

For labels b_j=floor(12(3/2)^(j-1)), 1<=j<=J, put B=b_J,
N_i=|F_(b_i)* intersect P_(b_i)*|,
e_i(m)=#{(a,p) in F_(b_i)* x P_(b_i)*:4m divides a-p},
O_i(m)=e_i(m)-N_i, Psi(m)=sum_(i!=j)e_i(m)e_j(m), and
D_J=sum_(i!=j)N_i N_j. A path starts at m_0=4 with
m_(s+1)=q_s m_s, q_s in {9,27}. Define

```text
delta_s=Psi(m_(s+1))-Psi(m_s)/q_s,
w_s=m_(s+1)/m_T,
E_T=sum_s w_s[delta_s]_+.
```

## Exact split; its correct limitation

For every m,

```text
Psi(m) = D_J + 2 sum_(i!=j) N_i O_j(m) + Phi_O(m),
Phi_O(m) = sum_(i!=j) O_i(m) O_j(m).
```

Consequently the positive-part upper bound is correct:

```text
E_T <= (1-m_0/m_T)D_J + E_cross + E_off,
E_cross = sum_s w_s [2 sum_(i!=j) N_i
                     (O_j(m_(s+1))-O_j(m_s)/q_s)]_+,
E_off = sum_s w_s [Phi_O(m_(s+1))-Phi_O(m_s)/q_s]_+,
w_s=m_(s+1)/m_T.
```

Telescoping gives the stronger version of the lower bound:

```text
E_T = Psi(m_T) - (m_0/m_T)Psi(m_0)
      + sum_s w_s[-delta_s]_+
    >= D_J - (m_0/m_T)Psi(m_0).                       (R1)
```

All zero pairs, including those involving the largest band, occur in D_J.
They need not be omitted from the lower bound.

It is false that the diagonal's positive contribution prevents cancellation
with the other terms on a single step. A synthetic exact bookkeeping control
has two bands, N=(1,1), and e=(27,27), then (3,3), then (1,1), with q=9 at
both steps. Psi is 1458,18,2; the defects are -144 and 0, so E=0 although
D_J=2. This is consistent with (R1), since the damped initial mass is 18.
It is not a P5 model. It prevents replacing the total signed arithmetic
problem by a prohibition on cancellation of an isolated Fourier summand.

## A complete post-resolution estimate

This supplies the missing converse at the level of the *long-path*
antecedent, without estimating any character sum.

Continue the all-q9 path until its first index R with `4m_R>=2^B`.
Every nonzero difference in any of the bands has absolute value less than
2^B, so O_i(m_R)=0 for every i. Thus Psi(m_s)=D_J for all s>=R.
The accumulated error satisfies the exact recursion

```text
E_(s+1)=E_s/q_s+[delta_s]_+.
```

After resolution, `[delta_s]_+=(1-1/q_s)D_J`, so

```text
E_T-D_J = (m_R/m_T)(E_R-D_J).                        (R2)
```

Before resolution Psi is nonnegative and nonincreasing. Therefore
`[delta_s]_+ <= (1-1/q_s)Psi(m_0)` and induction gives
`0<=E_R<=Psi(m_0)`. Also `0<=D_J<=Psi(m_0)`. Hence

```text
|E_T-D_J| <= (m_R/m_T)Psi(m_0).                      (R3)
```

The first q9 crossing gives `m_R<9*2^(B-2)`. L4958's bound and the original
geometric labels give

```text
Psi(m_0) <= C J^2 2^((5 alpha/3)(B+1)),
alpha < 17/30, so 5 alpha/3 < 17/18.
```

Stop at the first q9 crossing of `2^(2B)`. Equations (R2)-(R3) prove

```text
E_T = D_J + O(J^2 2^(-B/18)).                       (R4)
```

The constants are absolute. This path has O(B) refinements and is admissible
in L4967: the proof there requires an endpoint at least the prescribed cut,
not the first crossing or an upper endpoint bound.

Conversely, every admissible pair path has
`(m_0/m_T)Psi(m_0)=O(J^2 2^(-B/180))`, so (R1) shows that E_T=o(J^2)
forces D_J=o(J^2). Together with (R4), this proves the claimed equivalence.

**Consequence and post-mortem.** Off-diagonal equidistribution is not an
additional prerequisite for the unrestricted long-path consumer. The real
arithmetic obligation is still the selected zero-pair mass. This does not
refute the full weighted character construction: any genuine uniform upper
bound for its full signed error would still bound D_J. It does not prove
that L4968's short local allowance is necessary, or that no arithmetic
estimate can control zeros. No prohibition on signed methods follows.

The shared evidence tests the exact split and (R2) on 40 nested synthetic
profiles and the complete actual profiles through band 60. The compensated
synthetic example is retained explicitly.

**Verification record.** Author-recorded. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/evidence/_index|The shared
finite checks]] cover the declared instances; no independent assessment is claimed.
