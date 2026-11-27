---
name: theory/g0_cycles/L2305_phase_pencil_supplier/_refutation
desc: "A literal rational cycle refutes every common-phase adjacent-edge pencil supplier without an ordinary-pair alternative."
tags: []
sources: []
created: 2026-10-27T07:40:00Z
updated: 2026-10-27T08:08:53Z
---

# theory/g0_cycles/L2305_phase_pencil_supplier/_refutation

## Roadmap

Define the literal canonical pencils, partition every permitted boundary
interval exactly, and check all primitive triangles and all distinct norm
gaps for the retained counterexample. Then exhibit repairs outside the
refuted assertion to state its precise scope.

## Canonical pencils and their complete phase set

For one actual positive rational source, choose an exponent-one edge
$i\to j=i+1$. Since $x_i>1$,
$x_i<x_j=(3x_i+1)/2<2x_i$. For $b\in(x_i,x_j]$, place every actual
state in $[b,2b)$ by a power of two, and clear one common power of two.
This gives integer weights $l_k$ and placed values $u_k=l_kx_k$, with
$l_i=2l_j$.

The canonical triangle on distinct labels $i,j,k$ has coefficients

$$
(l_j-l_k,\ l_k-l_i,\ l_i-l_j)/g,
$$

where $g$ is their actual gcd. Here $g$ is a power of two, since one of
the three differences is $l_j$. Thus the norm of its value equals the
norm, when nonzero, of

$$
T_k=-x_i-1+r_k\left(x_k+\frac{1-x_i}{2}\right),
\qquad r_k=l_k/l_j.
$$

The weights change only when $b$ passes a dyadic placement of an actual
state. Each label has at most one such event inside $(x_i,x_j)$, whose
ratio of endpoints is below two. Sort all these rational events with the
two endpoints. Testing one midpoint of each successive interval covers
every phase. An event itself has the preceding interval's weights because
the annulus is closed at its lower boundary. The first endpoint is excluded
and the last is included. No phase or independent-label compatibility is
lost.

## Exact counterexample

The run-length encoded word C is held in
`evidence/assets/words.json`. Reconstruct it without a cached orbit: start
$S=E=0$ and replace $S\leftarrow3S+2^E$, $E\leftarrow E+a$ for each
exponent. Put $D=2^E-3^K$ and $x_0=S/D$, then apply every literal row.

The exact replay verifies $K=306$, $E=485$, $D=d>0$, a common reduced
denominator with 476 bits, every state above one, exact valuations and
306 distinct states. It then checks all 232 exponent-one anchors. They
have 41,528 common phases in total, each with 304 third labels, giving
12,624,512 actual primitive triangle presentations. Every value is
nonzero. The least norm lies in $(4.956,4.957)$; the least gap between
distinct norms within a single common pencil lies in $(2.106,2.107)$.
Every member is therefore nonstrict and every distinct within-pencil gap
is at least two. This refutes both alternatives.

The enumerator constructs primitive coefficients directly from the full
common-phase weights. It does not assume the pencil recurrence to certify
the absence result. All inequalities use exact integers over $d$.

## What survives this example

C has an ordinary pair on labels $(11,20)$ of norm below $0.387$.
Adding an ordinary-pair alternative therefore repairs this example. It
does not prove that enlarged supplier uniformly.

The original fixed-annulus bounded enlargement also succeeds. In the
original annulus, the ordered triangle $(5,0,7)$ has coefficients
$(3,-1,-2)$ and labels zero and two have equal height. The legal vector

$$
2(e_0-e_2)-(3e_5-e_0-2e_7)
=3e_0-2e_2-3e_5+2e_7
$$

is primitive, satisfies both annular equations and has nonzero norm below
$0.498$. Hence the refutation cannot be applied to the original bounded
family or to the full original canonical norm-gap family.

The second retained word F has no strict ordinary pair. It admits a
common-phase gap repair with primitive annular coefficients
$51e_8-99e_9-16e_{14}+64e_{27}$ and weights
$(2^{34},2^{33},2^{31},2^{27})$ on those labels. The replay constructs a
single common boundary realizing them, checks the two pencil norms differ
by strictly between zero and two, and verifies the vector's norm is below
$0.151$. This is a first test of the pair-plus-pencil repair, not a
uniform argument or a complete search over sources.

## Integrality and controls

Every coefficient used is an actual integer coefficient after common
clearing, and only its actual gcd is removed. For an integer source,
every nonzero value has norm at least one. Distinct normalized integer
values are positive odd integers, so their distinct norms differ by at
least two. The four literal integer controls retain their cycles.
The $5x+1$ anchor interval is computed from its actual state pair as
$(\max(x_i,x_j/2),\min(2x_i,x_j)]$, rather than assuming the $3x+1$
interval. Exact zeros remain visible, including those in the negative
cycle through seventeen.

The open two-block input is recorded on
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/phase_pencils|phase pencils]].
The false assertion is a rational supplier, not the integer-cycle target.
