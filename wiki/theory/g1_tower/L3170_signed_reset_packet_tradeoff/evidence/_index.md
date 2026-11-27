---
name: theory/g1_tower/L3170_signed_reset_packet_tradeoff/evidence
desc: |
  Exact partial fractions, all content factors, finite clocks, signed
  subsums, barycentric coefficients and three control maps.
tags: []
sources: []
created: 2026-10-26T06:44:28Z
updated: 2026-10-26T06:44:28Z
---

# theory/g1_tower/L3170_signed_reset_packet_tradeoff/evidence

[[theory/g1_tower/L3170_signed_reset_packet_tradeoff/_index|..]]

[[theory/g1_tower/L3170_signed_reset_packet_tradeoff/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3170_signed_reset_packet_tradeoff/evidence/main.py
```

The full run takes a few seconds. It uses exact integers and fractions,
the repository `Checker`, and no external assets. There is no reduced
mode. Failed checks raise or return a nonzero exit, also under `python -O`.
Floating logarithms are descriptive output only; they decide no test.

The checked domains and clauses are:

- q=2,...,16,24,32,64: reconstruct the original signed affine vector
  and compare it with direct reset composition; test both adjacent
  two-pole splits; normalize whole packets, two-piece packets, all
  monomials and a tail of max(1,floor(3q/8)) expanded plateaus.
- On each of those vectors, test all coefficient content, the evaluated
  gcd, the exact outside product, and positivity, which rules out every
  nonempty zero subsum. Fixed Y=3,93,234012487671 and the changing
  finite realizer are separate tests. The last fixed Y realizes the
  first three plateaus; its precision is 21,36,41 at q=2,3,4 and
  remains 41 through the other tested endpoints. It cannot borrow the
  clocks of the later finite realizers.
- q=2,...,8: every binary choice between the two pole splits, at
  Y=3 and a legal finite realizer. Check positivity, exact coefficient
  content, the fixed-Y evaluated gcd fence and the full realized clock.
- q=2,...,16: nearest-integer signed boundary transfers at Y=3 and
  a finite realizer. Every one of the at most 2^(q+1)-1 nonempty
  subsums is tested when signs are mixed. No zero subsum occurs in
  this finite domain. This is a diagnostic for that explicit rule,
  not an all-order theorem about signed transfers.
- Barycentric orders r=1,...,8, evaluated at depths d=2,...,6:
  the exact partial-fraction identity, denominator, full coefficient
  content and individual outside parts. These coefficients are an
  auxiliary diagnostic described on the research page; they are not
  silently substituted for an endpoint-preserving transformation.
- Multiplier/sign/gap (3,-1,1), (5,1,1), (5,1,3), at q=1,...,5:
  transported affine identities. Check the actual bounded cycles of
  3x+1, 3x-1 and 5x+1, their vanishing fixed-point leading factors,
  and the multiplier-5 actual-state congruence. Separately rederive
  the seed-7 form 9(s-7)/4096 from its actual parity word and retain
  its admissible zero.

The infinite asymptotics are proved on the claim's proof page, not
inferred from these tables. No proof of Evertse's theorem or of its
needed dimension-dependent strengthening is included. All checks
have author standing only.
