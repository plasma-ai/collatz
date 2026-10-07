---
name: research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger/obstruction_form
desc: |
  The exact shrinking-target formulation of adaptive pin deficits and the
  deterministic rigidity obligation left open by bounded searches.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T21:29:09Z
---

# research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger/obstruction_form

***

Tier-0 lead note; no tail theorem is claimed.

At a fixed schedule prefix let \(M=3^O\),
\[
q=(C_N+2^N)2^{-N}\pmod M.
\]
As the next depth \(d\) varies, the pin is exactly
\[
p_d=q\,2^{-d}\pmod M.
\]
Thus the bit-length event used by the probe,
\[
\operatorname{bitlen}(M)-\operatorname{bitlen}(p_d)\ge k,
\]
is **exactly** the event that the finite orbit of multiplication by
\(2^{-1}\) modulo \(3^O\) hits
\[
\{1,\ldots,2^{\operatorname{bitlen}(M)-k}-1\}
\]
during the admissible H1 interval
\[
d\in[d_{\rm prev}+1,\lfloor(5d_{\rm prev}+2)/3\rfloor].
\]
The target interval occupies between \(2^{-k}-2^{-\operatorname{bitlen}(M)}\)
and \(2^{-(k-1)}\) of the complete residue range.  After the block (gap
\(g=1\), the route's face), however, both \(O\) and \(q\) lift adaptively by
\[
O^+=O+d,\qquad N^+=N+d+1,\qquad
C^+=3^d C+2^N(3^d-2^d).
\]
Consequently an eight-hit enemy (a deficit of at least 32 bits at eight
consecutive anchors, the searches' pre-registered threshold) is a
shrinking-target problem for this
**non-stationary exact cocycle**, not eight independent samples and not a
single fixed-modulus equidistribution problem.

The two executed searches inspected 901,632 adaptive transitions and saw
maximum bit deficit 19.  The numerical coincidence
\(\lfloor\log_2(901632)\rfloor=19\) is only an extreme-value heuristic; it is
not used as a bound.  It explains why another polynomial-size blind search
has low value.  The next mathematical increment should instead control the
short admissible segment of the \(2^{-1}\)-orbit **uniformly under the lift
recurrence above**, or exhibit a lift invariant that makes repeated visits
possible.  This is the precise deterministic rigidity obligation left by the
failed falsification hunt.
