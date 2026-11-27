---
name: theory/models_computation/L11238_adjacent_convergent_tower_price
title: "Adjacent convergents pay restricted tower delays"
desc: "A monomial cross determinant and the real integer gap select a useful original-source form, including the full degree jump and affine content."
tags: []
sources: []
id: "L11238"
statement: "Put p=243, q=128, alpha=log2(p/q), and mu(a)=(a,-a) on signs. No infinite path of positive ordinary integers satisfying q*t_(j+1)=p*t_j-(17+eta_j)/2 with eta_j in {-1,1} can, for a fixed real gamma with 0<=gamma<2*(7-alpha), admit decompositions eta=X_i mu^i(y_i) of its entire infinite sign word at unbounded levels i, with m_i=length(X_i), K_i=2^i and m_i/K_i<=2^(gamma*K_i). More quantitatively, at any such decomposition with K>=64 and m/K<=2^(111*K/10), the same fixed original x=36*t_0-5 satisfies log2(x+1)>=(K/16-5/2)*ceil(2*m/K+2)+37*K/40-13. The affine forms used in this bound retain both polynomial degrees, every prefix coefficient, the actual nonunit terminal endpoint, the original chart and the entire primitive content."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:59:14Z
---

# Adjacent convergents pay restricted tower delays

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11238_adjacent_convergent_tower_price/_proof|_proof]]: Exact contact and determinant normalization, a paid degree-jump alternative, and an effective restricted tower-delay bound.

[[theory/models_computation/L11238_adjacent_convergent_tower_price/evidence/_index|evidence/]]: Four complete sign prefixes test contacts and large degree jumps; 42 transported forms retain all ordinary endpoints, denominators and primitive contents.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) rederives
the needed formal continued-fraction normalization, coefficient bound,
source transport and useful-pair selection. The
[finite evidence](evidence/_index.md) checks the exact algebra and full
original-source prices. No independent examination or Lean proof is held.

A useful preceding convergent pays a large next-degree jump through its
contact. If the preceding form instead vanishes, the distance between
the real sign-series interval and every ordinary integer bounds that
jump; the adjacent cross determinant makes the next form useful. Thus
the construction does not silently assume a nonzero denominator is a
nonzero source value, or choose an unpriced next convergent.

The strict sufficient exponent is 2*(7-alpha)=28-10log2(3).
This is a range proved for this construction, not a necessary tower
thickness or an upper limit on actual convergent gains.

The related construction in
[[theory/models_computation/L11235_bounded_prefix_thue_tower_exclusion/_index|L11235 uses bounded rectangular pairs and a real-root guard]].
That is context rather than a premise: the present proof is self-contained.
Both belong to
[[research/models_computation/source_arithmetic_tools/logarithms/_index|the fixed-source separation sketch with its remaining native acquisition and height obligations]].

**How to verify.** From the repository root run
`uv run --no-sync python wiki/theory/models_computation/L11238_adjacent_convergent_tower_price/evidence/main.py`.

## Roadmap

The stated restricted tower theorem has no open proof obligation at
author standing. Applying it to arbitrary native GE paths still requires
the actual infinite decompositions with the stated paid delay, or a
separate useful-form construction. Long finite substituted blocks alone
do not supply the contacts used here. The independent full selected-tuple
estimate, the other native languages and universal occurrence remain open.
