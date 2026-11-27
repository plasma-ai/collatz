---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/returns
title: Exact returns and the fixed seed
desc: |
  Full affine composition, endpoint banks, exact-depth congruences and
  control-map identities, without an interior depth bound.
tags: []
sources: []
created: 2026-10-24T21:29:02Z
updated: 2026-10-24T21:29:02Z
---

# Exact returns and the fixed seed

***

Let a finite shortcut parity word w have length L and O ones. Write
O_i for its odd count before position i, and define

```text
C(w)=sum_(i odd) 2^i 3^(O-O_(i+1)),
E(w)=sum_(i even)2^i 3^(O-O_(i+1)).
```

Literal branch composition gives, with z=x+1,

```text
2^L x'=3^O x+C(w),
2^L z'=3^O z+E(w),                  E=C+2^L-3^O,
2^(L+e)m'=3^O 2^d m+E(w),           z=2^d m, z'=2^e m',
2^L(x'-x)=(3^O-2^L)x+C(w).                         (1)
```

The first identity follows by multiplying the additive odd-step
contribution at i by all its later odd factors and clearing the
successive powers of two. The second follows either from z=x+1 or
by summing the even deposits in the z-map. In particular both endpoint
odd banks m and m' are present in the third identity. Concatenation
retains the ordered interior contributions:

```text
C(uv)=3^O_v C(u)+2^L_u C(v),
E(uv)=3^O_v E(u)+2^L_u E(v).                         (2)
```

There is no uniform negative increment. The block 110 gives
`x'=(9x+5)/8>x` for every positive x. Arbitrarily long finite chains
of depth-two or depth-three unit-gap blocks have positive completions
with their block-start pd labels preserved by
[[theory/g2_divergence/L1013_finite_pd_positive_completion/_index|L1013's completion theorem]].
A sign estimate conditioned on a divergent realization needs a new
argument; it is not refuted merely by those finite chains.

## Original-seed congruences and divergence

For the whole word put

```text
F(X)=sum_(i>=0)omega_i 3^(-O_(i+1))X^i,
nu=-F(2) in Z_2,
R_t=rep_(2^t)(-C_t 3^(-O_t)).
```

Each finite word has precisely this residue class of realizers. The
two possible lifts of a prefix residue produce opposite next parities,
which proves uniqueness and extension by induction. Thus any infinite
tape has one compatible two-adic seed. For t'>t,

```text
R_(t')=R_t+2^t H,       0<=H<2^(t'-t).               (3)
```

Equation (3) does not force H>0. If the seed is a positive integer n,
then R_t=n whenever 2^t>n. The exact depth d_t imposes the sharper
congruence

```text
n == 3^(-O_t)[2^t(2^d_t-1)-C_t] mod 2^(t+d_t+1).   (4)
```

Indeed depth d_t means `x_t+1==2^d_t mod 2^(d_t+1)`;
substituting the first identity in (1) gives (4).

For finite partial sums `S_t=C_t/3^O_t` and multiplier
`P_t=3^O_t/2^t`, one has `x_t=P_t(n+S_t)`. Since n>=1 and S_t>=0,

```text
P_t(1+S_t) <= x_t <= nP_t(1+S_t).                    (5)
```

Hence actual divergence is equivalent to positional DIV*,
`P_t(1+S_t)->infinity`, under this fixed-positive-integer realization.
This is the needed specialization of
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601's tape divergence coordinates]],
re-derived rather than imported as a premise. It is not equivalent to
positive exponential multiplier growth.

The arithmetic consumer is
[[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014's nonzero integer divisibility bound]].
No compatible family of varying lifts, rational realization, density
statement or two-adic seed can replace one fixed finite n in that bound.

## Unrestricted interior calibration

For the word `(110)^6 1^14 0 (1110 110)^8`, the retained positive
completion has initial successive pd anchors of depth at most three
at times 0,29,30,33,34. The first return has endpoint depths two and
three, length 29, odd count 23, interior maximum depth 14 and
`E=190820622636`. Its complete bank identity is checked from the
ordinary integer seed; the subsequent return lengths are 1,3,1.
The evidence recomputes the seed and both endpoint banks exactly.
The complete finite suffix supplies the defeating witnesses for the
intervening non-pd labels. This is a calibration with a deep interior,
not a tape with arbitrarily many unbounded excursions.

The definition of H2 by itself does not give a global depth ceiling.
For example, the formal tape obtained by concatenating `0^(3k)1^k`
for k=1,2,... has an even pd position at every stage start and
unbounded depths. From any stage start, the first depth in stage j
occurs at offset at least 3j and has depth at most j, so every
future score is nonpositive. This example is neither asserted to
satisfy DIV* nor to have a positive integer seed. A global ceiling
for the hypothetical actual divergent H2 orbit would need a proof.

## Backward residues and their availability

At time t let a_k be the backward time offset of the k-th most recent
odd step, for 1<=k<=O_t. The same affine expansion gives

```text
x_t=sum_(k=1)^O_t 3^(k-1)2^(-a_k)+3^O_t n2^(-t).
```

Modulo 3^K this uses only the last K odd steps, provided K<=O_t;
powers of two are units there. If also 3^K>x_t, it determines x_t
as the least nonnegative representative. Such a K is available at all
sufficiently late times: since
`S_t=sum_(odd i<t)2^i/3^O_(i+1)<2^t/3`,

```text
x_t/3^O_t=n/2^t+S_t/2^t<n/2^t+1/3<1
```

eventually. This availability identity does not estimate intersections
with the allowed forward cylinders. That separate arithmetic input is
what [the bilateral count](bilateral_counts.md) attempts to supply.

## Control maps

For the odd branch `(ax+b)/2`, a odd, define z=(a-2)x+b.
Its odd z-branch is az/2 and its even branch is (z+b)/2. With C_a
and E_a formed by replacing three by a in the odd and even deposit
sums, respectively, one obtains

```text
2^L x'=a^O x+b C_a,
2^L z'=a^O z+b E_a,
E_a=(a-2)C_a+2^L-a^O.                               (6)
```

Thus the bank and composition algebra transports to 3x-1 with z=x-1
and 5x+1 with z=3x+1; z=0 requires separate valuation handling.
A control seed form is `A n+b B`, so its sign and root condition
change with b. The 3x-1 cycle 5,7,10 has pair (A,B)=(1,5), which
vanishes as 5-5. The 5x+1 cycle 1,3,8,4,2 has pair (-7,7), which
vanishes at one. They test unconditional exclusions, but do not refute
a divergence-conditioned conclusion.

The exact pd cutoff in L1013 uses `3^3<2^5`. The analogous 5x+1
growth bound has `5^3>2^5` and does not decay. This identifies one
specific failure of transport; it supplies no missing height estimate
for 3x+1.
