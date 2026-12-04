---
name: theory/models_computation/ordered_phase_cover/L11029_separate_residue_counts/_proof
desc: A base-216 digit set with small separate residue counts and too many joint integer points.
tags: []
sources: []
created: 2026-10-29T13:17:22Z
updated: 2026-10-29T13:17:22Z
---

# theory/models_computation/ordered_phase_cover/L11029_separate_residue_counts/_proof

***

Let

    S_k={sum_(i=0..k-1) epsilon_i 6^(3i): epsilon_i in {0,1}},
    B_k=6^(3k).

Unique base-216 expansion gives |S_k|=2^k and S_k subset [0,B_k).
Modulo 2^M all terms with 3i>=M vanish; the residue depends on at
most min(k,ceil(M/3)) binary digits. Thus its residue count is at
most 2^ceil(M/3). The same argument modulo 3^n gives at most
2^ceil(n/3) ternary residues.

Nevertheless

    |S_k|/B_k^(1/16)=(2/6^(3/16))^k tends to infinity,

since 2^16>6^3. No fixed constant rescues the proposed sixteenth-root
bound from these separate count hypotheses. Translations preserve
the residue counts if a positive interval is desired; they do not
supply an original native anchor.

The shared checker reconstructs k=6 and all residue counts for
M,n=1,...,18. The proof for all k,M,n is the exact digit argument
above, not an extrapolation from that check. These are ordinary
integer sets, but not phases of one unit-input cyclic orbit. No
claim is made that they have the native coefficients or source
correlations, and no ordinary Collatz counterexample is supplied.
The proposition has author standing only.
