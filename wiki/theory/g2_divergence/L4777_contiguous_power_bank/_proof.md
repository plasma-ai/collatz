---
name: theory/g2_divergence/L4777_contiguous_power_bank/_proof
title: "Extreme valuations and the global partition"
desc: "Opposite strict valuation orders survive contiguous sums; an exact ordinary exponent realizes a cheaper full merger."
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# Extreme valuations and the global partition

***

Write Y=22z+7, c(2)=81,c(3)=9 and let T_i,O_i be the
cumulative data at a switch. The switch coordinate is
(c_next-c_previous)2^T_i 3^(O-O_i). It has two-valuation T_i+3
and three-valuation O-O_i+2. These are strictly increasing and
strictly decreasing, respectively.

In any contiguous interval, the unique term of minimum valuation
at each prime determines the valuation of its sum. Different groups
retain the strict orders. The initial term has strictly higher
three-valuation than every group; the source 7*3^(N+O) lies higher
still. Thus every nonempty subsum of the grouped coordinates is
nonzero. Grouping does not increase the bank's total absolute value.

The primitive normalization and form calculation of
[[theory/g2_divergence/L4775_paid_switch_matching/_proof|L4775 therefore apply unchanged]].
After division by the common three-power there is no other common
prime: the initial coordinate is a power of three, and the source
is odd and prime to eleven. The archimedean norm is the source,
H<=7*3^(N+O), and the selected finite-place norms are one.
Coordinate forms give the product of outside-S cores; replacing
the source form at two by the full sum contributes 2^(-q).
Each form system has determinant one. This proves the stated
normalized product with dimension h+2.

The adjacent partitions are a subclass, giving Psi_6<=Phi_6.
For exact minimization set D(0)=1 and

```text
D(j)=min_(0<=i<j) D(i)*64*kappa_S(B_(i+1)+...+B_j).
```

The answer is 2^Psi_6=D(l); comparisons are between integers.

For w=2323332, T=25,O=18, the full switch sum, after removal of
its powers of two and three, has coefficient

```text
-(227*27^3-128*16^3)=-3943753=-11^3*2963.
```

The adjacent minimum is 64^3=262144. Exact enumeration of all
contiguous partitions gives the one-group minimum 64*2963=189632.
The exponent N=1495875590 satisfies the admissibility conditions
and has this literal accepted future ending at depth two. The
checker verifies the original exponent cylinder and every cut
by modular powers, rather than treating a formal word as a history.

The original fixtures N=122420,5334230,1215047510 and the first
128 blocks of both retained ordinary nonpowers have Psi_6=Phi_6.
The stress source still pays its later complete-merger core 8665897:
6+log_2(8665897) exceeds 12+log_2(43). The new improvement neither
removes that loss nor proves any uniform price.

The interval valuation argument is algebraic and also has signed
and quinary versions. The signed native cycle has a zero centre
form; the quinary singleton cores differ. No orbit exclusion is
inferred from grouping alone. General exceptional relations can
have nonunit coefficients, noncontiguous support, or source
support; this partition minimum does not classify them.
