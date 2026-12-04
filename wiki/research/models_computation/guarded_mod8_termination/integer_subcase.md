---
name: research/models_computation/guarded_mod8_termination/integer_subcase
desc: "Periodic codings are excluded; the aperiodic powers-of-three integrality bridge is open."
tags: []
sources: []
created: 2026-10-24T11:22:40Z
updated: 2026-12-04T02:20:16Z
---

# research/models_computation/guarded_mod8_termination/integer_subcase

## The exact remaining integrality problem

Suppose a parity word eventually concatenates (110)^k 10 for k in {5,6}.
Choose a block boundary. Repeated 110 maps

    n -> 9^k(n+5)/8^k-5,

and the final 10 maps x to (3x+1)/4. In the variable y=2(n+5)>0,
one whole block is

    y_next = a_k y/b_k+3,
    (a_5,b_5)=(3^11,2^17),
    (a_6,b_6)=(3^13,2^20).

Both multipliers exceed 1. Valid integers require the specified parity
congruences, not merely a positive real orbit of these affine maps.
If all block boundaries are integral, iteration backwards in Q_2 gives

    y0=-3 sum_{j>=0} product_{i=0}^j (b_(k_i)/a_(k_i)).

The series converges 2-adically because each factor contributes at least
17 powers of 2. Conversely its fixed infinite coding gives the relevant
2-adic residue conditions; the remaining issue is whether its value can
be the positive even integer 2(n+5) for n>0.

An eventually periodic block coding cannot give such a positive integer.
For a periodic tail, compose its inverse maps y -> (b_k/a_k)(y-3).
This is y -> qy-c with 0<q<1 and c>0 in the real ordering, so its unique
rational fixed point is -c/(1-q)<0. Integrality of all forward iterates
forces the same fixed point 2-adically: every other initial rational has
finite 2-adic distance from it, and the forward period map eventually
makes that distance nonintegral. A finite inverse prefix keeps it negative.

For an aperiodic coding the displayed rational-term series also converges
in R to a negative real number. It is INVALID to identify that real limit
with its Q_2 limit merely because the latter is rational. The two
completions give different limits in general; no common rational-limit
theorem has been supplied. An explicit counterexample to that general
inference is

    sum_{j=1}^N -2^j/((1+2^j)(1+2^(j-1)))
      = -1+2/(1+2^N).

Every summand is negative in R, but the infinite sum is -1 in R and
the positive integer 1 in Q_2. These denominators are not the powers
of 3 of the K(F*) construction, so this refutes the general bridge,
not the subcase. A theorem using that extra arithmetic structure is
the exact missing input. A density estimate for the 2-adic set would
not exclude all positive integers either.

Thus periodic codings are ruled out, but K(F*) remains open for aperiodic
codings. No claim of full termination or of a
successful local-termination certificate follows from this calculation.

## Forced boundary valuations

For a block (110)^a 10 the source has n+5=2*8^a*r with r odd. After one
complete block its image is 1 modulo 3. On an infinite block orbit discard
at most the first block, then write every boundary as

    n=6*8^a*nu-5,       nu positive odd.

The 110 part gives 6*9^a*nu-5; the final 10 gives
(3^(2a+2)*nu-7)/2. Equating the next boundary yields

    nu'=(3^(2a+1)*nu+1)/2^(3a'+2).

Oddness of nu' makes the exact valuation v=3a'+2, hence v in {17,20}.
Conversely any positive odd nu and a in {5,6} realize the indicated
parity block. A valuation 17 or 20 uniquely gives the next a and positive
odd nu'. This proves the infinite-tail equivalence by induction.

Nu itself need not grow at each step: a=5,a'=6 gives multiplier about
0.169. The expanding coordinate is

    y=2(n+5)=12*8^a*nu,
    y'=(3^(2a+1)/2^(3a+2))*y+3,

whose two multipliers exceed 1. Periodic/eventually periodic codings are
excluded by the retained negative rational fixed-point argument. The
aperiodic positive-integrality question remains open.

## Dimension and its limitation

The inverse branches on Z_2 are

    f_a(y)=2^(3a+2)/3^(2a+1)*(y-3),       a in {5,6}.

Their attractor lies in 2Z_2; the two images have exact valuations 17 and
20 and are disjoint. Its Hausdorff dimension is the unique s>0 satisfying

    2^(-17s)+2^(-20s)=1,

approximately 0.0541777108584. Cylinder covers give the upper bound.
Give cylinders masses equal to their contraction ratios to power s;
separation and the ultrametric ball structure give the matching mass bound
and lower dimension. The finite state-dependent scaling to nu preserves it.

This dimension computation excludes
no specified positive integer: a countable set can lie in this attractor.
Positive real forward growth also filters no coding, since every coding
gives positive real iterates y'=lambda_a*y+3 with the prescribed bounds.

The real inverse series is negative, but its real boundary term does not
vanish on a positive forward orbit. Its 2-adic boundary term does vanish
if all iterates are integral. Identifying the two limits would repeat the
already refuted completion argument. Here 3^A>2^B for the block products,
so the available 2-adic precision does not defeat denominator height.

**Exact gap:** exclude the positive even integers of the boundary form
from this specific attractor, using its actual translations and powers-of-3
denominators. Neither dimension nor real expansion proves that separation.

## A growth form of the divergent half

*Report, not derived here, except the two lines marked. The computed
figures were not rerun, and the programs are not in the repository.*
Write `u = x + 5`. A **stretch** is a run of consecutive steps of an
orbit on which `v_2(x + 1) <= 2`, that is, on which no value is
`7 mod 8`.
[[theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/_index|L13521's card has the three blocks of a stretch]]:
`110` sends u to `9u/8`, `10` sends it to `(3u + 6)/4` and `0` sends it
to `(u + 5)/2`. The statement is

    GROW(c):  there is C with  x_N + 5 <= C (x_0 + 5)^c
              for every stretch x_0, ..., x_N from a positive integer.

**What it gives.** GROW(c), for any c, implies that no divergent orbit
has `v_2(x + 1) <= 2` from some time on: applied from that time it
bounds the tail. That is the divergent half of the target, Conjecture
4.13. It says nothing on cycles and it holds on every cycle. A
statement with a slope is different:
[[research/models_computation/guarded_mod8_termination/controls|the controls page shows that every slope statement at depth at most 2 also excludes cycles, and lists the cycles of other maps that it must respect]].

**The exponent.** One run of free blocks from `u_0 = 2 * 8^r` ends at
`2 * 9^r`, so `c >= log_8 9 = 1.05664...`.

**Computed.** For every odd start below `2^22`, followed while
`v_2(x + 1) <= 2`, the largest value of
`log2(u) - 1.0566 log2(u_0)` along the stretch is 0.000 in every
range of starts, and it is reached only by single runs of free
blocks. So in that range GROW holds with the exponent `log_8 9` and
`C = 1`, at the ends of blocks.

**The sharp form is false.** `u_0 = 2 * 8^378 * 15`, of 1139 bits, is
built from the block equation so that a second run follows the first.
Its stretch has 1164 steps and reaches

    log2(u) - (log_8 9) log2(u_0) = 0.156653...   at the end of a block,
                                    1.156653...   inside a block,

the second because the value of u before the even step of a block
`110` is `2 u_end - 5`. Two more starts of the same kind, with the
factors 7 and 23 in place of 15 and the runs 1449 and 4083, were
reported with the excesses 0.049 and 0.462. So
`x_N + 5 <= (x_0 + 5)^(log_8 9)` fails, and GROW needs a constant
`C > 1`. No start was found that exceeds the sharp form by more than
half a bit at the end of a block.

**What is proved toward it.** *Derived here.* A run of r free blocks
from u needs `8^r | u`, so `r <= log_8(u)`. Across the run `log2(u)`
grows by the factor `log_8 9` at most, and a defect does not raise a
value `u >= 6`. So a stretch with k defects has at most

    log_8(u_0) (lambda^(k+1) - 1)/(lambda - 1),      lambda = log_8 9,

free blocks, and `1/(lambda - 1) = 17.65...`. This is exponential in
k.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pole_five_blocks/_index|The page on blocks at the pole -5 reports that cutting L13521 replaces the base by any `theta > 1`, with a constant that is not effective, and gives two conditional routes to a bound polynomial in k for the blocks `(110)^r 10`]].
The corpus has no proof of GROW(c) for any c.

## A Riesz product for the language {110, 101}

*Report, not derived here; the identity is short and is given in
full. No second reader has read it. The source checked it against
enumeration for `n <= 10`; the computed figures were not rerun.*

In `z = x + 5` a block of the language `{110, 101}` is
`z -> (9z + 2b)/8`, on `z = 0 mod 8` for `110`, where `b = 0`, and on
`z = 6 mod 8` for `101`, where `b = 1`.
[[theory/g2_divergence/L10300_native_block_ceiling_maps/_index|L10300 writes the same two blocks as the map `g -> ceil(9g/8)` on `g = z/2`, allowed at `g = 0` and 7 modulo 8]],
and
[[theory/g2_divergence/L10303_guarded_map_small_window_equivalence/_index|L10303 turns an infinite run of that map into a real eta with `||eta (9/8)^j|| <= 1/9` for every j]].
Inverting a block, `z = (8z' - 2b)/9`. So a z that follows n blocks
with the bits `b_0, ..., b_(n-1)` is, modulo `8^n`,

    z = -(2/9) sum over 0 <= j < n of b_j (8/9)^j,

and each of these `2^n` residues follows its n blocks. Let `nu_n` be
the law of this residue for independent fair bits, and `c_n(u)` its
Fourier coefficient at the frequency `u/8^n`, the mean of
`exp(2 pi i u z/8^n)`. The bits are independent and each enters
through one term, so

    |c_n(u)| = product over 1 <= k <= n of |cos(pi phi_k)|,
    phi_k = (2u 9^(-k) mod 8^(n-k+1)) / 8^(n-k+1).

There is no sum over paths, because the two blocks have the same
multiplier. The phases satisfy `9 phi_(k+1) = 8 phi_k` modulo 1.

**Two small factors in a row.** Write `J = n - k + 1` and
`phi_k = r_k/8^J` modulo 1 with `|r_k| <= 8^J/2`. If `phi_k` and
`phi_(k+1)` are both within `1/17` of an integer, then
`r_k = 9 r_(k+1)`: the integer `(9 r_(k+1) - r_k)/8^(J-1)` has
absolute value below 1. So `q + 1` such factors in a row need
`9^q | r_k`. In digits: `phi_k = t_k/9^k + 2u/(8^J 9^k)`, with `t_k`
the residue of `-2u 8^(-J)` modulo `9^k` in `[0, 9^k)`. So `phi_k` is
near an integer when the top digits in base 9 of that residue, read
down from position `k - 1`, are all 0 or all 8.

**Computed.** At `n = 4000`, for all 3333 odd `u <= 10^4` prime to 3,
the rate `-log2 |c_n(u)|/n` lies between 0.9334, at `u = 5165`, and
1.0815, at `u = 283`; a uniform phase gives 1. The longest run of
factors with `phi_k` within `1/18` of an integer is 7, at `u = 1471`,
and the proportion of such factors is 0.1112, against `1/9` for a
uniform phase.

**What it does not give.** No bound `|c_n(u)| <= C rho^n` with
`rho < 1` is proved, even at `u = 1`. The source reduces that case to
a statement on digits that it could not prove: for all large n, the
digit in base 9 at position `n - J` of the 3-adic number `-2/8^J` is
neither 0 nor 8 for a fixed positive proportion of the `J <= n`. The
product counts residues. It excludes no integer.
