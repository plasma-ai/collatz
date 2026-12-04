---
name: theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing
title: "L10124: Two-sided phase packing for common-coast cycles"
desc: "Exact context residues give ordinary phase packing, finite representative exclusions and qualified period and complexity bounds."
tags: []
sources: []
id: "L10124"
statement: "Set K=1551848006402113504948370330097145984603738386486617026684794267558205, a=3^266, b=2^422, alpha=a/b and beta=3a/(2b). Consider positive cyclic itineraries of A(Z)=alpha*Z+K and B(Z)=beta*Z+K. For a chronological radius-j window s_(i-j),...,s_(i+j), with s_i=422 or 423 and r_i=s_i-156, every phase is in one residue class rho modulo Q_w=2^(1+sum_(h=0)^j s_(i+h))*3^(266+sum_(h=1)^j r_(i-h)). Put Qmin(j)=2^(422(j+1)+1)*3^(266(j+1)). A primitive ordinary cycle has at most p_w(2j+1) phases below Qmin(j), where p_w counts its distinct cyclic factors; a primitive rational cycle with common reduced denominator q has the bound q*p_w(2j+1). Every least representative at j=0,1,2,3 leaves the binary slice after exactly j+1 steps, so an ordinary cycle has minimum at least Qmin(3)>2^3375. With the published logarithm estimate retained in L328, every primitive ordinary cycle has period m>2^301 and some L with p_w(L)>3334L; in particular it has more than 1667 pairs of constant runs. The qualified real log-range is at least (2034/5)*log2(m)-3874/5. No exclusion of arbitrary switching is asserted."
status: "proved"
tier: 0
depends_on: ["L10120", "L328"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T16:22:37Z
---

# L10124: Two-sided phase packing for common-coast cycles

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/_proof|_proof]]: Exact context classes, ordinary phase counts, finite representatives and qualified period and complexity consequences.

[[theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/evidence/_index|evidence/]]: All contexts through radius three, exact packing constants, full carry identities and sign/multiplier/denominator controls.

***

The [proof](_proof.md) gives the argument with its exact domain.
The [executable evidence](evidence/_index.md) checks the stated finite
obligations and retains every compressed input it needs.

**Dependency roles.** The [[theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/_index|exact normal form]] supplies forced valuations, cyclic integrality and restoration of the physical source. Only the period, complexity and log-range conclusions consume the [[theory/g1_tower/L328_rhin87_effective_measure/_index|published logarithm estimate]], at its stated source qualification; its proof is not re-derived.

**Standing.** Author-recorded, tier 0. No independent examination or
formal verification is asserted. The finite checks do not substitute
for the written universal deductions.

## Roadmap

The stated result is established at this standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|complete ordinary closing problem]]
remains open outside the stated conclusions; this result does not settle
the shifted-gcd bound.
