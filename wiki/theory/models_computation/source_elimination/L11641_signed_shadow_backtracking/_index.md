---
name: theory/models_computation/source_elimination/L11641_signed_shadow_backtracking
title: "Signed-shadow backtracking at bounded actual cuts"
desc: "All-sign integer-shadow bounds force originally affordable bounded-excess words at the specified late cuts to reverse the actual prefix."
tags: []
sources: []
id: L11641
statement: >-
  For the fixed ordinary original n, N, A, R and y defined in Conventions,
  write T^s(y)=(3^(A+a_s)+C_s)/2^s, where a_s counts its actual odd
  letters, and put E_s=A+a_s. For every 1<=s<=1024, every native inverse
  word from T^s(y)+1 to a canonical rank Q<R with total odd count at most
  E_s+floor(A/200) has length at least s and begins by reversing the whole
  actual s-letter source prefix. Cancelling that segment gives the same Q
  at y+1, with both head clocks shortened by s and the original price R
  unchanged. No bound is imposed on even count or remaining word length.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:55:00Z
updated: 2026-10-29T04:02:12Z
---

# Signed-shadow backtracking at bounded actual cuts

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L11641_signed_shadow_backtracking/_proof|_proof]]: All-word signed-shadow estimates and a complete exceptional panel at one fixed ordinary original.

[[theory/models_computation/source_elimination/L11641_signed_shadow_backtracking/anchor29|anchor29]]: The first nonperiodic four-letter entry requires a macroscopic additional odd count, with no even-count cap.

***

## Conventions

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

Every originally affordable native incoming word in the stated odd-count
range must first backtrack the actual prefix, even after the shifted source
constant has become positive. The argument treats positive, negative and
zero shadow entries separately. The zero-carry repair is excluded at every
word length for the stated cuts by a complete exceptional-template check.

The [proof](_proof.md) is author-recorded, tier 0. The general inequalities
are elementary; the application to this specified original uses the complete
finite panel in the shared evidence. There is no independent verification
or conclusion about larger excess, later cuts or divergence.

**Research role.** [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_boundary|The joint cut-and-carry sketch uses this result to distinguish new incoming branches from forced backtracking]].
The [sharper anchor-29 estimate](anchor29.md) records a larger cost for one concrete first branch.

## How to verify

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/_index|The shared evidence replays all 8196 exceptional templates through cut 1024, sign-independent bounds, exact source guards and all four controls]].

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/main.py
```

## Roadmap

The stated backtracking assertion is proved at author scope. A useful
construction must supply a nonzero carry with a larger source-dependent
excess, or choose a genuinely different actual cut, always keeping Q<R.
