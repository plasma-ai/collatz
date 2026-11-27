---
name: theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder
title: "Finite first-departure and endpoint decoder"
desc: "Every bounded-excess donor reduces to finitely many departure roots and ordinary shadow endpoints; the specified excess-32 panel has no payer."
tags: []
sources: []
id: L11642
statement: >-
  Let N>=6 be divisible by 6, A=2N/3+2, y=3^A-10 and R<2^N.
  Every native inverse word from y+1 to a canonical Q<R with at most A+e
  odd letters has e>=1. If N>=10e+3, it belongs to the finite
  first-departure construction in Conventions: the boundary root, an even
  exit20 reserve f satisfying 5f+240<48e, or an odd exit14 reserve f
  satisfying f+45<18e, followed by at most f+e odd and
  floor(f/2+3e/5) even letters. Pre-reserve words can be enumerated
  completely by the bounded ordinary endpoints in the proof, followed by
  full native carry trees. For the fixed original defined in Conventions,
  this complete construction has no canonical Q<R at excess e=32.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:55:00Z
updated: 2026-10-29T04:02:12Z
---

# Finite first-departure and endpoint decoder

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/_proof|_proof]]: Critical inverse cycles partition every native word; shadow efficiency bounds the remaining reserve and full word counts.

[[theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/ancestry_corrections|ancestry_corrections]]: Distinctness of transient ordinary ancestors charges each low-state loss at most once and yields necessary prefix bounds.

[[theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/endpoint_compiler|endpoint_compiler]]: Distinct transient ancestors bound all pre-reserve endpoints; exact signed price and full residue tests decide each finite carry tree.

***

## Conventions

Use the shifted inverse letters and canonical ranks below. The three roots
are written H=2^(N+delta)*3^f-z:

| Root | Reserve | delta | z | Prefix |
| --- | --- | --- | --- | --- |
| Boundary | f=0 | 2 | 4 | (OOE)^(N/3) OO |
| exit20 | even f>=2 | 4-3f/2 | 19 | (OOE)^((A-f)/2) E |
| exit14 | odd f>=1 | (7-3f)/2 | 13 | (OOE)^((A-f-1)/2) OE |

The exit reserves also satisfy f<=A and f<=A-1, respectively. Their prefix
odd counts are A-f; the boundary prefix uses A. Prefixes are written in
inverse order from the meeting. The generic reduction compares with any
positive R<2^N; the exact computational clause uses the following original.

Use shortcut T(x)=x/2 for even positive x and T(x)=(3x+1)/2
for odd positive x. A canonical rank is a positive even integer not
having a factor 3; its physical head is one less than the rank. Inverse
letters act on shifted ranks by E(H)=2H-1 and O(H)=2H/3, with O allowed
only when the whole integer H is divisible by 3. Every intermediate
physical state is positive. The inverse word is read from meeting to donor.

The fixed original used in the computational clauses is defined exactly by

    D=3^23=94143178827, C0=452462283127,
    N0=181549864782, P=188286357654,
    j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
    N=N0+P*j*, A=2N/3+2,
    n=(2^(N+36)-C0)/D, R=n+1, y=3^A-10.

Here N is divisible by 6 and 2^(N+36)=C0 modulo 3^24, so n is
an ordinary positive odd multiple of 3 and R is canonical. The
inequalities 2^36<D<2^39 and the signed constant give
2^(N-3)<R<2^N. These comparisons, the congruence and the exact input
are checked directly by the evidence without materializing 2^N.

The forced 34-letter word W0=(OOE)^10 EOOO sends n to 4*2^N-5:
its affine multiplier is D, denominator 2^34 and constant C0-5*2^34.
Its parity guard is checked modulo 2^34. After k further OOE blocks
the value is 3^(2k)*2^(N+2-3k)-5, with each OOE native while k<N/3.
The two final O letters then reach y. Thus the original head clock
at y is N+36. This is one fixed integer, not a different finite realizer
for each search bound.

## Statement and standing

The [first-departure proof](_proof.md) partitions all native words and gives
a finite complete decision for every fixed excess in the stated range.
The [endpoint compiler](endpoint_compiler.md) replaces the pre-reserve word
tree by a bounded set of ordinary positive ancestors. The [ancestry
corrections](ancestry_corrections.md) give alternative necessary bounds.
All partial odd runs and full divisors remain present.

Standing is author-recorded, tier 0. The excess-32 exclusion is a complete
finite computation after the proved reduction. It does not bound the
excess a payer needs, force a payer at an arbitrarily chosen cut, or prove
Collatz. [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_boundary|The research sketch explains the remaining joint cut-and-carry selection problem]].

## How to verify

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/_index|The shared evidence recomputes the full excess-12, 24 and 32 endpoint and carry panels and a known paying calibration]].
The excess-32 panel covers 395 roots, 4372898 ordinary endpoint tests,
9280 eligible endpoints and 67224 full carry states. Exact source and
price guards are checked before pruning even an empty root.

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/main.py
```

## Roadmap

The bounded decision and its fixed-input exclusion are proved at author
scope. A supplier still must select the cut and excess and produce a
nonzero full carry with original price Q<R; a larger census alone does
not supply that rule.
