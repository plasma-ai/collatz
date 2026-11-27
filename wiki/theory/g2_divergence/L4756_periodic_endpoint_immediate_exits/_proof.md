---
name: theory/g2_divergence/L4756_periodic_endpoint_immediate_exits/_proof
title: Proof of the three immediate-exit families
desc: Exact modular powers establish integrality and constant low residues, followed by one literal block calculation.
tags: []
sources: []
created: 2026-10-27T11:41:20Z
updated: 2026-10-27T11:41:20Z
---

# Proof of the three immediate-exit families

***

For u=23, the word data are (t,o,E,Q)=(7,5,172,115).
For u=233 they are (11,8,5668,4513). Write A=3^o.
Exact modular exponentiation gives

| u | C | n_0 | h | A^h modulo Q | C A^n_0 modulo Q | s | Y_n_0 modulo 2^s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 23 | 76 | 15 | 44 | 1 | 57 | 6 | 8 |
| 233 | 2512 | 33 | 47 | 1 | 1155 | 9 | 44 |
| 233 | 2044 | 37 | 47 | 1 | 1155 | 7 | 88 |

The residues 57 and 1155 equal E modulo Q. Hence Y_n is integral
for n=n_0+hj. Each base endpoint is positive and the numerator grows
with j. Since Q is odd and A^h=1 modulo four, lifting the exponent
gives, for j>0,

```text
v_2(Y_(n_0+hj)-Y_n_0)
 =v_2(C)+v_2(A^h-1)+v_2(j) >= s.
```

Here v_2(A^h-1) is respectively 4, 5, 5; the values of v_2(C)
are 2, 4, 2. Thus the three low residues in the table hold for all
j>=0, without a bounded-parameter assumption. Writing the corresponding
endpoint in each row gives

```text
Y=8+64q:    v_2(Y)=3,  f_3(Y)=14+108q has depth 1;
Y=44+512q:  v_2(Y)=2,  f_2(Y)=50+576q has depth 1;
Y=88+128q:  v_2(Y)=3,  f_3(Y)=149+216q is odd.
```

The first block exits D in every case, proving
[[theory/g2_divergence/L4756_periodic_endpoint_immediate_exits/_index|L4756]].

For the associated root R_n, use A=2^t modulo Q: the same integrality
condition gives Q dividing C2^(nt)-E. Each base root is positive.
The repeated affine identity carries R_n to Y_n through u^n.
Terminal integrality forces the specified parity word: at every block
the divisibility 2^(d+1) divides 3^d z+2^d is equivalent to
v_2(z)=d. Equivalently, the odd multiplier can be inverted at every
earlier dyadic precision. This verifies the prescribed ordinary past.
It does not establish a first-boundary guard for every n.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/evidence/_index|evidence]]
recomputes the modular identities and separately replays the six named
literal first boundaries. The 3x-1 cycle and a literal 5x+1 prefix are
also retained; the calculation above uses the specific plus sign and
base-three residues and is not a universal separation inequality.
