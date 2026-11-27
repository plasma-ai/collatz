---
name: theory/g0_cycles/L2335_primitive_width_valuation_ceiling/_refutation
desc: "The seed 695 gives a primitive exact path to an eligible valuation 16 at width height 15."
tags: []
sources: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# theory/g0_cycles/L2335_primitive_width_valuation_ceiling/_refutation

***

Set $d=26777,H=15,v=695$. Then $d<2^{15}$, $0<3v<d$, and
$\gcd(v,3d)=1$. Follow the normal signed map
$z\mapsto(3z-d)/2^{\nu_2(3z-d)}$ from $z_0=v$.
Its first negative magnitude is $6173$. The exact word and all signed
states are retained under `evidence/assets/width_witness.json`.

After $101$ signed edges of exponent total $166$, it ends at
$-42215$ via

$$3\cdot922191821+26777=2^{16}\cdot42215.$$

All signed states are prime to $3d$; the checker verifies every step,
valuation, coprimality and the full affine endpoint identity.
The last output satisfies $3\cdot42215\ge26777$ and $16>15$,
contradicting the statement. The failed height-divisibility condition
is checked separately, so the witness cannot be mistaken for an SD
counterexample or an ordinary cycle.
