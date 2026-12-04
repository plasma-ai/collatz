---
name: research/models_computation/annular_gluing/coupled_payment
title: "Coupled original-anchor payment"
desc: "One-original reserves, a stopped falling-tail extension, binary clock obligations and exact real-window reductions with uniform escape still open."
tags: []
sources: []
created: 2026-10-28T02:33:48Z
updated: 2026-12-04T03:10:46Z
---

# Coupled original-anchor payment

[[research/models_computation/annular_gluing/_index|..]]

[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/_index|binary_integer_clock/]]: Exact native source minima, local digit-bank obstructions and a conditional stopped bank; uniform source-height separation remains open.

[[research/models_computation/annular_gluing/coupled_payment/continuation_clock|continuation_clock]]: A mixed bank extends once through a falling tail and one rise; exact renewal failures and a binary expanding language identify the remaining integer clock.

[[research/models_computation/annular_gluing/coupled_payment/diagnostics|diagnostics]]: Exact failures of fixed-window, clock-price, rounding and reset payments, with their valid bounds and the remaining net-solvency question.

[[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence/]]: Exact executable checks of integral exchanges, finite solvency, prefix families, carry words, counterexamples and native cycles.

[[research/models_computation/annular_gluing/coupled_payment/mixed_motifs|mixed_motifs]]: A coupled reserve through the first mixed-language exit, exact comparison failures, a finite source theorem and the remaining uniform lattice construction.

[[research/models_computation/annular_gluing/coupled_payment/original_bank/_index|original_bank/]]: A whole conditional termination sketch, exact unit prices, comparison-module and root guards, bounded-height obstructions, and the unresolved original-source payment.

[[research/models_computation/annular_gluing/coupled_payment/real_windows|real_windows]]: Exact digit and rational-multiplication windows, finite positive survivors, correlated boundary failures and a full-period minimum formulation of the open exclusion.

[[research/models_computation/annular_gluing/coupled_payment/return_interactions|return_interactions]]: Quadratic repeated-word payment, a conditional cubic whole-orbit sketch, the finite all-original horizon and the unbounded carry-defect gap.

[[research/models_computation/annular_gluing/coupled_payment/stopped_payment|stopped_payment]]: Exact minimality within the net-reserve class, endpoint-safe certificates, finite-core liabilities and the unpaid repeated-renewal margin.

[[research/models_computation/annular_gluing/coupled_payment/structured_payment|structured_payment]]: Parameterized finite-excursion payments, a horizon-independent expanding-body carry bound, and exact open source-clock and overlap obligations.

***

## Target and conditional sketch

The [[research/models_computation/annular_gluing/coupled_payment/original_bank/_index|original-bank construction]]
develops the complete conditional sketch with sufficient unit prices,
comparison-module structure, root-sensitive orientation and weighted source
prices. It preserves the open global solvency and arbitrary-renewal inputs.

The target is that every positive integer reaches 1. Keep one actual
positive odd original m, its odd orbit n_t, cumulative valuation A_t,
carry C_t, and D_t=2^A_t-C_t-3^t. Write j(n)=floor(log2 n),
x_t=2^A_t/3^t, S_t=x_t*n_t and G_t=t+8(j(n_t)-j(m)).

1. **Proved:** the coupled actual and comparison forms determine native
   compatibility. A positive odd center has source mass M=m+c_0 with
   2^(A_t+1) dividing M. Pair resultants do not add independent income.
2. **Proved conditionally:**
   [[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]]
   lifts integers H_t>=S_t+x_t with unit-paid decrements to compatible
   centers and nonnegative integer liabilities. An exchange changes
   gross mass and liability equally.
3. **[GAP 1]:** supply such a reserve at every actual prefix from one
   finite original-dependent initial bank. The 10m proposal
   [[theory/models_computation/annular_gluing/L9285_uniform_original_solvency/_index|L9285]]
   remains open. The cubic proposal
   [[theory/models_computation/annular_gluing/L9289_censored_cubic_price/_index|CCP]]
   is another explicit supplier, also open.
4. **Proved conditionally:** V=8j+H decreases by at least one. The
   nonnegative finite-chart reserve P(V)-beta, with
   P(v)=v+2^(floor(v/8)+1)-2, pays each signed debit once.
5. **Proved conditionally:** all funded prefixes obey
   t+8j(n_t)<B(m)=8j(m)+H_0. This includes censored paths, unfinished
   climbs, cycles and terminal endpoints under the same funding premise;
   finite B also bounds raw terminal liabilities. It forces termination.

Existence of some finite all-prefix bank is C-equivalent. This is a
scope statement, not a proof that coupled arithmetic cannot supply it.
Neither explicit quantitative proposal is claimed as a weaker keystone.

## Paid domains and exact failures

[[theory/models_computation/annular_gluing/L9284_paid_prefix_families/_index|L9284]]
pays specified initial families from 10m. The
[[theory/models_computation/annular_gluing/L9291_stopped_core_payment/_index|stopped-minimum and core-tail certificates]]
also pay smaller endpoints and complete finite tails with the actual
scale carried; arbitrary renewal remains open. Their exact formula,
minimal-bank domain and renewal counterexamples are retained in
[[research/models_computation/annular_gluing/coupled_payment/stopped_payment|the stopped-payment analysis]].

[[theory/models_computation/annular_gluing/L9287_quadratic_repeated_returns/_index|The quadratic interaction]]
pays arbitrary finite switches between qualifying repeated mildly
contracting periods from one m^2 bank. Fresh quadratic transport fails
at 63 to 61. The
[[theory/models_computation/annular_gluing/L9288_cubic_excursion_consumer/_index|cubic consumer]]
pays complete finite first-descent excursions conditional on their cubic
price, using one 4m^3 bank. These are substantive restricted consumers;
none asserts arbitrary orbit coverage.

The [[research/models_computation/annular_gluing/coupled_payment/return_interactions|interaction sketch]]
states the full conditional cubic argument, its 2965-step all-original
horizon, the precise failed majorant at 2966, and the unbounded
original-compatible carry-defect gap. Maximal-carry and single-defect
families pass exact first tests at the failed majorants. They are
separate original families, not composable CRT sources.

The [[research/models_computation/annular_gluing/coupled_payment/diagnostics|payment diagnostics]]
retain the false fixed-window bank, failed clock price, both rounding
orientations and nominal-reset failure. Bounded octal digit stripping
also fails; its exact coupled carry repair is unproved as a termination
mechanism. The evidence page separates finite tests, parameterized
proofs and open extensions.

## Integrality and controls

All successive payments belong to one actual positive odd original.
The native 3n-1 cycles through 5 and 17 and 5n+1 cycles through 13 and
17 exhaust finite-bank rules despite their nonzero final defects.
A native 3n+1 positive rational cycle also defeats CCP. These controls
show where integer-source separation is essential. No native-five
skip-free assumption, independent center extrema, or rational-shadow
substitution is used.

## Structured expanding supply

The [[research/models_computation/annular_gluing/coupled_payment/structured_payment|structured-payment sketch]] retains the full conditional C argument with its finite and censored gaps separated. L9295 gives the corrected original-dependent horizon; L9296 proves simple excursion prices; L9297 supplies a repeated-run integer clock; L9298 packs carries over any finite expanding body; L9299 proves WC and CP for at most five expanding runs followed by a falling tail. All are author-recorded at their stated scope. General WC (L9300) and the fresh-body clock GSC3 (L9301) remain open. The coefficient-overlap witness at 27 identifies the additional cost after falling interruptions; no original bank is replenished there.

## Mixed motifs and exact source reconstruction

The [[research/models_computation/annular_gluing/coupled_payment/mixed_motifs|mixed-motif construction]] uses arbitrary concatenations of 12 and 1122, retaining one original through arbitrarily many falling interruptions. L9304 proves a joint reserve through the first incompatible native edge conditional on the source clock MC2 (L9302). L9305 supplies that premise on all words of weight at most 84 and on all initial mixed words from p+5<2^84. L9303 proves the signed reconstruction rule and shows that the proposed uniform short-vector supplier is equivalent to MC2, not already a weaker solved step. The explicit zero-source exception, failed bounded-comparison window and tested repairs identify the next arithmetic input. Arbitrary continuation beyond the priced exit remains open.

The [[research/models_computation/annular_gluing/coupled_payment/continuation_clock|continuation clock argument]]
extends one enlarged original bank through a falling tail and one rise
(L9306), retains the actual renewal counterexample (L9311), and separates
bounded binary-block mass and positive variation (L9307) from the open
integer exclusion GE_bin (L9568). Fixed affine coupled payment fails on
native finite realizers (L9312); nonlinear and source-dependent suppliers
remain outside that refutation.

The [[research/models_computation/annular_gluing/coupled_payment/real_windows|real-window construction]]
derives one positive-real survivor from any infinite native mixed word
(L9309). Its explicit exclusion ZQ3 (L9310) remains open. Exact finite
arithmetic periods and correlated boundary tests identify a missing
original-height estimate rather than a whole-orbit payment theorem.

The [[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/_index|binary integer-clock construction]]
gives an exact signed dictionary, finite native source-height minima
through 41 signed steps (L9314), and rational refutations of three fixed
digit banks (L9315). A binary-prefix bank and one continuation are proved
conditional on uniform GH (L9316). GH itself (L9313), GE_bin and payment
of arbitrary later continuations remain open.
