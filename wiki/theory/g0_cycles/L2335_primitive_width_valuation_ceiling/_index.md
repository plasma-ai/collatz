---
name: theory/g0_cycles/L2335_primitive_width_valuation_ceiling
desc: "A primitive seed and a denominator below the height modulus do not bound eligible valuations by height."
tags: []
sources: []
id: L2335
statement: |
  For every H>=1 and odd d>3 prime to three with d<2^H, every odd seed
  v with 0<3v<d and gcd(v,3d)=1 has v_2(3Y+d)<=H at every
  Y on its seeded normal orbit whose odd output s satisfies 3s>=d.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# theory/g0_cycles/L2335_primitive_width_valuation_ceiling

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2335_primitive_width_valuation_ceiling/_refutation|_refutation]]: The seed 695 gives a primitive exact path to an eligible valuation 16 at width height 15.

[[theory/g0_cycles/L2335_primitive_width_valuation_ceiling/evidence/_index|evidence/]]: A retained primitive signed path and exact cycle controls, checked edge by edge.

***

**Standing.** Refuted at author standing, tier 0. The [exact counterexample](_refutation.md)
has $d=26777,H=15,v=695$, terminal input $922191821$, last valuation
$16$ and output $42215$. Every signed state is prime to $3d$.

The width condition $d<2^H$ is weaker than actual height divisibility.
Here $d\nmid2^{15}-1$ and $\operatorname{ord}_d(2)=3347$.
Thus this refutes neither [[theory/g0_cycles/L2332_seed_return_comparison/_index|SD at an actual height divisor]] nor [[theory/g0_cycles/L2336_uniform_height_valuation_bound/_index|the uniform order comparison]].

From the repository root, replay the retained word and signed states:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2335_primitive_width_valuation_ceiling/evidence/main.py
```

## Roadmap

The width-only repair is closed as false. A replacement must retain
$d\mid2^H-1$ or another ordinary-source condition that excludes this path.
