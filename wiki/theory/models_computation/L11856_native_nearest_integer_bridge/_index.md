---
name: theory/models_computation/L11856_native_nearest_integer_bridge
desc: "A two-digit integer recurrence is equivalent to a nearest-integer avoidance band with one invariant residue; at 9/8 that residue restriction disappears."
tags: []
sources: []
id: L11856
statement: |
  Let p>q>=2 be coprime integers, d=p-q, and 0<=c<d an integer.
  There exists an infinite sequence of positive integers g_n and digits
  epsilon_n in {0,1} satisfying q*g_(n+1)=p*g_n+c+epsilon_n if and
  only if there exists eta>0 with ||eta*(p/q)^n||<1/p for every n>=0
  whose nearest integers K_n and errors delta_n=eta*(p/q)^n-K_n
  satisfy q*K_0-1_(delta_0<0) congruent to c modulo d. For every
  eta in this band all errors are nonzero, the residue
  q*K_n-1_(delta_n<0) modulo d is independent of n, and the recovered
  g_n=(q*K_n-1_(delta_n<0)-c)/d are positive integers after a finite
  shift. The same set of positive eta is obtained using <=1/p in
  place of <1/p at every n.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:35:00Z
updated: 2026-10-29T05:35:35Z
---

# theory/models_computation/L11856_native_nearest_integer_bridge

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11856_native_nearest_integer_bridge/_proof|_proof]]: Exact signed-error recurrence, invariant residue and positive-source reconstruction for the nearest-integer bridge.

[[theory/models_computation/L11856_native_nearest_integer_bridge/evidence/_index|evidence/]]: Exact finite original-source replays of the nearest-integer bridge, its residue selectors and endpoint exceptions.

***

**Standing.** Author-recorded elementary proof and exact finite checks.
No independent verification, native exclusion or boundedness proof is
asserted. The proof uses the integrality of nearest integers to an actual
geometric progression; bounded formal error sequences alone do not suffice.

Here ||x|| is distance to the nearest integer. Since p>=3 the nearest
integer in the stated band is unique. The finite shift in the reverse
direction retains the same progression and its invariant residue.

At (p,q,c)=(9,8,0), d=1, so the residue condition is empty. Through the
native 110/101 normalization Y=2g-5, this identifies
[[theory/models_computation/L9577_native_nine_eighths_exclusion/_index|E_9's open exclusion]]
with emptiness of the positive real band ||eta*(9/8)^n||<1/9 for all n.
At (2187,2048,0) the retained selector is 0 modulo 139. At
(243,128,106) it is 106 modulo 115. The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/further_grammars|native grammar dictionaries]]
identify these two recurrences; their selectors cannot be dropped.

These are nearest-integer bands, not the one-sided Z-number band in the
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/z_number_bridge|separate Z-number transfer]].
The [[research/record_depth_duality/escaping_images/record_clocks/_index|complete record-clock consumer]]
still requires depth and matching FAST inputs. Excluding this one native
grammar would not supply either input for arbitrary positive orbits.

## Roadmap

The equivalence is proved below. Emptiness of the selected real bands,
and consequently the three native exclusions, remains open here.

Run `uv run --no-sync python wiki/theory/models_computation/L11856_native_nearest_integer_bridge/evidence/main.py`
for the finite checks; their scope and limitations are stated with the evidence.
