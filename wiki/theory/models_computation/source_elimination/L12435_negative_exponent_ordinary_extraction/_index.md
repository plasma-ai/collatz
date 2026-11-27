---
name: theory/models_computation/source_elimination/L12435_negative_exponent_ordinary_extraction
title: "Ordinary donor extraction from a negative exponent"
desc: "A matched suffix with negative power exponent yields a genuine positive canonical donor after its rational prelude is discarded, with an explicit original-price bound and both clocks."
tags: []
sources: []
id: L12435
statement: >-
  Let R be positive, even and 3-free, with T^s(R-1)=y=3^A-c>0,
  where A>=0 and c are integers. For a length-i word define its shifted
  numerator by O:M->3M and E at clock t:M->M+2^t.
  Let U be the actual length-i word of y, with a odd letters, starting
  its numerator at 1-c. Let V be any length-i word with b odd letters,
  starting its numerator at zero. If their final numerators agree,
  A+a-b=-m<0 and 3^m<=2^m*R, then there is a positive canonical Q<R
  and finite source and donor clocks at which R-1 and Q-1 meet.
  Specifically, the rational parity orbit of 3^(-m)-1 reaches an integer
  p_m at its m-th odd letter at clock tau<=2m^2. Under the matching
  hypothesis p_m>=1; if e=v2(p_m), v=v3(p_m/2^e+1),
  Q=(p_m/2^e+1)*(2/3)^v and i'=max(i,tau+e), then
  Q<(3/2)^m<=R and T^(s+i')(R-1)=T^(v+i'-tau-e)(Q-1).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:35:00Z
updated: 2026-10-29T13:44:27Z
---

# Ordinary donor extraction from a negative exponent

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12435_negative_exponent_ordinary_extraction/_proof|_proof]]: Final integrality forces a unique finite rational prelude, whose first ordinary point gives an explicit canonical head below the original price.

[[theory/models_computation/source_elimination/L12435_negative_exponent_ordinary_extraction/evidence/_index|evidence/]]: Exact extraction and a complete source/donor witness, with finite boundary tests and control-cycle replay.

***

The [proof](_proof.md) discards the rational prelude before using the
donor. The certified orbit begins at the positive ordinary head Q-1,
and both merger clocks and the price against the original R are literal.
The rational path is only a finite construction of that head.

This enlarges the conditional decoder in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/exit_coalescence|the source-conditioned suffix argument]].
It supplies no representation or hitting theorem. For the packet source,
whose exit has c=10, a negative exponent requires i>A; consequently this
repair cannot occur in the short exit windows used by its guarded payer.
No claim is made that a negative-exponent representation occurs anywhere
on that progression, or that this repair pays every canonical source.

## Roadmap

The conditional extraction, price bound and clock formula are complete
at author tier 0. Existence of an appropriate matched suffix remains an
open selection problem. No independent verification is claimed.

## How to verify

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12435_negative_exponent_ordinary_extraction/evidence/main.py
```

The checker constructs a complete nonvacuous example, retaining its
ordinary source, canonical donor, full price and clocks. It also tests
the extraction inequalities for 1<=m<=512 and replays the four controls.
Those finite tests support the algebraic proof; they assert no coverage.
