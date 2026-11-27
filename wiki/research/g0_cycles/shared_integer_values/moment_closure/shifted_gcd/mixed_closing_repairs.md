---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_closing_repairs
title: "Mixed closing repairs and the remaining boundary sum"
desc: "Two-run, interval and cyclic-lattice exclusions, with exact coverage failures and the remaining unrestricted closing equation."
tags: []
sources: []
created: 2026-10-28T03:26:10Z
updated: 2026-10-28T05:49:39Z
---

# Mixed closing repairs and the remaining boundary sum

***

The full ordinary closing problem
[[theory/g0_cycles/shifted_gcd/L2761_mixed_return_nondivisibility/_index|L2761]]
remains open. It asks whether D divides N for any word of
R_t(u)=3^t*u/2^(t+8)+1/8, t>=11, with D=2^(T+8m)-3^T>0. The
construction in [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_returns|the return-family page]]
retains the literal physical paths. Ordinary closure uses one shared
integer cyclic sequence, not separate residue realizations at each phase.

## Whole-divisor cancellation for two runs

[[theory/g0_cycles/shifted_gcd/L2777_two_run_return_exclusion/_index|The two-run theorem]]
excludes every cyclic word with at most two maximal constant runs. Its
mixed case is R_a^h R_b^k with a=11,12,13, b>=14 and h,k>=1.
Put p=3^a, q=2^(a+8), P=3^b, Q=2^(b+8),

    X=q^h-p^h, Y=P^k-Q^k,
    C=3^(b-a)-2^(b-a), D=q^h*Q^k-p^h*P^k.

The complete geometric sums give

    8(q-p)(Q-P)N = P^k(Qp-qP)X modulo D.

Since D is prime to six, D|N forces D|CX and D|CY. This is cancellation
from the entire closing equation. No termwise divisibility is assumed.
At the end of the contracting run the next input has v2(u)=b+5, hence
ordinary u>=2^(b+5). Its exact affine-center formula gives
u<1+2/delta, with delta=E ln2-T ln3>0. Consequently

    delta<2/(2^(b+5)-1)<1/8,
    h<=2bk, T<=27bk.

The divisibilities make delta exponentially small as bk or b grows.
Only the infinite tail uses the published Rhin input through L328,
delta>1/(520*T^(133/10)); that source proof is not re-derived. The tail
reduces to k=1,b<256 or k>=2,bk<1024. All 9705 remaining triples are
excluded by two separate exact author calculations: integer geometric
composition and rational logarithm intervals. Thus this is an unbounded
class exclusion with an explicit source qualification, not extrapolation
from a census. Arbitrary switching lies outside it.

## Why the run-gap extensions fail

The two-run identity becomes a sum of boundary terms with more switches.
It is false that a common divisor must divide every run gap: the
primitive word 13^3,14,13,14^6 has raw gcd(D,N)=5 while its two
contracting-run gaps are one and four modulo five. The associated
literal rational cycle has 300 distinct phases, minimum greater than
one, a common odd reduced denominator, and G=6.

[[theory/g0_cycles/shifted_gcd/L2778_run_gap_product_supplier/_index|Even a fixed multiple of the product of all run gaps is insufficient]].
For W_n=(13,14)^n(14,13)^n, the geometric factor
S_n=(2^(43n)-3^(27n))/(2^43-3^27) divides both D and N. These are
primitive positive literal rational controls, with physical period 54n
and G=6. Choosing n as a suitable prime's multiplicative order makes
that prime divide the common factor while avoiding every run gap and
any prescribed fixed multiplier. The explicit prime seventeen gives a
primitive 864-phase control. This cancellation concerns the raw closing
gcd; it does not violate the shifted-gcd target after reduction.

The repair that survives these controls uses the actual phase domain:
[[theory/g0_cycles/shifted_gcd/L2779_paired_block_return_exclusion/_index|all cyclic concatenations of (13,14) and (14,13) are excluded]].
The two pair maps have common multiplier 3^27/2^43<1 and centers
1935396044800/1170495537221 and 2353338253312/1170495537221. Each
pair boundary is a convex combination of these centers, hence below
three, whereas an ordinary boundary is at least 2^18. This works for
arbitrary switching within that grammar and uses no Rhin input.
Coverage of general mixed words by this grammar and the two-run class
is not established.

## Full-cycle lattice repair for large block centers

[[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/_index|A cyclic lattice criterion]]
handles common-multiplier blocks without a small absolute bound on their
fixed centers. Suppose their maps are (P*u+N_j)/Q with P=3^T<Q=2^B.
Put D=Q-P, N_0=min N_j, and let S be the product of the powers of two
and three dividing gcd_j(N_j-N_0). Write c_j=(N_j-N_0)/S and C=max c_j.
If C<P+Q, no ordinary cyclic itinerary can use two different intercepts.

Indeed ordinary cyclic closure first forces S|(D*u_i-N_0), because
Q^h-P^h is coprime to six for every positive period h. The normalized
integer z_i=(D*u_i-N_0)/S lies in [0,C] by the convex-center formula.
Its row gives c_(j_i)=z_i+Q*k_i and z_(i+1)=z_i+(Q-P)*k_i. The
range bound forces k_i in {-1,0,1}. At a nonconstant cyclic maximum,
the incoming and outgoing rows would require intercepts z_max+P and
z_max-Q in [0,C], giving C>=P+Q, a contradiction.
The shared ordinary sequence and its full closing row are used before
the range comparison, so this is not a single-phase residue-floor test.

[[theory/g0_cycles/shifted_gcd/L10104_adjacent_swap_block_exclusion/_index|An adjacent exchange supplies the required range bound]].
For a return block W and the block W' exchanging adjacent unequal
letters a<b, their common multiplier is unchanged, while

    |N_W-N_W'|
      = 2^(a+5+B_pre) 3^(a+T_suf) (3^(b-a)-2^(b-a)).

Thus C=3^(b-a)-2^(b-a)<P<Q whenever the complete block contracts.
No positive ordinary cyclic concatenation can use both block types,
regardless of their lengths or how often they switch. If the complete
block expands, both positive affine maps already increase every input.
The two constant-block possibilities require their own fixed-point test.

For example, let A be the mechanical word
t_j=13+floor((j+1)3085/4563)-floor(j3085/4563), and B its rotation by
3325. They differ at two adjacent positions and have normalized gap one.
Both constant fixed points are noninteger, and every mixed cyclic
concatenation of A and B is excluded by the lattice criterion. Yet the
raw closing gcd of A,A,B,B has 98912 bits: with their common P,Q,

    N_(AABB)=(P+Q)(P^2 N_A+Q^2 N_B),
    D_(AABB)=Q^4-P^4.

The large common geometric factor survives. The proof does not require
it to be absent or small. The criterion's
[[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/evidence/_index|exact evidence]]
recomputes this control and the constant fixed points.

## Why repetition does not supply a block cover

Let an m-letter return word W have total T with gcd(T,m)=1. If any
repetition of W is partitioned into consecutive blocks with a common
multiplier, unique factorization of 3^s/2^(s+8b) forces every block to
have the same letter count b and total s. Their average gives s/b=T/m,
so m divides b. Every block is consequently the same power of the same
cyclic rotation of W. Such a partition cannot create two distinct block
maps to which the lattice exclusion would apply. A theorem covering all
words therefore needs an input beyond repeating a word until equal
multiplier blocks appear.

Restoring coprimality for this omitted class also fails in a precise
small example. The mechanical word with m=11,n=5 has raw gcd one, but
exchanging its letters at positions three and four (counting from zero)
gives

    (13,13,14,14,13,13,14,13,14,13,14),
    T=148, B=236, gcd(T,m)=1, gcd(2^B-3^T,N)=7.

Thus even one adjacent perturbation need not retain mechanical
coprimality, as
[[theory/g0_cycles/shifted_gcd/L10107_perturbed_mechanical_coprimality/_index|the exact supplier refutation]]
records. The exact evidence above reconstructs its 296 distinct
physical phases, all greater than one, with common reduced odd
denominator and G=6. This is a rational control satisfying the global
bound, not an ordinary countercycle. Nondivisibility of the entire
closing denominator remains the relevant missing property.

## Residue-growth route and its exact break

Let r(W) be the least positive full-input residue modulo 2^(T+8m), and
let a_m minimize it over all positive-closing m-letter words. Any theorem
a_m->infinity would exclude an ordinary closed word by repeating it:
a_(km)<=u for its same positive ordinary starting value u. This
conditional consumer is elementary.

The proposed supplier a_(m+3)>=2^48*a_m is
[[theory/g0_cycles/shifted_gcd/L2776_grouped_residue_growth/_index|false at m=8]].
The exact a_8 and an eleven-letter word containing eighteen give a
strictly smaller ratio. Every prefix of that word contracts, so imposing
prefix contraction also fails. In particular a possible lower bound
2^(16m) and the weaker divergence a_m->infinity are not proved for all m. The missing
input is a uniform restriction on the new high residue digits under
the full closing condition; neither false recurrence supplies it.

## Endpoint estimates and the correct cyclic minimum

Composition need not preserve the single-row intercept 1/8. For
R_11^100 R_16^115 the positive rational closing coordinate at the
chosen start exceeds 2^156, but 215/[8(1-lambda)]<199. Its minimum
is strictly between 19009/10000 and 19010/10000. The proposed bound
at every specified phase is therefore false, even under positive
closing. It does not give an ordinary countercycle.

For an actual positive rational closing sequence every u_j>1/8, and

    lambda=product_j(1-1/(8u_j)),
    1-lambda<=sum_j 1/(8u_j)<=m/(8u_min).

Thus u_min<=m/[8(1-lambda)] is valid. This bound is at a cyclic
minimum; changing it to a selected endpoint discards accumulated
forcing. `evidence/util/closing_repair_checks.py` directly checks the
endpoint counterexample and product identity. The general minimum
inequality is the displayed elementary product argument.

## Exact remaining link

The class results exclude two-run words, the small paired-block grammar,
and arbitrary mixing of adjacent-swapped complete blocks. L2761 still
needs a restriction on the whole run-boundary sum or another use of the
shared ordinary cyclic sequence that covers the omitted words. The
coprime-total class above cannot acquire a nonconstant common-multiplier
blocking through repetition, and its raw gcd need not be one. Large
cancellation defeats the tested divisor suppliers but is compatible with
the successful lattice argument. An exhaustive return cover or a uniform
argument on the unblocked closing equation is missing.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/_index|The fixed-depth controls and consumer first-repeat tests]]
give further exact limits: any fixed local floor is eventually passed by
primitive noninteger mechanical controls, while the full-cycle lattice
argument remains applicable on its stated grammar. The weighted two-sided
floor is uniform in the alphabet but still only necessary.

Even full L2761 would cover only its explicit return family. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/complete_return_components|noninteger-cell excursion problem]],
the remaining roots and cells, and the crossing-free ordinary-height
branch remain separate gaps. The all-phase comparison consumer is
conditional, and the further bridge to all positive integer cycles
is not supplied. No keystone or independent verification claim is made.
