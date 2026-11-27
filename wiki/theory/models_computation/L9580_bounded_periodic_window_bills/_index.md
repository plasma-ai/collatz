---
name: theory/models_computation/L9580_bounded_periodic_window_bills
desc: "Original-source periodic-window divisibility bills are bounded on almost every fair binary code."
tags: []
sources: []
id: L9580
statement: |
  Fix coprime integers p>q>=2 and an integer d>=0. For a finite
  binary word W define C_W by q^|W| g_|W|=p^|W| g+C_W under
  qg'=pg+d+epsilon. For every repeated window U V^N of an infinite
  binary code, with u=|U|>=0, ell=|V|>=1 and N>=1, put
  B(U,V,N)=[q^u(q^(N ell)-C_V)-(p^ell-q^ell)C_U]
              /[(p^ell-q^ell)p^u].
  For a fair independent binary code, sup B(U,V,N) is finite almost
  surely. More quantitatively, for any integer a with (p/q)^a>q and
  K>=1, a set of codes of probability at least
  1-a(2K+6)2^(-K) has every bill at most [p/(p-q)]q^K.
  Every code in this set defined by repetition avoidance is not
  eventually periodic. This is a statement about formal codes only.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:56:33Z
updated: 2026-10-28T23:07:01Z
---

# theory/models_computation/L9580_bounded_periodic_window_bills

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9580_bounded_periodic_window_bills/_proof|_proof]]: Original-source periodic-window divisibility bills are bounded on almost every fair binary code.

***

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md); there is no independent verification or Lean proof.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/endpoint_ancestry|The endpoint-ancestry sketch]] explains the
certificate class and the unresolved original-integer exclusion.
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/evidence/_index|Exact executable evidence]] reconstructs the
finite witnesses and checks their original source guards. Finite checks
do not establish the all-scale conclusion; the written proof does.

## Roadmap

The stated result is closed at author standing. It does not settle any
of the three native exclusions or the full boundedness target.
