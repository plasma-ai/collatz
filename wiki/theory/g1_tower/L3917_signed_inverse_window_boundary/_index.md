---
name: theory/g1_tower/L3917_signed_inverse_window_boundary
desc: An exact signed predecessor language describes odd-run boundary banks and their positive reference across an earlier even step.
tags: []
sources: []
id: L3917
statement: |
  Let T(x)=(3x+1)/2 for odd x and x/2 for even x, and let x_0,...,x_d
  be a literal positive odd run with d>=1. A backward side path from x_i,
  1<=i<=d, beginning with an inverse even and containing exactly i inverse
  odds and e inverse evens has bank z=2^e*(x_0+1)-M. Its reversed word
  is exactly the first-hit word of a positive M>1 to 1 for the signed
  shortcut map (3x-1)/2, x/2, with those same counts. Conversely every
  such signed first-hit word gives that literal positive bank when i<=d.
  The next inverse odd is legal exactly when z=2 mod3. Every longer side
  head with more than i odds crosses one of these banks. One has e>=2,
  1<M<=2^e, and the sum of (x_0/z)^2 over all these distinct bank words
  with 1<=i<=d is at most 1/2, with tail e>E at most 2^(-E).
  For i>=2 the sharp bound is M/2^e<=15/32, with equality precisely
  M=15*2^a,e=5+a,i=2, a>=0. If i>=2 and x_0=(3^D*m-1)/2 follows
  an earlier run of D>=1 odds and one even from 2^D*m-1, then z has positive
  integer reference p0=2^(e-1)-M>=2^(e-5). Whenever the next odd is
  legal its value is 2^e*3^(D-1)*m+p with integer p=(2p0-1)/3>=1.
  These are boundary identities and upper bounds, not restrictions on
  the unrestricted predecessor trees after the first extra odd.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:40:07Z
updated: 2026-10-28T06:47:39Z
---

# theory/g1_tower/L3917_signed_inverse_window_boundary

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3917_signed_inverse_window_boundary/_proof|_proof]]: An exact signed predecessor language describes odd-run boundary banks and their positive reference across an earlier even step.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete at the stated scope, but has not been independently reviewed or formally verified.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/signed_boundary/_index|signed-boundary sketch]] uses the positive reference and its remaining ternary reserve to transport growing words. The boundary language depends on depth through i<=d; the mass estimate does not establish or exclude a paid incoming source.

The predecessor-set identity includes every run vertex:

```text
P(x_d)=P(x_0) union {x_1,...,x_d} union union_(i=1..d) P(2*x_i).
```

Here P includes its endpoint. Omitting the middle set is false already for 3,5,8: the vertex 5 belongs to none of P(3), P(10), P(16).

## How to verify

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/signed_boundary/evidence/_index|shared exact evidence]] checks literal words, full source equations, finite boundary grammars and native controls. The infinite statements use the written proof, not extrapolation from these tests.

## Roadmap

The stated result is closed at author standing. Admission of a smaller source on one fixed H1 original remains open.
