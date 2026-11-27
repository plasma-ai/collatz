---
name: theory/models_computation/L5833_symbolic_odd_run_capture
desc: "A guarded zero-head compiler cancels an unbounded odd run and supplies literal packet and delayed-stem capture families."
tags: []
sources: []
id: L5833
statement: |
  Let S(n)=(3n+1)/2 for odd n, 3n/4 for n=0 mod4, and (n-2)/4
  for n=2 mod4. Write its branches o,u,p and its guarded inverses
  P(y)=4y+2, U(y)=4y/3 for 3|y, and V(y)=(2y-1)/3 for y=2 mod3.
  Words act left to right. Give either kind of word counts a (o,u
  or U,V letters), b (one per o,V and two per other letter), and
  charge 2b-3a. In the shadow coordinate v=-(z+1), the forward maps
  are 3v/2,(3v-1)/4,(v-1)/4 and the inverse maps are
  P(v)=4v+1, U(v)=(4v+1)/3, V(v)=2v/3, with their mod3 guards.
  Suppose q is 12 or 60, r>=0, and f=op o^t g is a literal prefix
  from q*9^r-3. Suppose H is a guarded dyadic head from g(0) to 0.
  Put d=(b_H-a_H)-(b_g-a_g) and T=t+a_g-a_H>=0. If a guarded
  dyadic head J takes 2^(d-1) to 2, a_J<=2r+2, and
  2d+charge(J)<3, then G=H V^T J followed by
  (UV)^floor((2r+2-a_J)/2) gives a literal integer m<q*8^r-3.
  In particular, for q=12 put h=v2(r+1), u=(r+1)/2^h. If
  (-1)^h*u=3 mod4, the smaller endpoint is 8^(r+1)-3.
  For q=60 every odd r gives the smaller endpoint 40*8^r-3.
  If h=42 mod128, r=2^h-1, q=12, the prefix
  op o^(h+2) uoppu and head PVUVVU V^h UPV followed by (UV)^r
  give the smaller endpoint 4*8^r-3.
  For r=5 mod18 the positive original a=(64*60*8^r-237)/81
  has prefix oouu to 60*8^r-3 and is captured at 40*8^r-3<a.
  These are sufficient productions; neither productive-tail coverage
  nor termination of an outer capture recursion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:05:00Z
updated: 2026-10-27T17:05:09Z
---

# theory/models_computation/L5833_symbolic_odd_run_capture

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5833_symbolic_odd_run_capture/_proof|_proof]]: Exact transfer of a zero-head identity through a symbolic odd run, with explicit literal capture families.

[[theory/models_computation/L5833_symbolic_odd_run_capture/evidence/_index|evidence/]]: Exact zero-head identities, guarded integer replays, cofactor residues, delayed stems, and native controls.

***

The compiler keeps the unbounded length t as a literal repeated inverse
letter. Its finite input is the tail g and a head for g(0), whose
denominator does not depend on t. The
[[theory/models_computation/L5833_symbolic_odd_run_capture/_proof|proof]]
keeps every affine offset, guard, and the original threshold.

This supplies an infinite repair inside the
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|recursive capture argument]].
It does not justify choosing a productive tail on every unresolved original.
All ordinary acceptance branches and actual reserve crossings remain available.

## Standing and verification

Author-recorded proof, tier 0. The general statement is conditional on
the displayed forward and inverse guards. The infinite subfamilies prove
those guards explicitly. Run:

```sh
uv run --no-sync python wiki/theory/models_computation/L5833_symbolic_odd_run_capture/evidence/main.py
```

## Roadmap

The local compiler and listed families are proved. Selecting productive
tails or other captures for all original indices, with an outer
well-founded measure, remains open.
