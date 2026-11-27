---
name: research/models_computation/source_sensitive_nonvanishing/height_compression
title: "Uniform source height after logarithmic compression"
desc: "Exact boundary content and logarithmic bins preserve full prices; the native uniform height estimate and exceptional-height control remain open."
tags: []
sources: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T07:12:08Z
---

# Uniform source height after logarithmic compression

***

The stronger absolute-rate diagnostic is an effective absolute constant in

```text
M <= C 16^n H^2 P^(3/2).                       (CSU-log)
```

The active sourcewise target instead permits an arbitrary finite C_s for
each unchanged positive native root. [Sourcewise height](sourcewise_height.md)
proves its equivalence to native GE exclusion and the implication from C.
No implication from C to the absolute rate is asserted.

This is [[theory/models_computation/L10908_compressed_native_source_height/_index|L10908]],
not a consequence already supplied by a quantitative subspace count.
One unchanged positive native root supplies the complete history and
both nonunit endpoints. The three applications are the GE common clock,
the separately stated reset extension, and a useful original-coordinate
form for the full conjecture. Their residual suppliers are recorded in
[applications](applications.md). The uniform tool remains open.

## Complete arithmetic input

Put p=243,q=128,R=115. With the definitions in
[[theory/models_computation/L10906_boundary_run_content/_index|L10906]],
the original signed endpoint tuple has exact gcd q^f p^l, and its
primitive form is

```text
A-D+sum_switch z_i=0,
A=p^(B-l)U, D=q^(B-f)V, M=max(A,D), P=U_*V_*.
```

No zero subsum is deleted. U is odd with v3(U)<=4, V is 3-free with
its entire 2-part retained. Completing the current last run is a legal
forward continuation of this very root. It leaves the entire primitive
tuple unchanged and reduces v2(V) to at most 6. For

```text
Z=M^2/(4096^r P^3),
W=q^(3B+f)/(a^4 p^(B-l)4096^r), a=Rs-d_0,
K0=(243/242)^3 3^12 2^18,
```

the completed history satisfies (243/244)W<=Z<=K0W. Thus USU-half,
[[theory/models_computation/L10913_switch_uniform_source_height/_index|L10913]],
is equivalent to a uniform completed-run W bound up to these constants.
The equivalence also holds for a fixed root. A per-root constant does
not become an absolute common floor without its explicit price.

[[theory/models_computation/L10915_local_switch_height_growth/_index|The refutation of L10915]]
provides native counterexamples to a bounded local multiplier for Z.
Nor is W monotone: between completed runs of lengths g_old,g_new its
factor is q^(3g_new)/(p^g_old 4096). Adjacent unit runs give 512/243>1,
realized at successive prefixes of native root 2054552092179 with
binary word 010101. These failures force a global source argument;
they do not refute either frozen native estimate.

## A necessary threshold in one Subspace encoding

For the direct r-switch tuple omit one unit term and use n=r+1
coordinates. The other term is a signed coordinate sum. Omit the
largest endpoint at infinity, a least-2-valued term at 2 and a
least-3-valued term at 3. The selected determinants have local norm 1,
and the product of selected local form values is P/M.
For weights satisfying sum_i c_(i,v)=0 at every place, the geometric
mean gives the elementary inequality

```text
H_Q(x)>=(P/M)^(1/n).
```

Therefore H_Q(x)<=Q^(-delta) and Q>=n^(1/delta), delta>0, jointly require

```text
M/P>=n^n.                                      (CUT)
```

This deduction is independent of a Subspace Theorem conclusion.
At completed prefixes of a hypothetical fixed root, bounded alpha,beta
and the endpoint comparison give log2(M/P)=7B+O_s(1). Hence the direct
cutoff fails eventually whenever r has positive linear density in B.
For fixed r, a constant-run extension leaves the primitive projective
point unchanged; its raw endpoint growth does not cross an exceptional
height interval. This is a failure of this encoding, not a general
limitation theorem for all possible forms or nonlinear constructions.

The primary statement in Evertse--Schlickewei, *A quantitative version
of the Absolute Subspace Theorem*, J. reine angew. Math.548 (2002),
Theorem1.1 (0<delta<1), has cutoff Q>=n^(2/delta) and a subspace
count4^((n+9)^2)delta^(-n-4);
[the journal edition](https://doi.org/10.1515/crll.2002.060).
Evertse--Ferretti, *A further improvement of the quantitative Subspace
Theorem*, Annals of Mathematics177 (2013), Theorem1.1, has cutoff
Q>=n^(1/delta) and count
10^6 4^n n^10 delta^(-3) log(6n/delta)^2;
[the published article](https://doi.org/10.4007/annals.2013.177.2.4).
Its general Theorem2.1 also charges the coefficient-form height.
These statements count subspaces, not the heights of all nondegenerate
points. The interval endpoints in its Theorem1.2 are not effectively
determined there. Only the stated hypotheses and their applicability
are used here; no external proof is adopted as a premise for CSU-log.

## Logarithmic bins repair this threshold

[[theory/models_computation/L10907_logarithmic_switch_compression/_index|L10907]]
partitions switch positions into bins of width k=ceil(log2(B+1)).
The exact identity becomes D=A+sum C_jX_j, where X_j are {2,3}-units,
gcd(C_j,6)=1, |C_j|<=p^(k-1), and n=1+number of nonempty bins.
The primitive variable vector has height A. The n+1 coordinate/sum
forms have exact determinant height H=max(1,|C_j|), and their selected
local product remains P/M. The whole endpoint price survives.

A new gcd of the weighted grouped tuple is not divided out. There are
12 such examples among the short words; one has coefficients
(42665,42665) and weighted content 7. The variable vector remains
primitive, so this is a distinct arithmetic quantity.

The compressed dimension satisfies n log2 n<=2B for B>=4, whereas a
hypothetical fixed root supplies 7B+O_s(1) bits to CUT at completed
runs. The coefficient height has O(log B) bits. Thus this construction
removes the direct dimension cutoff; it does not bound exceptional
heights. Both the forms and dimension vary with B, and weights tailored
to one point cannot be treated as fixed for other prefixes. Padding old
prefixes with zero coordinates places them in degenerate subspaces.

## Conditional common-clock consumer

L10906 gives, after substituting K=4n+2log2 H as the logarithmic cost,

```text
4log2 a >= (14-ell)B+7f+(7+ell)l-8n-4log2 H-2log2 C-3.
```

Here ell=log2(p/q)>3/5 by p^5>8q^5, and log2 p<8. For 2<=B<64,
use n<=min(B,ceil(B/k)+1) and log2 H<=8(k-1). The maxima of
8min(B,ceil(B/k)+1)+32(k-1)-(39/5)B on the k=2,3,4,5,6
ranges are respectively 163/5,284/5,289/5,216/5,-168/5. All are
less than the deliberately safe allowance 174.

For B>=64, k>=7, n<=B/7+2, and k-1<=B/8. The last inequality follows
by writing 2^h<=B<2^(h+1), h>=6, and inducting on h in h<=2^(h-3).
Thus 8n+4log2 H<=6B. Comparing with the T1 slope gives

```text
log2 s >= (2-ell)B-1.05r-52-ceil(log2 C)/2,
R_*(t) >= -5300-50ceil(log2 C).                (CSU-R)
```

The constant uses a<115s, log2 115<7, and
R_*(t_B)>100log2 s-(200-100ell)B+105r-12. The unswitched case is paid
separately by q^B|a. A common floor, together with
[[theory/models_computation/L9907_integer_switch_clock/_index|the integer clock drop]],
would exclude an infinite native GE survivor. A root-credit version
provides only the corresponding per-root floor unless uniformized.

## Scope of the remaining gap

[[theory/models_computation/L10911_generic_compressed_source_height/_index|L10911]]
refutes a generic inference from the same grouping and positivity on
the single ordinary source y_0=1 under ceil(3y/2). The source has every
positive integral endpoint, all prices are retained, and the normalized
ratio tends to infinity. It is not a native 243/128 counterexample.
It shows that native arithmetic must enter the missing bound beyond
the grouping, full prices and theorem thresholds.

The next precise link is a uniform upper bound on
log2 M-(3/2)log2 P-2log2 H-4n over the actual native systems, or an
explicitly priced fixed-root bound. Nondegenerate exceptional-height
control coupled across the changing systems is unproved here. The
construction remains a live, first-tested repair. It does not claim
that the commissioned target is refuted or solved.

## Exact finite scope

The shared evidence keeps all8190 native words of lengths1--12,
8166 switched histories, both frozen physical sources and69 additional
last-run completions. It also checks 50 longer sources for exact content,
20 longer sources for compression, and one8192-letter bounded-run
native source. C=1 passes both native candidates on all these inputs.
The latter source has57343 bits, r=6127 and compressed dimension587
rather than6128, with H=6746447123263699637922780421763. Changing finite
sources is never identified with a single infinite ordinary source.
