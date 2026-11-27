---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion
desc: "Connected affordable complete kernels give rational recurrence stitching; primitive heights and original-source coverage remain open."
tags: []
sources: []
created: 2026-10-29T18:14:19Z
updated: 2026-10-29T20:02:55Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/_index|..]]

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/evidence/_index|evidence/]]: Exact source-cylinder, kernel, rational recurrence and exhaustive finite root checks for the completion construction.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/_index|source_pricing/]]: Source-sensitive pricing, signed small-boundary filters, sparse exclusion and the unpaid universal completion supplier.

***

The
[[theory/models_computation/L11880_affordable_kernel_recurrence_stitching/_index|conditional stitching theorem L11880]]
uses complete affordable integer kernels instead of demanding full rank
of their shifted coefficient matrix at any individual scale. Its proof
keeps one positive integer g_0 in the native recurrence
8g_(j+1)=9g_j+e_j, e_j in {0,1}, with r=9/8.

At prefix (m,n), set Q_(i,j)=e_(i+j+1)-e_(i+j). Completeness means
spanning ker(Q) over Q, not necessarily giving a saturated integer basis.
The affordable coefficient threshold is

    B_(m,n)=8^m/[(r^n-1)(g_0+1)+2n].

Height H<B makes every entrance difference vanish. A complete family then
places the positive increment vector in the rational row space of Q.
This gives a recurrence zeta=(8x-9)y-1 with zeta(r)=-1. Its finite rational
continuation agrees on n+deg(zeta)-1 terms. Adjacent prefix scales stitch
when n_i>m_(i+1) and n_(i+1)>m_i. An unbounded connected chain forces
eventual periodicity, impossible for one positive ordinary integer.

This supplies a conditional exclusion operation, not its universal input.
It is separate from the
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/_index|full shifted-rank and exact root-cylinder alternatives]].

## Supplier that would suffice, and its exact standing

One concrete sufficient input is: for every hypothetical eternal binary
integer tape, there are strictly increasing m_i tending to infinity and widths n_i=ceil(A m_i),
where 1<A<log(8)/log(9/8), with m_(i+1)<n_i and complete kernel families of
height exp(o(m_i)). For the fixed g_0, those families are eventually
affordable, and the theorem excludes the tape. More generally exponential
height exp(gamma m_i) is enough when gamma<log(8)-A log(9/8).

No such supplier has been proved. The proposed quantified supplier is
E_9-equivalent by this implication and the vacuous converse. E_9 remains
necessary for L529, with no reverse or strict-weakness claim. This is a
replacement certificate operation inside that necessary case, not a new
P or K result. Its practical gain is precise: full shifted rank at any
single scale is no longer required, and common roots are handled by
compatibility of rational continuations across scales.

An eternal tape must fail the complete affordable hypothesis or break
these overlap links infinitely often; merely having infinitely many good
scales with arbitrarily large gaps is insufficient for this argument.

## Why the elementary lattice bound does not yet pay

Select q=rank(Q) independent rows and a nonsingular q-column minor P.
For each free column b, set its coordinate to det(P) and the pivot
coordinates to -adj(P)b. These d independent integral kernel vectors have
height at most q^(q/2), by the determinant bound for matrices with entries
in {-1,0,1}. For q=0 use the coordinate basis. This elementary argument
avoids the cube-section volume qualification in a direct appeal to
Minkowski's second theorem. The bound grows like exp((q/2)log q), and when
q is comparable to m it does not fit the exponential affordability budget.

There is a stronger count for all but the last few directions. For integer
H>=1, let s be the rank of the span of the kernel vectors of height <=H.
A fiber of {0,...,H}^n under q independent rows of Q has at most (H+1)^s
points: its differences are all such short vectors, and projection onto s
suitable coordinates is injective. There are at most (2nH+1)^q images.
Therefore

    (H+1)^(n-s) <= (2nH+1)^q,
    s >= n-q-q log_(H+1)(2n).

For affordable H=exp(gamma m) and q<=m this leaves only O(log m) missing
directions. It still does not force completeness. The eternal eight-digit
control retains one unpaid direction, enough to defeat this inference.
Neither coefficient independence nor almost-completeness pays that last
direction. The remaining construction must use the binary/native integer
restriction or charge the gaps between affordable complete windows.


## Exact root and determinant tests

The complete binary kernel at m=5,n=10 for the word
101110110101001 has the positive rational root6487/433. Its normalized
annihilator is(32768/433)(1+x+x^2-x^4-x^5), with value-1 at9/8;
the dual norm is33201/433. The rational native tape lasts15 digits and
the recurrence's next predicted digit is-1. The root is not an integer.
Thus sign-only discharge fails even at width2m; ordinary integrality and
the complete native cylinder remain essential.

For the periodic nonzero quadratic-residue word modulo263, at m263,n526,
Q has rank262. The complete integer kernel is generated by the shifts
of Phi_263=1+x+...+x^262: telescoping proves membership; rank262 and
monic division prove completeness and saturation. This gives height1,
while all its shifted rows still have rank527 of789. The large binary
Hankel determinant therefore does not obstruct this primitive completion
operation. The periodic word has no infinite positive native source.

The finite complete-word tests at(m,n)=(1,2),...,(7,14) find no positive
integer whole-kernel root; the sole positive rational example in that
range is the word above. This does not prove the all-scale integral-root
exclusion. The complete no-000 source census below2^60, native lifetime
at least23, contains2600 sources and6358 eligible width2m/3m windows.
Their affordability caps are all zero. These finite source tests cannot
establish the fixed-source asymptotic supplier.

The same-source lattice fixture tests at m6,12,...,60 distinguish small
binary completion witnesses from the eternal eight-digit control's
exponential last direction. They are upper certificates from saturated
reduced bases, not exact shortest-vector optima. All whole-target coverage,
matching FAST and additional-grammar exclusions remain open as stated in
the complete record-depth/FAST consumer below. The connected-scale construction and the complete integral-root
alternative remain first-tested, unproved suppliers.

## Exact finite evidence and its scope

The [evidence entry point](evidence/main.py) uses exact integer and rational
arithmetic. Required inputs are in `evidence/assets/`; cached summaries
are compared with recomputation, never accepted as a success certificate.

- The fixed-source fixtures cover m=6,12,...,60 and n=2m,3m on three
  binary words and the eight-digit maps at original sources 1 and 137:
  100 windows in all. The 60 binary windows have affordable integer cap
  zero. The 40 eight-digit controls use K=7 in the threshold and have
  positive caps, but their affordable shifted span has codimension one.
  The stored reduced bases supply upper certificates, not exact optima
  for the shortest complete family or shifted spanning family.
- The complete no-000 census uses g_0<2^60 and native lifetime at least23,
  retaining leading-zero cylinders. Its 2600 sources include1209 with
  leading zero and have maximum lifetime28. At m>=6, n=2m or3m with
  m+n inside the full retained word, it has6358 eligible windows, all
  with affordable cap zero. There are6283 full shifted-rank witnesses;
  no window has every complete-kernel entrance equal to zero.
- Every binary word of length3m for m=1,...,7 is checked at n=2m.
  There is no positive integral whole-kernel root in that finite scope.
  The sole positive rational example is the explicitly retained length15
  word. This does not settle any larger width or eternal-source question.
- Four negative rational periodic sources, with periods01,001,0011 and
  001011, are checked at m=6,9,13,19,28,40 and n=3m. Their20 adjacent
  continuation identities and the strict-overlap boundary example are
  calibration; they are not positive integer paths.
- The QR263 test retains its one2367-bit source, all789 digits and native
  guards, rank262 certificate, complete height1 kernel, and shifted rank527.

The finite source words and eight-digit controls are specified exactly by
the retained inputs and deterministic generators. The source census is
recomputed by the native integer-source owner's existing exhaustive
cylinder algorithm. No finite least source is substituted for a different
prefix of an asserted eternal source.

## Complete record-depth/FAST consumer and controls

An unbounded positive shortcut Collatz orbit is injective and tends to
infinity. Its absolute record times tau_i satisfy tau_i<=D(R_i).
The full target still needs both D(R_i)<=g(R_i) eventually on divergent
endpoints and FAST_g excluding every divergent orbit with
tau_i<=g(R_i) eventually. These matched inputs imply L529; neither is
supplied by L11880. Characteristic hard-factor floors, their qualified
O(k^(133/10)) all-factor recurrence price, endpoint-preserving coverage,
and the separate E2187 and GE_bin obligations remain as in the
[[research/record_depth_duality/_index|record-depth research programme]].

The implication in L11880 works for every bounded nonnegative alphabet
with its own correct error budget. It therefore cannot itself provide
the binary-specific supplier: the eternal eight-digit native map is a
control. The positive-increment native argument does not apply to the
complete 3x-1 cycles through5 and17 or 5x+1 cycles through13 and17;
those cycles are not strict record paths. The predecessor overlap-filter
evidence retains those complete control cycles.

## Verification record

Author-recorded proof and finite checks only. No independent review,
formal verification, universal source supplier or boundedness proof is claimed.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/_index|Source-pricing arguments give the first-defect obstruction, signed low-variation alternative and exact sparse tests without supplying universal coverage]].
