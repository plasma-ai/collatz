---
name: theory/g0_cycles/L2672_signed_prefix_filter_repair
desc: "A full prime-power and derivative criterion constructs signed period-30 descents outside every virtual zero union."
tags: []
sources: []
id: L2672
statement: |
  Form e by concatenating 11 2^t for t=(2,3,4,5,6), then rotating
  forward three places. Put K=30, A=50, D=920008774747975 and
  b=36800350989919. Its positive odd integer 3x+b source has primitive
  rank (30,474609512712287). With h_i the indicator of second ones,
  f_i=e_i+h_(i+1)-h_i, G=Y^30-2^50 and P=R_f, the quotient F=R/P
  modulo G has a unique representative of degree<30 for every integer
  polynomial R of degree<30.
  Its coefficients and F(-2)/5 have denominators prime to D if and only
  if R(8)=0 modulo 25 and R'(3)=0 modulo 5. Among the 1024 subsets of
  the ten independent source boundary swaps, exactly ten satisfy this
  certificate and seven give strict original-rank descents, all outside
  every union of translates of the virtual zero set. The changes -1 at
  prefix 6 and +1 at prefix 21 give R_v-R_e=512Y^8(2^25-Y^15) and target
  rank (30,464943055472735). Its unique filter has thirty nonzero
  coefficients, thirteen negative, common denominator 69242844270821376
  and F(-2)/5=39945/1048576. This is a fixed changed-forcing construction,
  not a universal ordinary-source supplier.
status: proved
tier: 0
depends_on: ["L2668"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:09Z
---

# theory/g0_cycles/L2672_signed_prefix_filter_repair

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2672_signed_prefix_filter_repair/_proof|_proof]]: Exact full-D localization, lifted root and derivative conditions, and the signed boundary-swap witness.

***

**Standing.** Author-recorded proof and exact finite certificate, tier 0.
No independent verification or Lean warrant is claimed. The argument is
in [_proof.md](_proof.md).

For a word w with prefix sums S_i, R_w(Y)=sum_i 2^S_i Y^(K-1-i).
All indices in the statement are zero-based. Original rank means
(primitive odd period, maximum), ordered lexicographically.

**Dependency roles.** [[theory/g0_cycles/L2668_virtual_filter_descent/_index|L2668 supplies the actual-source virtual identities and full-D integrality consumer]].

The [[research/g0_cycles/trace_integrality/segment_filters/signed_profiles|source-relative construction and controls]]
distinguishes a joint polynomial certificate from actual scalar admission
and from rank. The [[research/g0_cycles/trace_integrality/segment_filters/evidence/_index|exact replay contract]]
retains all inputs and reconstructs all coefficients and states.

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/segment_filters/evidence/main.py
```

## Roadmap

The fixed-source result is complete at author standing. Ordinary-source
existence of a strict literal member and arbitrary shape coverage remain
open in the linked research.
