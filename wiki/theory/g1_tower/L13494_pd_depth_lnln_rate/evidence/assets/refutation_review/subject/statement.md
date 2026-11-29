# The statement field

This is the exact `statement:` field of the claim card.

For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
positive integers, let x_0 be a positive integer whose orbit
x_t = T^t(x_0) is divergent: x_t tends to infinity as t tends to
infinity. Put a_t = v2(x_t + 1), the exponent of 2 in x_t + 1 (the
depth at time t), and h_t = log2(x_t + 1), with log2 the base-2
logarithm. A time t is present-dominated (pd) when
3 a_t >= 3 a_(t+j) - 2j for every integer j >= 0, that is, when the
maximum D3(x_t) = max_(j>=0) (3 v2(T^j(x_t) + 1) - 2j) is attained at
j = 0. Then pd times occur after every time, and
liminf over pd times t -> infinity of a_t ln ln h_t / h_t <= 10^7,
where ln is the natural logarithm and the quotient is taken at the pd
times with h_t > e, which include all sufficiently late times. The
proof uses L13493, and through it Evertse and Ferretti (2013),
Theorem 3.1, as published. [map: T]

# The Statement section of the card

This is the card's Statement section, which states the conventions
and the consequences the card draws.

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. Let `x_0` be a positive integer whose
orbit `x_t = T^t(x_0)` is **divergent**: `x_t` tends to infinity. Put

    a_t = v2(x_t + 1)  (the depth at time t),    h_t = log2(x_t + 1),

with `v2` the exponent of 2 and `log2` the base-2 logarithm. A time t is
**present-dominated (pd)** when

    3 a_t >= 3 a_(t+j) - 2j    for every integer j >= 0,

that is, when the maximum
`D3(x_t) = max_(j>=0) (3 v2(T^j(x_t) + 1) - 2j)` of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] is attained at
`j = 0`.

**Claim.** pd times occur after every time, and

    liminf over pd times t -> infinity of  a_t ln ln h_t / h_t  <=  10^7,

with `ln` the natural logarithm. The quotient is taken at the pd times
with `h_t > e`, which include all sufficiently late times.

**Reading.** The factor `ln ln h_t` tends to infinity. So the claim
excludes, for instance, a divergent orbit with
`a_t >= h_t / sqrt(ln ln h_t)` at every late pd time, where the
quotient is at least `sqrt(ln ln h_t)`. Such depths are a vanishing
fraction of the height, which the bare statement that depth over height
has liminf 0 allows. Nothing is assumed about the order of odd and even
steps between the pd times.
