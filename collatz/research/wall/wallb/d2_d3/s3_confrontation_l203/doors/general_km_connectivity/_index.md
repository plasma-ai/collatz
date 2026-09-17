---
name: research/wall/wallb/d2_d3/s3_confrontation_l203/doors/general_km_connectivity
desc: |
  The pure-gamma closure (b3) is complete on the committed digraph
  grid (K in {2, 4, 8}, m in {0, 2, 4}, q = 3), where the 2^(m+K)
  enumeration is the proof. Extending complete closure to general
  (K, m) needs strong connectivity of the K-window transition
  digraph on Z/2^m in general — unclaimed here.
tags: []
sources: []
status: open
created: 2026-07-24T03:58:00Z
updated: 2026-09-17T13:24:44Z
---

# research/wall/wallb/d2_d3/s3_confrontation_l203/doors/general_km_connectivity

[[research/wall/wallb/d2_d3/s3_confrontation_l203/doors/_index|..]]

***

Open — a scope boundary of the pure-gamma leg, not a gap in the
verdict: fence G2 states the claim exactly at the committed grid.

**The approach.** The pure-gamma cycle kill (b3) needs one realized
cycle through each above-level residue. On the committed grid the
complete 2^(m+K) enumeration establishes strong connectivity
directly — every residue reaches every other, so every above-level
residue lies on a cycle and the closure is total for those
templates. For general (K, m) the same argument wants strong
connectivity of the realized K-window transition digraph on Z/2^m,
which is a statement about the 2-adic mixing of T-words; a
prose-level form of it exists in the fixed-template chapter (L167's
annex material), and nothing in this claim relies on it.

**The recorded route.** The mixing statement the approach names
already stands theorem-grade in this lane, as
[[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|L199's window
bijection (class mod 2^(k+d) = length-k parity word plus endpoint
congruence mod 2^d, bijectively)]]. Instantiate (k, d) = (K, m): for
K >= m each vertex a mod 2^m admits 2^(K-m) parity words consistent
with a, and for each such word the bijection realizes every endpoint
class b mod 2^m from exactly one full residue class mod 2^(m+K)
inside a — so the K-window transition digraph on Z/2^m would be
COMPLETE, not merely strongly connected, each edge realized by a full
residue class mod 2^(m+K) and hence above every n0 (the same per-edge
realization the committed enumeration certifies cell by cell); for
K < m, ceil(m/K) composed windows via the bijection at word length jK
give every ordered pair a path, i.e. strong connectivity. The same
object stands cross-area under two other names —
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118's class-to-word
bijection, whose joint local system is exactly one parity cylinder
with every profile realized at every scale]] and
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30's level-k
Terras bijection (clause (ii))]] — though only L199's form carries
the endpoint congruence the completeness argument reads. A route, not
a closure: the door closes only by a pose that writes the
instantiation down against this claim's digraph definition, with its
own evidence.

**What would close it.** Either a proof of strong connectivity for
all K >= 2, m >= 0 (then (b3) closes at every template), or a
per-template enumeration on demand — the digraph is computable for
any fixed (K, m) by the same complete enumeration, so any concrete
template can be closed mechanically; only the ALL-(K, m) statement
is open. Until then the pure-gamma verdict transfers to a new
template only by re-running the enumeration there.
