---
name: theory/g0_cycles/L1148_compact_return_window
desc: "The numerator height window gives a compact return band and excludes small-denominator rational phases, including the decorated forcing foil."
tags: []
sources: []
id: L1148
statement: |
  Let N,K>=1, D=2^N-3^K>0, U=2^(N-K)(3^K-2^K)/D,
  B=floor(U)+1 and R=floor((3/2)^K)-1. For every positive
  integer a<B with K odd steps in its first N iterates,
  abs(T^N(a)-a)<=R. Thus divisibility of the displacement by
  2^J, J=ceil(log2(R+1)), is equivalent to zero displacement.
  For any rational word x=X/q in lowest terms with q>1, a
  canonical residue r in [0,B) forces qB>2^N. In particular,
  no canonical residue modulo 2^N of any phase of the L1143
  family lies in [0,B) when its base
  slope a0/b0<=5/3 and its decoration parameters are r0,r0+1
  with r0>=4.
status: proved
tier: 0
depends_on: ['L1143']
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T20:24:14Z
---

# theory/g0_cycles/L1148_compact_return_window

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1148_compact_return_window/_proof|_proof]]: The numerator height window gives a compact return band and excludes small-denominator rational phases, including the decorated forcing foil.

[[theory/g0_cycles/L1148_compact_return_window/evidence/_index|evidence/]]: Exact executable checks for L1148, with finite coverage and limitations.

***

**Standing.** Author-recorded proof, tier 0.
No independent mathematical review or Lean warrant is claimed.
The exact argument is in [_proof.md](_proof.md).

[[theory/g0_cycles/L1143_decorated_denominator_family/_index|L1143 supplies the primitive nonintegral family and its denominator bound for the final clause]]. The return band and denominator cutoff themselves are elementary and independent of that family.

## Evidence

The checker recomputes the retained height-window profiles, the literal 171-to-175 path, all sign and multiplier controls, and the decorated-family cutoff for four bases and r0 in {2,3,4,8}. A failed sufficient test at r0=2 is reported as inconclusive. Runtime is normally seconds.
Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1148_compact_return_window/evidence/main.py
```

## Roadmap

The proposition's proof is complete at author standing.
[[research/g0_cycles/phase_sensitive_cycle_counting/_index|The phase-sensitive cycle argument identifies the remaining
uniform exclusion problem and the scope of this result]].

The family exclusion concerns canonical residues modulo 2^N in the
integer height window. It does not say the positive rational orbit
coordinates themselves exceed B; those can lie below B while their
canonical residues lie outside the window.
