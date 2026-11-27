---
name: theory/g2_divergence/L4577_coherent_five_row_occupancy/_proof
title: "Proof: Uniform coherent occupancy on a five-row resonance"
desc: "Exact sliding averages bound the original three-digit phase occupancy of a resonant five-row support for every scale above 81."
tags: []
sources: []
created: 2026-10-28T11:54:18Z
updated: 2026-10-28T11:54:18Z
---

# Proof: Uniform coherent occupancy on a five-row resonance

***

## Local averages and logarithmic weights

Let f be a period-one indicator in y=u/N. Suppose every u-interval
of length U has mass at most beta U. Tiling gives, on every [a,b],

    integral_a^b f(u/N)du <= beta(b-a)+U.

With F(v)=integral_a^v(f(u/N)-beta)du, we have F(v)<=U. Integration
by parts yields

    integral_a^b f(u/N)du/u <= beta log(b/a)+U/a.

For clock sectors with left endpoints x_j in x=3^theta, put u=Hx.
The total phase mass is therefore at most

    beta + U/(H log 3) sum_j 1/x_j <= beta + J U/H,

since x_j>=1 and log 3>1. The last expression pays all J sectors.

## Complete finite component

It suffices to take t=0. Put M=8, N=256 and
n_s=3^ceil(s rho-theta) 2^(8-s). On a sector the desired indicator
is f(y)=1_{XOR_s c_k(n_s y)=0}, y=H3^theta/256. The five relevant
sector endpoints in x are 1,256/243,4/3,128/81,2,3.
Exact maxima over EVERY common translate of a y-window of width
1/128 (U=2), using k=3, are:

| Left endpoint | Frequencies | Maximum moving average |
|---|---|---|
| 1 | 256,384,576,486,729 | 1574/6561 |
| 256/243 | 256,384,576,486,243 | 1127/6561 |
| 4/3 | 256,384,192,486,243 | 3491/13122 |
| 128/81 | 256,384,192,162,243 | 511/2187 |
| 2 | 256,128,192,162,243 | 2999/13122 |

The maximum beta=3491/13122 gives for H>=81

    meas B_3(H) <= beta+10/81=5111/13122<2/5.

For k=6 and U=1 the corresponding exact maxima are

    7175/177147, 4526/177147, 3005/59049,
    6611/177147, 6679/177147.

Thus H>=27 gives beta+5/27=13940/59049<2/5.

To check a whole continuum of moving windows, set
L=3^k lcm(n_s). Every digit change occurs at an integer point on
this L-grid. Sweep the changes, XOR the row codes, and merge the
good intervals. The moving integral is linear between positions
where either endpoint crosses such a boundary, so extrema occur
on this finite list. The routine evaluates these extrema exactly.
A separate prefix-integral implementation checks every candidate
extremum for the three-digit table without using the moving-slope
recurrence. The six-digit mean on the first sector is independently
reconstructed by its spectral event sweep as 178655/11337408.
All comparisons defining the displayed bounds are rational.

Replacing the support by its translate t changes theta to theta-t rho
modulo one and preserves Lebesgue measure and H. This proves the
stated general t. Independent affine offsets in the rows are not
allowed by this argument; its offsets are coherent translations.

The theorem treats this specific support and all real H in the
indicated ranges. It neither covers arbitrary growing support nor
replaces original-source integrality or the complete primitive-height
estimate in a Collatz application.
