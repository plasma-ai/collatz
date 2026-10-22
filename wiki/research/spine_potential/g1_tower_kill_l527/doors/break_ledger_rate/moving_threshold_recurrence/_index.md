---
name: research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/moving_threshold_recurrence
desc: |
  Exit-price recurrence screening: an exact geometric null, its bank-payment
  pushforward, and a coalesced gap-one return count. The count remains H1-free;
  quantization is word-determined; finite cosets supply no tail exclusion.
  Raw payment excess reverses under block deduplication. No tower kill follows.
tags: []
sources: []
created: 2026-10-20T01:24:19Z
updated: 2026-10-20T01:24:19Z
---

# research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/moving_threshold_recurrence

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/moving_threshold_recurrence/evidence/_index|evidence/]]: Exact geometric and exit-conditioned nulls with mutations, the complete
exit and block censuses with independent controls, four mandatory schedules,
saturated-coset and H2 witnesses, and endpoint-count assembly checks.
Finite diagnostics only; no divergent-orbit rate law is certified.

***

**Outcome.** No pd-history-conditioned exit-price law closing the tower horn
is established. The strongest true recurrence estimate obtained below is an
endpoint-only short-return count, with an explicit moving-bank specialization.
Its first failed screen as an exit-price law is the conclusion's currency:
an upper count neither forces a low return nor supplies an additive exit
payment. Independently, its proof survives removal of H1 and fails H2 overlap.
The bank-quantization and finite-coset suppliers fail the cylinder-coordinate
screen. These are failures of the specified suppliers,
not a proof that a tail-sensitive recurrence law is impossible.

All new arguments and computations here are author-recorded, tier 0. The
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|owning
door]] supplies the operative bar and its existing obstructions. The
[[research/g1_tower/shared_break_ledger_l428/routes/stretch_exit_block_form/_index|block
form]] fixes the injection sites: the two endpoint mantissas and the exit
carry. No automatic or tower seed-integrality assertion is assumed.

## Target and attempted composition

Use the shortcut map `T(x)=(3x+1)/2` for odd `x` and `T(x)=x/2` for even
`x`, with `x_t=T^t(x_0)`. Put `a_t=v2(x_t+1)`. A maximal-odd-run anchor
`r` has `d=a_r>=1`, `x_r+1=2^d m` with odd `m`, and even exit `e=r+d`.
The next anchor is `r'=e+g`, where `g>=1`. Its coordinates satisfy THEOREM U

    m' 2^(d'+g) = 3^d m + (2^g-1).

A time `t` is pd when `3a_t-2t` is a maximum of the same score over all
later times. The anchor clearance is

    Q_r = max(0, max_(anchors rho>e) (3a_rho-2(rho-e))).

The hypothesis to be excluded remains exactly H1 in its eventual form past
the first anchor:

    for every V, eventually every pd anchor r has Q_r > V.

[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] gives this
TENDING formulation at tier 1. An exit is every complement of
`g=1, m'<=m`, including zero-prelude exits.
[[theory/g1_tower/L594_exit_regime_r1_r2/_index|L594]] supplies the held
narrowing, at tier 1 with its stated dependence on L579(iv); it gives no
exit density. The intended composition was:

1. Use the order sieve and the endpoint-only unit relation to bound access to
   low banks after nonconsecutive excursions, uniformly under pd-history
   selection and a threshold increasing with clearance.
2. Convert that restriction into a lower price at the generalized exits, in
   the block's injection currencies, with each charge accounted for once.
3. Accumulate it using TENDING and contradict
   [[theory/g1_tower/L578_clearance_financing_cap/_index|L578's financing cap]]
   and [[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579(vi)'s
   bank telescope]], with all-hop counts and bank levels kept distinct from
   pd counts and bank increments.

Step 1 has the precise upper-count output below. The attempted implication to
step 2 fails: excluding short low-low returns leaves the option of high banks,
and the counting argument does not consume the eventual clearance threshold.
No implication from this output to the target is claimed. L578 remains tier 0;
L579 is tier 1, and its sharper divergent-tail error constant carries its
recorded L683 dependence. No new argument here uses that sharper constant.

## Exact null and its injection-currency pushforward

Fix positive `d,g`. The source mantissas with this exact gap are one odd
class

    3^d m = 1+2^g (mod 2^(g+1)).

Modulo `2^(g+K)` the class has `2^(K-1)` members. Its quotient
`u=(3^d m-1)/2^g` ranges bijectively over the odd classes modulo `2^K`.
Therefore, for `1<=k<=K`, exactly `2^(K-k)` members have
`d'=v2(u+1)>=k`:

    P(d'>=k | d,g) = 2^(1-k).

The final cell is a censored tail. After one more lift bit, exactly half its
members have depth exactly `K`, and half are deeper. Independently,

    P(g=t | d) = 2^(-t),                   t>=1,
    P(g=t | d,g>=2) = 2^(1-t),             t>=2.

The second formula is the entry-tree null. Using it on all `t>=1` gives total
mass two. These are finite residue-class counting identities, hence Haar
probabilities in the inverse limit. They assert no independence after suffix-pd,
first-exit, or low-return selection.

The conditioning issue is visible before any census. A pd source requires
the next anchor's score to be no larger than its own, hence

    3d' <= 5d+2g,       d' <= H(d,g) := floor((5d+2g)/3).

Conditioning the geometric law on **this necessary inequality alone** gives

    P(d'>=k | d,g,d'<=H) = (2^(H+1-k)-1)/(2^H-1),  1<=k<=H+1.

This is not the full source-pd conditional law, since later anchors impose
further restrictions. Already at `d=g=1`, it gives `P(d'>=2)=1/3` and
`P(d'>=3)=0`, versus the unconditioned values `1/2` and `1/4`. Using the
geometric reference in a pd-selected stratum is therefore a descriptive
comparison only, not a conditional-law test. In particular, any attempt to
promote the unmodified geometric tail to a pd-history recurrence law first
fails at its conditioning hypothesis.

On a `g=1` bank-rise exit put

    h(d) = floor(log2(3^d))-1,
    B = floor(log2(m'/m)).

Then, **exactly**, `d>=2`, `1<=d'<=h(d)`, and `B=h(d)-d'`. To see the
last equality, write `m'/m=(3^d+1/m)/2^(d'+1)`. For `d>=2`, adding
`1/m<=1` cannot cross a power of two: equality `3^d+1=2^a` is excluded by
reduction modulo eight. Thus the floor is unchanged. In particular, this
dyadic bank quantum reads only the depth word.

The correct reference on the **exit** multiset is consequently the geometric
law truncated to `d'<=h`, not the unconditioned law:

    P(B>=j | d,g=1,bank rise) = (2^h-2^j)/(2^h-1),  0<=j<=h,
    E(B | d,g=1,bank rise) = ((h-2)2^h+2)/(2^h-1).

The tail probability is zero for `j>h`. The full payment still contains
`epsilon=log2(1+1/(3^d m))`; the formula does not erase it from THEOREM U.
It proves only that the integer bank-price quantum supplies no additional
arithmetic information beyond the landing-depth distribution.

There is a relevant distinction between one-hop and suffix conditioning.
On this bank-rise face, `d'<=h(d)` already implies `d'<=H(d,1)`, since
`log2(3)<5/3` follows from `27<32`. Thus the preceding next-anchor pd
barrier adds **no restriction** to this exit-conditioned null. A later
anchor can still change it. For an exact example fix `d=2`, both following
gaps one, and require the source score to dominate the next two anchor
scores. The first landing depth is `d'=1` or `2`, with weights `2/3,1/3`
before this score filter: each fixed finite parity prefix maps its source
class bijectively onto the odd landing classes, so the next fixed gap leaves
these weights unchanged. The next depth `d''` must satisfy

    3d'' <= 14+2d',

so its geometric survival factors are `31/32` and `63/64` respectively.
Consequently the bank tail after this finite necessary-pd filter is

    P(B>=1 | these conditions) = 124/187,         not 2/3.

Direct enumeration of odd `m` modulo `2^14` gives depth counts `(1024,512)`
before and `(992,504)` after the filter. This is an exact finite cylinder
calculation. It is still not the full suffix-pd distribution; it shows why
carrying the unmodified geometric reference through a later score condition
requires a new argument even on the bank-rise face.

## A true moving-threshold count, and its failure as a demand law

The general endpoint-only counts already occur in
[[theory/g1_tower/L612_low_low_hop_census/_index|L612]] and
[[theory/g1_tower/L613_pair_uniform_census_rate/_index|L613]], both tier 0.
The following gap-one specialization coalesces the unit carries before applying
the [[theory/g1_tower/L611_ess_uniform_count_import_row/_index|tier-1 ESS
import interface]]. The imported theorem is consumed as published; this is
not a new source verification or a novelty claim.

Fix a `W`-hop word with every gap one, depths `d_0,...,d_W>=1`, and fixed
odd endpoint mantissas `a,b`. Set

    z_0 = 3^(d_0+...+d_(W-1)) / 2^(d_1+...+d_W),
    z_(i+1) = 3^(d_(i+1)+...+d_(W-1)) / 2^(d_(i+1)+...+d_W),  0<=i<W.

The block relation, divided by its landing term, is

    (a/(b 2^W)) z_0 + sum_(0<=i<W) (1/(b 2^(W-i))) z_(i+1) = 1.       (R)

Regard the rational tuples as elements of an algebraic closure of `Q`.
All left terms are positive, so no nonempty left subsum vanishes. As the depth
vector ranges over `Z^(W+1)`, the `z`-tuples form a fixed multiplicative group
of rank `W+1`. Indeed,

    z_0/z_1 = 3^d_0,
    z_(i+1)/z_i = (2/3)^d_i       (1<=i<W),
    z_W = 2^(-d_W)

recover every exponent. This is an injective group homomorphism; its image
has the stated rank. Constants arising from the fixed gaps are in the
coefficients, not extra generators. ESS therefore gives at most

    A_W = exp(C_W),
    C_W = (6(W+1))^(3(W+1)) (W+2)                             (C)

such words for each ordered pair `(a,b)`, uniformly in that pair. For `W=1`,
`C_1=8,957,952`. This improves the count constant on the specified face; it
does not change what the count controls. The argument uses the bridge algebra
of [[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580(b)]],
at tier 0, and independently checks the coalesced normalization and recovery.

On a divergent positive orbit, distinct occurrences with fixed endpoint pair
and the same word would repeat the source value `2^d_0 a-1`, forbidden by
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29's visit-once
property]], tier 1. With `q_M=ceil(M/2)`, **any subset selected by pd history**
of forward pairs with both banks at most `M`, span at most `K` all-anchor
hops, and every intervening gap one has size at most

    D_M(K) = q_M^2 sum_(W=1)^K exp(C_W).                       (MR)

Selection may depend on the entire suffix: a subset cannot exceed the common
unselected count. This is a deterministic count, not a conditional probability
assertion. It bounds all such pairs over the whole orbit, so it also bounds
them in every window without a starting-index restriction.

Here is an explicit moving-bank version, including constants. For integer
`V>=1`, let

    N_V = 2^V,                 M_V = 2^floor(V/8),
    K_V = max({0} union {k>=1 : k<=2^floor(V/4), 8C_k<=V}).

For `K_V>=1`, using `e<4` in (MR) gives

    number of selected low-low pairs with span <= K_V
        <= 2^(3 floor(V/4)).                                         (M)

Each of the three factors `q_M^2`, `K_V`, and `4^C_K` is at most
`2^floor(V/4)`. Both `M_V` and `K_V` tend to infinity. The first nonzero
`K_V` occurs at `V=71,663,616`; the constant is explicit and enormous.
For `K_V=0` the short-pair count is zero by definition.

In a window of `N_V` consecutive anchors whose internal gaps are all one,
partitioning the low-bank positions into greedy groups separated by more than
`K_V` gives

    # {m_i<=M_V} <= ceil(N_V/(K_V+1)) + 2^(3 floor(V/4)).               (P)

To justify the packing, keep the first low position and then the next low
position more than `K_V` beyond it, iterating. At most
`ceil(N_V/(K_V+1))` positions are kept; each discarded low position forms
a distinct counted short pair with the last kept one. The low-bank fraction
therefore tends to zero. This is an **all-anchor** assertion; no pd-density
transfer is implicit.

**First failed screen: the currency conclusion.** The exact proposed supplier
is (MR), with moving specialization (M) and packing consequence (P). Its
attempted exit-price conclusion would require an additional inequality that
turns the missing low-low pairs into payment at the block's endpoints or exit
carry. No such inequality follows: every selected pair set may be empty,
including when all banks exceed the threshold. The supplier therefore fails
as a complete demand law at this earlier screen; no later screen pass is
claimed for the missing implication.

**Independent H2 failure.** Nothing in (R)–(P) uses `Q`, H1, or even
unbounded depth. One may set `V` using a clearance threshold, but that does
not insert the TENDING quantifier into the proof. The proof survives deleting
H1 entirely, so it fails the door's H2-overlap requirement. An arbitrarily
selected pd-history subset does not repair this: the uniform upper count
only removes possibilities. It cannot force a low landing, locate an
exception, or charge repeated bank levels as additive exit expenditure.

For the original target the still-missing implication is concrete: TENDING
must force more low-return pairs within the relevant moving span than (MR)
permits, or force another injection payment with a proved upper budget. No
such lower supply, span localization, or budget inequality has been obtained.
The existing smooth-support exclusion does not supply it: it forces support
to escape fixed finite sets and has the same H1-free direction. The order
sieve also supplies no nonconsecutive memory. Seed `97` has consecutive
anchor coordinates

    (d,m)=(1,49) -> (1,37) -> (3,7),          gaps 1,1.

Prime seven disappears and returns although `ord_7(2)=3` divides neither
gap nor their sum. The two-hop bridge carry is `3+4=7`. This refutes that
extension of continuous persistence, not a theorem about all long returns.

## Ordered screens and the surviving complement

| Screen | Endpoint count (MR) | Bank-rail supplier | Adaptive-coset supplier |
| --- | --- | --- | --- |
| Admission and PRE-KILL input class | Genuine family-level Diophantine input; not a fixed-polynomial valuation | `B=h(d)-d'` is word-determined; first failed screen | Finite residue refinement alone is cylinder data; first failed screen |
| Injection-currency conclusion and hop autonomy | **First failed screen:** endpoint count couples several hops but supplies no exit-payment lower bound | Full ratio keeps the epsilon term; no extra bound follows from the lattice identity | On `g=1`, exit carry is one; odd-carry novelty is identically one |
| Saturated coset | Does not assert novelty on that coset | No universal novelty price is inferred from bank rise | L597 forbids pricing the saturated reset coset; disjoint cosets are not covered by that obstruction |
| Four schedules | All replayed; short-return upper counts provide no required exit payment | Escape has rising bank; staircase has no internal exits | Each finite word is inhabited; no infinite integer realizer is inferred |
| H2 and TENDING | **Fails:** proof deletes H1 unchanged | A word identity does not consume TENDING | Finite conditioning is not the eventual tail condition |
| Census versus exact null | No new cashable count payment appears in the finite census | Raw mean excess, deduplicated mean deficit; no global implication | Counting a family needs a separate integer-exclusion step |
| Psi and composition | No Psi with both required clauses; no binding scale relative to n*(K) | No unbounded realizer lower bound | Lattice occupancy leaves a one-point error per inhabited cylinder |

The endpoint count passes the input-class test, but it is not an accepted
exit-price candidate: the schedule tests do not supply its missing demand
implication, and the H2 screen independently rejects its promotion to one.
The table records logical applicability, not a certificate that merely running
the schedules proves a candidate's infinite theorem.

For the adaptive lane, the
[[research/g1_tower/shared_break_ledger_l428/leads/finite_modulus_closure_wall/_index|finite-modulus
closure wall]] remains an unreviewed candidate bar. The narrower elementary
fact used here suffices: a parity cylinder `x=r mod 2^A` has, in `[1,X]`,
at most `X/2^A+1` integer points. Arbitrarily small relative measure does
not remove the possible single point. Thus multiplying geometric factors does
not exclude a fixed positive seed after its bit horizon. This does not rule out
the wall's noncongruential reopenings: the actual pd suffix, integrality of the
limit, or a magnitude inequality. The
[[research/g1_tower/shared_break_ledger_l428/routes/depth_dlog_ruler/_index|depth–dlog
ruler]] remains a description of the exact demanded classes, not an additional
payment law.

**Exact surviving complement.** No case of L527 is removed here. Retain all
divergent-H1 integer-orbit candidates on the unbounded-bank, unbounded-support
face left by the held exclusions: low pd banks may occur only singly or after
high excursions, and may return beyond the moving span being counted; the bank
may also stay above that moving threshold. Mixed-gap excursions are outside
the sharper gap-one count, although L612's weaker general-gap count remains
available. No transport theorem excludes the saturated coset at mixed-gap
exits. No integer realization of a formal word is assumed. The original
residual-cell requirement on Psi is unchanged: (i) a realizer lower bound at
every scale and (ii) unboundedness on **every** residual DIV* and H1 word,
with binding relative to `n*(K)=min{n:P_n>=2^K}`. Neither clause is supplied
by the return count.

All original dead classes remain at their stated scope: finite-window
additive/per-hop prices, J and over-depth, the union-radical rate without its
specified prime-cap or primitive-divisor input, grammar shape in place of
TENDING, finite adaptive congruences, fixed rational germs, and the cheap-window
Ostrowski skeleton. The polynomial filter is only for fixed polynomials; the
PRE-KILL still admits actual Archimedean/2-adic inequalities, Diophantine inputs,
and family-level counts. None of these boundaries is enlarged by this test.

## Census and schedule evidence

The exact census covers `1<=seed<100000` plus the door's fixed extras and
saturation skeletons: 100,554 distinct seeds, step cap 500,000, first hit of
one with 32 terminal padding steps for suffix scores. Every enumerated orbit
converges. The reconstructed totals are:

| Quantity | Count |
| --- | ---: |
| Anchor hops | 1,888,645 |
| Generalized exits | 1,354,874 |
| Nonempty-stretch exits | 364,232 |
| Zero-prelude exits | 990,642 |
| Nonempty exit types: gap only / joint / gap-one bank rise | 183,434 / 73,158 / 107,640 |
| Equal-bank exits after a nonempty stretch | 0 |
| Distinct nonempty block identities | 18,140 |
| Even-gap write-shorthand failures at nonempty exits | 13,488 |

The independent census, block bridge, pilot fractions, order controls, and
clearance-accounting seams are replayed by [the entry point](evidence/main.py).
The pilot reproduces `24785/32287` and `4840/32287` at length two and
`14804/54272` for gap three at length one. The fresh-prime calibration gives
`57053/99384` on the positive-J attached stream and a recharge run of 13
at seed 10087. Its factor supports are independently certified by trial
division over the full finite calibration domain; no arbitrary-size
probable-prime assumption is used.

The new comparison fixes the source depth and pushes the geometric null into
the exact bank quantum `B`. It compares all 366,205 gap-one exits, then
deduplicates by the complete maximal-stretch anchor-state tuple including its
exit; zero-prelude blocks are kept. A separate source-hop deduplication is
also reported. Projections to the preceding pd anchor can retain distinct
earlier histories, so the conditioned view deduplicates by that pd source
as well as the block. The script reports every source-pd, prelude, and
projected-clearance bin, rather than selecting a favorable stratum.
The bins are `Q<2`, `[2,4)`, `[4,8)`, `[8,16)`, `[16,32)`, and `Q>=32`.
If the finite orbit prefix has no preceding pd anchor, the projected bin is
the first bin and its context is marked absent; this does not assert that a
missing predecessor had clearance zero.

| Weighting | Events | Mean B minus depth-matched null mean |
| --- | ---: | ---: |
| Orbit-event multiset | 366,205 | about +0.095787 |
| Complete blocks | 25,290 | about -0.164116 |
| Source hops | 20,347 | about -0.203243 |
| Blocks with prior-pd context | 25,409 | about -0.163013 |

For the raw multiset the `B>=2` tail is below its null despite the positive
mean residual. For unique blocks, the `B>=2` and `B>=8` tails have small
positive residuals despite the negative mean. The exact signed differences,
the eight conditioning/mutation controls, and all integer histogram cells are
regenerated in disposable output. Decimals above are descriptions only.
Merged trajectories are not independent samples. Suffix-pd and first-exit
selection are not licensed Haar conditioning. In particular **no absence of
observed excess is established**; a blanket no-excess verdict is false for
this test. No observed excess supplies a global injection either.

The four required schedules have the following exact roles:

- Backward separation `d_i=i,g_i=2i`: `Q=0` from `i=3`, with recurring
  depth-zero pd times. H1 fails; no H1 demand is licensed.
- Forward separation, odd-index depth `i`, even-index depth one, every gap
  one: deep-block `Q=3i`, shallow-block `Q=3i+1`; shallow anchors are eventually
  non-pd. H1 holds structurally, so all-anchor depth tending cannot replace it.
- Escape `d_n=n+2,g_n=1`: all anchors are pd, `Q_n=3d_n+1`. The bank-rise
  exits include zero preludes. Their payment grows, but the return count
  does not force an additional expenditure.
- Staircase from depth three for eight levels: depths
  `3,5,8,13,21,34,54,86,137`, clearances
  `13,22,37,61,100,160,256,409`, sum 1058, and no internal generalized exit.
  The 370-letter lift gives a 369-bit seed reaching one at step 3003.
  The checker independently enforces every global pd flag and both strict
  bank inequalities; a printed success banner alone is not used.

An additional structural H2 control concatenates, for `n=1,2,...`, depths
`n+4,n+5` and then `n+4` copies of depth two, all gaps one. Both pulse
anchors are pd, with clearances `3n+13` and four respectively. The next pulse
is too far away to exceed four at the second anchor; later pulses are farther
still. Thus Q is unbounded along pd anchors and does not tend to infinity.
Every complete block has multiplicative growth at least `9/8`, so the word
also has DIV*. This is an abstract word control, not an integer orbit.

## Post-mortem and disposition

The attempted repair was to let an endpoint-only unit count handle arbitrary
pd-history selection before taking a moving threshold. Coalescing the gap-one
carry terms makes the exact count smaller and avoids pricing intermediate
mantissas. It still counts exceptions without requiring any to occur. H1 does
not enter the injection or the packing. Substituting a threshold named after
clearance does not fix that logical direction. No link of the tower-kill
composition moved.

The order-sieve lane fails when persistence is extended through a period in
which the prime is absent; the two-hop seed 97 exposes that step directly.
Smooth-support escape remains useful but supplies no low-return frequency.
Retrying this angle needs a new theorem coupling actual pd-suffix information
to nonconsecutive return locations, not a larger fixed-bank census or a
sharper ESS constant.

The bank-rail alternative fails for a different reason: its exact dyadic
payment is the landing-depth word in another unit. Its raw excess reverses
under deduplication, and the telescope bounds net change, not total positive
rise or the sum of bank levels. The
[[research/g1_tower/bounded_recycling_exclusion_l579/leads/nonincreasing_bank_tail_exclusion/_index|nonincreasing-bank
fragment]] retains its length bound and its finite-height fence; no frequency
conclusion is extracted. The
[[research/spine_potential/g1_tower_kill_l527/leads/single_sided_supply_channel/_index|single-sided
supply channel]] stays open at its actual tail/integrality obligation.

The final adaptive-coset alternative has no new noncongruential input and is
not advanced. Its surviving complement is precisely the wall's reopenings,
not an enlarged impossibility claim. No further iteration of any of these
three suppliers is justified by the present evidence alone. The named next
mathematical move is a TENDING-specific **lower supply or deterministic
avoidance theorem on an actual integer orbit**, with the index and moving bank
threshold specified and the resulting payment bounded by the financing
ledger. Without that new input, retain this account as a negative screening
result and leave the tower horn open.
