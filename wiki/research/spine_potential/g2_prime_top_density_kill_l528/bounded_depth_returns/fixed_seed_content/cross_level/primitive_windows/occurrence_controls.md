---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/occurrence_controls
title: Occurrence controls and the scope of repairs
desc: |
  Positive-cycle and formal-tape controls distinguish original pd anchors, useful exits, parity masks and fixed-run arithmetic.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Occurrence controls and the scope of repairs

***

Each counterexample below refutes the named inference only. Formal tapes
are not ordinary integer orbits, and varying finite sources are not a
single divergent source. The useful all-H2 height supplier remains open.

## Consecutive pd times need not provide distinct exits

For M>=1 set \(K=3^{M-1}\) and

\[
 z=2^M\frac{2^K+1}{3^M}.
\]

The elementary lifting identity \(v_3(2^{3^{M-1}}+1)=M\) makes z a
positive integer of depth M. Its tape starts \(E^MC^K\) and reaches z=2.
Every time 0,...,M-1 is globally pd. On the E run the depth drops by one;
on the C run it is zero; and the eventual cycle never exceeds the earlier
score. Yet all these prefixes are \((3^t,0)\), have one direction, and
feed the same exit at M. Arbitrarily long consecutive pd banks alone give
neither distinct exits nor independent source rows. This is a convergent
H2 family, not a DIV counterexample.

## Bounded formal depth and growth do not bound exit gaps

Consider the formal tape

\[
 \prod_{i\ge1}E^2C^{k_i},\qquad k_i=1+\lfloor v_2(i)/3\rfloor.
\]

Its depth is at most two; its pd times are cofinal because
\(3d_t-2t\to-\infty\) and has cofinal right-hand maxima. For N blocks,

\[
 \sum_{i\le N}k_i=(8N-s_8(N))/7,\quad
 \mathrm{length}=(22N-s_8(N))/7,\quad O=2N.
\]

Its multiplicative drift is positive since \(3^{14}>2^{22}\).
For any fixed integer G>=3, exit gaps exceeding G occur exactly at multiples
of \(8^{G-2}\). A bank with every successive gap at most G has at most
\(8^{G-2}\) exits. Skipping exits cannot cross such a gap. The tape also
has at most seven consecutive EEC blocks. Positive depth-two drift does not
force arbitrarily long EEC shadows.

The exact EEC identity \((EEC)^r\Longleftrightarrow8^r\mid z+4\)
and its image formula survive. What fails is the frequency-to-consecutive-run
inference. The one-source ordinary-integer bounded-depth-two problem is
not settled by the tape. At depth at most one, the two-step inequality
\(z_{t+2}\le3z_t/4+3/4\) does exclude divergence; it does not extend
unchanged to depth two.

## The carry kernel and the full prefix kernel differ

The digit carries force first failure one and the identity
\(W(2)=s(1-y)\), but the full prefix kernel contains price-four E
relations whose W(2) is nonzero. Adding them preserves the genuine odd class
and can cancel the first failure. For z=28,T=5,H=7, a genuine row zero
through shift one has minimum original price 11; a row first failing at two
has the same minimum. The complete saturated basis is
[[theory/g2_divergence/L4338_pd_digit_source_roots/_index|L4338]].

Disjoint digit windows also give arbitrary delayed genuine banks by the
2-adically small-column construction and L4335. Adding all carries can
greatly lower feasible prices: on z=28, delay one drops from the root-only
minimum 1010451 to a full-carry witness of price 1561; delay two drops from
620703606187 to a witness of price 70307. The full-carry searches cap,
so these last two values are not asserted minima. The full expanding-relation
completion removes the residual carry-only first-shift restriction.

## Full binary mask rank is sufficient, not necessary

In weighted state coordinates, a full binary row rank for the first S
columns supplies an odd genuine kernel vector by an odd integer minor.
Among 2495 finite bit-window tests, all 2416 full masks supplied such a
vector; another 46 deficient masks did too. Thus the converse is false.
An H-bit window is not universally sufficient: for 3044 globally pd sources
below 8192, depth at most three, the no-odd counts for R=1,...,6 were
0,0,3,9,14,34. The maximum minimum state in a failed tested window was 668.
These are specified finite windows; they do not refute adaptive logarithmic
windows or a DIV-conditioned height estimate.

The long-C controls \(y=2(2^k+1)/3\), k odd, and the positive shadows
\(y=8^m-4\) test two different ways an initial window can be unhelpful.
A two-block family

\[
 y=\frac{2^e[2^k(2^hu-1)+1]}{3^e},\qquad h=\lfloor2k/3\rfloor,
\]

with a small odd u chosen for integrality, supplied the stated odd windows
in all 60 tests. The global pd certificate uses
\(3h\le5e+2k\) and \(3^{3h}u^3\le2^{5e+2k+2h}\) to control later
scores. Such favorable examples do not prove the general occurrence input.

## Fixed support does not force a full source-period image

With n imposed rows and support S=2n, full rational period rank can coexist
with deficient binary period rank. At n=3, seventeen words in each of the
ternary and quinary tests have source rank three, period rank three, and
binary period rank two. The n=2 deficient length-five words contain a
strongly connected graph with ten vertices and fourteen edges.

More explicitly the aperiodic formal tape

\[
 E^{8+\tau(k)}C^4\quad(k=0,1,\ldots)
\]

uses the Thue--Morse bit tau and has only deficient length-five windows.
Its depth is bounded by nine, so pd times are cofinal. Both blocks have
positive multiplier drift, since \(3^8>2^{12}\) and \(3^9>2^{13}\).
This is a symbolic counterexample, not a positive divergent integer. The
ordinary-integrality repair is precisely the longer-window dichotomy of
[[theory/g2_divergence/L4341_logarithmic_source_period_windows/_index|L4341]].

Repeated short words give explicit two-term source-null circuits, but every
gap costs \(2^{S-u}(3^e+1)\). Their period matrix is independent of y
for a fixed word; their coefficients are affine in y. Four lift families
verify this on 28 lifts, which are controls rather than one source orbit.
The complete construction is useful only if those word-dependent costs can
be coupled to primitive height.

## Fixed mask dimension is not fixed expanding-run count

The actual positive integers \(y=8^m-4\) have prefix \((EEC)^m\).
For a four-row repeated-word bank, early four-bit columns wholly inside
this prefix have span at most three over \(\mathbb F_2\). A fourth
independent column must meet its end, so its position is at least 3m-3.
Its later match forces S>=3m-2, and this selected window contains at least
m-1 complete E runs. For m=2,4,8,16,32,64, the first selected windows
have respectively 4,6,9,18,33,66 started E runs.

Thus a fixed number of imposed mask rows does not supply a fixed number
of complete expanding runs. An estimate whose constants depend on a fixed
run count cannot be applied with that count set equal to the mask dimension.
No imported Diophantine approximation estimate is used in the elementary
window theorem. Growing dimension and quantitative primitive height remain
separate obligations.

## Control maps and the remaining mechanism

Qualitative genuine delayed occurrence, the Hankel criterion and the
logarithmic-window integrality argument extend to odd p, with changed growth
bounds. In the 5x+1 case the tested shifted states remain \(z=3x+1\equiv1\pmod3\).
In the 3x-1 case vanishing fixed-point and cycle forms are retained. No
stable numerical offset or positive real rate proves nonzero evaluation.
The target still needs a new ternary or H2 estimate coupling full content,
source-sensitive cancellation and paid height on the same ordinary source.
