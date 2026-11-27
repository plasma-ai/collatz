---
name: theory/models_computation/source_elimination/L5495_signed_forward_macros
desc: "Complete forward power-pair folds, unbounded next-gap states, a positive-offset counterexample and an eligible exponent-increase repair."
tags: []
sources: []
id: L5495
statement: "For odd z and P=2^u3^v z+1, u>=1,v>=0, let d=floor(u/2). Advancing z by O and P by (OE)^d E when u is even, or (OE)^d OO when u is odd, gives P'=3^a z'+b with (a,b)=(v+d-1,(1-3^(v+d-1))/2) or (v+d+1,(7-3^(v+d+1))/2), respectively. These are literal positive words and protected checkpoints. On the L5493 original family, the initial pair (3^A-7,3^A-1) reaches S'=P'/9+1/9 after eight simultaneous letters when A=19 mod128, before original-rank payment; thus negative offsets are not an invariant. When A=71 mod128, the source instead has a literal early merger with m_+=2*3^(A+1)-1 at original clocks B+63 and9, even though rho(m_+)=2^(A+2)>2^A; it remains below rho(p) and R. The L5494 h=2 neighbor exit with ell=1 has arbitrarily large exact even gap r on inhabited original guards, so the next folded exponent is unbounded even at fixed ell. On A=187 mod256 the unpaid checkpoint Z=(3^(A+3)+199)/512 admits no affine cylinder reset from any m_(A+d) to2^u Z+1 with u>=1; this excludes neither isolated meetings nor later source checkpoints. The same pair P=9Z-1 has exactly floor((v2(5Z-1)-1)/3) consecutive OEE/EEO returns with odd source endpoints; each lowers v2(5Z-1) by three, and its three terminal valuation modes have the explicit successor table in the proof."
status: proved
tier: 0
depends_on: [L5493, L5494]
created: 2026-10-27T07:53:00Z
updated: 2026-10-27T15:07:13Z
---

# theory/models_computation/source_elimination/L5495_signed_forward_macros

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5495_signed_forward_macros/_proof|_proof]]: Exact positive-power compression, original-source lifts of signed-offset failure, and a short changed-exponent merger on the fractional successor.

***

The [proof](_proof.md) supplies exact successors and a tested change
of eligible exponent. These are author-recorded results, with no claim
of global signed-state closure. The
[research continuation](../../../../research/models_computation/recursive_source_guards/_terminal_macros.md)
states the remaining return and coverage gaps.

## Roadmap

Neither restricting offsets to one sign nor bounding the next state by
the incoming odd-run length is valid. A selector may change its exponent
while retaining eligibility against the original rank; the displayed
repair proves that this allowance can produce an early merger.

[[theory/models_computation/source_elimination/L5500_preterminal_phase_merger/_index|The earlier-phase certificate covers every original of the terminal family]]
under H(R), at source clock 58. The local successor questions here
remain mathematical questions, but their closure is not required
to cover those original labels. General fixed-original exhaustion
is still open.
