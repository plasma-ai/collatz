---
name: theory/g2_divergence/L4981_p5_marked_run_bound/_proof
title: 'Proof of the marked guarded-run bound'
desc: |
  Exact oldest-point size and multiplicity estimates give conditional run consumers.
tags: []
sources: []
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:30:00Z
---

# Proof of the marked guarded-run bound

***

This proves [[theory/g2_divergence/L4981_p5_marked_run_bound/_index|L4981]]. All logarithms in this
proof are base two unless a different base is displayed.

## Endpoint and mark conventions

The positive shortcut map is T(x)=x/2 for even x and (3x+1)/2 for odd x.
In z=x+1 coordinates a block 1^d0 acts by

```text
f_d(z)=(3^d z+2^d)/2^(d+1),
g_d(z)=2^d(2z-1)/3^d,  d in {2,3}.
```

For y in D, sigma(y) counts only a prefix whose every block endpoint lies
in D. If the next block exits D, its cost is not included. The exit-inclusive
cost differs by d_exit+1. For example y=4 maps to 5: sigma(4)=0, whereas
the exit-inclusive cost is three.

At a joint hit z, the original past has odd cost K first crossing
K_b=min{k:3^k>2X}, shortcut cost J, and oldest point y. Canonical last
two excludes an oldest point divisible by three. The future from z first
crosses shortcut cost b+1 and ends in D. The backward chain, read forward,
is the actual ordinary orbit from y to the marked z. It then follows z's
actual future. Therefore sigma(y)>=J+b+1.

Conversely, such a marked ordinary run gives a joint hit only when it also
satisfies the same current band, first crossings, canonical ownership,
oldest common core and terminal guard. An unmarked run-length inequality
does not include these hypotheses.

## Size and multiplicity

Write the inverse word as y=(2^J z-C)/3^K. Its normalized deposit satisfies
0<=C/3^K<4: composing the inverse branches updates a deposit B by
(8B+4)/9 or (16B+8)/27, each preserving [0,4).
The complete starred guards give

```text
17X/16 <= z <= 31X/16,
2X < 3^K < 54X,
(17/864)2^J-4 < y < (31/32)2^J.                    (R1)
```

Indeed K<=K_b+2 and 3^K_b<=6X. At b>=12, K>=9 and J>=12.
Since (17/864-1/64)2^J=(7/1728)2^J>4, (R1) gives
2^(J-6)<y<2^J. Also K>=2J/3 and 3^K<54X imply

```text
J < (3/(2 log_2 3)) b + 9/2 + 3/(2 log_2 3) = ab+c. (R2)
```

The oldest ordinary y fixes its whole forward orbit and its first block
depth d_0. A permissible marked z has cumulative odd cost K in
[K_b,K_b+d_0-1]. Consecutive cumulative odd costs differ by two or three,
so this interval contains at most two possible orbit points. Additional
canonical and real guards can only remove them. This proves the stated
two-to-one bound and, using sigma(y)>=J+b+1>log_2 y+b+1, its counting
consequence. It also gives the necessary inequality

```text
sigma(y) >= (1+(2/3)log_2 3) log_2 y - O(1).         (R3)
```

There is no converse to (R3) here. Its missing marks are material.

## Conditional consumers

A uniform finite exponent bound on sigma excludes an infinite run directly.
If 1<mu<1+1/a, a joint hit would give

```text
1+b <= (mu-1)(ab+c)+C,
```

whose right side has slope less than one. If mu<=1, the stronger inequality
b+1<=C follows instead. Thus the stated strict threshold forces eventual
emptiness of the original N_b. Neither the exponent bound nor its
cofinal-band substitute is established.

For z>=4, 1<f_d(z)/z<2 for both d=2,3. An infinite positive P5 orbit
is strictly increasing and unbounded, and cannot skip a dyadic band above
its source. Every point on it has sigma=infinity. Hence cofinally many
empty bands at any fixed finite window multiplier exclude that orbit.
This is a one-way sufficient condition, not an equivalence with the
zero-pair estimate or with qualitative P5 exclusion.

## Integrality and controls

The oldest point is a literal ordinary integer, counted once, and the
marked point lies on its deterministic forward orbit. A word, a rational
periodic point, or a 2-adic point does not supply that condition.
For 3x-1, the positive cycle 5,7,10 has the fixed block anchor z=x-1=4;
the strict-growth premise fails there. For 5x+1 the corresponding block
ratios are 25/8 and 125/16, both above two, so the dyadic occupancy
consumer does not transport. A generic incidence inequality distinguishes
neither control.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/marked_runs/diagnostics|diagnostics]] retain the fixed-period height
bound, finite lifts, and the exact traces of rejected oldest candidates.
They do not supply a uniform estimate for (R3).
