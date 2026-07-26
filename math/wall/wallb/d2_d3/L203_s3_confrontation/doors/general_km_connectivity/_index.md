---
name: wall/wallb/d2_d3/L203_s3_confrontation/doors/general_km_connectivity
desc: |
  The pure-gamma closure (b3) is complete on the committed digraph
  grid (K in {2, 4, 8}, m in {0, 2, 4}, q = 3), where the 2^(m+K)
  enumeration is the proof. Extending complete closure to general
  (K, m) needs strong connectivity of the K-window transition
  digraph on Z/2^m in general — unclaimed here.
status: open
created: 2026-07-24T03:58:00Z
updated: 2026-07-24T04:00:12Z
---

# wall/wallb/d2_d3/L203_s3_confrontation/doors/general_km_connectivity

[[wall/wallb/d2_d3/L203_s3_confrontation/doors/_index|..]]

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
prose-level form of it exists in the fixed-template estate (L167's
annex material), and nothing in this claim relies on it.

**What would close it.** Either a proof of strong connectivity for
all K >= 2, m >= 0 (then (b3) closes at every template), or a
per-template enumeration on demand — the digraph is computable for
any fixed (K, m) by the same complete enumeration, so any concrete
template can be closed mechanically; only the ALL-(K, m) statement
is open. Until then the pure-gamma verdict transfers to a new
template only by re-running the enumeration there.
