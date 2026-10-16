---
name: bloom_2026_erdos_problem_251_discussion
title: "Bloom (2026): Erdős Problem #251, its discussion and proof claims"
desc: |
  Dated record of the public web page asking whether sum p_n/2^n is
  irrational, with its discussion, proof claims and history as read on
  2026-09-17; proves Tao's identity reducing it to the dyadic series of prime
  gaps. Context for the gf family's integer series and window transforms
  (L172, L180), the entropy-decrement lead and the L71 no-go.
tags: []
sources: []
license:
  discussion_20260917.html.gz: unstated
  history_20260917.html.gz: unstated
  problem_20260917.html.gz: unstated
  proof_claims_20260917.html.gz: unstated
created: 2026-09-17T07:45:00Z
updated: 2026-10-16T00:44:01Z
---

# Bloom (2026): Erdős Problem #251, its discussion and proof claims

[[_index|..]]

[[bloom_2026_erdos_problem_251_discussion/reformulation_gap_series|reformulation_gap_series]]: Proves Tao's identity that the prime series equals two plus the dyadic series of prime gaps, so the two irrationality questions coincide.

[[bloom_2026_erdos_problem_251_discussion/source_record|source_record]]: Identifies the dated public page, discussion comments, proof claim and history for Problem 251, with the commenters' own qualifications.

[[bloom_2026_erdos_problem_251_discussion/web_source_snapshot.json|web_source_snapshot.json]]: ...

***

The
[[bloom_2026_erdos_problem_251_discussion/source_record|source record]]
identifies the inspected public problem page, its nine discussion comments,
its single registered proof claim and its revision history, all
snapshotted on 2026-09-17 (UTC). This is a web source unit; no canonical
PDF exists for the online material. The only mathematics compiled from it
is Tao's two-line reformulation,
[[bloom_2026_erdos_problem_251_discussion/reformulation_gap_series|proved in full here]].
The other comments announce or discuss manuscripts that have their own
source cards or are recorded as claims with their authors' qualifications;
nothing on the forum is treated as acceptance or review. The capture
`discussion_20260917.html.gz` (the page titled "251 Discussion Thread | Erdős
Problems", snapshotted 2026-09-17) contains no copyright, license or terms line,
and erdosproblems.com's homepage and FAQ (https://www.erdosproblems.com/ and
https://www.erdosproblems.com/faq, read 2026-10-02) state no copyright, license
or terms of use, the only reuse-related text on the captured pages being a
recommended citation format; the term is unstated. The capture
`history_20260917.html.gz` (the page titled "Erdős Problems", snapshotted
2026-09-17) contains no copyright, license or terms line, and the same
erdosproblems.com pages state no terms; the term is unstated. The capture
`problem_20260917.html.gz` (the page titled "251 | Erdős Problems", snapshotted
2026-09-17) contains no copyright, license or terms line, and the same
erdosproblems.com pages state no terms; the term is unstated. The capture
`proof_claims_20260917.html.gz` (the page titled "Erdős Problems", snapshotted
2026-09-17) contains no copyright, license or terms line, and the same
erdosproblems.com pages state no terms; the term is unstated.

**Compilation scope.** The reformulation is a complete elementary
identity, checked here. Everything else in this unit is a dated record of
what erdosproblems.com displayed; comments are author claims and confer no
mathematical standing.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only, not a consumed result. The page asks about the
value at $z=1/2$ of the integer-coefficient series $\sum p_nz^n$, the kind of
series
[[../wiki/research/g2_divergence/gf/_index|the gf family]]
studies for orbits:
[[../wiki/theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172]]
makes a rational forward-orbit generating function force an eventually
periodic orbit, and
[[../wiki/theory/g2_divergence/gf/L180_pinning_package/_index|L180]] shows
that every nonzero finite-window integer transform of the orbit stream is
rational exactly when the generating function is. Tao's gap transform,
[[bloom_2026_erdos_problem_251_discussion/reformulation_gap_series|proved here]],
is a window transform of the same kind applied to a value rather than to a
function: the first difference turns the prime series into $2$ plus the
dyadic series of prime gaps, so the two are rational together. Tao's comment
points to Shannon entropy to rule out a periodic binary expansion, and the
[[../wiki/research/g2_divergence/div/corset_pivot_enemy_form_l534/leads/tao_entropy_decrement/_index|tao_entropy_decrement lead]]
reads Tao's entropy decrement argument as a cross-scale mechanism on the
divergence side; the two are parallel uses of entropy, and neither consumes
the other. The countermodel announced in the ninth comment, a sparse
perturbation of the prime gaps with a rational dyadic sum that keeps their
growth scale, every fixed eventual congruence and their short-block
statistics, is a statistics-only obstruction of the kind
[[../wiki/theory/g2_divergence/bx/L71_counting_grade_nogo/_index|L71]]
proves for counting-grade inputs, whose axioms stay consistent with a bad set
of lower density close to 1. The source settles nothing: the reformulation is
an exact identity, the conditional claims are their authors' and unreviewed,
the countermodel's note is not held, and no claim or lead cites the source.
