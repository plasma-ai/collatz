---
name: research/spine_potential/paid_excursion/repetition_limits
desc: "Complete original-source repetition tolls exclude structured codes but do not follow from drift or computability."
tags: []
sources: []
created: 2026-10-28T04:56:08Z
updated: 2026-10-28T04:56:08Z
---

# research/spine_potential/paid_excursion/repetition_limits

***

[[theory/spine_potential/paid_excursion/L8997_original_source_repetition_toll/_index|The exact repetition theorem]]
charges a literal prefix U V^r at the original source using

    R=(P_V-Q_V)(P_U*m+B_U)+Q_U*B_V,
    2^(|U|+r|V|) divides R,
    0<R<P_(UV)*m+B_(UV).

All prefix, endpoint and admission terms are present. On a hypothetical
survivor with finite Gamma_infinity it gives

    (r-1)|V| log 2-log(lambda_(|U|+|V|)) < log Gamma_infinity.

This restricts repetitions, but has the wrong direction for an upper
bound on lambda by itself. Its useful structured consequence is explicit:
the Thue-Morse choice of blocks 1101 and 1110 cannot be the parity code
of any rational 2-adic source. A positive ordinary source can agree
with that code for only O(log m) letters, with the constant in L8997.
The proof uses 4096/729>1; native five gives 4096/15625<1 instead.

The word-level fact that positive drift need not produce triples of
identical aligned blocks remains true. Thue-Morse has no such triple,
since its choices at positions 2j,2j+1 are opposite. Its first 128
letters have the exact positive finite realizer
123897609902684650568643527987361741467 and endpoint
2316668729715611081618325874610766105324755587. These are finite
moving realizers; the theorem excludes a single rational source for
the infinite word.

The stronger extension from a short description and positive drift to
unbounded repetition payment is also false without the ordinary-source
arithmetic. [[theory/spine_potential/paid_excursion/L8998_computable_repetition_price_avoidance/_index|The avoiding-code construction]]
gives one computable native 2-adic code with coefficient (27/16)^n
at block n and bounded lower prices from *all* repeated prefixes, at
every bit offset. Its source is not asserted ordinary positive.
The exact finite witness contains 4096 letters, has a 4094-bit least
positive realizer, and avoids every tested forbidden repetition.

These statements leave a specific gap. Repetition-based numerical
prices do not enforce a growing cost on all high-growth native words;
the simultaneous original integer congruences may contain additional
information. Neither ordinary-source feasibility nor impossibility of
that avoiding code has been established. The
[[research/spine_potential/paid_excursion/source_budget|calibrated suppliers]] remain open, and no theorem
against every nonlocal certificate is inferred.
