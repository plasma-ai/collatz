---
name: theory/g2_divergence/L4384_ternary_source_circuit_basis/_proof
title: "Argument: A small saturated basis for the ternary source clock"
desc: "Adjacent source circuits have entries at most five and form the whole integer source-and-sum kernel for every legal consecutive ternary clock; the original period becomes a bounded carry row."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# Argument: A small saturated basis for the ternary source clock

***

## Index of the adjacent circuits

Each C_i kills both ones and A. They are independent by their first
nonzero coordinates. Identify the sum-zero lattice integrally with
first-difference coordinates h. The remaining source equation is
sum d_i h_i=0. In these coordinates the adjacent relations have entries
(d_(i+1),-d_i)/g_i at positions i,i+1, up to a common sign convention.

Their maximal minor omitting coordinate j has absolute value

```text
|d_j| product_(i=1)^(n-3)|d_i| / product_(i=0)^(n-3)g_i.
```

For a saturated kernel of the primitive row d/gcd(d), the corresponding
minor is |d_j|/gcd(d). The ratio gives exactly the stated index. This
also treats n=3 by empty products and allows negative differences.

For the legal clock put mu_i=3^(k_(i+1)-k_i) in {1,3}. Then
d_i=(mu_i-2)3^k_i 2^(n-2-i), with mu_i-2 in {-1,1}.
Powers of two decrease by one and powers of three are nondecreasing.
Substitution in the index formula gives exponent zero at each prime,
so the index is one. The four possible triples, up to an overall sign,
are

```text
(mu_i,mu_(i+1))=(1,1): (-1,3,-2),
                       (1,3): (1,1,-2),
                       (3,1): (-3,1,2),
                       (3,3): (3,-5,2).
```

These give the entry and l1 bounds. Rounding real coordinates in this
integer basis incurs at most one half the sum of the basis norms,
which is at most 5(n-2).

## The exact original period after preconditioning

Use the normalization of
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358]],
now with residual level ell_t-h along each column. Its exact recurrence
is 2u_(t+1)^h=mu_t u_t^h+epsilon_t, with -1<=epsilon_t<=3.
The source is proportional to 3^k_t/2^t, independent of h except
for a common factor. Define the aligned v rows as in the statement,
over the consecutive interior interval needed for the circuit. Direct
substitution gives

```text
2v_(t+1)(s)=mu_t v_t(s)+eta_t(s),
eta_t(s)=3^(Omega_s-k_(t+1+s)+k_(t+1)) epsilon_(t+s),
|eta_t(s)|<=3^(D_s+1).
```

The exponent lies between zero and D_s. For each of the four circuit
types, its value on three consecutive v entries is a signed sum of
the two neighboring eta values. The absolute value is therefore at
most 2*3^(D_s+1)=6*3^D_s. At s=0 this is the full original period,
not a reduced residue or a deleted integer row. No finite-deposit or
infinite-tail cleanliness hypothesis is needed.

## Multiplier and evaluation controls

For the quinary clock (mu_0,mu_1,mu_2)=(1,5,1), the sources are
(8,4,10,5). Their primitive adjacent circuits have index three.
The full-kernel vector (1,-2,-1,2) is absent from that local lattice:
the first circuit coefficient would have to be 1/3. The literal quinary
shortcut segment 6,3,8,4 realizes this clock; its canonical tape weights
are 1,1,5/2,7/4 and all four levels are zero. Thus the ternary feature
mu-2=+/-1 is essential for saturation.

The homogeneous clock alone can also occur for the signed ternary map.
Every source-null vector evaluates to a constant complete pair; if its
constant is nonzero, full content removal leaves primitive precision zero.
These circuits are useful for rounding directions inside an already chosen
affine source fiber. To preserve the entire pair, the direction must also
annihilate all imposed value rows. The circuit theorem alone is not a
source-surviving certificate supplier.

The exact finite evidence tests all 2044 binary increment words of lengths
two through ten and compares the index formula with saturated kernels on
the nontrivial fixtures. On the literal seed 1980976057694848447,
starts 167 through 184, h=6 and rows 0 through 8, the preconditioned
entry maxima are (3,3,6,4,9,9,1,3,4). Their complete-zero kernel has
rank seven and a basis with maximum l1 norm 82 and covering bound 178.
These particular starts include non-pd positions; they are not a pd-only
supplier. The all-length theorem rests on the proof above.
