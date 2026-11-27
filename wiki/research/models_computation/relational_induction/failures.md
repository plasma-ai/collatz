---
name: research/models_computation/relational_induction/failures
desc: "Exact failure points for bounded catalogues, center valuations, original-price resets, arbitrary driver carries, and mixed real-adic shortcuts."
created: 2026-10-27T17:33:05Z
updated: 2026-10-29T02:41:11Z
---

# research/models_computation/relational_induction/failures

***

The
[[research/models_computation/relational_induction/_index|current proof sketch]]
retains the following distinctions. These failures do not refute
convergence or the complete relational calculus.

## Positive-anchor suppliers after refills

[[research/models_computation/relational_induction/refill_calculus/_index|The full refill-and-crossing analysis]]
records three distinct failures that a continuing proof must not conflate.
Negative endpoint anchor is not sufficient for an anchor-1 identity:
the actual source r=80,w=955 with P=EEEEEOO has anchor -7/128,
all physical prefixes above its original n, and no such image. Five short
refills force a negative anchor, but the actual maximal five-refill source
with w=253429360482828270853 likewise has no anchor-1 image.

The shortest refill EO V has an all-even-work obstruction only within
the coefficient's K+8 odd-letter budget, by
[[theory/models_computation/relational_induction/L8239_short_refill_odd_budget_obstruction/_index|the depth-aware phase bound]].
The native source word has one more odd letter. This obstruction does not
rule out that additional letter, more ternary work or a later endpoint.

At B^q EOE, B=EO V^5, the
[[theory/models_computation/relational_induction/L8240_compound_refill_anchor_barrier/_index|all-clock anchor bound]]
does exclude every nonpositive head anchor for r>=76. Positive rational
anchors after crossing remain possible. The complete specified band/depth
screen gives only inherited clauses, and
[[theory/models_computation/relational_induction/L8241_two_odd_run_supplier_decision/_index|an actual integer excludes the whole two-odd-run class]].
Neither bounded band failure nor this run-class counterexample excludes
more interleaved native words or later meetings. A price-controlled positive
anchor bound or a recursive decreasing trace is the exact missing input.

The successful
[[theory/models_computation/relational_induction/L8237_three_uniform_refill_mergers/_index|long and composed-short refill clauses]]
already close their full guards, including finite zero-direction sources.
The residual at a fixed exit therefore cannot be declared permanent from
the fixed-exit ternary screens alone.

## Literal bounded words and unsupported residual extrapolation

The [[theory/models_computation/relational_induction/L8242_paired_refill_run_merger/_index|paired refill merger]]
has an unbounded altitude and clock advantage over physical descent.
Therefore a uniform bounded advantage is false, even in the compound
residual family. Finite failure of selected lap-offset partners does not
exclude all original-priced companions. The
[[theory/models_computation/relational_induction/L8248_early_ternary_merger/_index|depth-nineteen early clause]]
also closes a complete class inside a finite ternary zero direction.

Existence of never-descending 2-adic words alone does not establish a
permanent residual for an unspecified joint binary/ternary integer
calculus. Such an obstruction needs the precise clause class and an
integer-compatibility argument. The bounded literal result below has
that narrower declared scope.

[[theory/models_computation/relational_induction/L8230_bounded_word_cover_obstruction/_index|The all-odd ternary-reserve theorem]]
excludes every finite catalogue of fixed smaller-source word pairs,
even with binary and ternary guards. Its formal limiting obstruction
has coordinates -1 at 2 and 0 at 3. The diagonal -1 is not a valid
obstruction, since the actual clause n=6a+5, h=4a+3 is native and
smaller on positive integers.

A finite recursive proof with parameterized clocks need not be such a
catalogue. It can reopen this step by proving its unbounded clauses and
trace condition.

Finite residual ratios at one or two ternary refinements do not imply
the same factor for all refinements.
[[theory/models_computation/relational_induction/L8231_guarded_run_merger/_index|The extra-ternary run clause]]
removes n=1296a+1275 at a guard missed by those low refinements.
No nonregularity theorem for the full merger residual, and no unchanged
exponential residual rate, is proved here. Nonregularity of a larger
stopping-time language would not prove it for this smaller language.

## Two centers and unpaid height

The native maps F5(x)=(9x+5)/8 and
F17(x)=(2187x+2363)/2048 have words OOE and V=OOOOEOOOEEE.
For r>=1, choose odd positive v with
2^(11r+3)v=141 mod27 and put

    n=(2^(11r+3)v-141)/9.

Then F5(n)=2^(11r)v-17 and r following V circuits reach
3^(7r)v-17. Every physical prefix expands the positive incoming
value. The valuation vector changes from

    (v2(n+5),v2(n+17))=(5,2)
    to (2,11r).

Conversely, choose odd positive v with
2^(3r+11)v=12603 mod3^8 and put

    n=(2^(3r+11)v-12603)/3^7 > 0.

One V circuit reaches 8^r v-5, followed by r native OOE circuits.
The vector changes from (2,13) to (3r,2). The first example is
57327->61219->68872. Direct substitution proves both constructions;
their congruences force the native parity words. They refute either
fixed lexicographic order on the two valuations, and every fixed
positively weighted sum. Full source and carry information is outside
that obstruction.

The stronger
[[theory/models_computation/relational_induction/L8234_post_exit_same_center_refill/_index|post-exit refill]] shows that even the same center can
reload after two physical steps. Thus merely completing one active
run is not a global descent argument.

Near the -5 cycle, 8^r u-5 reaches 9^r u-5 for positive odd u.
The first post-exit odd donor is 3^(2r-1)u-2. It is already too
large at r=10,u=1:

    1162261465 > 1073741819.

The height accumulated before an exit cannot be replaced by a fresh
zero-height starting condition.

For the even-parameter family with r=15,w=11, the first donor is

    n=1371862870241274205887192162976350994450368680340123,
    q=1377604112916666287860460599863505661932733406308667.

The price q<n is false, but n physically descends at clock 175.
For r=20 the analogous sample descends at clock 243. The run-inverse
repair using the companion 2q+1 was tested with s=0,...,256 and
the full valuation v3(2^s(2q+1)+1), at r=15,20,30.
No such donor pays the unchanged n; the smallest occurs at s=1
and odd count 1, and exceeds q. This finite failed repair does not
exclude all s or all mixed words.

## Driver carries and alternate orders

For y=3^a u+D, lockstep advancement of y and u has formal updates
(a,D) as follows:

| Parity of u | Parity of D | New pair |
| --- | --- | --- |
| even | even | (a,D/2) |
| even | odd | (a+1,(3D+1)/2) |
| odd | odd | (a-1,(D-3^(a-1))/2) |
| odd | even | (a,(3D+1-3^a)/2) |

The odd-odd case at a=0 leaves a state space restricted to
nonnegative powers of 3. More decisively, allowing arbitrary D at
the induction base u=1 gives every positive integer 3^a+D.
That unrestricted base is circular. An invariant for only the reachable
carries could reopen the route; no such invariant is supplied.

A union of two individually useful orders need not be well founded.
The relation allowing either numerical decrease or decreased popcount
has the infinite descending chain

    2^10, 2^10-1, 2^20, 2^20-1, 2^30, 2^30-1, ...

where the first step of each pair decreases size and the next decreases
popcount. Finite success under both orders does not construct one
well-founded combined measure.

## Real and adic series

For the actual parity indicators epsilon_i and cumulative odd counts b_i,

    T^k(n)=(3^b_k/2^k)(n+S_k),
    S_k=sum_(i<k) epsilon_i 2^i/3^b_(i+1).

On n=8^r-5 with k=3r this gives
S_k=5[1-(8/9)^r] and T^k(n)=9^r-5.
A real limit and a 2-adic limit cannot be identified without an
additional theorem. Expanding eventually periodic words give negative
rational initial points by the geometric-series calculation, but this
does not classify nonperiodic residuals.

A finite top bit is not itself decreasing fuel: 2^d-1 follows d
odd steps to 3^d-1. The bit lengths at d=4,10,40 are
4->7, 10->16 and 40->64. A usable positivity mechanism needs more
than the finiteness of the binary expansion.

## What remains open

An original smaller head's convergence certificate supplies a finite
trace only when every unpaid transition advances that actual head and
all its reachable cycle terminals have sound closing clauses. The
[[research/models_computation/relational_induction/head_certificate/_index|head-certificate construction]]
retains the exact failure of the generic terminal axiom: (n,h)=(27,5)
gives (31,2) at clock three. L8262 supplies a boundary only for the first
native mixed contraction chain. Further expanding A returns do not
inherit its original-source coefficient and carry bounds by renaming
the local parameter. L8263 rules out only the specified cycle suppliers;
backward propagation of a complete terminal certificate remains open.

The [[research/models_computation/relational_induction/top_bit_trace/failures|top-bit trace's exact failed-inference record]]
separates original-head budget failures from the live B2 bound. One source
run per head letter fails at (27,11); two with an arbitrary smaller head
fail at (27,5). The genuine top-bit two-run bound is open. The native
post-prefix family in L8265 has certified examples where both fixed-center
scalar ranks increase, and scalar closeness to the remaining head orbit
also increases at an unpaid state. These results leave a global charge
using the complete original source and head carries unresolved.

The [[research/models_computation/relational_induction/paired_refill/_index|complete paired phase bank]]
preserves original prices during a run but does not automatically close
its exits. The source-to-bank ratio is unbounded on the actual family
of L8244. L8245 excludes only a pure odd inverse chain and a single even
detour of length at most 4096; L8246 supplies a longer native clause on
a compatible deeper guard. Neither finite failure nor a nonempty deeper
guard settles complete coverage. L8247 excludes only one fixed weighted
rank family on two full return guards. State-dependent ranks and a
smaller mutually closed relation system remain outside that obstruction.

The bounded signed phase argument and the two donor substitutions are
valid. The exact fixed-exit counterexample and the arbitrary refills are
also valid at their stated scopes. The missing input is a well-founded
source-priced trace condition or a recursive complete guard argument
coupling the crossing grammar to later actual meetings. None of the
failed local measures proves that such an input is impossible.

## Conditional frequency and mixed-state completion

The [[research/models_computation/relational_induction/guard_completion/_index|guard-completion argument]]
retains the exact word-code moment without turning it into positive-integer
coverage. A source's native guard changes an inverse word's ternary cost:
only the excess odd count supplies further digits after necessary constant
divisibility. The [[theory/models_computation/relational_induction/L8256_conditioned_refill_density/_index|constant conditional covered fraction]]
at unbounded merger altitude refutes a uniform conditional decay bound over
all source families. It leaves aggregate horizon-tail asymptotics unknown.
A bounded expected count also fails to force noncoverage: a count identically
one has zero no-hit probability. Neither inference can stop the selector route.

The [[theory/models_computation/relational_induction/L8258_even_departure_run_mergers/_index|unbounded even-departure clauses]]
close genuine complementary guards with the original head. The other odd-run
exits reduce to (u,9u+2). The exact further A(k) substitution on
Y=4804 modulo 65536 has k=(19683Y-54220)/65536. An original-price
CRT lift has k>n, and k/n is unbounded along the lifted families. That
substitution cannot be silently paid against the current large parameter.
A richer mixed-state clause or a different actual merger is still possible.

The [[theory/models_computation/relational_induction/L8260_departure_return_rank_obstruction/_index|two helper return counters]]
terminate their individual runs but recharge each other. Their specified
fixed weighted rank family fails; relation-dependent ranks and avoiding those
macro calls remain outside the obstruction. The universal helper itself is
C-equivalent by [[theory/models_computation/relational_induction/L8259_departure_helper_equivalence/_index|strong induction]],
so its name cannot be used as a weaker proved premise.
