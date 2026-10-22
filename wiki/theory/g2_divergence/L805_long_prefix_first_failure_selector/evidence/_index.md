---
name: theory/g2_divergence/L805_long_prefix_first_failure_selector/evidence
desc: |
  Check long-prefix selection without minimality, a sharp length
  control, a qualifying transient obstruction at r=8192, and its
  later actual integral selector of height383 at r=12288.
tags: []
sources: []
created: 2026-10-21T01:10:15Z
updated: 2026-10-21T01:10:15Z
---

# theory/g2_divergence/L805_long_prefix_first_failure_selector/evidence

[[theory/g2_divergence/L805_long_prefix_first_failure_selector/_index|..]]

[[theory/g2_divergence/L805_long_prefix_first_failure_selector/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L805_long_prefix_first_failure_selector/evidence/main.py
```

All arithmetic is exact, using Python integers and the repository's
pinned `python-flint` with one thread. Mathematical checks remain active
under `python -O`. The program writes no files and uses no network,
private input, discovery cache, external theorem or stored success.
Full replay takes about80 seconds below2GiB on the author check.
`--quick` omits the primitive quotient reconstruction and expressly
makes no all-witness height claim.

The literal input [assets/window.json](assets/window.json) contains all
36865 signs, sixteen literal channels, the prescribed defect index,
both complete scan certificates, the later selector, one complete
remainder row and the exact selected large coefficient as a decimal
string. Its size is208194bytes. The checker rebuilds every certificate;
a file digest is not an acceptance condition. The literal channels
also occur in L803's input, but that other input file is not read.

The declared public code dependency
`wiki/theory/g2_divergence/L803_actual_jump_height_separation/evidence/main.py`
supplies integer coefficient extraction, sparse monic division,
complete remainder rows, small direct recurrence ranks, the T16
inequalities and the rejection wrapper. Its `main` and controls are
not run by this entry point. Its helper loader reads
`wiki/theory/g2_divergence/L799_minor_content_height_separation/evidence/util/arithmetic.py`,
which supplies independently checked finite-field polynomial bases,
complete signed scans and bounded-memory exact convolution. Both files
are used unchanged. Small direct checks control the imported arithmetic.
The claim's general proof is elementary and self-contained; reuse of
arithmetic does not confer independent verification.

The full entry point checks:

1. Nonminimal exact recurrences, numerator-dominated finite orders and
   their combination, over both5 and23 and both parities. Dense recurrence
   consistency ranks independently verify the actual jump; dense matrices
   check both window ranks and every integral kernel equation.
2. The length-boundary input L=2, N=5 has a first nonzero discrepancy
   but no complexity jump. The theorem's threshold rejects it. Absent
   failure, an earlier failure, a nonunit initial coefficient and a
   missing factor two are rejected. Weight18 and weight32/diagonal16
   controls exercise T16, including early and late violations.
3. Direct polynomial division checks sparse reductions and whole remainder
   rows. Direct convolution checks block boundaries. Every small signed
   interval is enumerated independently, and dense Hankel matrices control
   the polynomial rank certificates, including a singular failure.
4. The whole literal word is checked against its channel construction.
   Separate polynomial certificates verify the r=8192 actual jump and
   both same-prime ranks, followed by the complete signed scan. The exact
   recurrence has the specified initial transient and every later zero
   through its first failure. The independent complexity lower bound and
   the exact recurrence upper bound separate order8192 from degree8191.
5. The later long-prefix input, every triangular entry and the entire
   integer adjugate identity are checked. Every original kernel equation,
   the sum2, height383, fixed c=9/2 bound and complete new signed scan
   are checked afresh. The actual jump is certified by the cross-polynomial
   argument applied to these exact inputs; its new complexity is bounded
   below by16384, not asserted equal to that number.
6. Rational polynomial xgcd proposes an inverse of H=(GF)_[0,8193]
   modulo G. Sparse monic reduction and coefficient gcd give T. Its
   first convolution coefficient k determines the primitive reduced
   generator Q_*=T+(k/2)X^8192G. All65 bounded convolution blocks verify
   every original integer kernel equation. The gcd of all reduced
   coordinates is one, and the sum is6 modulo23 with T_42>0.
7. The whole remainder row at42, its norm258, the exact T_42, the
   whole height41023bits and T_42>258*2^(5*8192) are reconstructed.
   The monic reduction of the whole Q_* is also checked. The proof in
   the [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/transient_selection|transient
   investigation]] turns these certificates into all-witness bounds.
   A damaged row, doubled primitive vector and changed constant coefficient
   fail their mathematical obligations.

The finite comparison is an input discriminator for the inverse
construction. It does not repeat bad levels unboundedly in one source
or prove universal occurrence of the long-prefix hypothesis.

**Author verification record.** On2026-10-21 UTC the entire entry point
`wiki/theory/g2_divergence/L805_long_prefix_first_failure_selector/evidence/main.py`
was run under `python -O`, with one thread and a2GiB process-tree ceiling.
All8 check groups passed. The fresh inverse, primitive quotient and65
convolution blocks took about74 seconds after the qualification stage.
The output gave r=8192, coordinate42, row norm258, height41023bits,
sum6 modulo23 and the strict rate-five crossing. It also gave
r'=12288, selector height383, sum2, the actual-jump lower bound16384,
both rank certificates and both complete signed scans. This is author
evidence at tier0, not independent verification or an occurrence theorem.
