---
name: theory/g1_tower/L830_ternary_prescribed_pd_completion
desc: |
  A finite word starting with one and containing at least three ones
  has a positive natural realization in any class modulo 3^A.
  Padding certifies its initial pd decisions against the entire future.
tags: []
sources: []
id: L830
statement: |
  Let T(x)=(3x+1)/2 for odd positive integers x and T(x)=x/2
  for even x, and d(x)=v_2(x+1). A time p is pd if
  3d(T^(p+j)x)<=3d(T^p x)+2j for every j>=0.
  Let v be a Boolean word of length L beginning with 1 and
  having O>=3 ones. Define C_0=0,
  C_(i+1)=3^(v_i)C_i+v_i*2^i, and C=C_L.
  For any integer A>=0 and any residue b modulo 3^A, put
  H=3(O+A), M=L+H, and R=[-C*(3^O)^(-1)]_(2^M).
  Let x be the unique integer in [0,2^M*3^A) satisfying
  x=R modulo 2^M and x=b modulo 3^A.
  Then x>0, its actual parity prefix is v 0^H,
  q=T^M(x) satisfies 1<=q<=3^(O+A), and for every k>=0,
  2^(3d(T^k q)-2(H+k)) <=
  8*(27/64)^(O+A)*(27/32)^k < 1.
  If r_i is the run depth at position i of v followed by zero,
  for 0<=i<=L, then p<=L is pd on x's entire future exactly when
  3r_i-2i<=3r_p-2p for all p<=i<=L.
  The binary length of x is at most 4L+5A.
  No convergence or H1 assertion is made. [map: shortcut T]
status: proved
tier: 0
depends_on: [L825]
created: 2026-10-20T18:50:24Z
updated: 2026-10-20T18:50:24Z
---

# theory/g1_tower/L830_ternary_prescribed_pd_completion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L830_ternary_prescribed_pd_completion/_proof|_proof]]: Coprime binary and ternary congruences preserve an initial parity
word; added zero padding controls the whole future pd comparison.

[[theory/g1_tower/L830_ternary_prescribed_pd_completion/evidence/_index|evidence/]]: Exact residue-preserving profile completions, every actual branch,
the infinite-tail endpoint bound, and a second certified pd cutoff.

***

## Significance

Finite pd information and a prescribed finite ternary residue can coexist
on an actual positive natural orbit. The future comparisons defining pd
are certified against every later state, including the unknown tail.
This extends L829's finite-profile completion by a ternary congruence.
It is a control construction, not a natural H1 witness.

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/_index|guarded-inverse investigation uses the construction to test whether finite pd data can fund inverse depth]].
Combining the residue choice with L827 shows that an inverse-depth budget
depending only on a fixed finite pd profile cannot ensure a smaller
predecessor. This does not exclude a policy using the actual seed, its
ternary digits, or unbounded adaptive forward information.

## Proof

The
[[theory/g1_tower/L830_ternary_prescribed_pd_completion/_proof|proof combines the two coprime congruences and bounds the post-padding endpoint]].
Its only consumed result is the global score estimate from
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_index|L825, which bounds every later natural state without assuming convergence]].
No external theorem beyond elementary integer arithmetic is used.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L830_ternary_prescribed_pd_completion/evidence/main.py
```

The evidence checks actual branches, prescribed ternary residues, endpoint
bounds and initial pd inventories. The universal claim rests on the written
proof.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. No independent verification
or formalization is asserted.

## Roadmap

The stated construction is proved. It supplies exact controls for the
linked inverse argument; whole-H1 availability of a smaller predecessor
remains open.
