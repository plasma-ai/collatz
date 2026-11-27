---
name: theory/g1_tower/L3607_reset_remainder_lower_bound/_proof
desc: Exact reset algebra, a shifted complete-pd window, and the logical scope of the resulting lower bound.
tags: []
sources: []
created: 2026-10-27T00:51:48Z
updated: 2026-10-27T00:51:48Z
---

# theory/g1_tower/L3607_reset_remainder_lower_bound/_proof

***

## Reset algebra

All quantities in the identity are finite real numbers. Put
sigma_i=X_i-g_i-H_i>=0. Substitution of R_i gives

```text
X_0+sum_(i<j)(c_i-g_i+R_i)=X_j+sum_(i<j)sigma_i.       (1)
```

Apply X_(i+1)>=g_(i+1)+H_(i+1) inside the definition of R_i and sum:

```text
sum_(i<j)R_i>=sum_(i<j)(g_(i+1)-c_i)+H_j-H_0.         (2)
```

The identity (1) is not asserted using undefined differences of infinities.
The lower bound (2) also has a well-defined extended version when every
H_i,g_i,c_i is finite, X_i is allowed to be positive infinity, and R_i is
defined without subtracting any infinite quantity.

## Packing on one hypothetical H1 orbit

Use consecutive sufficiently late pd anchors c_i, depths d_i, exits e_i,
odd parts m_i, and exit banks B_i=3^d_i*m_i. Put
G_i=c_(i+1)-e_i, let o_i count all odd letters in that stretch, and
k_i=G_i+d_(i+1). By
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|the positive
stretch identity and toll bound]],

```text
2^k_i*m_(i+1)=3^o_i*B_i+A_i,
0<A_i odd,       log2 A_i<=G_i+(alpha-1)o_i,
alpha=log2 3.
```

By [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|the pd exit
inequality]], G_i<3d_(i+1)/2. Consequently A_i<2^k_i. The sharper
reset in [[theory/g1_tower/L3606_ranked_spatial_packing/_proof|L3606]]
therefore has the form X_i>=g_i+H_i, with the quantities in the statement.
All X_i and H_i are finite and H_i>=0. Also

```text
g_i>=d_(i+1)-(alpha-1+p)o_i-s-2.                      (3)
```

To apply (2), the window must start at c_1 and end at c_(j+1).
Write

```text
F'=sum_(i=1..j)d_(i+1),
N'=sum_(i=1..j)k_i=N-k_0+k_j,       N=e_j-e_0.
```

The same exit inequality gives F'>2N'/5 and
sum_(i=1..j)o_i<=N'-F'. Furthermore
sum_(i=1..j)d_i=F'+d_1-d_(j+1). Substituting (3) into (2) gives

```text
sum_(i<j)R_i
 >=alpha*F'-(alpha-1+p)N'-(s+2)j
      -p*d_1+p*d_(j+1)+H_j-H_0
 >delta*N-(s+2)j-delta*k_0-p*d_1-H_0,                 (4)
delta=1-3alpha/5-p>0.
```

The last line uses N'>=N-k_0 and drops nonnegative terms. The quantities
k_0,d_1,H_0 are fixed when j grows. H1 gives d_i tending to infinity,
and disjointness of the complete runs gives j=o(N). Divide (4) by N
to obtain the stated limit inferior. The finite value of H_0 is used
here; it must not be replaced by an infinite initial charge.

## All-run envelopes

For fixed integer s>=0 define

```text
E_s(z)=sum_(maximal binary one-runs)(length-s)_+,
Phi_p(M)=sup_(a>=0)(E_s(3^a*M-1)-p*a),
H_i=Phi_(p+2)(m_(i+1)),
g_i=(k_i-s)_+-log2 A_i-p*o_i-2.
```

Here Phi_p may be infinite, but Phi_(p+2) is finite and nonnegative
by the bit-length bound, since p+2>alpha. Deleting the lowest
bit_length(b) bits and, if needed, decrementing the upper quotient shows
E_s(z-b)>=E_s(z)-bit_length(b)-1 for z>=b>=1.
Apply this to z=2^k_i*3^a*m_(i+1)-1 and b=3^a*A_i. The bottom
k_i ones in z are separated from its upper runs. Since
bit_length(b)+1<=alpha*a+log2 A_i+2, taking the supremum gives
Phi_p(B_i)>=g_i+H_i, also in the extended sense.

Set W_i=Phi_p(m_(i+1))-H_i in [0,infinity]. Restricting the low
supremum to phases at least d_(i+1) gives

```text
W_i>=Phi_p(B_(i+1))-p*d_(i+1)-H_i.
```

The next reset and the same calculation (3)-(4) prove the lower bound
for sum W_i. This argument requires no global low-price finiteness
theorem. If an H1-specific bound made these nonnegative spreads have a
subcritical asymptotic sum, it would contradict (4) directly. Such a
bound would itself force all of the included low envelopes to be finite.
Thus this conclusion does not make the missing arithmetic estimate
invalid; it describes what that estimate would prove.

The same algebra applies when a reset's high term depends on k_i:
one simply defines H_i using that interval's own k_i. At the next
interval it is H_(i+1), and the sum still telescopes. No equality of
the adjacent thresholds is required.

## What cancellation does and does not establish

Equation (1) shows that merely substituting the definition of R_i into
the telescoped bound gives no new arithmetic information. It is not a
theorem that the potential cannot decrease. For example, for 0<=i<=6
take X_i=7-i, H_i=6-i, g_i=1 and c_i=0. Then X_i=g_i+H_i,
all H_i are nonnegative, and R_i=0 for 0<=i<6. Equation (1) gives
the genuine descent X_6=1 from X_0=7. An infinite continuation with
the same reset, nonnegative H_i and R_i=0 would be impossible; that
is the intended form of a potential contradiction, not a defect in it.

Likewise (4) and an independently proved H1 upper bound below delta
would exclude H1. A finite pd window with a large remainder can refute
a stated finite-window estimate, but cannot refute every eventual H1
estimate with a fixed initial charge. No actual H1 counterexample is
available here. The complete sufficient H1 supplier remains equivalent
to L527 by contradiction and vacuity; no weaker-keystone claim follows.

Positive tolls supply the subtraction law; negative tolls for 3x-1 do
not. For multiplier five the analogous closing coefficient is negative,
and actual banks retain 2^d*m=1 modulo 3. All asymptotic statements
keep one positive integer and its fixed original anchor. Finite cyclic
controls, including the admissible seed seven, are unchanged.
