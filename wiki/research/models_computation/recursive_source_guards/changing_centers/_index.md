---
name: research/models_computation/recursive_source_guards/changing_centers
desc: "Conditional original-rank coverage by rational shadows or a finite relative donor bank; exact guarded payments and the remaining pointwise and binary-block gaps."
tags: []
sources: []
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T15:45:36Z
---

# research/models_computation/recursive_source_guards/changing_centers

[[research/models_computation/recursive_source_guards/_index|..]]

[[research/models_computation/recursive_source_guards/changing_centers/continuation/_index|continuation/]]: Conditional relative-bank payment, failed absolute charges, exact native guards, and the open binary-block exclusion obligation.

[[research/models_computation/recursive_source_guards/changing_centers/evidence/_index|evidence/]]: Complete finite exponent panels for the open unblocking bound and exact native control cycles.

***

The target is the positive-integer Collatz conjecture. The proposed
supplier must carry each prescribed original to a literal native merger
with a positive integral head below that same original's rank. A bound
for one center, a small residual set, or a newly chosen finite lift is
not this supplier. The complete supplier is equivalent to the target;
no strictly weaker keystone is asserted.

All new claims here are author-recorded. The quantitative p-adic input is
the published [[../library/yu_1999_padic_logarithmic_forms_ii/_index|Yu
Theorem 1]], with every parameter of its rational specialization
displayed in L10000 and L10004. The theorem's statement and setup are
checked; its full proof has not been re-derived here.

## Original rank and the complete implication chain

For a positive integer x, let u be its odd part and write
u+1=2^a*3^b*k, a>=1, b>=0, k coprime to 6. Its canonical rank is
rho(x)=2^(a+b)*k, a positive even integer. The odd head
h=2^(a+b)*k-1 has rho(h)=h+1=rho(x). After removing initial
halvings, u follows a odd letters to 3^(a+b)*k-1, while h follows
a+b odd letters to the same point. Thus it suffices to settle the
canonical heads. Rank 2 means odd part 1 and is the base case.

Fix a canonical original n with R=rho(n). If its native orbit meets
the orbit of any positive integer m with rho(m)<R, strong induction
on R pays n. Every donor must meet that inequality against the
unchanged R, including after a long prelude or a change of center.
Conversely, if every orbit terminates, every original meets donor 1.
This is why the universal supplier, including entry and exhaustion,
is C-equivalent rather than a smaller assumed theorem.

The rational-shadow branch is the following conditional sketch. A second
branch, [[research/models_computation/recursive_source_guards/changing_centers/continuation/_index|the finite relative-bank argument]],
replaces its unblocking and positive-carry links with the consumer in
[[theory/models_computation/source_elimination/L10010_relative_bank_coverage/_index|L10010]]
and an open upper growth-rate bound. Both branches retain general entry
and universal original-priced coverage as separate obligations:

1. Normalize an arbitrary positive original to its canonical head,
   retaining R. The preceding elementary calculation supplies this step.
2. Reach an entry with an arithmetic source and affordable potential
   donors. [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the entry for one infinite progression]]:

       N=181549864782+188286357654*j, j>=0,
       A=2N/3+2, K=(2^(N+6)+17)/3^23,
       n=2^30*K-5, R=n+1,
       T^(N+36)(n)=3^A-10, W=floor(N/35).

   Here 2^(N-1)<R<2^N. [GAP 1] An entry for every other canonical
   original, with donors affordable under its own R, remains open.
3. For x0=Y-10, Y=3^A, retain the complete native affine state

       2^t*x_t=3^(o_t)*Y+c_t,
       mu_t=3^(o_t)/2^t,
       S_t=sum_(s<t, letter_s=E) 2^s/3^(o_s).

   [[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_index|L10001 proves c_t=3^(o_t)(S_t-9)-2^t]].
   Thus blocking c_t<-2^t is exactly S_t<9, and it cannot return
   after its first crossing b. The coefficient and constant both stay
   attached to the one original. This identity is held.
4. Bound the first and every later actual rational shadow.
   [[theory/models_computation/source_elimination/L10000_center_family_shadow_bound/_index|L10000 gives v2(Q*3^A-P)<N/70 for the initial O^kE family]],
   Q=3^k-2^(k+1), P=9Q-2^k, k>=4. The exceptional long case
   requires k=2+v2(A-2), which couples height to log A. A=2 is the
   negative source -1 and is excluded from positive entry.
   [[theory/models_computation/source_elimination/L10004_changing_center_transport/_index|L10004 bounds every actual successor against its pulled-back height]],
   with no new exponent or original. [GAP 2] The number and joint
   height of changes before crossing are uncontrolled.
5. [GAP 3] Prove finite b for every prescribed positive source in
   the entry family, preferably with a bound such as 2^b<=A^32.
   The displayed bound is an open candidate, supported only by the
   finite tests below. Entropy and a fixed-center estimate do not
   establish this pointwise input.
6. Given finite b, [[theory/models_computation/source_elimination/L10004_changing_center_transport/_index|L10004 proves positive carry by tau<3*2^31*b*log A+1]].
   Until tau, every zero-tail target -c_t/3^(o_t) has height below
   3^(3b), independently of the number of E letters. If tau<N-1,
   the first positive constant C has rho(C)<=C+1<R. The candidate
   bound in step 5 would ensure tau<N/70 for A>=2^60, leaving a
   separate smaller-exponent range. This conditional bridge is held.
7. [GAP 4] Produce an actual native merger with an affordable donor
   after the crossing or carry change. An affordable constant is not
   itself a donor to which the source is known to merge. [[theory/models_computation/source_elimination/L10002_center_exit_mergers/_index|L10002 proves eight guarded original families pay]];
   their complementary originals remain open.
8. [GAP 5] Exhaust the prescribed originals, including every survivor
   outside the proven guards, then apply step 1's induction. Finite
   success and a zero-Haar-measure remnant do not supply exhaustion.

## Formal grammar, its useful scope and its obstruction

For an integer offset d, the post-first-O companion is
3^(A+d)-1, with positive odd original donor
h_d=2*3^(A+d-1)-1 whenever A+d>=1. Its rank is 2^(A+d),
below R if A+d<N-1. Formal meeting at the same terminal clock t
requires o_t=d+p_t and equal constants; equivalently
S'_t=3^d*(S_t-9). Hence |d|<=t is necessary and finite
exhaustion of those offsets is complete for formal meetings at t.

[[theory/models_computation/source_elimination/L5513_odd_companion_window/_index|L5513 supplies the short-window completeness statement for smaller-rank odd donors]].
Its hypothesis is a bound on both source and companion clocks. Its
even-normalization exception is an even run whose next odd point is
after W. A pinned odd endpoint before W removes that exception for
the preceding finite prefix; it does not remove arbitrary long
companion clocks. The finite exclusions here preserve this scope.

[[theory/models_computation/source_elimination/L10003_negative_grammar_obstructions/_index|L10003 classifies the negative grammar and exhibits two all-offset rational obstructions]].
The constants are generated from -1 by c->c or c->3c+2^t at
clock t. Negative ones are exactly -2^r, 0<=r<=t; no grammar
constant is divisible by 3; positive odd 109 is absent forever.
The rational sources -65/81 and -109/2187-10 clear the floor at
10 and 13 but never have formal capture at any clock or offset.
The second has positive carry 109 from clock 15. These examples
do not refute positive-original coverage. Their actual positive
lifts leave their rational shadows at 129 and 131 and pay later,
at (terminal clock, offset)=(529,-81) and (166,-61).

Automatic capture at the first O after a zero tail is also false.
For exit indices 15 through 160, the two prefixes have only 15
and 12 immediate captures, respectively, out of 146; all possible
formal offsets at each exit were checked. The rational examples
are exactly two all-offset obstructions, not a classification of
every inverse image of zero or every positive grammar hole.

## Failed charges and their repairs

[[theory/models_computation/source_elimination/L10005_unblocking_without_descent/_index|L10005 refutes mandatory descent before floor clearance]].
One prescribed original has word OOOO(OOOOOEEE)^26 through
212 letters, clears at b=204, and has mu_s>=1 and x_s>=x0
through clearance. It has no formal meeting through 212, then
actually pays at (766,22). At its first center exit v, the exact
local budget is B=mu_v(9-S_v); clearance says the sum of m
reciprocal local multipliers is at least B. It forces a multiplier
at most m/B, not at most 1/B. The missing factor m is why a
mandatory height-repayment interpretation fails.

[[theory/models_computation/source_elimination/L10006_cumulative_center_height/_index|L10006 refutes a linear cumulative pullback-height charge]].
The finite positive original lifts of OOOO(OOEOOOE)^(2M+2)
remain blocked, have log A<(14M+52)log2, and have summed
successor heights at least (15M^2+30M)log3. The original may
depend on the length. Grouping the repeated seven-letter word
repairs this example: its one pulled-back target is 81083/9315,
with shadow shorter than 2^34 log A. Arbitrary native words need
not have a bounded period or long homogeneous run.

A pulled-back target already bounds an absolute clock. Summing its
predecessors' heights charges shared prefixes repeatedly. A bound
on one suitable current target is a distinct proposed repair. The
bounded negative-carry phase in step 6 realizes that repair after
finite crossing; before crossing it remains open.

Direct universal entry by x+10=z*3^A does not preserve donor price.
For x=27 one has A=0,z=37 and rho(27)=28. Every integral same-core
pure head has rank z*2^(A+d)>=74. A later native entry is not
refuted, but no general construction is proved; any separation
estimate must also retain the height contribution of z.

## Residual-set estimates and the pointwise test

Let B_t be the native prefixes with S_t<9. Blocking implies
mu_t>1/18, hence o_t>(t-log2(18))/log2(3). Put
p=1/log2(3)>1/2 and z=p/(1-p)>1. The generating-function bound
for the number of words with at least pt-O(1) odd letters is

    #B_t <= constant * (1+z)^t/z^(pt)
          = constant * 2^(H_2(p)*t),

where H_2(p)=-p log2 p-(1-p)log2(1-p)<1. The cylinders thus
give a Haar-null forever-blocked set with Hausdorff dimension at
most H_2(p), approximately 0.94996. L10001 supplies a positive
dimension lower bound: OOOO followed by arbitrary OOE and OOOE
blocks stays blocked, with dimension s satisfying
2^(-3s)+2^(-4s)=1 and s>0.2876. No exact dimension is claimed.

The parameter map j->3^(A0+DA*j) has
v2(Y(j)-Y(j'))=4+v2(j-j'), so these dimension statements transfer
to the 2-adic parameter. They do not show that the exceptional
set omits every nonnegative integer j. A forever-blocked positive
integer would tend to infinity: it cannot be eventually periodic
by L10001, and infinitely many visits to a finite set would repeat
a state. The missing pointwise claim is therefore substantive.

The [finite evidence](evidence/_index.md) replays these exact domains:

| exponent domain | inputs | replay cap | largest b | exponent attaining it |
| --- | --- | --- | --- | --- |
| A=6 mod 4, 6<=A<2^20 | 262143 | 1024 | 251 | 178098 |
| A=A0+DA*j, 0<=j<2^16 | 65536 | 2048 | 297 | 1069964117433218 |
| A=2 mod 4, 2^20<A<2^22 | 786432 | 2048 | 423 | 1276162 |

Every tested input has finite b and satisfies the exact integer
inequality 2^b<=A^32. The third interval is disjoint from the
first. The exponent 32 is a candidate chosen from finite data;
it has no proved universal warrant. The test detects a failure
if it appears, but its success does not narrow the universal
quantifier or prove a bound for an untested exponent.

## Controls and next pointwise input

For the native map O=(a*x+c)/2, E=x/2, put gamma=c/(a-2).
Then

    2^t*(x_t+gamma)=a^(o_t)*(x0+gamma+gamma*S_t),
    S_t=sum_E 2^s/a^(o_s).

The shift is -1 for 3x-1 and 1/3 for 5x+1. Exact complete
cycle replays accompany the finite evidence. The 3x-1 cycle
(5,7,10) has multiplier 9/8 and S_infinity=4; its negative
gamma permits cancellation. The cycle through 17 has
S_infinity=16, so crossing a threshold 9 is also compatible
with a nontrivial cycle. The 5x+1 cycles through 13 and 17
have multiplier 125/128 and unbounded S while remaining
disjoint from the trivial cycle. The 13 cycle even reaches
positive formal carry at clock 190, as checked in L10004.
Thus no generic global payment follows from a threshold or
positive carry alone.

The shadow branch still needs a bound on the least nonnegative
integer exponent whose native word remains in B_t, retaining
the full coefficient, carry, elapsed clock and original R.
The first finite test of 2^b<=A^32 survives. Period grouping
and the conditional height bound suggest targeting a suitable
current rational target rather than its accumulated past heights.
The concrete missing input is a pointwise relation between that
target's height and the fixed A which excludes an infinite
blocked positive original. After positivity, a separate native
capture construction is still needed: the monotone odd-count
argument used before positive carry ceases to hold.

Integrality is used at four exact places: A is an integer in
the logarithmic-form theorem; each lift fixes one positive
original before continuation; a positive integer cannot halve
forever; and every actual donor is a positive integer priced
below unchanged R. Neither rational examples nor density
estimates substitute for these requirements.

The current joint-bank attempt seeks min H<=A^32*3^(t/9), or a recurrent
one-sided cover, for each prescribed original. The consumer is proved,
while the upper bound is open. [[theory/models_computation/source_elimination/L10009_positive_height_cap/_index|The absolute original-carry cap is refuted]];
[[theory/models_computation/source_elimination/L10008_one_child_capture/_index|one-child steering is refuted]];
[[theory/models_computation/source_elimination/L10007_rational_separation_blockers/_index|logarithmic rational separation alone has a scoped 2-adic obstruction]].
None refutes the remaining positive-original relative-bank construction.
The [[theory/models_computation/source_elimination/L10011_binary_block_reduction/_index|exact two-residue integer reduction]]
identifies [[theory/models_computation/source_elimination/L10012_binary_block_exclusion/_index|GE_bin as an additional open exclusion obligation]].
The continuation page retains its finite tests, the new guards, controls,
and the precise missing arithmetic upper bound.
