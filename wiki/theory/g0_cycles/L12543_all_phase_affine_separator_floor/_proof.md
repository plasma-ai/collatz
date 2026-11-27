---
name: theory/g0_cycles/L12543_all_phase_affine_separator_floor/_proof
desc: "Exact all-phase enumeration and its uniform dyadic-height consequence, with a scalar repair of the same witness."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:20:02Z
---

# theory/g0_cycles/L12543_all_phase_affine_separator_floor/_proof

Take the explicit word at the statement's retained JSON path. Compute
rho(e)=sum_i3^(305−i)2^(sum_(j<i)e_j). Its length and total are
306 and 485, with 151 entries above one. The exact computation gives
gcd(2^485−3^306,rho(e))=1. Thus its minimal native forcing is
c=2^485−3^306 and its first actual state is rho(e). Reconstruct
every odd row and each intervening even shortcut state; the result
closes, has all exact valuations and has minimum greater than 6621c.
Since gcd(306,485)=1, the word cannot be a proper power. The density
guard is 5·485<8·306.

The complete finite domain has 485·486/2 unordered pairs with diagonal,
and four forms per pair: 471420 evaluations. For each nonzero form,
divide its absolute value by its exact largest power of two. The
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence/_index|retained checker]]
tests every such value against c, counts 485 zeros and finds minimum c.
It independently checks all distinct-phase differences. Their smallest
normalized odd part is

```text
113007223639894251250023493797101890247218970275130025105548876292584422716886920504351627254764187269786503318211861662216258917967419252483331.
```

This exceeds c. The equality c in the four-form domain is expected:
any even edge Y_j=2Y_i gives 2Y_i−Y_j−c=−c, using its reverse
form if the phase ordering requires it. Zero forms are not separators.

For the all-height consequence let L be nonzero and write
abs(L)=2^v n with n odd and n>=c. Put z=c+2^h abs(L).
Odd integrality requires h+v>=1. When h+v=1 the exponent is one;
when h+v=2 the exponent is greater than two. For an exact exponent
two one must have h+v>=3. Then

\[
 S_c(z)=c+3\,2^{h+v-2}n,\qquad
 z-S_c(z)=2^{h+v-2}n\ge2c.
\]

No legal height supplies the stipulated one-row near return. A zero
form would give the base state c, which is excluded by the endpoint
condition.

At phases 378,400 the retained L has valuation 11 and the displayed
odd part n. Its difference from c has valuation two, with

```text
d=2735461809767236178896525489540611461028128966761096330396183852921930720303478383726654180064845547481966157284396554732954841733627277453107.
```

Direct integer comparison gives 0<d<c. The row
3(c+8d)+c=4(c+6d) has odd successor because c is odd and 6d is
even. It has exponent exactly two, endpoints above c and error −2d.
This extra scalar operation lies outside the four specified forms.
It gives an open native path, not a closed lower-rank cycle.

The argument uses actual integer phases of this one native cycle.
It supplies no ordinary forcing-one example; the signed and
multiplier-five cycles are not excluded by these calculations.
