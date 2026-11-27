---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/inverse_word_selection
desc: "Rank-aware inverse normalization, exact finite carry envelopes, two primitive merger families, and the missing successful-row selector."
tags: []
sources: []
created: 2026-10-27T00:40:00Z
updated: 2026-10-27T03:51:31Z
---

# research/models_computation/exact_invariants_and_burst_ranks/source_elimination/inverse_word_selection

***

The target is termination of every positive integer under the shortcut
3x+1 map. The frame is exact source elimination on positive integer
fibers, using a proper rank and literal incoming words. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/primitive_selection|primitive cut analysis]]
supplies the two-prime charge state and its narrower all-clock failures.
The operations below handle general positive meetings and allow the
terminal ternary valuation to increase. They do not force a successful
word for every source.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/even_budget_grammar|complete even-budget grammar]]
handles unbounded odd work by safe adaptive pruning and exact fiber
parents. At complete return meetings it gives a finite weighted rank
recursion equal to the full inverse minimum. Its first-return conjugacy
and explicit descent obstructions leave the same pointwise supplier open.

## Argument from the target to the remaining link

For odd n write n+1=2^i 3^b v, gcd(v,6)=1, and put

    pi(n)=(i+b,v), rho(j,v)=2^j v,
    Q(j,v)=pi(oddpart(3^j v-1)), o=(1,1).

Extend pi through odd part. The odd members of a fiber are
2^i 3^(j-i)v-1, 1<=i<=j. Their initial odd runs reach the same even
value. Thus the quotient retains termination and rho is proper on its
states, not on all even multiples treated as distinct integers.

1. [GAP 1 closed at author standing.] A merger Q^u(x)=Q^v(p) gives
   h=sum_(i<u)L^i delta_x-sum_(i<v)L^i delta_p, with
   (I-L)h=delta_x-delta_p and norm_1(h)<=u+v, where L is pushforward
   killed at o. Both clocks are charged.
   [[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250 supplies finite-stage summability]]
   for the positive source a(j,v)=2^(-j)v^(-2), whose log-square
   moment is at most 66, using fixed catalogues of 8/9 contractions.
2. [GAP 2 false.] Fixed return depth and the specified bounded incoming
   budgets are not complete suppliers. The exact scopes are retained in
   L5251-L5259. In particular,
   [[theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/_index|L5483 excludes fixed finite catalogues of smaller-value literal mergers]],
   not every canonical-rank reduction by a larger incoming integer.
3. [GAP 3 partially constructed; global selection open.] For every
   nonabsorbing source x, find either an actual future rank decrease,
   absorption, or a literal merger into a lower-rank fiber. The
   [[theory/models_computation/source_elimination/L5264_rank_aware_inverse_normalization/_index|rank-aware normalizer]]
   and [[theory/models_computation/source_elimination/L5265_valuation_layered_carry_envelope/_index|finite carry envelope]]
   are exact tools. The
   [[theory/models_computation/source_elimination/L5266_two_primitive_rank_paying_families/_index|two primitive families]]
   give new paying guards, including a nonpacket progression, but not a
   covering theorem.
4. [GAP 4 open, equivalent to the target.] Increasing finite catalogues
   yield a residual whose mass is the original a-mass on nonterminating
   components. Reassigning an atom is not absorption. Vanishing of the
   residual would imply C by
   norm_1(sum_(i<N)L^i a)/N <= norm_1(b_J)+2 norm_1(H_J)/N,
   first taking N to infinity at fixed J, then J to infinity. The
   existence of the residual does not establish its vanishing.

The full pointwise supplier in step 3 is itself equivalent to C. Proper
integer-rank induction proves one direction; under C every source merges
with the terminal fiber. In the finite-envelope form one can take a
meeting at 1 and the incoming word OE from head 1. This is an equivalent
form with a concrete acting tool, not a strictly weaker keystone.

## Exact finite tool and its limit

Write I_a(z)=(2^a z-1)/3. At a position with k odd inverses remaining
and terminal valuation nu=v3(p+1), the period 2*3^(k+nu-1) permits
run shortening with nonincreasing canonical rank. The period larger by
three preserves exact nu. A paying head can be made canonical using
nu additional inverse O letters, which must be charged.

The rank bound gives

    2^a m+2 < 2R(3/2)^(k+nu),  2^(nu+1)<R.

Consequently these exponentially large normalization periods are already
inactive on the deep portions of paying words. Fixed-depth finiteness
does not give a bound on depth or an inevitable new digit of the source.
There are even arbitrarily long normalized nonpaying words from a fixed
positive ternary unit z. At each step choose the unique a in 3,...,8
with 2^a z=4 mod 9. Its inverse macro is canonical and increasing.
For any finite length at least two, normalize the last exponent modulo
six; the resulting head still exceeds the original z. This refutes
descent required of every candidate branch, not an existential bound
for a selected paying witness.

Whole blocks can escape single-run inactivity. If A and B are the
carries of equal-clock/equal-odd blocks, replacing A by B>A before a
suffix with s odd divisions retains terminal valuation at least nu when
3^(k+s+nu) divides B-A. A necessary condition is

    3^(s+nu) < 2^(r-k).

Thus bounded local blocks cannot absorb arbitrary remaining odd depth in
this safe class. The four exact block witnesses below escape only the
specified finite precisions; they are not asserted to precede forward
rank descent for every original.

| Precision | Original word | Replacement word | Head decrease |
| ---: | --- | --- | ---: |
| 1 | OOEOEEEE | OEEEOEEO | 6 |
| 2 | OOEEEOEEEE | OEOEEEEEEO | 18 |
| 3 | OEOOEEOEEEEEE | OOEEEEEOEEEEO | 54 |
| 4 | OOOEEEOOEEEEEE | OEEEEOEEEEEOOO | 162 |

For fixed r,k, retain the maximum carry separately modulo 3^(k+nu).
The finite test is

    A_nu=M_(r,k,nu)(2^r z+3^k mod 3^(k+nu)),
    2^nu(2^r z-A_nu+3^k) < R*3^(k+nu).

L5265 proves that some eligible layer succeeds exactly when a paying
odd head with those clocks and odd count exists. Numerical minima alone
fail at z=35: the heads 981 and 995 have ranks 982 and 664. Keeping a
fixed ternary precision also cannot justify arbitrary same-continuation
pruning: [[theory/models_computation/source_elimination/L5267_fixed_precision_pruning_failure/_index|L5267 constructs exact counterexamples inside one positive inverse tree]].
That result does not compare minima over all alternative continuations.

## Two guards that actually pay

L5266 proves, for every j>=0:

| Original n | Incoming p | Literal clocks | Quotient clocks | Rank contraction |
| --- | --- | --- | --- | --- |
| 1317690363+103079215104j | 950880807+74384733888j | 34,5 | 11,1 | <8/9 |
| 48127+25165824j | n-2 | 21,21 | 4,5 | <2/3 |

Neither original path pays its rank before or at the displayed meeting,
and both meetings are primitive for every j. The first uses a negative
dyadic shadow, keeping both denominator directions available. The second
has v2(n+5)=2, outside n=2^(3l+1)C-5 for l>=1 and odd C. Its incoming
valuation can increase with j. The cochain norms are bounded by 12 and 9,
so these families fit the held finite-stage consumer.

These are genuine first tests of whole-word comparison with distinct
parity blocks. They do not construct a transitive global order or select
their own guards on an arbitrary original integer.

## Two overstrong supplier requirements fail exactly

**An incoming merger strictly before every forward rank decrease.**
For n=123 the rank is 124 and its prefix is

    123,185,278,139,209,314,157,236,118,59.

The first rank decrease is clock 7 at 236, whose odd part 59 has rank
40. The 41 canonical odd heads p<123 with p=1 or 3 mod 6 have complete
resolved orbits whose union has size 174. It contains none of the
original states through clock 8 and first contains the clock-9 value 59.
The evidence computes the entire union, not a truncated incoming tree.

Every other odd representative of a lower-rank fiber lies on its
canonical representative's initial odd run. An even incoming head either
reaches its odd part before the meeting, or uses only E steps to reach
it. The former case is covered by the union; in the latter the meeting
itself already has lower rank. Hence no lower-rank incoming head, at any
incoming clock, meets this original before clock 7. Ordinary forward
payment must remain an alternative. The full supplier is not refuted.

**Equal-clock/equal-odd smaller-value mergers alone.** For a resolved
integer define H(n)=tau(n)-2*kappa(n), where tau is first hitting time
of 1 and kappa counts odds. L5261 gives the all-clock cocycle. A merger
with equal clocks and odd counts requires H(n)=H(p). Explicit resolution
gives

    H(27)=-12,
    p=1,3,5,7,9,11,13,15,17,19,21,23,25,
    H=0,1,2,1,1, 2, 3, 2, 3, 2, 4, 3, 2.

Thus no smaller positive odd p<27 has such a merger at any clock.
Larger values with lower canonical rank, unequal charges and forward
payment remain available. This is not a counterexample to C or to the
general rank envelope.

## Complete bounded tests and their scope

The following inputs have no paying inverse word in the tested grammar:
at most four arbitrary-exponent I_a macros, followed by the full
canonical inverse O tail, from every original odd meeting before first
forward rank payment. Exponents were not cut off heuristically. With j
raw macros remaining and nu_max the largest possible paying valuation,
the finite search follows the necessary bound

    (2^a x+2) 2^(j-1+nu_max) < R 3^(j+nu_max).

This bound makes the grammar finite. The canonical tail is charged but
does not increase the raw-macro parameter. At clock zero each source is
divisible by three and admits no odd inverse. An earlier even meeting
can be continued by E letters to its next odd meeting without adding an
incoming odd division; its rank is unchanged along those E steps. This
covers even meeting clocks for this scoped test as well.

| Source | First rank payment, any state | First rank payment, odd state | Search calls at depth four |
| ---: | ---: | ---: | ---: |
| 15392350127833709010939 | 84 | 86 | 220980 |
| 196950514683 | 32 | 34 | 10417 |
| 800352832096173599005457669115 | 104 | 106 | 868565 |

Every finite search completes below its declared cap. This does not
exclude arbitrary raw odd depth. These inputs already have the displayed
forward payment; their unresolved role is an earlier incoming supplier,
not the full supplier or the conjecture.

## Post-mortem and next link

The normalization attempt improves the finite representation, but its
period growth leaves the hard depth regime untouched. Retaining valuation
layers repairs the false least-value shortcut and produces a nonpacket
family. Whole blocks escape the bounded-local-replacement restriction.
These successes justify keeping variable-length comparisons, both clock
charges and the original rank threshold.

The exact missing implication is a successful-row theorem: for every
nonabsorbing positive original n of rank R, some actual meeting
z=T^t(n), incoming r,k and valuation layer satisfy the strict envelope
test, or the forward path already pays. Appending the actual next letter
only preserves existing heads. It does not force another branch of the
maximum recurrence to improve them. No well-founded measure on the full
complement has been proved.

The next construction is a comparison rule for compatible compositions
of distinct variable-length blocks, retaining the growing valuation
precision. Its first calibration is the equal-clock pair in L5266 and
the unequal-clock dyadic family; any claimed closure must preserve
transitivity, literal guards and rank payment when they compose. The
fixed-precision L5267 pair is a mandatory failure test. A finite-length
search, eventual zero source digits or a density of eligible rows cannot
replace the same-original improvement theorem.

All statements here remain at author standing. The native control
guards of the positive families fail at the second O. Generic
normalization, residue recurrences and analytic consumers are compatible
with the controls' cycles and assert no universal termination.

## Evidence

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/_index|finite evidence and its exact domains]]
retain the witnesses, affine reductions, resolved unions and bounded
grammars. Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/main.py
