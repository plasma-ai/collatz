---
name: theory/g2_divergence/L4356_hidden_prime_levels_bounded_pd/_proof
title: "Proof: Unbounded hidden ternary levels at formal depth two"
desc: "Formal expanding tapes with cofinal depth-two present-dominated starts can hide arbitrarily many ternary levels in backward odd-tick deposits."
tags: []
sources: []
created: 2026-10-26T16:20:00Z
updated: 2026-10-26T16:20:00Z
---

# Proof: Unbounded hidden ternary levels at formal depth two

***

## Construction and the pd envelope

Fix a>=1 and G=2*3^(a-1). Within each stage start with elapsed s=0,
append `1^d 0^G` with `d=floor((2s+6)/3)`, and update `s` to `s+d+G`.
Use five or six such blocks per stage, with any fixed aperiodic binary
selector choosing the number. The first run has depth two. At every
later run start within that stage, `3d-2s<=6`. Moving one position
inside an odd run decreases this expression by five; at an even
position the odd-run depth is zero. Later stages satisfy the same
bound with an additional nonnegative elapsed-time subtraction.
Thus every stage start is present-dominated at depth two.

The reset run of length two occurs only at stage starts, since G>=2
and the second run has length at least four. The tape therefore recovers
the aperiodic sequence of stage lengths, and is aperiodic.

Write s_j for elapsed time before block j+1, so s_0=0. Since the
fractional part discarded in the floor is at most 2/3,
`s_(j+1)>=5s_j/3+G`. The total odd count D in the first five blocks
is `s_5-5G`, hence

```text
D >= ((1+5/3+(5/3)^2+(5/3)^3+(5/3)^4)-5)G
  = (1036/81)G > 10G.
```

Because `(3/2)^2>2`, their multiplier `3^D/2^(D+5G)` exceeds one.
The sixth odd run has length greater than 2G and separately expands.
Both possible complete stages therefore expand. No integer realization
of the infinite concatenation is inferred from these formal multipliers.

## Hidden prime levels

The only backward gaps between consecutive odd positions are zero and G.
Their deposits are zero and `2^(G+1)-2=2(4^(3^(a-1))-1)`.
The latter has exact valuation a: starting with `v_3(4-1)=1`, each
cubing adds one because `v_3(A^2+A+1)=1` when `A=1 mod 3`.
The alignment factors in
[[theory/g2_divergence/L4355_prime_tick_integral_transport/_index|L4355's backward transport]]
are powers of two, so every gamma entry retains this divisibility.
The mu entry `3-2^(Gamma_h-Gamma_(h-1))` is a unit modulo three.
The first zero row thus forces `3^a|mu`, and every later defect is
divisible by `3^a` as well.

Along an ordinary integer realization, the forward odd-tick identity is
`2^d z_next=3z_current+(2^d-2)`. Modulo `3^a` each tick multiplies
by three and a unit power of two. After a ticks the odd-position
values are zero modulo `3^a`. Dividing the deposit by any `3^b`, b<a,
still leaves it zero modulo three; division by `3^a` reveals a unit.
This proves the stated obstruction using one constant shallow bound.

## A smaller control and its repair

An aperiodic concatenation of `1^4 00` and `1^5 00` already gives
cofinal pd starts of depth at most five and expanding blocks. At odd
ends all raw backward rows modulo three equal `(0,...,0,1)`.
Thus aperiodicity of the full parity tape alone does not imply raw
ternary normal orders. After one odd tick every odd-position z is
divisible by three; division turns the deposits into 0 and 2. Their
gap marker is aperiodic and has cofinal leading Hankel normal orders
over F_3. With sufficiently late consecutive odd ends, reversing the
row order gives those Hankel rows, and an invertible minor lifts a
next-unit integral vector. This repairs algebraic selection for this
class but gives no height bound and uses moving endpoint banks.

The finite evidence checks a=1,...,5, both stage lengths, exact
deposit valuations, and the raw-rank collapse. Finite positive lifts
do not turn either construction into an infinite ordinary orbit.
