---
name: theory/models_computation/source_elimination/L5501_complementary_phase_macro
desc: "A changed companion closes an unbounded complementary earlier guard before source rank payment; its other exits retain the original threshold."
tags: []
sources: []
id: L5501
statement: "Put K=805175+1572864*j, X=(3^32*K+117065)/2^19, n=2^36*K-5 and R=n+1, with j>=0, and W=(OOE)^12 EOEO O^6 EOEOEOEEO. (i) If p=(243X-63)/16 is integral, p+1=2^h*w with h>=3 and w odd, and 3^(h+1)*w=5 modulo8, then rho(n)=R, rho(p)=p+1<R, and source W EOEO O^h EE and companion O^h EO meet at (3^(h+1)*w-1)/4, at clocks61+h and h+2. Every source rank through the meeting is at leastR; every h>=3 has infinitely many actual original lifts. (ii) Separately, let r>=14, H=3r and A=2r+2. If 3^8*X=2^(H+9)*v+885 for positive oddv and Y=3^A*v=155 modulo256, then v3(v)=1, m=2*3^(A-1)*v-1 has rank2^(A+1)*v/3<R, and T^(71+H)(n)=T^8(m)=(9Y+13)/128, again before any source rank belowR. The source word is W EOEO OOO EO (OEO)^r EEOEEEO and the companion word is OEOEEOEE. Every r>=14 has infinitely many actual original lifts. Both families have oddX and are outside L5500. The proof also gives the complete even-exit table and the ineligibility of the immediate reset3u at its unpaid h=3,e=2 interface(9u+2,u)."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5501_complementary_phase_macro

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5501_complementary_phase_macro/_proof|_proof]]: Original guards, a decreasing odd-run valuation, exact original-rank comparisons, and the unpaid outward interface.

[[theory/models_computation/source_elimination/L5501_complementary_phase_macro/evidence/_index|evidence/]]: Exact original lifts, symbolic rank inequalities, terminal words, complete even exits, unpaid complements and control cycles.

***

The [proof](_proof.md) and [exact evidence](evidence/_index.md) have author
standing only. The original rank induction H(R) resolves the displayed
terminal guards because the actual positive companion has rank belowR.
No unconditional termination theorem is asserted.

The [earlier-phase supplier](../../../../research/models_computation/recursive_source_guards/_preterminal_phase.md)
uses this macro on a complementary guard to
[[theory/models_computation/source_elimination/L5500_preterminal_phase_merger/_index|L5500's even-parameter family]].
The odd-run valuation decreases inside the first macro. A second,
variable-clock phase rule repairs an unbounded part of its even exit.
The remaining exits and
global fixed-original exhaustion remain open; the new companion is
always compared with the originalR.

## Roadmap

The stated complementary earlier-guard macro and variable-clock even-exit repair are closed at author standing (tier 0; no independent review or Lean formalization). Closing the remaining exits and global fixed-original exhaustion remains open.
