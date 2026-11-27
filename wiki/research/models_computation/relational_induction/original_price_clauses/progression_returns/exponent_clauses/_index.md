---
name: research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses
desc: "Original-priced exponent clauses, finite-phase obstructions, and native unbounded-run junctions with complete coverage still open."
created: 2026-10-29T15:57:23Z
updated: 2026-10-29T17:12:11Z
---

# research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses

[[research/models_computation/relational_induction/original_price_clauses/progression_returns/_index|..]]

[[research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/centered_returns|centered_returns]]: Asymmetric centered returns with an integer source-decrease trace, a finite-bank obstruction and total admission still open.

[[research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/cycle_lifts|cycle_lifts]]: Two parameterized original-priced closures obtained by lifting an unequal-clock seed through native canonical-cycle runs.

[[research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/evidence/_index|evidence/]]: Exact rational certificates, native exponent and centered-return witnesses, finite charge reductions and guarded asymmetric traces.

[[research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/finite_phase|finite_phase]]: Exact moment bounds and the equal-slope boundary exclude finite fixed-word covers at the first seven ladder phases.

[[research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/mersenne_junctions|mersenne_junctions]]: A uniform twelve-letter Mersenne junction and exact fixed-suffix charge obstructions, with larger-head payment still open.

***

Write T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x. E and O denote these letters with their actual parity guards. A word P has affine data (3^j,C_P,2^L), where j is its odd count and L its length. Every parameter below is an ordinary integer.

For (c,b0)=(35,40) or (19,278), take b=b0 modulo486, b>=b0, and set

    N=b+1,  theta=1024/729,
    n_b=(1024*2^b-1024-3c)/729=(512*2^N-1024-3c)/729,
    M_N=2^N-1,  S_N=3^N-1,
    T_I=2^(N-I)*3^I-1,  0<=I<=N.

The originals are positive integers. For c=35 and19, respectively, the native words F_a are OOOOEOOO and OOOOOEOO. Their data are (2187,9c+2048,256). Substitution gives

    n_b --F_a EE--> T_1 --O^(N-1)--> S_N,
    M_N ------------------O^N-----> S_N.

The first path takes N+9 steps. Integer start and integer formal endpoint force all intermediate native guards: a wrong parity introduces a denominator2 that subsequent odd-numerator affine steps cannot cancel. The displayed paths therefore prove convergence equivalence between n_b and M_N; they do not make M_N an affordable induction call.

A useful actual smaller original is p=M_(N-1). Its price is always measured against n_b:

    n_b-p=[295*(2^(N-1)-1)-3c]/729>0.

It need not equal the genuine top-bit head. A native co-orbit certificate with p closes n_b by ordinary strong induction. Later values of either trajectory may exceed n_b and are never repriced.

## Argument and standing

The [original-conditioned construction](../_index.md) seeks finite co-orbit certificates with smaller originals for every positive input. Its unrestricted semantic coverage is equivalent to Collatz. A chosen recursive grammar additionally needs a sound trace through its nonclosing transitions.

The [finite-phase analysis](finite_phase.md) proves that a finite set of fixed incoming words at T_0 through T_6 cannot cover either residual family. It includes counterexamples to stronger candidate moment estimates, a replacement exact bound and the equality-slope boundary. This restriction does not exclude moving targets, infinitely many parameterized clauses or ordinary finite certificates.

The [Mersenne junction analysis](mersenne_junctions.md) closes N=423 modulo1024 at the original price, classifies fixed-suffix charge obstructions at527, and reduces a larger-exponent repair to four odd roots with an unresolved incoming payment problem. The [cycle-lift construction](cycle_lifts.md) gives two parameterized closing families near527 by unbounded native OE runs followed by fixed junctions. These are genuine infinite families, not complete coverage of either residual class.

The [centered-return construction](centered_returns.md) retains these actual originals and their paid heads while admitting rational displacement ratios and independent suffix clocks. It gives four source-realized decreasing returns, an eight-return prescribed trace and a well-founded trace implication for finite source-decreasing macros. A finite bank of pure-power centered returns cannot cover the lifted source family; the asymmetric returns escape that restriction. Total admission of a finite closing or decreasing macro remains open. A contracting cycle centered at 1 also exists under 5x+1, so its existence alone cannot distinguish the target map from the controls.

**Current verification record.** The displayed proofs and finite arithmetic checks are author-recorded. No independent review, formal construction, whole-conjecture proof or strict-weakening warrant is asserted. The auxiliary families are C-implied; their reverse implication and strictness are unproved. No implication to a distinct recognized open problem is known.

**Open links.** The complements of the explicit exponent guards, q>=4 endpoint relations, other q=2,3 guards, s=1,2 departures and histories outside the original progressions remain without a total constructor. The centered policy has a sound conditional rank but lacks total macro admission; no global decreasing rank covers unrestricted head replacement and source-only advancement. The ordinary GE_bin, E3 and E11 exclusions remain separate open duties. A finite census, a profinite complement or a local run counter does not close these links.

The [executable evidence](evidence/_index.md) recomputes the exact rational bounds, finite charge obstruction, native word witnesses, unbounded-run calibrations, centered-return census and prescribed asymmetric trace, and control failures. Its entry point is evidence/main.py. Replaying it supports only its stated arithmetic domain and the accompanying reductions.
