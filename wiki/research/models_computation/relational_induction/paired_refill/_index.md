---
name: research/models_computation/relational_induction/paired_refill
desc: "Original-priced paired refill runs, a complete seven-head bank, and the open guard coverage problem beyond its fixed-envelope obstruction."
created: 2026-10-28T01:11:29Z
updated: 2026-12-09T06:46:49Z
---

# research/models_computation/relational_induction/paired_refill

[[research/models_computation/relational_induction/_index|..]]

[[research/models_computation/relational_induction/paired_refill/evidence/_index|evidence/]]: Exact word, carry, guard, price, CRT, bounded-detour and ternary-lift certificates for the paired-refill results.

***

The target remains convergence of every positive integer under the shortcut
Collatz map. This construction advances actual trajectories at unequal
clocks, keeps full affine carries and native guards, composes co-orbit
relations, and invokes strictly smaller ordinary integer induction
parameters. Complete guard coverage and a global decreasing trace remain
open. The local results below are author-recorded at tier 0.

## Whole argument and current gap

Write A(m) for co-orbiting of m and 3m-1. Under A(t) for all positive
t<m, every positive integer below n=2m-1 converges: strong induction
on that integer uses halving in the even case and A((N+1)/2) in the
odd case. A positive head h<n co-orbiting with n therefore closes A(m).
Different clocks are legitimate, and co-orbiting is transitive through
deterministic tails. The original price n is never replaced by a later
source value or by another frame's fixed source rank.

The current sketch has the following links:

1. **Held:** native word rules and strictly smaller integer calls are sound.
2. **Held on full displayed guards:**
   [[theory/models_computation/relational_induction/L8242_paired_refill_run_merger/_index|a seven-state paired run merger]]
   retains one smaller original head through arbitrarily long compound
   refills and merges at unbounded altitude over n. The two
   [[theory/models_computation/relational_induction/L8249_phase_offset_mergers/_index|phase-offset merger clauses]]
   give further unbounded initial-run families. The
   [[theory/models_computation/relational_induction/L8248_early_ternary_merger/_index|early ternary clause]]
   closes a complete original-source class inside a finite zero direction.
3. **Held:** [[theory/models_computation/relational_induction/L8243_seven_head_refill_bank/_index|seven explicit original heads supply every refill phase]]
   for r>=13 and q>=5 native blocks. A native run counter terminates
   each maximal run, while the bank preserves the original prices.
4. **[GAP 1]:** close every reachable departure from the bank, including
   subsequent run types, at the original price. The
   [[theory/models_computation/relational_induction/L8244_unbounded_bank_separation/_index|unbounded separation family]]
   prevents a fixed multiplicative source bound by this bank, but its
   r=13 sources already have an earlier smaller joining head. The
   [[theory/models_computation/relational_induction/L8246_deep_guard_inverse_clause/_index|long inverse-word clause]]
   closes a nonempty deeper subfamily, without covering arbitrary
   members by that particular word construction. The
   [[research/models_computation/relational_induction/prefix_grafts/_index|full-carry prefix analysis]]
   treats the corrected r>=15 residual, supplies a genuine half-family,
   and reduces full-guard heads at its odd-run exit to a finite prefix
   problem. More interleaved prefixes and adaptive guards remain open.
5. **[GAP 2]:** cover the rest of the positive integer language and
   supply a decreasing trace across arbitrary successive run types.
   Universal semantic smaller-head coverage is equivalent to the target.
   A finite or recursively parameterized complete presentation is an
   additional desired construction, not an established weaker premise.

No independently confirmed strictly weaker keystone is asserted. The strength
of the restricted exit problem relative to the whole target is unknown.

## Source family and complete phase supply

Set

    V=OOOOEOOOEEE, B=EO V^5, rho=2187/2048,
    n=(2^(11r+3)w-47)/3, Y_0=3^(7r)w,
    w positive odd, 2^(11r+3)w=47 modulo 9.

The source follows OOE V^r to 3Y_0-17. Each B updates
Y to f(Y)=3^34(9Y+19)/2^57. The bank is

    9Y-5, 3^18 Y-1, 3^9 Y-43277, 9Y-37,
    9Y-7, 27Y-10, 9Y-17.

Each entry is the tail of a positive original head below n. Its current
value may be much larger. A seven-state permutation supplies every phase
after any q>=5 B blocks. This is a run closure, not an exit theorem.

For z=3Y-17, A=3^36,D=2^57,C=70*3^35-17D, the integer
M=(A-D)z+C is positive. B is native exactly when 2^57 divides M,
and lowers v2(M) by 57. A maximal B run therefore ends on one
ordinary integer. This local counter can be recharged after a departure,
so it cannot justify induction through arbitrary other run types.

L8242 uses h=(8n+27)/9 with the extra original guard 9 dividing n.
It gives arbitrarily large merger-to-source height ratios before physical
descent. A bounded-clock advantage over descent is therefore false for
this frame. Finite failures of selected near-resonant partners do not
exclude other original-priced partners.

## The EOE exit and a helper relation

At an EOE departure write Y=8t+1. The exact transfer is

    3Y-17 --EOE--> 9t-5,
    9Y-37 --EEO--> 27t-10.

Let J(t) assert that the final entries co-orbit. Its reachable guard
includes t=-1/8 modulo 3^34 and the stronger original progression.
J on that guard remains unproved. Its parameter is not uniformly
smaller than the original m: as w tends to infinity,

    t/m -> (3/32)rho^r(3^36/2^57)^q,

which is unbounded in r or q. Observing t<Y does not license A(t).

[[theory/models_computation/relational_induction/L8247_exit_weighted_rank_obstruction/_index|Two exact J returns and their rank obstruction]]
give parameter transitions

    8u -> 9u,
    256u+180 -> 243u+171.

The first has a finite consecutive binary-valuation run; the second
decreases the ordinary parameter. No fixed real weights in
t*2^(a*v2(t))*3^(b*v3(t)) decrease on both full guards. This
does not exclude ranks adapted to narrower reachable guards or relation
states. Induction on the 3-free part also has an unresolved minimum
class containing every t=3^j, not only t=1.

A tested alternative is a mutual helper R(Y) asserting that the source
and all seven bank members co-orbit for Y>=6. On Y=4u, u>=2,
the native identities

    T_OO(3Y-17)=H_3(3u),
    T_OO(H_0(Y))=H_5(3u)

give a source-to-companion edge conditional on R(3u), with 3u<Y.
This is a legitimate conditional edge, not a proof of R. A smaller
mutually closed family of pair relations could suffice for the original
source-to-head task. Its expanding runs would still need a proved trace;
the displayed edge is an exact first calibration of that approach.

## A distinct long departure and the scope of its obstruction

For r=13,q=5, the complete reachable Y class is fixed modulo
3^273. Ordinary CRT supplies, for every s>=84,

    Y=5+4^s U, U positive odd, U=1 modulo 3.

At 2s further native clocks the source is 9^s U-1, while the bank
values are 3^(s+a_i)U+2 with a=(0,21,5,1,1,8,1). All bank
values are below the original m, every source prefix still exceeds n,
and the ratio to the largest companion is unbounded. Convergence of the
original heads supplies no fixed source bound without another invariant.

[[theory/models_computation/relational_induction/L8245_bounded_inverse_detour_exclusion/_index|The exact inverse-run price exclusion]]
rules out the pure odd chain and every single even detour of at most
4096 doublings on this family. It does not exclude all ancestors.
L8246 deliberately goes outside that bound. A finite even e solves

    4^(e/2)=-2/(3Ystar-17) modulo 3^274.

On a compatible deeper guard, a=2e+9 odd steps followed by e-1
even steps join a positive smaller original head to 3Y-17. The
word is astronomical but its guard, original price and every parity have
a compact exact proof. The 273-digit lifting calculation is a first
test of an unbounded inverse-word grammar, not coverage for arbitrary Y.

The r=13 family is already covered by the earlier head
h0=3^91*w-6, before the five B blocks. Its original price follows
from [2^146-3^92]w>29. Thus separation and endpoint-specific
ancestor exclusions do not make this family an uncovered convergence
instance. The [[theory/models_computation/relational_induction/L8251_original_price_half_ladder/_index|corrected original-price family]]
starts at r=15 and has a new paying half-clause for r=15,...,22.

On the full r=15 ternary guard, the
[[theory/models_computation/relational_induction/L8252_full_guard_prefix_reduction/_index|bounded-prefix reduction]]
retains every carry and gives at most918 prefix letters even when the
price holds only on a finite interval. The one- and two-even-block
sublanguages are completely excluded at the odd exit; additional
interleaving has not been decided. A single even detour for a given Y
needs enough ternary valuation to repay its even work; compatible deeper
classes do not guarantee this for that Y. Guard-adaptive heads, later
meetings, and a smaller closed mutual relation family still need a
complete selector and a decreasing trace.

## Failure scopes, integrality and controls

The separate [[research/models_computation/relational_induction/refill_calculus/_index|short-refill and anchor-decoder analysis]]
still lacks a uniform depth-sensitive terminal bound for non-17-basin
leaves after EO V^s, 2<=s<=19, or a paying transient replacement.
Five short refills having a negative formal anchor is not an arithmetic
image or smaller-head existence theorem.

Finite ternary screens keep their stated depth, coefficient and path
restrictions. Their residuals are not persistent obstructions. Existence
of a never-descending 2-adic path does not alone refute a joint
binary/ternary positive-integer calculus. Failed credit-price inequalities
also do not rule out every state-dependent reweighting. None of these
broader prohibitions is a premise of the sketch.

All sources, heads, induction substitutions and run exponents are
ordinary integers. Signed rational anchors supply finite algebraic word
certificates only; no unproved rational signed orbit behavior is consumed.
Every identity keeps the +1 carry. The original controls remain
disjoint at m=3: (3,7) for 3x-1 and (3,13) for 5x+1. For J,
the 3x-1 entries (4,17) at t=1 also reach disjoint cycles. The
calculus retains these unresolved branches.
