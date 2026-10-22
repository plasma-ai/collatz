---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange
desc: |
  Ordered carry replacement toward positive natural H1 exclusion.
  Mixed exchanges give smaller joins without consecutive source zeros.
  Binary and ternary budgets exclude even source-adapted word powers at
  sufficiently deep odd endpoints and bound finite pump factorizations.
  Unbounded switching still owes actual-source terminal access.
tags: []
sources: []
created: 2026-10-20T22:44:14Z
updated: 2026-10-21T06:38:01Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/adaptive_pumping|adaptive_pumping]]: Periodic corrections have exact ternary endpoint and binary seed budgets.
A repeated mixed block gives smaller joins on a source class, but no
source-adapted word power can undercut a fixed seed at sufficiently deep
odd-run endpoints. Boundedly many adaptive pumps also have a finite
length budget; unbounded switching retains the terminal-access gap.

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/affine_relays|affine_relays]]: Exact affine relays fixing minus one fail at a single zero and,
on a whole H1 word, after arbitrarily many deferred resets.
A smaller join at 111 escapes the functional restriction.
Shadowing a different negative cycle gives actual smaller paths,
but its reset can reach zero or return with a negative zero-count
difference. Whole-H1 availability remains open.

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/distributed_corrections|distributed_corrections]]: Distributed odd insertions give an actual smaller join, but a two-run
family misses every odd multiple of nine. Exact insertion slopes need
unbounded state when corrections continue. Deep odd endpoints shadow
the negative inverse tree only up to their ternary depth. A half-neighbor
reaches the next odd core, but does not track successive cores.

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/evidence/_index|evidence/]]: Exact integer and rational replay of ordered, count-changing and time-changing
joins, including different prefix lifts with long initial odd runs;
monotone and distributed insertions, exact relative affine states,
complete endpoint and core-tracking failures, affine reset boundaries,
point-specific escapes, negative-cycle shadows and their resets,
mixed same-count exchanges without consecutive source zeros,
adaptive-period guards and deep-endpoint separation,
and the finite state/count check for the fixed-count obstruction at 27.

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/mixed_exchanges|mixed_exchanges]]: Mixed exchanges give equal-time, equal-count smaller joins without
consecutive source zeros, with arbitrarily long initial odd runs and
no drop below the seed in the displayed prefix. A whole H1 word still
blocks the fixed shift by three.
Binary-cylinder access gives no height bound, and bounded extra odd
depth cannot produce smaller joins at late H1 run endpoints.

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/monotone_splicing|monotone_splicing]]: Inserting ones and deleting zeros forces contraction but is rigid on
isolated-zero prefixes. An early odd prefix with a late even insertion
has an exact ternary cost and a fixed-seed size bound. Coupled even
insertions can cancel part of that cost, but the entire family with
new ones only at the beginning fails at 27. H1 availability is open.

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/replacement_calculus|replacement_calculus]]: Integer-endpoint actualness and automatic positivity, ordered carry
defect equations, exact count and time scaling, and explicit and
parametric replacement families. Different prefix lifts allow long
initial odd runs and small normalized carry; common lifts expose
anchor and ternary phase conditions.

[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/scope_tests|scope_tests]]: Whole-word H1 obstructions to componentwise rightward exchange and
positive-deficit shortening, a zero-count bound on count decreases,
and exact finite failures of broader comparisons. These scopes do
not refute availability for a least positive natural H1 seed.

***

This is an author-recorded research argument by Plasma AI toward step 3 of
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|the G1-K sketch]].
Its target is a positive smaller seed whose actual orbit joins that of a
least positive natural H1 seed. The entire future must be shared. A matching
finite pd profile is insufficient. The replacement calculus and scoped
obstructions below are proved here at author standing; the H1 availability
implication is open. No positive whole-H1 exclusion link is established.

## Target and editable argument

Use the shortcut map `T(n)=(3n+1)/2` for odd integers and `T(n)=n/2` for
even integers. On a positive orbit put `d_k=v_2(T^k(n)+1)`. A time `p` is
pd when `3d_(p+j)<=3d_p+2j` for every `j>=0`. H1 means

```text
for every V there is K such that every pd p>=K has d_p>V.
```

This is a condition on the complete future. It does not require every
maximal odd run to have large depth. On arbitrary words the pd-free
convention remains as in the keyhole program.

The intended contradiction has these links.

1. Assume the existing (S) consolidation gives a natural H1 seed. Zero
   fails H1. Choose the least positive such seed `n`. The consolidation
   and its standing are those of the parent sketch, not new results here.
2. Choose an actual prefix `w` of `n`, of length `N`, one-count `O`, carry
   `C_w`, and positive endpoint `x`. Find an ordered replacement `v`
   whose integer seed `m` satisfies `m<n` and reaches `x`.
3. The integer-endpoint lemma proves that `v` is an actual prefix and that
   `m>0`. The common future transfers H1, contradicting the choice of `n`.

Link 3 is held. Link 2 is the unproved availability law, including access
to the actual ternary residue of `w`. Counting all words does not supply
that access. In the equal-length, equal-count case, it suffices to find

```text
C_v=C_w modulo 3^O,       C_v>C_w.
```

The upper carry bound follows from integrality and the positive endpoint;
it is not an additional search condition. Different counts or lengths
require the exact scaling in
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/replacement_calculus|the replacement calculus]].
That page also supplies a defect flow for simultaneous ordered rightward
exchanges and count-increasing families with no consecutive source zeros.

For natural seeds,
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_index|L825 supplies unbounded pd times through attained future score maxima]].
Together with H1, this permits a sequence of increasing minimum depths over
the entire future. The missing deduction is from that sequence, and the
exact natural realization, to a replacement in link 2. Neither a finite
sequence of large depths nor an arbitrary-word H1 construction makes it.

## Discriminated routes and post-mortems

**Move every chosen one right.** This gives a positive carry difference
without cancellation. It also has a strict structural limitation: the
last changed one must be followed by at least two source zeros. A whole
infinite H1 word can have all zeros isolated. Thus H1 as a word condition
does not force this subclass of replacements. The proof and its precise
naturality limitation are in
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/scope_tests|the scope tests]].
The broader ordered replacement allows both directions and is not refuted.
A retry restricted to rightward moves needs an additional theorem about
natural H1 seeds; increasing a displacement bound does not repair the
word-level obstruction.

**Use endpoint order to control mixed moves.** The proposed comparison
that a larger source with no consecutive zeros has a larger endpoint at
equal one-count is false. Seeds `249` and `248` have five ones in eight
steps, but endpoints `238` and `242`. This removes that comparison as a
proof of carry maximality. The stronger assertion that a no-consecutive-zero
word maximizes carry in its equal-count ternary class is false, by the
mixed construction below. The replacement route must use the exact residue
and endpoint equation instead of this order comparison.

**Use both signs of displacement at fixed count.** The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/mixed_exchanges|inverse-offset construction gives a same-count family with no consecutive source zeros]].
Its words are `w_L=1^L A`, `v_L=00 1^L B`, of length `35+L`
and count `22+L`, and their carry difference is `3^(23+L)`.
Every source in the prescribed binary class has the smaller join
`m=n-3`. For `L>=2`, every source prefix multiplier is greater than
one. There are infinitely many source multiples of three, so these
also have no smaller direct ancestor. The initial odd depth is `L+3`
and normalized source carry tends to one. In particular,
`274954763679` and `274954763676` join at `565017009356` after
37 steps, with 24 ones each.

This refutes no-`00` carry maximality without requiring a count change.
It does not force the family's suffix at a fixed H1 seed. The whole
H1 word `1^3 0 1^4 0 ...` defeats every equal-time, equal-count
translation by three at every prefix, by the affine reset boundary.
An unequal-count join `111 -> 108` at `167` remains an actual-point
escape, not an H1 example. The mixed family is a positive operation
control; its proposed whole-H1 forcing remains unproved.

**Change the count.** A 30-step source prefix with isolated zeros admits
one extra candidate one and the contraction `m=(n+2)/3`. In particular,
`1901874043` and `633958015` join at `2058665195`. The source starts with
two ones and the larger seed is `1 mod 3`, so this control is not just an
even-seed contraction or the elementary `n=2 mod 3` inverse. This supports
keeping count changes after the rightward obstruction. It does not make
the residue condition automatic at a least H1 seed.

A second 30-step family has two extra candidate ones and a positive
carry difference: `m=(n-4)/9`, with the base join
`9203023867 -> 1022558207`. This gives a stronger sign-controlled
operation. Once its integer condition holds, the positive endpoint
forces positivity and the positive carry difference forces contraction.
Its source also starts with `11`, has no `00`, and is `1 mod 3`.

These two controls both have a forward drop during the displayed
prefix. The positive-carry control also has the elementary smaller
predecessor `(8n-5)/9`, since its seed is `4 mod 9`. They are operation
checks, not compatible test prefixes for a least H1 seed.

A 34-step family gives `29023002619 -> 9674334207`, again by
`m=(n+2)/3`, while every source state at times `1,...,34` is strictly
above its initial value. Its source still has no consecutive zeros;
the base seed is `7 mod 9`. This is a stronger finite test of the
least-seed interface. It proves neither global ancestor minimality
nor H1. At equal times this family remains in the class `n=1 mod 3`.

**Delete the larger neighbor's first even step.** This removes the extra
ternary-class condition. The same carry relation gives an equal-count
34/33-step family `11843133435 -> 5921566719=(n+3)/2`, with common
endpoint `21632881628`. The source is divisible by three, has no `00`,
and stays above its initial value throughout all 34 steps. A multiple
of three has only doubled ancestors, so this source has no smaller
direct ancestor at any depth. No H1 property is inferred for the control.
This operation still has a normalized-carry threshold. For a source
starting with `11`, a positive larger-neighbor offset at fixed count
requires `C_w/3^O>=5-4(2/3)^O`. The whole-word H1 example
`1^2 0 1^3 0 ...` stays below `271/99`, so none of its prefixes
supports this shortening. Deleting one even step repairs the extra
ternary-class condition but does not give word-level H1 forcing.

**Change both count and time with different prefix lifts.** Write the
34/33-step base pair as `A=11843133435`, `B=5921566719`. For each
`d>=1`, choose `z` satisfying

```text
3^d z=B-1 modulo 2^33,
4^d z=-2 modulo 3^(2d),
1+3^d z>=B.
```

The words `1^d w` and `1^(2d)(10)^d v` give an actual smaller join

```text
n_d=2^(d+1)z-1,
m_d=2^(2d)(4^d z+2)/3^(2d)-1.
```

The calculus proves existence of the parameters, positivity, integrality,
contraction and the whole join. These sources have arbitrarily long
initial odd runs and normalized carry tending to one. They have no
consecutive source zeros or forward drop in the displayed prefix;
for odd `d` they are divisible by three and have no smaller direct
ancestor. This supports leaving both time and count free after the
small-carry obstruction. It does not give a natural H1 example.

The source cannot be held fixed while choosing those congruences. More
strongly, for a fixed unit `z`, every candidate `1^e(10)^k v` is
restricted by `a=v_3(4^d z+2)`. For `d>=2,a=1`, no choices of
`e,k>=0` contract. Such sources exist with the same long-run and
forward-growth properties. The exact all-length proof is in the scope
tests. Varying only these two prefix lengths therefore does not repair
actual-residue access; a new candidate family or a global H1 arithmetic
implication is required.

**Prepend the actual path to a fixed count-changing gadget.** This fails
as a uniform repair. The `m=(n+2)/3` control cannot even be prefixed
by a common nonempty all-one word: the new carry difference is not integral
after division by the required power of three. More generally, its common
prefix extension is an inverse path to the positive anchor `1`. The exact
anchor calculation in the replacement calculus identifies this as a return
to an already restricted prefix-recycling mechanism. It supplies no new
whole-H1 forcing theorem. A later local modification that leaves the early
prefix unchanged cannot give an arbitrarily late smaller-seed construction:
if `m<n` shares `s` first parities with `n`, then `2^s<n`.

**Insert ones and delete zeros.** These edits change both count and
time and force contraction whenever the resulting endpoint seed is
integral. Nevertheless, an odd source outside `2 mod 3`, with no
`00` in its prefix, admits no nontrivial integral edit of this kind.
The obstruction is the exact ternary valuation of each terminal odd
run, not a displacement cutoff. The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/monotone_splicing|splicing account proves this rigidity and the sign comparison]].
The initial ternary hypothesis holds for a least H1 seed. The hypothesis
excluding `00` is a scoped obstruction, not an asserted property of that
seed. H1 as a word condition does not force the occurrence of `00`.

**Put an early contraction before a later even insertion.** For the
source `AB`, with `q` ones and carry `a` in `A`, the candidate
`1^e A 0^g B` first reaches
`y=2^g n+(2^g-1)a/3^q`. Its integrality and contraction require
`2*3^(q-1)<=g<e<=floor(log_2 n)`. Thus a fixed source cannot use
arbitrarily late cuts in this family. Allowing an arbitrary initial
word with a bounded number of zeros still leaves a finite bound on
`q`. The attempt needs a change in how the corrections are placed,
not a larger search over these exponents.

**Coordinate two insertions.** The individual reset conditions do not
extend to simultaneous insertions. The splicing account gives an exact
two-site carry equation and the control `20701287 -> 18153471`, with
source word `111` and candidate word `1^16 0^2 1 0^6`. The source is
divisible by three and grows through that prefix. The two insertions
together are integral although the earlier one fails its separate
one-site condition. This repairs that particular cost restriction;
it supplies no uniform access to the actual residue of an H1 seed.
If every new odd step stays at the beginning, contraction bounds the
total inserted zeros. A finite alignment argument then covers every
possible insertion position at a fixed source. The complete family
fails at `27`, even with arbitrary source length and freely coordinated
sites. This terminating control does not refute H1-forced availability;
that implication would still have to force one of the finitely many
possible first joins. Distributed additional odd steps or an unbounded
initial word are different constructions whose availability is open.

**Distribute the additional odd steps as well.** The exact family
`19875+39366q -> 16543+32768q`, `q>=0`, uses source word `1`
and candidate `111110111110000`. Its nine extra ones cannot all fit
in its initial five-one run, and its relative affine map has slope
`19683/16384>1` and positive intercept. It is an actual contracting
join on its ternary class. But the whole family of words
`1^r 0 1^s 0^4`, with arbitrary `r,s>=1`, has no integer seed at
`T(n)` when `9 | n`. Even arbitrary candidate words cannot give a
smaller predecessor of `T(9)=14`. These are scoped arithmetic and
terminating failures; no natural H1 seed is asserted or excluded.

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/distributed_corrections|distributed-correction account maps and tests the candidate proof chains]].
Its exact relative affine state also shows why bounded spacing between
insertions does not produce finitely many arithmetic states: each
inserted letter produces a new slope. A finite-state proof would still
need a preserved region and a law that every terminal state is a join.
Allowing unbounded arithmetic registers or deletions is outside that
particular restriction, but has no supplied H1 liveness law.

**Use the negative inverse shadow or the next odd core.** At an
endpoint `3^d z-1` with ternary-unit `z`, all integral inverse paths
through odd count `d` shadow the negative integer inverse tree of `-1`.
The first extra odd inverse must leave that shadow and meet a new core
residue condition. The distributed family demonstrates a successful
phase exit; the H1-forced choice remains open.
A different exact identity sends `(n-1)/2` to the next source odd core
when the first gap is one and the next depth is at least two. Its
proposed iteration is false: at `495`, the half-neighbor `247` reaches
core `157`, but never the subsequent core `265`. Reaching a core does
not transfer the source's H1 tail. These failures and their repairs'
remaining obligations are proved in the same account.

**Restore an affine relation across long odd runs.** A finite set of
exact relative states cannot support arbitrarily long common odd
stretches unless the relative map fixes `-1`. The natural candidate
`m+1=lambda(n+1)` then has a strict reset obstruction: for a least seed,
whose `n+1` is a ternary unit, and a contracting slope `lambda=2^h3^a`, the sum `a+h`
is negative, and no candidate word restores the fixed point after the
first source block `1^d0`. Deferring the reset does not repair its
word-level forcing: on `1^3 0 1^4 0 ...`, every finite prefix with
a zero still fails, with no candidate-length or reset-count cutoff.
This is an abstract whole-H1 word, not a natural H1 example.

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/affine_relays|affine-relay account proves the failure and tests two changed constructions]].
The actual join `111 -> 55` at `167` shows why a functional reset
cannot be required of a point-specific join: its relative affine map
fixes `167` and does not fix `-1`. Shadowing the negative cycle
`-5,-7,-10` instead gives exact smaller positive paths with unbounded
count differences. Its two explicit reset controls reach a scaled
core or return to the obstructed fixed-point form; neither reaches
a common endpoint. The whole H1 continuation `1^6 0 1^7 0 ...` also
excludes every functional joining identity for the initial translation
`n-4`. Point-specific joins and their source-dependent terminal law
remain open.

**Repeat corrective blocks with the actual endpoint phase.** The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/adaptive_pumping|adaptive-pumping account gives exact binary and ternary repetition budgets]].
The mixed period `R=111110100` supplies the smaller join
`97959 -> 72479` at the one-step source endpoint `146939`, with candidate
word `R^2`. Its progression includes source multiples of three with
arbitrarily large initial odd depth. The fixed period nevertheless fails
at that one-step cut for every odd multiple of nine, at every repetition
count. The failed inequality is the actual ternary valuation condition.

Allowing the period itself to depend on the source does not give an
unlimited correction. Let `L(n)` be least positive with `4^L>=3^L n`.
At the end of any odd run starting at `y>=n` with depth `d>=L(n)`,
no seed `0<m<n` has a joining word `R^k`, for any nonempty `R` and
`k>=2`. Counts, times and periods are unrestricted in this statement.
The proof combines binary actualness at the small seed with ternary
actualness at the deep endpoint; it does not require a ternary-unit core.
A bounded number of adaptive powers and a bounded number of connector
letters also has a finite total-length bound on a nonperiodic common
future. Thus this class cannot be a cofinal H1 supplier.
Earlier joins, other cuts and words with unboundedly many distinct phases
remain outside that conclusion. Adding the individual phase budgets does
not produce a global rank: changing the period replenishes valuation
through an exact determinant term. The ordinary integer reset is a
special case, with its retained local-charge failures. No finite terminal
law for unbounded switching has been supplied.

## Remaining construction

The supported operation leaves both count and time free and changes an
early parity. For a least positive H1 seed `n`, choose an actual source
prefix of length `N`, count `O`, carry `C_w` and endpoint `x`. The
general obligation is to find a word `v`, of length `M` and count `P`,
such that

```text
m=(2^M x-C_v)/3^P is an integer smaller than n.
```

The branch lemma then supplies positivity and the actual whole join.
Zero fails H1, an even least seed would immediately descend, and `1`
fails H1 on its two-cycle. Thus the remaining least seed is odd and
greater than one. It must also be `3 mod 4`: otherwise
`T^2(n)=(3n+1)/4<n` gives an H1 seed below it. In particular its
source begins with `11`, as required by the small-carry test.
A change at source time `L` must have `2^L<n`;
arbitrarily late pd data must be coordinated with an early parity change.

For the tested class `M=N+h`, `P=O+a`, `h,a>=0`, the exact
construction problem is

```text
C_v-2^h C_w=3^O t,
2^h n=t modulo 3^a,
t>(2^h-3^a)n.
```

These conditions are sufficient and necessary within that class.
When `3^a>2^h`, a nonnegative `t` supplies contraction automatically.
The different-prefix family realizes this with `a=2d,h=3d-1` and
`t=3^(2d)-2^(3d-1)-2^(2d+1)>0` for `d>=2`. The same-time
34-step control has `t=-2`; neither sign is excluded from the general
construction.

The exact missing theorem is that the complete H1 floor, natural
realization and least-seed minimality force these conditions at the
actual source residue for some ordered candidate. The families above
choose their source by congruence and do not prove that theorem. The
shorter fixed-count alternative also remains available on suitable
sources, but its positive-deficit law is not forced by word-level H1.

The fixed-suffix test still concerns the actual source, not freely
chosen examples. Its parameters impose the precise inequality

```text
2^a(4^d z+2) < 3^a 2^(d+1) z,
a=v_3(4^d z+2).
```

H1 has not been shown to force it or even the required suffix. Extending
only the two prefix lengths has a complete failure family, so that retry
is exhausted as a uniform repair. A source-adaptive replacement must
alter additional one positions and solve the actual ternary phase while
retaining its contraction margin, or a new global H1 implication must
restrict that phase. The distributed attempts additionally leave an
exact-state and terminal-access obligation. They supply no invariant
region with admissible transitions ending in a join, and no law that
allows a core reset to replace a common future. Further work must
construct that region or an unbounded arithmetic policy with its actual
residue, height and terminal proofs; merely proposing one does not
advance the link. No such construction is currently held. A pigeonhole
over all residues, a finite high-depth profile, and free choice of
congruence parameters supply none of it.

The affine-relay tests make one further restriction explicit. If the
exact relative map at a cut is `H(x)=lambda(x+1)+c`, a join requires
`(1-lambda)(x+1)=c+1` at the actual source endpoint. Insisting on
`c=-1` discards valid smaller joins; allowing `c` to change removes
that restriction but supplies no phase or termination theorem. A retry
must control this actual equality with moving reference values, rather
than repeat fixed-point resets or infer a join from a small slope.

The mixed-exchange account also tests two arithmetic repairs. Binary-cylinder
lifting gives integral inverse words at the actual ternary residue, but
any fixed finite prefix catalogue yields seeds tending to infinity with
the source endpoint. Increasing binary precision has no proved height
saving. At an endpoint of a `d`-step odd run starting at `y>=n`, every
smaller joining seed with `P` odd steps must satisfy
`P>d` and `(3/2)^(P-d) n>=y+1`. Since a natural H1 orbit tends to
infinity, a bounded excess over the exposed run depth cannot suffice
at cofinally late such endpoints. Unbounded excess is permitted; its
phase access and finite terminal law are still owed. Undoing the exposed
run and replaying the source prefix only recovers the original seed.

Repeated-block corrections do not discharge this excess-count obligation.
The adaptive-pumping bounds apply even when repetitions and periods are
chosen from the actual source residue. A continuing construction using
cofinally late endpoints must allow unbounded repetition complexity or
unbounded connectors, and prove a terminal join while retaining the exact
quotients across those changes. Word-level H1 supplies no bounded-complexity
shortcut. These are restrictions on the attempted suppliers, not a new
positive availability premise or a claim that all replacements are exhausted.

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/_index|guarded inverse account supplies the earlier greedy, finite-profile, and prefix-recycling failures]],
while
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_ancestry/_index|the carry ancestry account supplies the live-label, first-query, and normalized-mass failures]].
Their scoped failures remain in force. A signed defect is not by itself a
new finite resource or a decreasing potential.

The keyhole conclusion remains conditional. The permanent `{0,1}` collision,
both conductor signs, NatKR/EZ versus Read, and the distinction between prefix
one-count `O` and ladder index `K` stay unchanged. Export to L527 separately
uses (T) and the L601/L687 interface; no converse bridge is used here.

## Verification scope

The proofs and finite controls are author-recorded and have no independent
review warrant. The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/evidence/_index|exact checker retains and replays the joining and failure witnesses]].
It also checks the finite part of the `27` state/count obstruction; the
two-cycle argument makes that particular obstruction all-time. That
terminating example is not an H1 verdict. The abstract H1 obstruction is
proved with an infinite tail argument, not inferred from the checker.
