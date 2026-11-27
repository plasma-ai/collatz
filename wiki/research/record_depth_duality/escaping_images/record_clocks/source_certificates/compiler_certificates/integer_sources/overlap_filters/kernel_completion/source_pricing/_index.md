---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing
desc: "Source-sensitive pricing, signed small-boundary filters, sparse exclusion and the unpaid universal completion supplier."
tags: []
sources: []
created: 2026-10-29T20:02:55Z
updated: 2026-10-30T04:59:36Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/_index|..]]

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/evidence/_index|evidence/]]: Exact sparse-cylinder, first-defect and unchanged-root checks.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/_index|gram_source/]]: Integral native Gram floors, two-minority exclusion and the source-qualified determinant supplier.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/_index|modular_lattices/]]: Joint modular kernel obstructions and original-source repairs, with the universal native coverage and boundedness inputs kept open.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/negative_cones/_index|negative_cones/]]: Exact Newton source budgets, finite negative-cone certificates and an E9-equivalent termination gap.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/_index|primitive_quotients/]]: Primitive cyclic and clock quotients, same-source derivative charges, and the open complete-kernel supplier.

***

The native source is one positive integer g_0, with
8g_(j+1)=9g_j+e_j, e_j in {0,1}, r=9/8. Set
beta=log_8(r), lambda=1+beta and h=log_8(g_0+1).
The full-kernel consumer and its exact original-prefix budget B are in
[[theory/models_computation/L11880_affordable_kernel_recurrence_stitching/_index|L11880's conditional rational-recurrence stitching theorem]].

The proved operations are
[[theory/models_computation/L11881_first_defect_kernel_price/_index|L11881's full-rank first-defect construction and coarse-price obstruction]],
[[theory/models_computation/L11882_signed_low_variation_trap/_index|L11882's signed boundary-mass exclusion]], and
[[theory/models_computation/L11883_sparse_native_affordability/_index|L11883's complete one-minority affordability exclusion]].
All are author-recorded. The source-to-certificate implication remains open.

## Localization and quantitative scope

If B>1 and n>=1, then

    (r^n-1)(g_0+1) < 8^m,
    r^n-1 >= r^n/9,
    h < m-beta n+lambda.                         (LOC)

For n=A m with 1<A<1/beta and N=m+n, this gives

    N > ((1+A)/(1-A beta)) (h-lambda).

This is a necessary finite inequality, not an exclusion theorem. Its
asymptotic coefficient tends down to

    kappa_* = 2/(1-beta) = 2.1200851578... .

For the alternative m+n+1 convention, survival needs that additional
digit; this does not justify silently replacing finite inventories.
The exact B>1 predicate, rather than a rounded ratio, must decide
affordability.

### QS scope

Any bound L(g)<=rho log_8(g+1)+C for finite rho,C proves E9 directly.
It is a quantitative strengthening in form; the reverse implication
from E9 is unknown. The assertion `strictly stronger than E9` is not
proved by merely observing its stronger-looking quantifiers.

If rho<kappa_*, combining QS with LOC gives only

    (kappa_*-rho) h < C+kappa_* lambda

for an affordable window. Thus it excludes such windows only above a
source-size threshold depending on C and the strict margin. At
rho=kappa_* the inequality yields no such threshold. The decimal2.12
is slightly below kappa_*, but its small margin and the additive C
cannot be omitted. In no case does the displayed argument make ALL
positive-budget finite certificates vacuous.

The count `7*8^h*4^(-rho h)` in a heuristic count is a heuristic extrapolation of
uniform residue density into an interval shorter than its modulus.
For N>h it is not an exact first-moment count for ordinary sources
below8^h. Establishing that short-interval location estimate is part
of the source-location problem itself. LOC does not prove that a finite search is intrinsically
unable to encounter its super-critical regime.

## Eventual rank deficiency is already an exclusion supplier

In fact the small-rank conclusion has a direct, stronger consumer.
Let delta_j=e_(j+1)-e_j be any infinite sequence, and suppose for every
sufficiently large m the m by ceil(A m) Hankel matrix Q has rank<m,
with fixed A>1. A nonzero left-kernel vector gives

    p(E) delta_j=0,   0<=j<n,   q=deg p<=m-1.

Reversing p and dividing by its leading coefficient constructs a
rational formal power series P/Qstar, deg P<q, deg Qstar<=q,
Qstar(0)=1, agreeing with delta for n+q terms. For q=0 the continuation
is zero. At scales m and m+1, once n_m>=m+1, both rational series
agree for at least q+q' terms. Their cross numerator has degree at
most q+q'-1; it must vanish. Consecutive continuations therefore coincide.
Unbounded agreement lengths make the whole delta series rational.

For binary e, delta takes three values. A rational recurrence determines
the next value from finitely many preceding values, so delta is eventually
periodic. Bounded e forces zero total difference over the period, and e
is eventually periodic too. On a positive native integer path that is
impossible: a positive period increment D would have (9/8)^(pj)D
integral for all j, forcing8^(pj)|D indefinitely.

Thus eventual rank deficiency alone excludes an eternal source.
SST's o(m/log m) rank bound is far more than this direct consumer needs.
The eternal-source specialization of either supplier is E9-equivalent
by its exclusion implication and vacuous converse. The finite uniform
finite uniform SST statement is stronger in form and is not known to follow
from E9. No strictness is established.

This identifies the exact hard half: ordinary source arithmetic must
force rank deficiency on enough overlapping scales. Renaming it
`super-critical structure` or `near periodicity` does not construct that
input. Low rank at a single scale is insufficient: the first-tested word
0^12 1 0^32 has rank0 at m3,n6 and full rank at m7,8,10,13 with n=2m.
Every finite prefix has its own positive native realizer, but that does
not supply one eternal integer or an affordable budget.

## Exact census scope

Lifting every cylinder to depth14 below2^42 enumerates14-step survivors,
not all12-step survivors. The latter population has2^12*8^2-1=262143
positive sources, whereas the former has2^14-1=16383. The sources
8^12 and8^13 have lifetimes12 and13 and witness the distinction.
Use N=m+n retained digits for L11880, not an unannounced extra digit.
No finite absence of affordable windows supplies an asymptotic theorem.

## Two-minority exclusion and remaining source pricing

[[theory/models_computation/L11885_two_minority_native_floor/_index|The two-minority graph certificate proves g_n-g_0>=8^m and B<1]]
for every n>m>=1 and every positive original source. The two-atom Hankel
incidence equations are paths; a height-one kernel vector pairs nontrivially
with the actual strictly increasing increments. This settles the sparse
corner without a valuation bound or external theorem.

The direct two-one valuation condition remains an exact source identity:
if the ones are at a<b and g_0=8^a u, then

    8^(N-a) divides 9^(b+1)u+9^(b-a)+8^(b-a).

The elementary run-length estimate does not bound that valuation strongly
enough; the graph certificate avoids this particular failed step. The96
specified cylinders and their maximal constant tails are replayed at their
unchanged originals in the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/evidence/_index|Gram/source evidence]].
A three-atom height-one extension and its monotone sign argument fail at
explicit native fixtures, without refuting a three-minority floor theorem.

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/_index|integral Gram source floor]] keeps the last
primitive direction coupled to its original bill. Its universal supplier
remains open. The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/negative_cones/_index|negative Newton source family]]
gives a distinct E9-equivalent termination obligation with an exact finite
source budget. The finite order20 certificate proves no all-order theorem.

The [[theory/models_computation/L11893_conditional_cluster_native_lifetime/_index|conditional cluster lifetime theorem]]
uses Evertse Corollary1 at its recorded library standing. Its primitive
normalization retains the extra gcd and yields an ineffective constant for a
fixed number of minority clusters. No result bounds that number on arbitrary
integer tapes.

## First-defect cancellation tests

The unit-defect assumption is false even in the retained root
examples: the integer-root exits give2 and3; one rational-root
exit gives-2. L11881's formula(FD) handles nonunits algebraically, and
L11881's coarse-price obstruction explains why its larger bill does not solve payment.

The next repair tested exact integer-lattice cancellation rather
than accepting that bill. The test constructs K, divides each
column by its integer content, and independently computes the
saturated kernel from a unimodular Hermite transformation of Q^T.
LLL reduction is used only to exhibit a complete finite family;
no optimality or asymptotic rate is inferred.

| Fixture | m,n | d | H(K) | F | Saturated-family height |
| --- | --- | --- | --- | --- | --- |
| Period7 with first flip | 6,12 | 1 | 2 | 225 | 1 |
| Period11 with first flip | 10,20 | -1 | 7 | 5633 | 1 |
| Period19 with first flip | 18,36 | -1 | 22 | 2490369 | 3 |
| Period31 with first flip | 30,60 | 1 | 42 | 16642998273 | 3 |
| 0110 then0 | 2,4 | 2 | 3 | 28 | 1 |
| 0110 then1 | 2,4 | 3 | 5 | 37 | 1 |
| Rational-root word then0 | 10,15 | -1 | 34 | 98416 | 3 |
| Rational-root word then1 | 10,15 | -2 | 928 | 1311744 | 2 |

For the periodic fixtures the base period marks the nonzero
quadratic residues modulo7,11,19,31. The first2m digits are
periodic, the next is flipped, and the final m-1 digits use a
fixed seed. The filter is1+x+...+x^m. In the root-word rows,
the displayed prefix and exit are followed by the fixed finite
tail needed for N=2m+p. The script retains each complete word.

Every row uses its full word's least positive integer realization
and replays all native guards at that same source. These are
separate finite fixtures, NOT one common growing integer path.
All have B<1; even their very short saturated families are unpaid.
The unchanged original root tests inL11882 are separate and precede
any such full-word lift.

A further first test keeps the genuine defect8 possibility. For
m=4,8,12 set p=m, take

    e=0^(2m) 1 0^(m-1),
    c=(8x-9)(1+x+...+x^(m-1)).

Here M=17, c_p=8, h_i=e_(i+m)-e_i, the first defect is8, and
all p initial columns of Q are0. Thus Q has rank m and

    K=8^m J,

whose column contents remove the entire8^m factor and leave
the height1 complete family J. This illustrates why D^m cannot
be treated as a lower bound for the primitive family. However
the initial2m zero digits force8^(2m)|g_0, so B<1 at the same
original source. The exact tests verify both the cancellation
and its unpaid source bill. This nonmonic c has c(9/8)=0, and
M=17 lies outside the low-variation trap; neither premise is
silently discarded.

The saturated-family tests do not refute a source-sensitive
valuation or subresultant cancellation theorem. They also do
not supply one. Merely running the saturated-kernel algorithm
at more lengths would repeat the already retained finite census.
The missing theorem must bound all independent directions and
their original-source cost jointly, or supply the special signed
M<=7 certificate before the budget is lost.

## Primitive quotients and same-source charges

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/_index|The primitive-quotient construction prices the last independent kernel coordinate and separates it from the actual source bill]]. Cyclic and strict-dual clock families refute unqualified completion estimates; signed height-one filters charge their unchanged originals. The finite unit-prefactor counterexamples do not refute arbitrary-prefactor eventual or actual-eternal-source bounds. A paid factor-or-completion supplier remains open, independently of the full-target DEPTH and FAST gaps.

## Analytic scope

Let F(z)=sum e_nz^n and G(z)=sum g_nz^n for a hypothetical eternal
positive native source. Then

    (8-9z)G(z)=8g_0+zF(z).

The ordinary complex convergence radius of G is8/9, since
g_0 r^n<=g_n<(g_0+1)r^n. It has a nonzero pole there and a meromorphic
continuation on the open unit disc. These are different radii.

F has complex radius1 and p-adic radius1 at every prime: its nonzero
coefficients are1 and occur infinitely often. G also has p-adic
convergence radius1. If its p-adic radius were larger, g_n and
g_(n+1) would be divisible by p for every sufficiently large n; the
bounded binary e_n=8g_(n+1)-9g_n would then be eventually zero,
contrary to a positive eternal source. Integrality supplies the reverse
radius inequality.

Thus the convergence-radius product for G is8/9, NOT1. Removing the
known pole produces the bounded integer series8g_0+zF, whose
convergence-radius product is1. A rational rescaling preserves the
full all-place product, with every denominator place included; it
does not make arbitrary selected S-products identical.

Pólya-Carlson applies to F. A rational finite-alphabet series is
eventually periodic, already excluded on a positive native source;
otherwise its complex unit circle is a natural boundary. This is the
precise dichotomy, not an exclusion of F. The statement is available
in the held Bell--Miles--Ward transcription and the authors' version
at https://arxiv.org/abs/1307.2369 . The Borel--Dwork strict-radius
criterion, for example Theorem11.1.4 in
https://kskedlaya.org/weil-cohom/chapter-11.html , requires a strict
product gain for its specified analytic/meromorphic domains. The
available unit discs for the pole-cleared series do not supply it.

No theorem here proves that every possible adelic capacity argument
fails or that all maximal p-adic meromorphic domains have been
identified by a root test. The eight-digit control shares the basic
bounded-coefficient radii, so a method consuming only these data has
not separated it from the binary case. Digit-sensitive arithmetic is
still available but unbuilt. These radius calculations do not establish a universal capacity barrier.

The Fourier observation has a similarly limited scope. Parseval over
the entire residue group does not bound the low-frequency partial
sum or the signed short-interval Fourier pairing required for QS.
The suggested L1 limitation is heuristic for an absolute-value
single-scale estimate; it is not a refutation of every Fourier repair.

## Complete consumer, controls and next input

The two candidate arithmetic suppliers are: an affordable nonzero signed
filter of boundary mass at most7 at one original prefix, or complete
affordable kernels on the connected prefix scales required by L11880.
Each universal statement over hypothetical eternal positive integer sources
is E9-equivalent by its conditional exclusion and vacuous converse.
No strict weakness against L529 is established.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/_index|The completion owner retains the full record-depth and matching FAST consumer]].
Endpoint coverage D(R_i)<=g(R_i) and the matching FAST_g exclusion remain
separate gaps, as do characteristic floors, their qualified
O(k^(133/10)) recurrence price, E2187 and GE_bin. None is supplied here.
The complete3x-1 and5x+1 control cycles are bounded and do not meet the
growing positive9/8 source hypothesis. On the eight-digit native control,
the signed bound becomes |z_i|<=7M, so the binary trap does not carry over
at M=2,...,7. Original positive integer states supply the entrance
divisibility; positive Archimedean growth is also needed in the trap.
Varying finite CRT lifts are never one eternal positive integer source.

## How to verify

From the repository root run

    uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/evidence/main.py

The exact integer/rational code uses the declared repository dependencies
SymPy and python-flint. It checks35 sparse minima, the rank and census
controls,96 specified two-minority cylinders,11 complete first-defect
fixtures and2 unchanged-root exit tests. Expected runtime is below10
seconds, one thread and4 GiB. Inputs are generated deterministically in
the retained code. No output file is a certificate. The proofs, not a
finite trend, establish the stated reductions; the generic supplier is open.
