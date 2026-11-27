---
name: theory/g0_cycles/L9057_complete_anchor_contraction
desc: "One complete source and a fixed smooth anchor give a finite exhaustive contraction decision."
tags: []
sources: []
id: L9057
statement: |
  Use T_w(x)=(3^K x+N(w))/2^A, with K=length(w) and A=sum(w).
  Let w be a positive-exponent word with D=2^A-3^K>0, rotated to
  its least cycle value m=N/D. Fix h=a/b in Z[1/6], in lowest terms
  with b>0 and h<m. There is a finite exhaustive decision for all
  same-cell positive literal target words obtained from
  phi(x)=h+alpha(x-h), 0<alpha<1, alpha in Z[1/6].
  Writing alpha=p*2^u*3^(-s) with p>=1 coprime to 6 and S=bN-aD,
  every candidate obeys s<=v_3(S), u>=u_min, where
  u_min=1-v_2(S) if a,b are odd and u_min=-v_2(S) otherwise.
  The proof's finite congruence enumeration and exact K-step trajectory
  test find precisely these targets. Each target has smaller minimum
  and gcd(N(t),D)=G*gcd(p,D/G), where G=gcd(N(w),D).
  Ordinary closure transfers in full.
  For binary w, any accepted target lowers primitive rank (A-K,b_w,m)
  when the construction uses one primitive source turn.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:21:05Z
---

# theory/g0_cycles/L9057_complete_anchor_contraction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9057_complete_anchor_contraction/_proof|_proof]]: One complete source and a fixed smooth anchor give a finite exhaustive contraction decision.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is the
mathematical warrant; the exact executable checks are author evidence,
not independent verification.

The [[research/g0_cycles/recursive_denominator_targets/cyclic_anchors/_index|cyclic-anchor account]]
explains this claim's role in the complete ordinary-source supplier sketch
and preserves the failed stronger inferences. It does not settle the
arbitrary binary or nonbinary supplier.

**How to verify.** Read the proof and run the command in the
[[research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence/_index|shared evidence account]],
which states the exact finite coverage and its limitations.

## Roadmap

The stated result is complete at author standing. The research account names
the additional source-selection hypotheses needed for a uniform supplier.
