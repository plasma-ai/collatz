---
name: theory/models_computation/L9664_matched_source_horizon/_refutation
desc: "A primitive complete rational source avoids both separate physical-word horizons."
tags: []
sources: []
created: 2026-10-29T01:25:00Z
updated: 2026-10-29T01:25:00Z
---

# theory/models_computation/L9664_matched_source_horizon/_refutation

***

## Exact input and assertion

The input is the complete integer array `wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/evidence/assets/complete_word.json`. It has

    K=190537, A=301994,
    counts(e=1,2,3)=(93463,82691,14383),
    D=2^301994-3^190537>0, bit_length(D)=301971.

The affine composition is performed on the entire word, giving rho_0 and
then every rotation by 2^e_i rho_(i+1)=3rho_i+D. Its closure, divisibility
and rho_i>D are checked. The separate reconstruction gives gcd(D,rho_0)=1.
Also gcd(K,A)=1, so the word is primitive; 4A<7K, and there is an exponent
one. The bound rho_i>=3^(K-1) gives x_i>5167357.

The complete list has 190537 rotations and 97074 maximal-block quotients,
287611 coordinates in total. At each true block start s with k letters,
the original quotient numerator is N=(rho_s+D)/2^k. For each list numerator
N and epsilon=+-1, put B=N-epsilon D and remove only its two- and
three-parts to obtain signed H. No B is zero on this input.

For every such channel and every integer 0<=j<=190537,

    abs(center(D*3^(-j) mod 2|H|)) >= D.

This is the exact finite assertion checked. It does not bound all coefficient
vectors or all small parameter values t, and it makes no assertion about
unbounded orbit depth or an unbounded mixed-prime family.

## Why the complete checker covers the asserted domain

It explicitly checks 399068 channels. The other 176154 are covered by these
equalities of six-free parts:

    incoming exponent one: 2(rho_i+D)=3(rho_(i-1)+D),
    incoming exponent two: 4(rho_i-D)=3(rho_(i-1)-D).

Thus a rotation plus channel may be skipped only across an incoming one, and
a minus channel only across an incoming two. Every maximal run has a checked
anchor: the word is neither all ones nor all twos. Quotients are not skipped
by this rule. Additional repeated quotient channels may be checked again;
the reported count does not mean independent moduli. The totals satisfy
399068+176154=2*287611.

For a channel M=2|H|>2D and P=3^J, compute z=-D/M modulo P. At depth j,
let t_j be its centered residue modulo 3^j. Then

    h_j=(D+M*t_j)/3^j,

and this is the centered residue modulo M: |t_j|<=(3^j-1)/2 gives
|h_j|<=M/2+(D-M/2)/3^j<M/2. A visit is exactly
abs(D+M*t_j)<3^j D. Since D and M are units modulo three, t_j is nonzero
for j>=1. If M>=(3^J+1)D, no depth can visit.

Otherwise choose L with the exact integer inequality M>=4*3^L*D. A visit
forces the top L balanced ternary digits of t_j to vanish. If they do not,

    abs(t_j)>=(3^(j-L)+1)/2,

whereas a visit would require abs(t_j)<(3^j+1)D/M. These are incompatible.
There is no visit for j<L. The balanced ternary digits are obtained exactly
by shifting z by (3^J-1)/2 modulo 3^J and subtracting one from each ordinary
ternary digit. The checker enumerates every run of L balanced zero digits
and subjects every surviving depth to the exact numerator inequality.
When L=0 it checks every positive depth. When M<=2D it uses the direct
centered recurrence, including j=0. At M>2D, j=0 has h_0=D.

Batching inverses changes no value: multiply all unit moduli modulo P,
invert that product once, and recover each individual inverse by prefix
products and a backward pass. All exclusions and final comparisons use
integers. Screening rates affect only which input was tried, never this
complete check.

The implementation was checked against the direct recurrence in 1120 cases,
individual inverses in 120 cases and the previous checker in 100 large cases.
These comparisons support the author implementation; they are not an
independent examination of the theorem or its full run.

## Successful larger-horizon repair on the same input

The q_2-1 channel visits at depth 287093, its first visit on that channel.
This is greater than K but less than 2K. Its norm is approximately
0.3027567806799092. The exact raw coefficients and valuations are in
`wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/evidence/assets/larger_horizon.json`; the raw mass bound is below 2^455014.

`wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/evidence/util/compile_sparse.py` uses the source's actual backward window of length
287095 and weight 463021 and forward window of length four and weight six.
It evaluates the resulting integer vector against newly streamed original
source numerators. After the literal unit conversion the vector has:

    support four,
    coefficient mass < 2^463022,
    coefficient height < 2^463021,
    even coefficient sum,
    0 < literal value < 1.

The value is approximately 0.6972432193200908. Its original D, exact
numerator and all coefficients are in `wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/evidence/assets/compiled_source_190537.json`; the proof
and checker use exact integers, not that displayed approximation. A larger
source window thus genuinely repairs this instance. Neither 2K nor any other
universal horizon follows from it.


## The matched binary horizon also fails

On this same input, every coordinate and both shifts satisfy

    abs(center(D*2^(-j) mod 3|H|)) >= D,  0 <= j <= A=301994.

The exact shared-H reductions and channel counts are the same as above.
The whole-source checker tests all coordinates, including every interior
block quotient. This is a failure of the union of the separate horizons,
not only of the ternary orientation. Neither depth bound is a bound on all
coefficient vectors or on every possible affine parameter.

## Exact binary horizon checker

For M=3|H|>2D, let z=-D/M modulo 2^J. At depth j, the centered low
j bits of z give t_j in [-2^(j-1),2^(j-1)), with

    h_j=(D+M t_j)/2^j.

A visit implies |t_j|<(2^j+1)D/M. Choose L by an exact integer comparison
M>=4*2^L*D. When j>=L, a centered j-bit t_j whose top L bits are not
all equal has |t_j|>=2^(j-L), too large for that inequality. When j<L,
the same inequality is less than one, whereas t_j is odd and nonzero.
Therefore scanning all runs of L zero bits or L one bits is a necessary
filter. Every candidate receives the full comparison
|D+M t_j|<2^jD. Missing leading bits are explicitly padded with zeros.
The preliminary exclusion M>=(2^J+1)D also follows from |t_j|>=1.
No rate or floating-point predicate rejects a depth.


The integer run-mask implementation marks exactly the starts of constant
bit runs: adjacent equality bits are intersected with shifted copies using
binary doubling. It checks the same candidates as the explicit bit-string
filter. Its comparisons with direct recurrences and the string filter are
retained in the evidence; they support author code, not independent review.

## Verification and repair

Both exclusions are recomputed from the complete word by the full evidence
entry point. All obligations remain active under optimized Python. The
larger-horizon and mixed-pair certificates repair this input with explicit
literal costs. They do not prove a universal source-selection statement.
