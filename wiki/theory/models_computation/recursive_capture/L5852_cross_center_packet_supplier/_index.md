---
name: theory/models_computation/recursive_capture/L5852_cross_center_packet_supplier
desc: "Complete fixed-tail center-change heads supply guarded packet captures with explicit original-index thresholds."
tags: []
sources: []
id: L5852
statement: |
  On nonnegative integers define S by o(x)=(3x+1)/2 for odd x,
  u(x)=3x/4 for x=0 mod 4, and p(x)=(x-2)/4 for x=2 mod 4.
  Inverse letters are P(x)=4x+2, U(x)=4x/3 when 3 divides x,
  and V(x)=(2x-1)/3 when x=2 mod 3. Words are chronological;
  affine evaluations outside literal guards use these same formulas.
  Let q be 12 or60 and let g be a fixed literal forward tail
  for X=q*9^r-3 at some exponent. In v=-(x+1) coordinates suppose
  g(2)=-D/2^d<0 in lowest terms. The fixed-count decoder lists all
  reduced inverse heads H taking this shadow to zero, with binary
  count d. Write gamma=3^d3/2^e2 for the slope of H g.
  Then H g(x)+1=gamma*(x+3), and the compatible packet cylinder
  forces e2=2. For every r in that literal cylinder with
  r>=max(1,ceil((-1-d3)/2),d3-e2+2), the inverse word H followed
  by V^(2r+1+d3) captures below the unchanged n=q*8^r-3,
  with endpoint m+1=2^(2r+3+d3-e2)*(q/12).
  If b is the binary count of g, the literal cylinder of r is
  periodic with period 2^max(0,b-5). This supplies no claim that
  every exponent has such a tail.
status: proved
tier: 0
depends_on: ["L5843"]
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# theory/models_computation/recursive_capture/L5852_cross_center_packet_supplier

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5852_cross_center_packet_supplier/_proof|_proof]]: Exact argument and scope for L5852.

[[theory/models_computation/recursive_capture/L5852_cross_center_packet_supplier/evidence/_index|evidence/]]: Executable author checks for L5852.

***

The [proof](_proof.md) records the exact hypotheses, integer guards
and scope of this result. Standing is author-recorded, tier 0.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/recursive_capture/L5852_cross_center_packet_supplier/evidence/main.py
```

[[research/basin_section_rigidity/stateful_descent/recursive_capture/_index|The recursive-capture sketch states how this result is used and what remains open]].

## Roadmap

The stated result has no remaining author proof gap. Universal
coverage and outer termination are separate open obligations.
