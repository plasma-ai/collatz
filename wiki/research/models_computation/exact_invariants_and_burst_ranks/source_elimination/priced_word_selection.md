---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/priced_word_selection
title: "Priced word selection and unbalanced acquisition"
desc: "Complete finite decoding and exact edit obstructions leave source-dependent original-priced unbalanced merger acquisition open."
tags: []
sources: []
created: 2026-10-29T16:23:09Z
updated: 2026-10-29T16:23:09Z
---

# Priced word selection and unbalanced acquisition

***

The target is convergence of every positive integer under shortcut T.
A canonical rank is a positive even R not divisible by3, with head R-1.
The full supplier asks for a canonical Q<R and finite clocks t,l with
T^t(R-1)=T^l(Q-1), for every canonical R>2. The common value need not
be below R. The rank, rather than an intermediate state, pays the induction.

## End-to-end argument

1. **[GAP1 proved: representation.]** Strip an input's even run. If
   odd n has n+1=2^i*3^v*w, i>=1 and gcd(w,6)=1, then the canonical
   head 2^(i+v)*w-1 reaches n in v literal odd letters.
2. **[GAP2 proved: consumer and equivalence.]** The full supplier gives
   C by strong induction on R, beginning with R=2. Conversely C gives
   Q=2 and a meeting at1. Thus the unrestricted hardest link is
   C-equivalent, not known to be strictly weaker. Native prefix
   excision and complete numerical decoding are tools on that form.
3. **[GAP3 proved: complete interface.]** For any actual target x and
   a formal length-l word with b odd letters and shifted constant m,
   Q=(2^l(x+1)-m)/3^b. Requiring Q integral, even, 3-free and
   2<=Q<R is necessary and sufficient for a literal donor; a wrong
   binary division cannot be repaired later. The all-O case and every
   partial odd run are retained. [[theory/models_computation/source_elimination/L12713_counted_suffix_normal_form/_index|The counted normal form gives an exact sparse decoder and the full priced interval]].
4. **[GAP4 partial: paying domains.]**
   [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|The guarded exponential payer has complete original clocks and price]].
   The A=14 modulo2^34 retiming domain in L12713 and
   [[theory/models_computation/source_elimination/L12716_unbalanced_native_merger_cylinder/_index|the 59-to-1 unbalanced cylinder]]
   are additional sufficient domains. Their union is not proved to
   cover every original. [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_word_edits|The forward form of the native half-price identity]]
   can meet above the source's starting value, but must still pay its
   full incoming history when applied internally.
5. **[GAP5 exact failures after repairs: acquisition.]**
   [[theory/models_computation/source_elimination/L12714_balanced_word_edit_obstruction/_index|R28 refutes a universal balanced word-edit supplier at every clock]].
   Adding odd work with affine slope at most1 fails there as well.
   At the large source, the first native half-price application yields
   two valid local donors above its unchanged R. Unbalanced deletion
   repairs R28 on a native cylinder, but that cylinder misses the
   large source at its original and distinguished exit cuts. No
   source-dependent law forces an originally affordable edit.
6. **[GAP6 open: assembly.]** An unpaid original must acquire a donor,
   consume the same already covered companion's finite remaining
   clock, or switch to a strictly cheaper covered companion. Native
   admission alone supplies neither coverage nor a fresh clock.
   No theorem forces one fixed ordinary source out of the unpaid
   complement. Density,2-adic compactness, and changing finite
   realizers do not supply this step.

## The fixed source and the scope of the failed repairs

The exponential source uses

    D=3^23, C0=452462283127,
    N=181549864782+188286357654*j, A=2N/3+2,
    R=(2^(N+36)-C0)/D+1.

The actual prefix (OOE)^10 EOOO followed by (OOE)^(N/3) OO
reaches 3^A-10 at source clock N+36. Its distinguished parameter is

    j_star=1459496671757834122103436258709470307111638647474261862182822545006511862668855.

It has the L12433 payer Q=2^(A+63) at complete clocks N+1201 and
A+1228. A claim of all-clock nonpayment at that original is therefore
false. The finite source and donor words have649 and586 odd letters.

[[theory/models_computation/source_elimination/L12712_canonical_short_tail_rigidity/_index|The original-price rigidity bound extends the short-tail power decoder to every canonical donor]].
For A>=40H, any paying merger with both post-exit tails at most H
has a power donor, equal tail clocks and separate coefficient equality.
The complete1165-letter decoder gives22 representations at j_star,
and none at j_star+2^256 or j_star+2^1160. For every H there are
ordinary originals with an O^H exit shadow and no payer in that whole
tail box. This excludes bounded-tail template coverage, not growing
parametric words or earlier source cuts.

[[theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction/_index|The source719 refutes extending affine-zero power selection to all positive originals]].
Its canonical original is R320. It nevertheless has the literal
numerical merger T^2(319)=T^10(111)=719, with Q112<R320 and donor
word OOOOEOOEOO. This keeps nonpower donors, numerical cancellation
and unequal clocks in the full dictionary. L12434 also gives Q2 at1.
[[theory/models_computation/source_elimination/L12435_negative_exponent_ordinary_extraction/_index|Negative-exponent matching conditionally produces an ordinary donor after discarding its rational prelude]],
but supplies no matched representation; at this exponential family it
requires source exit clock greater than A.

[[theory/models_computation/source_elimination/L12717_pre_reserve_shadow_optimality/_index|The positive control shadow gives a complete pre-reserve inverse minimum]].
Its minimal continuation then stops unpaid, while other branches after
the reserve remain open. At fixed j_star the retained L11641/L11642
cut/excess exclusion is stronger; the uniform lower-count proof does
not extend that fixed-input range. A larger finite census is not the
missing source-conditioned selection theorem.

## Failure log and the next tool

| Proposed step | Exact failure | Repair still requiring a theorem |
| --- | --- | --- |
| Sign or size of the shifted constant supplies grammar membership | The native A8 value k1159 is outside the exact grammar at deadline13 | Use counted arithmetic admission and full price |
| Retiming's smaller deadline supports induction | Its required prefix k0 is larger, not the same residual | A well-founded quantity including count and numerical carry |
| Balanced edits eventually cover all originals | At27 the terminal charge differs from every smaller positive input | Delete source work or use a priced numerical carry |
| Add odd work with paid affine slope | At27 the charge forces deletion of at least29 odd steps | A source-conditioned unbalanced excision |
| A locally cheaper companion pays the original | Both donors at the first OOEE cut exceed original R | Pay the full incoming history |
| Pre-reserve nongreedy choices recover the height cost | The complete control-shadow minimum excludes them | Cross the reserve or choose another actual cut |
| A finite tail catalogue covers the exponential family | Ordinary originals have arbitrarily long unpaid tail boxes | A genuinely height-sensitive or unbounded operation |

The next required tool is a source-conditioned unbalanced prefix-excision
law preserving the native congruence and original-price inequality. The
59-to-1 cylinder is a complete first test of that interface; it is not
an acquisition theorem. The other viable interface is a source-specific
nonzero numerical-defect cancellation or an admitted negative-exponent
representation with L12435's price. No global decrease for these choices
is proved. The bare ordinary survivor exclusions for the three separate
block alphabets also remain open and are not implied by these finite
domains; [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_templates|the larger source-elimination sketch retains those distinct obligations]].

## Evidence and standing

All results here have author standing. The complete shared
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/priced_words/_index|priced-word evidence]] checks the finite
grammar, native witnesses, charge counterexample, symbolic original
prices and control cycles. Required assets are retained with that owner.
The exact all-clock and uniform conclusions use the stated proofs, not
extrapolation from the checks. No independent tier, strictly weaker
keystone, pillar or whole-C conclusion is claimed.
