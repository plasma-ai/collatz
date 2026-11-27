---
name: theory/spine_potential/L1559_guarded_proper_height_cylinders
desc: Exact mixed-clock word pairs and a variable-burst identity give strict original-height descent on fully guarded ordinary source progressions.
tags: []
sources: []
id: L1559
statement: |
  Let J(n)=2^d q^9 for n+1=2^d q with q positive odd.
  If fixed literal shortcut words w,v join n_0,m_0, with slopes
  A_w,A_v and affine donor m(n)+1=a(n+1)+beta, a=A_w/A_v>0,
  then on any ordinary source progression n>=n_0 preserving
  both words, donor integrality, and valuations d=v2(n+1),
  e=v2(m(n)+1), the height ratio is
  2^(8(d-e))*(a+beta/(n+1))^9.
  If both its value at n_0 and its limiting value
  2^(8(d-e))*a^9 are less than one, every point of that progression
  has strict original-height descent. This test proves all five
  fully specified common-future families on this card.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T10:25:00Z
updated: 2026-10-27T10:37:35Z
---

# theory/spine_potential/L1559_guarded_proper_height_cylinders

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1559_guarded_proper_height_cylinders/_proof|_proof]]: Fixed-valuation affine prices certify whole ordinary cylinders, including a length-9117 mixed word outside all earlier homogeneous classes.

***

The [proof](_proof.md) states the general cylinder test and all full
guards. Let \(n+1=2^d q\), \(q\) odd, and \(J(n)=2^d q^9\).

The concrete pairs are:

| Source \(n\) | Donor \(m\) | Original height ratio bound |
| --- | --- | --- |
| \(435+648r\) | \((256n+15)/81\) | \(J(m)/J(n)<1/512\) |
| \(31+2^{60}r\) | \(15+32\cdot3^{34}r\) | \(J(m)/J(n)\leq1/2\) |
| \(32767+2^{72}r\) | \(127+2^{18}3^{29}r\) | \(J(m)/J(n)\leq1/256\) |
| \(2^{997}-1+2^{9119}r\) | \(1+4\cdot3^{5123}r\) | \(J(m)/J(n)\leq2^{-996}\) |

Here \(r\geq0\) is any integer. Another family has
\(n=2^Dq-1\), \(m=2^{D-2}q-1\), \(D\geq3\), \(q\) positive odd,
and \(3^{D+2}q\equiv-125\pmod{256}\); its ratio is \(1/4\).

The first row permits \(m>n\). Complete all-length tests at the first
endpoints of \(n=435,1083,2379\) find no clock larger than the original
\(3/2\), despite the paid \(J\) donor. At \(n=1731\), source 1215 has
clock \(2187/1024\), so this tightness is not claimed on the whole
progression.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/evidence/_index|retained word fixtures and exact evidence]]
replay all literal base words, their affine constants, full ordinary
lifts and finite all-length source comparisons. The universal
progression claims follow from the affine identities and slope
inequalities. They use no L6000 and no independent tier is claimed.

## Roadmap

These cells supply cases of
[[theory/spine_potential/L1556_proper_height_join_consumer/_index|L1556's full-conjecture consumer]].
The missing step is a construction that covers every original source;
the last row is generated from one completed finite orbit.
