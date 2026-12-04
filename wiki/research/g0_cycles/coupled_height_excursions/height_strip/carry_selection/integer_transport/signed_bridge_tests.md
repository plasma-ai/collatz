---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/signed_bridge_tests
desc: "Exact unbounded signed-path encoding and 300 finite graph controls with full U, size above one, and explicit shorter changed-forcing targets."
tags: []
sources: []
created: 2026-10-27T21:55:03Z
updated: 2026-10-27T21:55:03Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/signed_bridge_tests

***

[[theory/g0_cycles/L2702_signed_u_path_encoding/_index|L2702 encodes every primitive full-U rational source]]
in an unbounded graph, with no chosen return alphabet. A vertex is (h,u),
u a nonzero integer that is odd exactly when h is nonzero. An edge with
alpha>=1 satisfies

```text
2^alpha*u'=3u+2^max(-h,0)-2^max(h,0),
e=alpha+max(-h',0)-max(-h,0)>=1,
e'=alpha+max(h',0)-max(h,0)>=1.
```

A path from (h,u) to (-h,-u) gives the two physical half words. With
D>0 their concatenation has a unique positive rational unit orbit, whose
actual U is exactly the prescribed path. A finite graph restricts this
encoding and does not cover arbitrary ordinary sources.

One way to obtain demanding finite tests is an exact-cost backward dynamic
program. At remaining length n retain exponent sums within a stated band
about floor(n*log_2(3)), computed exactly as bit_length(3^n)-1.
Path selection preserves the terminal signed seam and both physical
exponents; no real logarithm decides an edge or exponent total.
The retained inputs are the resulting exact words and target heights,
so their checks require neither the search program nor a random seed.

| Graph restriction and initial seam | Half lengths | Exact retained records |
| --- | --- | ---: |
| abs(h)<=6, 1<=abs(U)<=127, (3,1) | 41,53,94,306,612,918 | 150 |
| abs(h)<=10, 1<=abs(U)<=2047, (3,1) | 41,94,306 | 75 |
| abs(h)<=10, 11<=abs(U)<=2047, (6,11) | 41,94,306 | 75 |

The 300 records contain 299 distinct rooted words: the last group repeats
one length-82 word. Counts below are counts of input records, with no
extra coverage attributed to the duplicate. Every input is primitive, has changing absolute height and normalized
minimum above one, and has entire integer U but nonordinary S. The
checker recomputes the signed path from the physical word and verifies
each displayed graph bound and the antiperiodic seam. In particular the
last set tests sources that never approach |U|=1.

The context-cut operation succeeds on all 300, using common contexts of
length at most nine. The strengthened dyadic and mixed-core cuts are
separately checked on twelve selected words, one from each length and
graph restriction. No universal statement follows from these tests.

All 300 have explicit shorter targets at their actual reduced forcing f.
For full U their actual gate is G=D/f: 277 have G=1, where q=0 is a
target; the remaining 23 have gates in {7,19,29,17021}. Exact legal-height
residue selection supplies their retained q words. Every target is
replayed as an unedited literal t seam, including positivity, the bounds
0<R_i<f*S_i, exact target valuations, positive physical exponents and
nonfixedness. Thus none of these sources is globally least at its actual
forcing. They do not test the conjunction of full U, size and leastness,
and they give no evidence of a unit target at gate D.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence owner]]
holds the compact mathematical word and target fixtures. They are a
selected finite set, not a complete census of the bounded graph. The
open input remains a theorem supplying a strict arbitrary cut or legal
periodic unit target for the admitted ordinary source.
