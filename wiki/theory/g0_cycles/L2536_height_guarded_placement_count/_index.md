---
name: theory/g0_cycles/L2536_height_guarded_placement_count
desc: "Open nonvanishing of the full-conductor reset-displacement count inside bounds determined by one positive V source."
tags: []
sources: []
id: L2536
statement: |
  For every primitive u=V_(r_1)...V_(r_N), r_i>=1, with D=2^(3R+2N)
  -3^(2R+N)>0, R=sum r_i, G=gcd(D,rho_u), assume G does not divide
  rho_w for w=P^r_1 E...P^r_N E, P=(1,2), E=(2). Let Y_i be the
  positive rational w-cycle phase immediately before E_i plus five,
  Y_max=max Y_i, T_i=sum_(j<=i) r_j, and
  B_i=2^(3T_i+2(i-1))*3^(2(R-T_i)+N-i). There exist integers d_i>=0,
  cyclically indexed, such that r_i+d_i-d_(i-1)>=0,
  (9/8)^d_i Y_i<(7/6)Y_max, and
  sum_i B_i*(8/9)^d_i=0 mod G, with modular inverses of nine.
status: open
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2536_height_guarded_placement_count

[[theory/g0_cycles/_index|..]]

***

This is a source-conditioned, finite-choice sufficient condition for
[[theory/g0_cycles/L2532_full_conductor_binary_placement/_index|full-conductor binary placement]].
The [[theory/g0_cycles/L2535_rank_guarded_reset_displacements/_index|displacement criterion]]
proves closure, conductor retention and strict original-rank descent
for any solution. Nonvanishing is open; no keystone or strict
weakening relative to the whole cycle statement is asserted.

**Finite standing.** Every one of 109 retained singular primitive
rational sources has a solution with $0\le d_i\le2$. Eighty-eight
already have a binary solution. The other 21 have no binary solution,
but each admits a solution using a value two only where its actual
height bound permits it. The
[[theory/g0_cycles/L2535_rank_guarded_reset_displacements/evidence/_index|complete finite count replay]]
retains the sources and counts every allowed vector in these stated
windows. These 109 inputs are selected witnesses, not an exhaustive
source census, and none is an ordinary unit-forcing source.

The binary restriction is false even at coprime primitive totals
$(K,A)=(94,149)$, with source minimum above 1,000. Its full G is
215663. In that case the guarded three-choice search has exactly
54 closing vectors. This refutes neither the displayed unrestricted
height count nor its ordinary-source restriction.

## Exact next link

Prove nonvanishing using the source's full return equation, or find
a source with zero count after allowing every height-permitted d.
Every local bound is finite and is computed using exact rational
inequalities. A transfer recurrence can count jointly by previous
displacement and the residue of the partial sum modulo G, then impose
the cyclic last-to-first condition. Reachability separately at prime
powers is insufficient.

A proof would still leave coverage of arbitrary least-source words
open. It would not by itself prove L526.

## Roadmap

- [ ] Prove nonvanishing of the height-guarded full-conductor reset-displacement count using the source's full return equation, or exhibit a positive $V$-source with zero count.
- [ ] Combine a proof with [[theory/g0_cycles/L2535_rank_guarded_reset_displacements/_index|the L2535 displacement criterion]] and separately extend grammar coverage to arbitrary least-source words.
