---
name: theory/g2_divergence/L561_coset_segment_dichotomy/evidence
desc: |
  Deterministic exact-integer checks for L561: primitive-root and
  order certificates, equality of the cube image with <8>, exact
  mod-9 localisation, the unique full-period minimum 4, and the
  dyadic--triadic carry identity on declared finite grids.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/L561_coset_segment_dichotomy/evidence

[[theory/g2_divergence/L561_coset_segment_dichotomy/_index|..]]

[[theory/g2_divergence/L561_coset_segment_dichotomy/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/L561_coset_segment_dichotomy/evidence/verify/_index|verify/]]: Independent dyadic-reverse attack on the whole L561 coset-segment row:
first-return order discovery, set-equality of the cube subgroup, the
membership-built coset and its exact mod-9 image, unique full-period
minima, and the carry identity solved from the dyadic side alone.

***

`main.py` uses Python integers and the shared `tools.Checker` harness.  It has
no random sampling and no Python `assert` statements.  Every representative
is computed by an inverse-free formula and redundantly compared with Python's
exact modular inverse.

Quick mode runs clauses (a)--(d) over every complete period for
\(2\le n\le8\), a total of \(2186\) period positions.  At each conductor it
also exhausts all units to compare the complete cube image with
\(\langle8\rangle\).  It checks clause (e) at all positions when
\(P_n\le61\), and otherwise at 61 deterministically evenly spaced positions
including both endpoints, for \(263\) duality positions in total.

Full mode widens clauses (a)--(d) to every complete period for
\(2\le n\le12\), a total of \(177146\) period positions, and again exhausts
the cube image at every conductor.  It checks clause (e) at every position
for \(2\le n\le10\), then at 61 evenly spaced positions for each of
\(n=11,12\), for \(19804\) duality positions in total.

Run from the claim directory:

```sh
python evidence/main.py --quick
python evidence/main.py
```

For \(n=2\), the order \(P_2=2\) has only the prime divisor \(2\); the order
certificate therefore checks exponent \(P_2/2\) and does not fabricate a
\(P_2/3\) test.  For \(n\ge3\), both prime-divisor certificates
\(8^{P_n/2}\ne1\) and \(8^{P_n/3}\ne1\) are checked.

Exit 0 means every stated check on the selected finite grid passed.  These
bounded computations cannot prove the primitive-root lift, the assertions for
all \(n\), or any claim about arbitrary proper segments.  Those universal
statements rest on `_proof.md`.  The program proves nothing about Collatz
divergence.
