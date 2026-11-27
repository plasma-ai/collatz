---
name: theory/models_computation/L8001_matched_family_renewal_obstruction
title: "L8001: matched-family renewal obstruction"
desc: "A decoded same-type neighbor loses the next native branch domain, even when family widths match."
tags: []
sources: []
id: L8001
statement: "Let x_0 start a positive native 3x+1 rational cycle with odd denominators and word a_1,...,a_n, n>=2, E=sum a_i, D=2^E-3^n>0, q=E-a_n, and v=v2(x_0+1)<q. Suppose y=(x_0+1)/2^v starts a positive native cycle of the same n,E with word a'_1,...,a'_n, and d=a'_n-a_n-v>=0. Then d is positive and odd. For beta>E with s=(2^beta-1)/D an integer, put s_star=(3^n s-1)/2^E. After the native branch W=(a_1,...,a_(n-2),a_(n-1)+a_n,v), the parameter in the decoded cycle's family is p=2^d s_star, which is even and has Dp+1 odd. Thus it fails the next overlong branch domain. Its next n native odd steps have word (a'_1,...,a'_(n-1),d), with endpoint 2^(a_n+v)y+3^n s_star. Rephasing during those first n-1 steps, or repeating the decoded presentation two or more times, requires a nonintegral family parameter. These assertions apply in particular to ordinary integer source cycles; they do not exclude a different adaptive branch or a direct smaller-cycle decoder."
status: proved
tier: 0
depends_on: [L8000]
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:56:05Z
---

# L8001: matched-family renewal obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8001_matched_family_renewal_obstruction/_proof|_proof]]: Mod-three restrictions, the changed final exponent and failed rephasing.

***

**Dependency role.** [[theory/models_computation/L8000_native_binary_neighbor_branch/_index|L8000 supplies the first native word and parameter formula]].
Its proof uses only parity and exact rational arithmetic, so the same formula
holds for the odd-denominator rational cycles specified here; the proof below
states how integrality of the parameters is retained.

**Standing.** Author-recorded tier 0, with a complete
[[theory/models_computation/L8001_matched_family_renewal_obstruction/_proof|proof of the scoped renewal failure]].
No independent or formal verification is asserted.

## Verification

Read the proof and run from the repository root:

    uv run --no-sync python wiki/research/models_computation/native_seam_return/evidence/main.py

Two rational coefficient-three matched-width witnesses test the stated domain.
An additional ordinary integer production-five control shows why a finite
descent cannot be consumed as a coefficient-independent renewal theorem.

## Roadmap

No author-proof obligation remains for the statement. The equality case
beta=E and changed-type repairs have narrower qualifications, recorded in
[[research/models_computation/native_seam_return/renewal_repairs|the domain-repair analysis]].
The result leaves integer cycle exclusion open.
