---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/hankel_forcing/limits
title: Exact limits of the lattice repairs
desc: "Finite original lifts, a large-mass finite recurrence, and the obstruction to universal quadratic pure-digit propagation delimit the tested repairs."
tags: []
sources: []
created: 2026-10-28T08:03:30Z
updated: 2026-10-28T08:03:30Z
---

# Exact limits of the lattice repairs

***

All deductions here are author-recorded. The distinctions matter to the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/hankel_forcing/_index|whole-target sketch using lattice forcing]].

## Finite lifts do not separate the infinite integer hypothesis

Put P=243, Q=128, D=115. For any binary word s_0,...,s_(n-1),
the integral recurrence requires

```text
y_0 = D sum_(i<n) s_i Q^i P^(-i-1) modulo Q^n.
```

This specifies one residue modulo Q^n. Since D and Q are coprime,
the additional condition y_0=107 modulo D specifies a class modulo
DQ^n. Choose its positive representative and add a sufficiently large
multiple if necessary. The recurrence then has positive integer states
through all n letters and follows the original two shortcut words.
Thus every finite binary word has a positive original lift. A statistic
of the word alone cannot distinguish all positive finite originals from
formal words. A restriction involving the height of one fixed source
can still distinguish them. In particular no lower estimate of the
form y_0 approximately (Q/2)^n is asserted for every individual word.

A null sample comparison cannot establish that an infinite-orbit
determinant estimate is false. Conversely, a different sample
distribution would not prove such an estimate. The exact source-height
condition must remain in the proposed implication.

## Low finite rank does not bound recurrence mass

The binary word

```text
100110010100001010011010
```

has a rank-12 matrix (s_(j+i)) with 12 rows and 13 columns. Its
one-dimensional rational kernel has primitive generator

```text
(60,-42,1,-107,117,57,-62,-25,168,-45,-19,-73,9),
```

whose mass is 785. Its last coordinate is nonzero. Therefore its
unique order-12 recurrence on the 12 available positions cannot be
scaled to an integral nonzero recurrence of mass below 128. The word
has the positive original-class lift

```text
20368842426360486465958333843167301071847533376168577.
```

This refutes the finite-rank-to-small-mass inference only. It does not
meet, or refute, a stronger hypothesis involving the full lattice
forcing inequality and a long recurrence interval. L9445 handles the
long interval directly without the small-mass inference.

## A universal quadratic pure-digit lift loses its source

Let lambda>1, d=lambda-1, and consider the formal dynamics
Y'=lambda Y-ds_0 on every binary future. Allow a finite-memory
quadratic observable

```text
N(Y,v)=a(v)Y^2+b(v)Y+c(v),
```

where v consists of the next r binary letters. Suppose
N(Y',v')-lambda^2 N(Y,v) is independent of Y for every Y and every
binary block of length r+1. Comparing coefficients gives

```text
a(v')=a(v),
b(v')-lambda b(v)=2d a(v')s_0.
```

The first equation makes a constant: successive shifts connect every
pair of r-letter blocks. In the second equation, varying the last
letter while holding the preceding block fixed shows that b is
independent of its last argument. Repeat this elimination until b is
constant. The two choices s_0=0,1 then force b=0 and a=0. The
observable is a pure finite-digit function and has no dependence on
the source Y.

For propagation multiplier lambda instead of lambda^2, comparison of
the quadratic coefficients gives a(v')=a(v)/lambda. Periodic paths
force a=0, and the remaining linear coefficient is constant. This
reduces to an ordinary linear source plus a finite-digit function.

The obstruction covers universal exact pure-digit propagation, with
finite anticipation. It does not cover selected identities valid only
on a special integer orbit, unbounded memory, or defects that retain a
controlled dependence on the state. Those possibilities still need a
specific supplier and its full price.

## General alignment does not supply Hankel structure

The rows W_s(t) of an original-pd bank obey an exact common variable
clock, with defects d_s(t)=2W_(s+1)(t)-3^(K_(s+1)-K_s)W_s(t).
The integer kernel forcing of L9444 applies without extracting a
constant multiplier. Its conclusion is that W_0 belongs to the real
span of the defect rows when the forcing inequality holds.

This is not yet the binary consequence: shifting the row index s
does not shift a column to the next actual pd start. The columns can
have arbitrary occurrence gaps. Moreover the limiting aligned
homogeneous scale 3^K_s/2^s stays between one and three, whereas L9445
uses an exponentially growing lambda^s. Replacing these two missing
properties by the word "alignment" would not prove the general-H2
bridge.
