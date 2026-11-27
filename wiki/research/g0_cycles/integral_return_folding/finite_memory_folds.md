---
name: research/g0_cycles/integral_return_folding/finite_memory_folds
desc: "Complete context folds, unbounded binary runs, the preceded double return, and precise finite-memory obstructions."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-28T01:24:51Z
---

# research/g0_cycles/integral_return_folding/finite_memory_folds

The target is L526. Use O=(1), P=(1,2), Q=(1,2,2), with
shortcut words 1,110,11010. These arguments are author-recorded.
The construction improves the complete-source supplier on specified
grammars; it does not supply a parsing of every countercycle.

## The whole-source rank and the held dictionaries

Choose a nontrivial positive ordinary cycle with least lexicographic
pair (primitive exit count, minimum). This is a well-founded pair
of positive integers. The [one-exit base](one_exit.md) and all
strict-exit dictionaries remain applicable. Each comparison uses
one original primitive turn; a descent of a powered presentation's
exit density would not suffice.

For fixed odd mu, the state sigma_(d,c)(x)=(mu x+c)/3^d obeys

    f=(e+c) mod2,
    d'=d+e-f,
    c'=(3^e c-mu e+3^d' f)/2.                       (1)

The invariant is c/3^min(d,0) in Z. It keeps every carry rather
than replacing carries by residues alone. A finite state set closed
under input blocks is not by itself a cyclic supplier: every source
word must have a state fixed after that one word. The dictionaries
below provide explicit assignments from a bounded number of preceding
blocks, and hence meet this extra condition without repeating the word.

[[theory/g0_cycles/L2451_finite_memory_defect_descent/_index|Two finite
memory dictionaries]] prove the following strict-exit descents:

- With mu=23, every O preceded by Q and followed by P,Q is covered,
  including adjacent QOP chains and every P/Q continuation. Four
  states, determined by the last two grouped blocks, save at least
  the number of O symbols.
- With mu=71, every cyclic parsing into P,Q,QOPQ,QOQ containing
  QOPQ saves at least three exits per QOPQ. Five states determined
  by the last three blocks suffice. QOQ-only mixtures are handled by
  [[theory/g0_cycles/L2446_cluster_window_literal_descent/_index|the
  cluster dictionary]].

[[theory/g0_cycles/L2452_unbounded_run_minimum_descent/_index|The mu=73
dictionary]] covers P,Q,W_j=P O P^j Q for arbitrary j>=1. Its
three boundary states close after one source turn, and a fixed
interior P loop supplies every j. It never increases exits. At every
actual source minimum m it has state (4,-28), so its ordinary target
contains (73m-28)/81<m. This supplies strict lexicographic descent
even when exit saving is zero. The positive rational word
W_1 P (QP)^20, with K=110,A=175, has zero saving and shows why
the second coordinate is necessary. No integer cycle is asserted by
that control.

The ordinary premise enters in the full-conductor transfer. A closed
state walk gives 3^d N(t)=mu N(w)+c Delta, and Delta is prime to
six. Only one ordinary source supplies Delta dividing N(w). Positive
conductor and literal target bits then supply positivity and exact
valuations. A<2K rules out the trivial target, and its primitive root
has no more exits than the presented target. No finite open path or
rational fixed point supplies ordinary divisibility.

[[theory/g0_cycles/L2453_double_one_window_descent/_index|The mu=31
dictionary]] covers the full cyclic alphabet P,Q,POOQ. Its three
boundary states reset after every macro, and it saves exactly one
exit per POOQ. It also gives a target minimum at most
(31m+23)/36<m. The other O-run lengths are not inferred from this
double-O result.

## A complete Q-preceded unbounded family

[[theory/g0_cycles/L2454_contextual_long_return_descent/_index|The mu=583
dictionary]] covers R_j=Q O P^j Q for all j>=3, provided every R_j
is preceded by Q or another R_i in the cyclic macro parsing. In atomic
terms each O has at least two preceding Q blocks. There are eight
boundary states, determined by the last three macros. A fixed interior
P loop supplies arbitrarily large and varying j. Every Q or R ends
at an allowed R entry, whereas no P does. This proves the complete
context grammar rather than checking isolated windows.

The full exit potential, including target exits crossing macro
boundaries, saves at least two exits per R_j. The state closes after
one original source turn. This is an exit descent even when the
minimum increases: the positive rational R_6 Q^5 control has K=34,
A=54 and a larger target minimum. It prevents replacing the original
rank by a minimum comparison without a new proof.

Both missing entries have exact failures. With only one Q before O,
the O state is (6,400); evaluated at the P-fixed source -5 it is
-2515/729. Six P blocks reach a state whose value there is +1,
and subsequent pairs of P blocks increase d by one. For j=2 from
an otherwise permitted entry, the final Q gives (5,-268). Five P
blocks reach value -1 at source -5; every subsequent P decreases d
by one. Thus neither omitted case can be added to this particular
finite dictionary with all P/Q continuations. Another multiplier or
an ordinary closed-source construction is not excluded.

## Exact finite-memory equations

Here a synchronizing L-memory fold means a nonempty finite state set
S closed under every block in a specified finite alphabet, for which
every length-L block word sends all of S to one state. This is a
particular construction class, not all finite folds or all ordinary
operations. Normalize mu>0 to be odd and prime to three.

Any such fold containing P and Q has P- and Q-fixed states. Let the
target P-fixed word have numerator n_P in {5,7,10}; its periodic
value is -n_P. A Q-fixed target has numerator n_Q among the ten
length-five weight-three numerators; its value is n_Q/5. Write the
P-fixed state's slope as a, so its map is

    sigma_P(x)=a(x+5)-n_P.

Apply Q^L to this state. It reaches the Q-fixed state, whatever the
initial state was. If the emitted length-5L word has h ones and
numerator n, evaluation at the source Q-fixed point 23/5 gives

    a=(2^(5L)n_Q-5n+5n_P 3^h)/(48*3^h).           (2)

There are only 30*2^(5L) choices in (2). Keep positive slopes of
the form mu/3^d with mu odd and prime to three. Their P-fixed state
is c=5mu-3^d n_P, with the usual integer normalization for d<0.
This bounds mu and d as a consequence of memory L; no independent
multiplier, carry, or height box is imposed.

For each candidate seed s, let S_s be its states reached by all words
of at most L blocks. If a synchronizing L-memory fold exists with
that seed, S_s is its entire reachable core from s: a longer word
has the same image as its last L blocks applied to s. Thus S_s is
closed. Every state in it returns to s under P^L, so it is strongly
connected. Any fixed state of any cyclic word belongs to this core,
by applying sufficiently many repetitions of that word. Extra transient
states in the original fold cannot change a cyclic operation. Checking
closure and synchronization of S_s is therefore a finite complete
decision procedure for the recurrent cores of the stated class.

The [exact replay](evidence/lookback_folds.py) yields 960 candidate
seeds at L=2, with maximum normalized mu 35557, and 30623 seeds at
L=3, with maximum mu 8059679. At L=3 the alphabet {P,Q} has 21
distinct synchronizing recurrent cores. For each of the following
alphabets the only L=3 recurrent core is the identity state
(d,c)=(0,0), mu=1:

    {P,Q,QOPPQ}, {P,Q,QOPPPQ}, {P,Q,QOPQ,POQ},
    {P,Q,POQ,POPQ}, {P,Q,QOPQ,POPQ}, {P,Q,QOQ,POPQ}.

This includes memory at most three. It does not rule out longer
memory, nonsynchronizing finite folds, even or dyadic slope classes,
source-dependent maps, or a restriction using ordinary cyclic data.
In particular it is not a barrier theorem for the full folding frame.

## Why periodic P/Q seeds do not escape

For the normalized state class in (1), every finite periodic orbit of
the P-state map is already a fixed point. To see this, evaluate the
state relation on the source P-fixed point -5. If the state period
is r, the target has A=3r,K=2r. Its value has only a power of three
in its denominator, whereas its cycle conductor is prime to three;
therefore it is a negative ordinary integer cycle. Negating it gives
an ordinary 3x-1 cycle with average factor sqrt(8). If its odd
minimum is m, then 3-1/m<=sqrt(8), forcing m<7. The possible odd
minima 1,3,5 reach either the cycle through 1 or the cycle through 5.
The first has A/K=1 and is incompatible; only the cycle through 5
remains. Every three target steps return to the same target phase,
with two odd steps, so (1) fixes d,c after each P.

The analogous Q statement also holds. Evaluation at 23/5 and
conductor cancellation put the target in (1/5)Z, positive, with
A/K=5/3. Multiplying by five gives a 3x+5 cycle. Its odd minimum
satisfies 2^(5/3)<=3+5/m, hence m<29 because
32*29^3>92^3. The exact odd-start census through 27 reaches only
the fixed cycles through 1 or 5 and the cycles
(19,31,49), (23,37,29). The fixed cycles have ratios 3 and 2;
the two three-odd cycles have ratio 5/3 and shortcut length five.
Thus every periodic Q-state orbit is fixed as well. The replay
retains the actual paths of this finite census.

This closes the proposed period-two-seed repair for P or Q. It does
not force an arbitrary finite P/Q fold to have bounded synchronizing
memory, nor bound all allowed slopes.

## Fixed-H recovery and the long-run obstruction

The [shortcut recovery test](window_calculus.md) for QOPQ starts
at (d,c)=(2,-1) and asks to reach four exact H terminal states.
The tail

    QQPPQPPQQPPPQPQPQPQQQQPQ Q^36 PQQQP

has 65 blocks and reaches (-1,-4/3). The complete source has
K=191,A=313; direct rational iteration confirms a target saving
47 exits under H(x)=(9x-11)/8. The exponent 36 is essential:
replacing it by 37 ends at (-2,-16/9) and does not close.
Also (1,2) goes under P to (0,4), so a d<=0 boundary of the
full reverse closure cannot hold once this predecessor is reached.
These are exact witnesses, not universal H recovery.

For the longer defect, the
[[theory/g0_cycles/L2449_mixed_recovery_literal_descent/_index|guarded
transport]] reaches M_2(x)=(x+2)/3 after QOP^2Q. Its shortcut
state is (1,2), with the same three-step lag as H. A following Q
sends it to (0,3), fixed by Q; this is not an H terminal state.
A following P sends it to (0,4). Evaluating at the P-fixed source
-5 gives target -1 at both states (1,2) and (0,4). Repeated P
therefore emits only ones: d decreases by one per P, and
c=5-3^d. This is an exact unbounded state escape. The small value
M_2(m)<m alone supplies no target cycle or return state.

The escape rules out a finite all-continuations fold containing this
particular M_2 entry. It does not exclude another start, another
multiplier, source-dependent closure, or full ordinary cyclic
restrictions. The existing mixed recovery windows still work.

## Rational denominators and a separate minimum criterion

Allowing sigma_s(x)=(a x+c)/(b 3^d), with a,b odd and prime to three
and gcd(a,b)=1, introduces an actual ordinary divisibility guard
modulo b. The
[[theory/g0_cycles/L2455_rational_fold_residue_constraint/_index|complete
residue quotient]] proves that a finite set closed under P,Q must
cover every residue modulo b: the P,Q affine permutations generate
translation by the unit 3/16. Such a set has at least b states and
cannot synchronize when b>1.

Constant P and Q inputs then require ordinary cycles of 3x-b and
3x+5b with exact ratios A/K=3/2 and 5/3. Their odd minima are
respectively less than 6b and 29b. Complete exact small-start censuses
exclude the twenty denominators listed in L2455 with no bound on
the multiplier, state count, carries or memory. This closes the tested
inverse-dictionary and short-period rational-denominator repairs,
not the full rational fold class. The 3x-217 cycle through 313 has
P-state period 18, so the integer-slope fixed-P argument does not
extend automatically to rational denominators.

The same quotient supplies the ordinary guard for any finite fold
at an unexcluded denominator. After finitely many source turns a
state repeats; three-power denominator cancellation gives an ordinary
target of totals rK,rA. If it strictly lowers the source minimum,
this is a valid descent for a source chosen by minimum alone.
It supplies no original primitive exit comparison. The mu583
minimum-increase control shows why the distinction matters.

For the earlier dictionaries, direct minimum comparisons are available.
At a source minimum m>23/5, mu23 supplies respectively
(23m-45)/32 or (69m-131)/128 after the prefixes 11000 or 1110000,
according as the next macro is P or OPQ. No OPQ endpoint is a global
minimum, because OPQ increases its positive input. For mu71 every
possible minimum, including the first Q inside QOPQ or QOQ, has
state (4,46), giving (71m+46)/81<m. The final Q of either defect
macro cannot be a minimum, since the part after its first Q increases
the input. For the mu37 POQ dictionary the minimum follows a
standalone Q; reversing the last two target exponent-one steps gives
(37m+35)/54<m. The exact affine phase checks are retained with the
[context-fold evidence](evidence/util/context_folds.py). These
comparisons do not assert minimum descent for every finite fold.

## Remaining supplier and continuation

The hardest binary inputs include Q O P^2 Q after Q or another return,
and Q O P^j Q with j>=3 after P. Arbitrary P/Q continuation and
unbounded Q-run count remain part of those inputs. The finite-memory
equations replace a multiplier box by an exact classification at a
stated memory; the mu583 construction shows why a context restriction
can survive after the unrestricted finite alphabet fails. The known
guarded M_j exits still require whole cyclic recovery in the omitted
cases. Mixtures of the independently descended species are not covered
merely by concatenating their tables.

A further exact test starts with a Q-fixed state, whose target fixed
point is n_Q/5. If a complete window X must also fix that state and
its target numerator is n_t, its slope is forced to be

    alpha=(5n_t-n_Q Delta_X)/(5N(X)-23 Delta_X).

For each specified X this is a complete finite candidate equation,
followed by the normalized carry and ordinary row tests. It offers a
different selection condition from a global memory bound. It does
not by itself prove that a surviving state has finite normal closure,
or that a finite list of windows covers the missing source grammar.

The [endpoint replay](evidence/endpoint_folds.py) enumerates every
same-weight target for X=QOPPQ, QOPPQQ and QOPPQQQ: respectively
12376, 319770 and 8436285 words. The normalized class (1) has
respectively 3, 38 and 1283 candidate states. These counts impose no
multiplier or carry bound. They do not certify finite P/Q closure of
the nonidentity candidates.

One can instead connect two distinct fixed-block states. Let the
initial state's source and target fixed values be x_i,v_i, and the
terminal state's values be x_e,v_e. If X has data K,A,N and its
target has weight h and numerator n, comparison of the two affine
coefficients forces the initial slope

    alpha=3^(K-h)(3^h v_i+n-2^A v_e)
          /(N-2^A x_e+3^K x_i).

Here the initial state is alpha(x-x_i)+v_i and the terminal slope
is 3^(h-K)alpha. For P-fixed endpoints use x=-5 and v=-n_P;
for Q-fixed endpoints use x=23/5 and v=n_Q/5. The same replay
enumerates every one of the 2^17 target bit words across QOPPQ,
all three P phases and all ten Q phases, then checks normalized
integrality and the full forced row. Connecting a Q-fixed state to
a P-fixed state yields exactly the identity. The reverse connection
yields 24 candidates, including identity; normal closure of the other
23 remains unproved here. The first verdict exhausts this particular
fixed-endpoint repair, not context folds with nonfixed endpoints.

The mu583 return ends at z=(6,-511), which is neither P-fixed nor
Q-fixed, although zQ is Q-fixed. Its permitted entry states need
not be fixed either. This supplies a concrete next construction:
retain entry and exit states that reach Q-fixed states after a short
Q context, solve their simultaneous affine equations with the defect
row, and prove the resulting context grammar. The complete mu583
dictionary is one positive test. The mu211 dictionary below supplies
the P-preceded j=2 case with nonfixed endpoints. The Q-preceded j=2
cases still need another supplier; the fixed-endpoint tests do not
provide one.

The current alternatives are to derive an unbounded structural
classification of finite P/Q state sets from the two fixed-point
basins above, or to use the simultaneous ordinary inverse rows at
unbounded run count. In the inverse arm the precise lost estimate
is E_t=sum_(i<t)(log32/log27)^i in the bound on total Q length;
it has no bound independent of t. A common-source contraction or
reset must replace that factor, not merely a larger finite census.
These are remaining constructions within this frame, not established
lemmas or a reason to stop the whole attack.

## Complete unbounded binary runs

Write B_k=1(10)^k in shortcut bits. The
[[theory/g0_cycles/L2456_complete_long_binary_fold/_index|two-state mu7
dictionary]] covers every complete cyclic parsing into B_k, k>=1,
and O B_k, k>=3. Its exact tail loop gives arbitrary varying k.
Every carry and every source-target boundary is retained. The saving
is exactly

    #(B_k,k>=2) + #(O B_3) + 2#(O B_k,k>=4),

which is positive at positive conductor. This extends beyond the P,Q
alphabet without truncating the run depth. The omitted O B_1,O B_2
and longer consecutive O strings are not covered by that table.

## A double return with its complete predecessor condition

[[theory/g0_cycles/L2457_preceded_double_return_descent/_index|The mu211
dictionary]] covers P,Q,R=Q O P P Q when every R is preceded by P.
It has eight recurrent states, twenty literal rows and forty-eight
consecutive-row exit inequalities. Every one of the forty-one legal
four-macro contexts has a unique state, and every legal fifth macro
obeys the shifted-context law. This proves closure on one source
turn, including short cycles read with periodic prehistory. It saves
at least one exit per R. Discovery-only initial states are not part
of this cyclic dictionary.

This handles exactly the complementary short return after P, not
R after Q or R. The fixed-P/Q endpoint restrictions in the earlier
classification are not hypotheses of this construction.

## Exact larger-memory census and its limit

The endpoint equation (2) has a fast exact filter: for a fixed P
phase n_P the target's first five bits are forced by the odd slope
congruence. In (2), write its numerator as X. The normalized slope
requires X=16 mod32. Reducing X to the first five target bits gives
n_P 3^h-N(t)=16 mod32, which has exactly one of the thirty-two
five-bit prefixes for each n_P; the classifier exhausts that prefix
domain as well. The remaining 5L-5 bits are enumerated, with no multiplier
or carry cutoff. Each resulting seed must be P-fixed, reach a
Q-fixed state after Q^L, return under P^L, and have a complete
synchronizing core. The
[complete classifier](evidence/lookback_five.py) recomputes:

| Alphabet and memory | Raw endpoint candidates | Fixed-transit seeds | Recurrent cores |
| --- | --- | --- | --- |
| P,Q; L=4 | 953443 | 260 | 24 |
| P,Q; L=5 | 29287128 | 1157 | 25 |
| P=110,B0=11100; L=5, homogeneous B0 output has one exit | 5235376 | 225 | 1 |

These raw candidate counts retain endpoint-word multiplicity and are
not the distinct-seed counts of the memory-three enumeration. The
only additional memory-five P,Q core has mu323 and normalized states

    (4,361),(4,481),(4,562),(5,265),(5,280),
    (5,361),(5,400),(5,508),(6,118).

All cores are independently replayed with rational affine arithmetic.
For mu323, 183 declared contextual extensions are tested in the box
|d|<=60, |c|<=10^60 with at most1000 tagged states. Among the hard
defect species it closes only QOPQ after P and POOQ after P, both
already covered by other dictionaries. The extra OZ and OZZ tests
are the existing P,Q blocks. Every reported escape is only a failed
bounded first test, not an infinite-state or ordinary-cycle theorem.
The exact domain and successful full graphs are retained with the
classifier's input data.

For P,B0, the source fixed values are -5 and19/5. Restricting the
homogeneous B0 target to one exit gives n_B in{19,31,38,49,76} and

    lambda=(2^(5L)n_B-5N(t)+5n_P 3^h)/(44*3^h).

Here the normalized class requires X=44 mod88. Its modulo8 part
forces the unique three-bit prefix with n_P 3^h-N(t)=4 mod8;
the remaining factor11 is tested on the full word.
The same complete endpoint argument applies, and the only listed
core is identity. This does not exclude longer memory, nonunit slopes,
or a minimum-only fold that increases the presented exits of pure B0.
The [source-conditioned account](source_conditioned_targets.md)
gives the separate denominator11 guard and its failed phase repairs.

## A finite-fold obstruction at the full binary alphabet

[[theory/g0_cycles/L2458_finite_binary_fold_obstruction/_index|L2458]]
proves that every nonempty finite affine state set with positive
rational 2-adic-unit slopes and 2-adic-integral intercepts, closed
under O=1 and Z=10, contains identity. Its only O-fixed states are
x and3x+2. The proof has no state-count, multiplier, memory or
odd-denominator bound. The stronger singleton assertion is false:
{x,3x+1,3x+2} is closed. Dyadic and even phase shifts lie outside
the unit class and give source rotations with no rank improvement.

A finite collection of these dictionaries misses some primitive
positive-conductor formal binary words. No conclusion about the
ordinary integrality of the missing words follows. Thus increasing
a fixed memory cannot yield one universal object of this class;
source-conditioned restrictions or an infinite family remain live.
The [closed ordinary landing repair](source_conditioned_targets.md)
uses information that the formal-language obstruction does not have.

Multiple species cannot simply concatenate different mu folds: in
an affine chain the slope changes only by powers of two and three,
so its prime-to-six part is conserved. Other O-run contexts, exponents
at least three, unbounded old suffixes, uniform inverse rejection, and the
full language/height comparison retain their separate open inputs
in the [whole sketch](_index.md). In particular none of these new
dictionaries supplies a polynomial bound on the source maximum.

All new descents use one positive ordinary closed source. The sign
and multiplier enter their state tables and the minimum inequality;
the negative 3x+1 cycle through -5 is explicitly preserved. The
positive 3x-1 and 5x+1 controls remain literal. No nested-path order,
alias-free coding or bounded open continuation is imposed.
