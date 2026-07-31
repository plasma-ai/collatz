# REPORT — repair-regrade: fence lots (verify_fence_regrade)

**Outcome.** Lot 1: **refutation-failed**. Lot 2:
**refuted-as-stated**. The Lot 2 mathematical floor `19/10` survives, but its
EXTREMAL paragraph's additional assertion that the exact ratios along
`K_i=d_i+2` approach that limit *from below* is false: the ratios are strictly
above `19/10` from `i=58` onward. These verdicts describe one independent
cycle on the repaired bytes.

## Header — vehicle and freeze

The isolated vehicle is verify steward `main.collatz.verify_fence_regrade`, on
branch `main.collatz.verify_fence_regrade`. The frozen artifact is commit
`7840f2ce30cbd07cdf88029c005e29590e612c18` on `main.collatz`. All adjudicated
artifact bytes came from `git archive` or `git show` at that commit, never from
a claim working tree.

Rooted frozen surfaces read:

- `math/spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/`
  (page plus complete evidence tree);
- `math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/`
  (page plus complete evidence tree);
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/`
  (page plus complete evidence tree);
- `math/lemmas.md` at the pin for row context.

At dependency-check time, the live ledger was read separately, read-only, as
`git show main.collatz:math/lemmas.md`. No separate proof page occurs in the
three frozen lead directories.

## Independence

**Committed-clean/no-merge check.** PREPARE's printed `git status` was “nothing
to commit, working tree clean”; no `MERGE_HEAD` or conflict marker existed, and
`git log --merges main.collatz..HEAD` printed nothing. At verdict time the same
merge-log command again printed nothing; the only then-uncommitted paths were
this verifier's two new harness directories. No merge was run.

**Invariant base.** Both PREPARE and the verdict-time rerun of
`git merge-base HEAD main.collatz` printed
`7840f2ce30cbd07cdf88029c005e29590e612c18`.

**Resolving pin and frozen extraction.** `git cat-file -t
7840f2ce30cbd07cdf88029c005e29590e612c18` printed `commit`. A single
`git archive` containing the three directories and `math/lemmas.md` printed a
36-entry manifest and was extracted under this node's scratch tree. The tar
SHA-256 was
`36ed92c2fcb3f82fc6a0207c9debf3933b7dd5cfeeca7a90222282d0c0a01ff9`.
Pinned page SHA-256 values were Lot 1
`740d13fcd0ef69a50366f99415ae5a5d8904001c884c826a0f21cb478ced6a66`,
Lot 2 `4fc9ce4401bebafa464a5aaaa7e1a132bd7ea48c48fea5ce58add961733c4632`,
and ETCF `3e0552ca6a3acdfd95369dd9810e8b8ab747059c067e417c7f70744a43677fba`.

**Subscriptions and inbox.** PREPARE found two auto-wired subscriptions
(`main.collatz` public/outbox), established they had consumed no messages,
unsubscribed both, and printed an empty subscription table. At verdict time
`fractal radio subs` again printed only its header. Inbox listings at both
checks printed `0 unread (0 total)` and `[]`; there are no arrival UUIDs.

**Seed defect carried, not hidden.** PREPARE boilerplate contained the stale
pin `009a3af42b189bd38eb6cf0a99a102c5c69b9313`, while the mission and
merge-base name `7840f2ce…`. This was radioed at priority 9 as UUID `105D47E4`.
Exact probes showed both lot directories byte-identical at the two pins, but
the live row context and the repaired ETCF evidence differ. In accordance with
the mission and the recorded resolution, every adjudicated read used
`7840f2ce…`. The inbox remained sealed.

**Blind attack ordering.** The mathematical attack list for both lots was
fixed before any withheld audit/grading prose was read and committed as
`ATTACK_LIST.md` in commit `5ac83925`. Its committed SHA-256 is
`d1cdafeb5689ace0780ce5e57d659dc266037b55b846960b174d121a53bf4115`.

## Lot 1 — schedule-family section of pd_ladder_and_h1_reach

### (a) Restatement

Under the shortcut map `T(x)=(3x+1)/2` for odd `x` and `x/2` for even `x`,
let `Π` consist of every integer schedule `D=(D_i)_{i≥0}` satisfying all three
inventory fences:

1. `D_i≥21`, `D_i` is nondecreasing, and `D_i→∞`;
2. eventually, every increment `D_{i+1}-D_i` belongs to `{0,1}`;
3. for some member-dependent finite `A,B>0`,
   `D_i≤A log₂(i+2)+B`.

Starting from `(N_0,O_0)=(0,0)`, choose the largest integer `m_i≥0` for which

`3^{O_i+D_i+m_i} ≥ 2^{N_i+D_i+1+3m_i}`,

append `1^{D_i}0(100)^{m_i}`, and update length and ones-count. The resulting
infinite word is `W(D)`. The two-parameter schedules
`D_i(a,b)=b+ceil(a log₂(i+2))`, with `a>0` and integer `b≥20`, lie in `Π`, and
`W★=W(D(1,20))`.

The schedule-family theorem is a **candidate proof, tier-0 own chain**. It
quantifies over every `D∈Π` and asserts:

- `W(D)` satisfies the positional predicates `DIV*` and `H1`;
- its multiplier satisfies the memberwise bound
  `P_n≤C_B(n+2)^{Aλ}`, where `C_B=2^{γ+λB}` and the witnesses may depend on
  the schedule; consequently its positional height, and the realizer envelope
  used below, are polynomial (of degree at most `Aλ+1` after the
  `M+n/3` factor);
- uniformly in `D`, for every integer `K≥1`,
  `p_{W(D)}(K)≤256(K+1)^2`;
- no nonnegative integer realizes `W(D)` under `T`; equivalently, its least
  cylinder representatives are unbounded and its 2-adic seed has infinitely
  many nonzero binary digits.

No schedule-uniform firing depth is claimed: that depth may depend on `A,B`
and a hypothetical realizer `M`. Lemmas A and B (exact band rotation and at
most `2ℓ` code words on one constant-depth stretch) are used uniformly; the
W★-specific dyadic stretch geometry is explicitly not imported. The eventual
pd criterion is

`s_i+j` is pd iff
`5j≤5D_i-3D_{i+1}+6m_i+2` for `0≤j<D_i`,

with no gap position pd on the unit-step tail and least pd depth
`ceil((3D_{i+1}-6m_i-2)/5)`.

The explicit subfamily is claimed injective: the word recovers its schedule as
the ordered list of maximal runs of at least two ones, and distinct `(a,b)`
give distinct schedules. Hence it has continuum cardinality. This is expressly
the weakest coverage statement: the full `DIV*∧H1` class also has continuum
cardinality, and no class-density, all-quadratic-words, map-gap closure, or
reduction claim is made.

The repaired residual says `a=0` fails `H1`; L614's linear-depth single-zero
word is outside `Π` and outside the greedy form; memberwise exponential lower
bounds give only eventual finite localization of possible firing. They do not
give an every-`K` fence, and L614's reverse-firing assertion, if retained,
requires its own proof. Rung labels are unchanged: analytic family theorem and
exclusion are candidate proof/tier 0; bounded tables are computational evidence.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all”: not present.** The universal quantifier
   is over the explicitly fenced inventory `Π`, and the proof was checked on
   that whole inventory symbolically, not inferred from sampled parameters.
2. **Induction presupposing termination: not present.** The band induction is
   a forward invariant on every finite prefix; infinitude comes from the
   already-given schedule domain.
3. **Probability/averaging as proof: not present.** Density and factor tables
   are labelled computational; the family theorem uses exact inequalities.
4. **Circular Collatz use: not present.** Exclusion uses the tier-2
   parity-residue bijection plus an elementary collision inequality, not L527
   or a statement equivalent to it.
5. **Exceptional sets dropped from density reasoning: not present.** The
   schedule family has no measure/density exceptional-set step.
6. **2-adic conjugacy misuse: not present.** Only the elementary
   nonnegative-integer direction is used; the page expressly rejects the
   converse “rational tape implies eventually periodic.”
7. **Finite verification overreach: not found.** Prefix checks are fenced;
   `D_i→∞`, uniform factor counting, and eventual exclusion are analytic.
8. **Relaxed/averaged dynamics substituted for the orbit: not present.** The
   exact parity cylinder and shortcut map are used.
9. **Model-class transport instead of entailment: not applicable.** No axiom
   extension is classified.
10. **Uniformity from finitely many family members: attack failed.** The
    uniform constant comes from one rotation-language bound per depth and an
    exact transition count. Schedule-dependent height/firing constants are
    disclosed rather than promoted to uniform ones.
11. **Consequence sentences: attack failed.** Injectivity, continuum size,
    exclusion, and the repaired L614 sentence were separately checked. None
    consumes an every-`K` cap.
12. **Sequence inventory omitted: not present.** `Π` carries monotonicity,
    unboundedness, eventual unit steps, and logarithmic boundedness before the
    universal quantifier.
13. **Reproducibility notes: reproduced.** Every author leg and all stated
    counters reran from pinned bytes; see docket check 4 below.
14. **Verdict words: satisfied here.** The verdict is written in full.
15. **Certified-bracket routine silently capped: not applicable.** The legs
    use exact integer power comparisons and fixed exhaustive ranges, not a
    returned numerical enclosure.
16. **Harness leg without a failing input: not present.** Both the author
    family controls and the disjoint leg have demonstrated red inputs.

The neighboring evidence-own-clauses discipline was also checked: the repaired
unboundedness clause has an exit-determining bounded-schedule control.

### (c) Weakest steps re-derived

**Tail pd criterion, including the quantifier order.** Let `s_i` be the start
of the `D_i` run and `B_i=3D_i-2s_i` its anchor score. Direct subtraction gives

`B_i-B_{i+1}=5D_i-3D_{i+1}+6m_i+2`.

On the eventual unit-step tail this is at least
`2D_i-1+6m_i>0`, so later anchors strictly decrease. The exact greedy power
bounds give `m_i<5D_i/12+1`, whence
`h_i:=3D_{i+1}-6m_i-2>D_i/2-8≥5/2`; therefore the next anchor beats the first
gap one by `h_i-1>0`, and later gap positions score still lower. A run point
at offset `j` has score `B_i-5j`, so it is a suffix maximum exactly when
`5j≤B_i-B_{i+1}`. Its least pd depth is
`D_i-floor((B_i-B_{i+1})/5)=ceil(h_i/5)→∞`. Earlier arbitrary jumps are finite
and unused; this is the required eventual quantifier, not an all-index claim.

**Uniform quadratic count.** Write each block as segments
`U_i=1^{D_i}`, `V_i=0(100)^{m_i}`. Windows meeting at most two segments give
at most `2K+3` factors. A window meeting at least three contains a complete
middle segment. From `m_i>2D_i/5-2`, either a complete run or complete gap
forces a relevant starting depth at most `K+5`. At most one schedule
transition has each pre-depth, and each transition lies in at most `K` windows,
giving `K(K+5)`. If all covered blocks have one depth `d≤K+5`, then
`m_i≤d`, block length is in `[d+1,4d+1]`, and the factor is named by at most
`4d+1` starting offsets and an `m`-word of length
`ℓ=ceil(K/(d+1))+2`. Hypothetically continuing the same rotation only names
the actual prefix and never asserts a post-transition letter; Lemma B gives at
most `2ℓ` names. Thus each depth contributes at most `32K+126`, and

`p(K)≤2K+3+K(K+5)+(K+5)(32K+126)=33K²+293K+633`.

Finally
`256(K+1)^2-(33K²+293K+633)=223K²+219K-377`; it equals `65` at `K=1` and
increases thereafter by `446K+442`. The constant is genuinely uniform in
`D`.

**Exclusion and continuum.** Greedy maximality gives `1≤P<2^γ` at boundaries
and `P_n≥1` everywhere. Each block-start one contributes more than
`1/(3·2^γ)` to `S_n`, so `S_n→∞` and `DIV*` follows. The log fence on `D_i`
gives `P_n≤C_B(n+2)^{Aλ}`, hence a hypothetical realizer has the nondecreasing
polynomial envelope
`Φ_M(n)=C_B(n+2)^{Aλ}(M+n/3)+1`. Tier-2 L260(T1) says equal length-`K`
factors give congruent values mod `2^K`. Among positions `0,…,p(K)` two factors
agree; distinctness of a divergent realized orbit then gives
`2^K+2≤Φ_M(p(K))`. The uniform quadratic bound makes the right side
polynomial in `K`, contradiction for sufficiently large member-dependent `K`.

Every `V_i` contains only isolated ones, separated from the next `U` run, so
the maximal runs of length at least two recover exactly `(D_i)`. If `a<a'`,
then eventually `(a'-a)log₂(i+2)>1+|b-b'|`, preventing equality of the two
ceiling schedules; equal slopes with unequal offsets differ everywhere. This
proves the parameter injection and continuum cardinality.

### (d) Strongest attack

The attack family absent from the disclosed first cycle was adversarial
schedule geometry: arbitrary finite jumps, arbitrarily long constant stretches,
late unit-step onset, and a reverse-parsing collision search. The proof audit
above closed the apparent weak points at stretch ends and transitions.

The preserved disjoint leg is
`.fractal/main.collatz.verify_fence_regrade/harness/lot1/disjoint_schedule_space.py`.
Exact rerun:

```sh
python3 .fractal/main.collatz.verify_fence_regrade/harness/lot1/disjoint_schedule_space.py
```

It imports no author evidence. Instead of five forward parameter rays, it
exhausts all 126 nondecreasing five-block prefixes over depths 21–25, appends a
unit-step tail, reconstructs the schedule from maximal runs, compares the pd
formula to literal suffix maxima, and enumerates exact factor sets. Printed
output was:

```text
SCHEDULE_PREFIXES=126
DISTINCT_REVERSE_RECOVERED_WORDS=126
TAIL_PD_INTEGER_COMPARISONS=17325
EXACT_FACTOR_SET_CHECKS=4032
MAX_FINITE_FACTOR_COUNT=105 AT_PREFIX=(21, 21, 22, 23, 25) K=32
SYMBOLIC_BOUND_DIFFERENCE_AT_K1=65; FORWARD_DIFFERENCE=446K+442>0
OVERALL=PASS
```

Its named failing input is `--mutate-head`; that run returned 1 after printing
a reverse-recovery mismatch and `OVERALL=FAIL`. No mathematical counterexample
was found, so this strongest attack failed.

### (e) Dependency check

At verdict time the live ledger SHA-256 was
`7edcc05ee975f1289db3836f8c0220820d327f09e6b876e618a325fc30c2f780`.
L260, used for the factor/residue bijection, stands proved at tier 2 with no
stale mark. L601 is used for well-defined positional vocabulary and the target
identification, not as an unproved premise: the only direction needed here is
re-derived from the compatible residues (`R_{N+1}=R_N` or `R_N+2^N`), so
bounded least representatives are equivalent to an eventually constant
nonnegative integer seed. L614 (tier 0) is a comparison/refutation target and
is explicitly not consumed. L527/L529 are identification targets, not
premises. The collision inequality was re-derived above from L260 rather than
consumed from a tier-0 lead. No load-bearing external dependency stands below
tier 1.

### Evidence re-runs and disjoint reproduction (docket check 4)

After extracting the pin and creating the Python 3.11+ scratch venv, the exact
author commands were, from the pinned evidence directory:

```sh
python main.py
python family_certificate.py out.json
```

`main.py` printed `checks=18 failures=0` for the reach/pd leg,
`checks=14 failures=0` for the independent complexity leg, exact agreement on
the 30k factor table
`{8:17,16:33,32:119,64:564,128:1445,256:2858}`, and `ALL LEGS GREEN`.
`family_certificate.py` printed `checks=107 failures=0`; all 21 mutation
controls fired. In particular, every `b+5`-capped bounded schedule failed the
formula-level unboundedness witnesses, confirming the repaired clause is
falsifiable.

An additional copy-only mutation changed the W★ cross-pin `(21,7)` to
`(21,8)`. The full family driver printed `FAIL W-star head cross-pin`,
`checks=107 failures=1`, and returned 1. The disjoint keeper's red command is:

```sh
python3 .fractal/main.collatz.verify_fence_regrade/harness/lot1/disjoint_schedule_space.py --mutate-head
```

It likewise returns 1. These are concrete inputs that make the respective legs
fail.

### Verdict

The repaired schedule-family surface survived every named mathematical,
evidence, mutation, consequence, and dependency attack in this cycle. Verdict:
**refutation-failed**.

## Lot 2 — positional_height_complexity_fence (whole)

### (a) Restatement

For every infinite binary word `w`, the page defines
`H_w(N)=P_N(1+S_N)=(3^{O_N}+C_N)/2^N` and
`H*_w(N)=max_{m≤N}H_w(m)`. Lemma 1, labelled **Proved, tier-0 own chain**, says
for every `w,N`,

`H_w(N)+1≤2(3/2)^N`,

equivalently `3^{O_N}+C_N+2^N≤2·3^N`; the constant is sharp because the
all-ones word attains equality.

The factor-height package is also labelled **Proved, tier-0 own chain**:
Lemma 1′ replaces `N` by `O_N`; Lemma 2′ says every factor `v` of
`w[0..N)` satisfies `H*_w(N)+1>3^{O(v)}/2^{|v|}`; Corollaries R′ and F′ give
the run and full-language consequences. With `E_w(N)` the maximum
supercritical window excess, Theorem D′ states for every word and `N`

`(1/2)2^{E_w(N)}≤H*_w(N)≤(1+O_N)2^{E_w(N)}`.

Its consequences are expressly one-sided: `E→∞` forces only `H*→∞`, not
`DIV*`; a displayed block word refutes the converse. The F1 face
identification is prose judgment, not theorem.

The central fence, Theorem 1, is a **candidate proof, tier-0 own chain**. For a
word satisfying `DIV*`, if

`(F)  liminf_{K→∞} H*_w(p_w(K))/2^K=0`,

then no nonnegative integer realizes `w`; equivalently, the least cylinder
representatives are unbounded and the 2-adic tape has infinitely many nonzero
bits. Proposition 2, labelled **Proved**, claims exactness: (F) holds iff, for
every fixed integer `M≥1`, the firing inequality fails at infinitely many
`K`.

Candidate-proof consequences are:

- Corollary 3: `DIV*`, memberwise polynomial `H*`, and
  `p_w(K)=2^{o(K)}` imply (F);
- Corollary 4: `DIV*` and `liminf p_w(K)/K<κ=1/log₂(3/2)` imply (F);
- Corollary 5: an intermediate envelope `c2^{N^θ}` and
  `p_w(K)=o(K^{1/θ})` imply (F);
- Corollary 6: inside `DIV*∧H1`, either the Corollary 3 stratum or the strict
  sub-`κ` stratum satisfies TIF*. `H1` places these words in L527's supply
  inventory but is not used in either exclusion proof.

The repaired RESIDUAL paragraph identifies this mechanism's complement as
`DIV*∧H1` words with positive liminf ratio. On memberwise exponential-height
and exponential-complexity words, the repaired cap only localizes possible
firing to a finite initial range `1≤K<K_0(γ,h)`; it never declares that range
empty or gives an every-`K` fence. W★ and the schedule family fall under
Corollary 3. Candidate full-entropy/polynomial-height witnesses show the
full-exponential stratum is not excluded. L614 is explicitly not touched: its
measured signature fails (F), and its separate all-`K` assertion is only named
as context.

On the single-zero class `S` of eventually strictly increasing run values, the
page labels the score-ceiling lemma, mass floor, and factor-count injection
**Proved**. It labels the theorem
`liminf p_w(K)/K≥19/10` a **candidate proof, tier-0 own chain**. The claimed
extremal is `d_0=21`, `d_{i+1}=floor((5d_i+2)/3)`, labelled candidate proof plus
computational evidence: its exact factor formula is asserted, its liminf is
asserted to equal `19/10`, and the ratios at `K_i=d_i+2` are additionally said
to approach `19/10` **from below**. The conditional sub-`κ` vacuity consequence
is candidate proof. Bounded-gap extension is only a candidate remark;
unbounded gaps and a general `κ_H1` remain open. Measured tables are
computational evidence, and literature novelty remains expressly owed.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all”: not present.** Universal statements are
   over all words or the explicitly defined class `S`.
2. **Induction presupposing termination: not present.** Lemma 1 and the
   extremal recurrence use ordinary finite-prefix induction.
3. **Probability/averaging as proof: not present.** The LP proof is
   deterministic; measured slopes are labelled evidence.
4. **Circular Collatz use: not present.** Theorem 1 is a necessary collision
   condition, not an assumed Collatz conclusion.
5. **Exceptional sets dropped from density reasoning: not present.** The
   single-zero class and its eventual tail are retained explicitly.
6. **2-adic conjugacy misuse: not present.** Only the elementary
   nonnegative-integer/tape direction is used.
7. **Finite verification overreach: found.** The author leg checks extremal
   indices only through `i<30` and promotes the observed “below and ascending”
   behavior to the unlimited exact subsequence. An exact counterexample occurs
   at `i=58`.
8. **Relaxed/averaged dynamics substituted for actual orbit: not present.**
   Positional height is used as an exact rational trajectory, with the realizer
   envelope derived explicitly.
9. **Model-class transport instead of entailment: not applicable.**
10. **Infinite-family uniformity from samples: not present in the core fence.**
    The schedule-family application preserves member-dependent height
    constants. The extremal defect is instead an unjustified finite-pattern
    extrapolation.
11. **Consequence sentences: refuted.** The EXTREMAL sentence “approached from
    below” is a free-standing exact claim and is false; the lower floor and
    limit need not fall with it.
12. **Sequence inventory omitted: not present.** The class `S` carries the
    eventual strict-increase fence, and unbounded-gap words remain outside the
    claimed theorem.
13. **Reproducibility notes: mixed.** All five Lot 2 drivers reran with their
    stated counters. Their executed scope, however, does not warrant the
    infinite monotone/below gloss. On the shared ETCF edge, `main.out`
    reproduces exactly, while `run.log` is stale relative to the repaired
    driver's output contract.
14. **Verdict words: satisfied here.** The verdict is written in full.
15. **Certified-bracket routine silently capped: not found.** Exhaustive `q`
    scans have fixed stated ranges and do not return cap artifacts as proofs.
16. **Harness leg without a failing input: not present.** Shipped mutations
    fired; the disjoint LP leg fails when its hereditary constraint is removed.

The evidence-own-clauses discipline fails only at the promoted asymptotic
direction: no shipped leg reaches the exact first counterexample index.

### (c) Weakest steps re-derived

**Sharp ceiling and the fence.** Put `U_N=H_w(N)+1`. On a one,
`U_{N+1}=(3/2)U_N`; on a zero,
`U_{N+1}=(U_N+1)/2≤U_N`, since `U_N≥1`. With `U_0=2`,
`U_N≤2(3/2)^N`; equality at every step occurs on the all-ones word, so the
constant 2 is sharp. If `M≥1` realizes a `DIV*` word, then
`x_N=P_N(M+S_N)≤M H_w(N)≤M H*_w(N)`. Divergence makes the orbit values
distinct. Applying the L260 factor/residue pigeonhole to the nondecreasing
envelope `Φ(N)=M H*_w(N)+1` gives
`2^K+2≤M H*_w(p_w(K))+1` for every `K`. Condition (F) contradicts this for the
fixed `M`.

**Proposition 2 exact quantifiers.** Failure of the firing inequality is

`H*_w(p_w(K))<(2^K+1)/M`.

If the liminf ratio is zero, this strict inequality holds infinitely often for
each fixed `M`. Conversely, if it holds infinitely often for every `M`, take
`M=ceil(1/ε)`; along an unbounded set of `K`,
`H*/2^K<ε(1+2^{-K})`, so the liminf is at most `ε`. Letting `ε↓0` gives (F).
The `+1/+2` terms and quantifier order are therefore correct.

**The `19/10` LP.** With `L=K-2`, let `u` be the largest run value at most
`L/2`, `w_1<w_2≤L` the next top values (using normalized `w_2=1` when the
next value lies beyond `L`), and `m_u` the normalized mass through `u`. The
mass floor yields

`m_u≥(5/2)u`, `m_u≥(3/2)w_1`, and
`m_u+w_1≥(3/2)w_2`.

If `u≤1-w_1`, the normalized factor contribution is at least
`m_u+1-w_2`; minimizing the maximum of
`(3/2)w_1` and `(3/2)w_2-w_1` gives `w_1=(3/5)w_2` and lower bound
`1-w_2/10≥9/10`. If `u>1-w_1`, the contribution is at least
`m_u-u+1-w_1`; splitting at `u=(3/5)w_1` again gives at least
`1-w_1/10≥9/10`. Exact vertex enumeration independently found Case A minimum
`9/10` and the stronger Case B minimum `11/12`. Thus the floor proof survived;
the defect lies only in the extra extremal approach-direction sentence.

### (d) Strongest attack

The new attack family was exact long-range recurrence arithmetic, structurally
disjoint from the first-cycle artifact attack and from the author's finite
direct-enumeration/DP route. The asserted exact factor formula can also be
derived independently. There is one all-ones factor and all `K` factors with
exactly one zero. Every factor with at least two zeros is uniquely indexed by
the gap `d_j` between its first two zeros and the number `a` of initial ones;
strict increase of `(d_j)` makes `j` unique, and precisely
`0≤a≤min(d_{j-1},K-2-d_j)`. Hence, for every `K`,

`p(K)=1+K+Σ_{j≥1,d_j≤K-2}(min(d_{j-1},K-2-d_j)+1)`.

At `K_i=d_i+2`, the recurrence also gives
`d_{i-2}+d_{i-1}≤d_i`, so for `i≥2`

`p(K_i)=d_i+Σ_{r=0}^{i-2}d_r+i+3`.

Put `Δ_i=10p(K_i)-19K_i`. Then

`Δ_i=10Σ_{r=0}^{i-2}d_r-9d_i+10i-8`

and

`Δ_{i+1}-Δ_i=10d_{i-1}-9(d_{i+1}-d_i)+10≥0`.

Indeed, with `a=d_{i-1}`, one has
`d_i≤(5a+2)/3` and
`d_{i+1}-d_i=floor((2d_i+2)/3)≤(10a+10)/9`.
At `i=58`, exact integer recursion gives

```text
d_i = 157782180676562
K_i = 157782180676564
p(K_i) = 299786143285472
10 p(K_i) - 19 K_i = 4
```

Therefore

`p(K_i)/K_i=74946535821368/39445545169141>19/10`,

contradicting “approached from below.” In fact the nonnegative increment just
proved makes every `i≥58` ratio strictly greater than `19/10`. The preceding
three exact differences `10p-19K` are `-11,-6,-1`; the next is `6`, and the
next ratio is smaller than the `i=58` ratio, so the author's evidence gloss
“ascends” also fails beyond its executed range. This does **not** refute
convergence to `19/10`: a far exact ratio in the keeper lies only
`43/2973782496141968882380` from `19/10`, from above.

The preserved leg is
`.fractal/main.collatz.verify_fence_regrade/harness/lot2/disjoint_lp_and_automaton.py`.
Exact rerun:

```sh
python3 .fractal/main.collatz.verify_fence_regrade/harness/lot2/disjoint_lp_and_automaton.py
```

It prints the exact LP vertices, constructs a 17,583-state suffix automaton
instead of substring sets, agrees with the closed formula at
`K=64,128,256,512,1024` with counts `(91,215,465,949,1943)`, and then prints:

```text
EXACT_CLAUSE_COUNTEREXAMPLE=i=58 d_i=157782180676562 K=157782180676564 p(K)=299786143285472 10p-19K=4 ratio=74946535821368/39445545169141
DELTA_INCREMENT_RESIDUES_MOD_9=(10, 2, 3, 4, 5, 6, 7, 8, 0)
EVENTUALLY_ABOVE_19_10_FROM_I=58
PAGE_CLAUSE_APPROACHED_FROM_BELOW=REFUTED
OVERALL=PASS
```

Its named failing input is `--drop-hereditary`: removing
`m_u≥(5/2)u` lowers Case B's exact minimum to `3/4`; the leg prints
`OVERALL=FAIL` and returns 1.

Repair shape: retain the exact factor formula, the `19/10` lower floor, and the
limit if separately justified; replace “approached from below” by “eventually
approached from above,” and remove or explicitly range-fence the evidence
assertion of monotone ascent.

### (e) Dependency check

Live rows at verdict time: L260/L261/L315 stand tier 2; L29/L45 stand tier 1;
none is stale. The central collision proof consumes L260(T1), tier 2. ETCF's
general divergent-orbit form may also consume L29(i), tier 1; Lot 2 itself
derives distinctness directly from `DIV*` under a hypothetical realization.
L601 (tier 0) supplies definitions and target terminology only; the necessary
tape direction is elementary and re-derived. L614 (tier 0) is a negative
control/comparison target, never a premise. L544 (tier 0) is prior-art
identification with its rider expressly not consumed. The tier-0
`height_complexity_collision` lead is context, not a proof edge: the collision
inequality is proved directly here and on the repaired ETCF page from L260.
The shared ETCF import was verified before this verdict as described below.

No dependency defect causes the verdict; the exact false extremal clause does.

### Evidence re-runs and disjoint reproduction (docket check 4)

From the pinned Lot 2 evidence directory, the exact commands were:

```sh
python main.py
python vacuity_probe.py
python slope_floor_probe.py
python fhi_main.py
python fhi_dictionary.py
```

Printed tails were respectively:

```text
checks=76 mutations=6 failures=0; ALL LEGS GREEN
checks=27 mutations=2 failures=0; ALL LEGS GREEN
checks=22 mutations=5 failures=0; ALL LEGS GREEN
CHECKS=10 FAILURES=0
CHECKS=11 FAILURES=0
```

All thirteen shipped mutations fired. An independent copy mutation changed
the extremal upper target from `19/10` to the false `189/100`; the full slope
driver printed `checks=22 mutations=5 failures=1` and returned 1. That confirms
the executed finite target is gated, but the executed target stops before the
new counterexample.

The disjoint keeper's red command is:

```sh
python3 .fractal/main.collatz.verify_fence_regrade/harness/lot2/disjoint_lp_and_automaton.py --drop-hereditary
```

It returns 1, with Case B minimum `3/4`. Thus the leg has a concrete failing
input on the load-bearing LP constraint.

### Verdict

The exact EXTREMAL consequence sentence is false at the exhibited recurrence
index, despite survival of the central fence and `19/10` floor. Because the
whole page is the adjudicated surface and consequence sentences are independently
refutable claim surfaces, the verdict is **refuted-as-stated**.

## Cross-lot — Theorem A import vs repaired escape_time_complexity_floor

The repaired ETCF Theorem A says: for a positive `T`-orbit with pairwise
distinct values and
`τ(N)=min{j≥0:x_j+1>2^N}`, the length-`N` factors at starts
`0,…,τ(N)-1` are distinct, hence `p_w(N)≥τ(N)`. Lot 2 quotes exactly this form
and the polynomial-growth consequence
`τ(N)≥((2^N-1)/c)^{1/D}`. Its load-bearing form
`2^K+2≤Φ(p_w(K))` is also quoted with the same quantifiers and constants.

Most importantly, both Lot 2's RESIDUAL paragraph and Lot 1's repaired L614
sentence consume the **repaired** cap: exponential memberwise lower bounds
give eventual finite localization only. Neither imports the stale every-`K`
form, and neither infers that the finite initial range is empty. The shared
mathematical edge is faithful.

The exact pinned ETCF rerun was:

```sh
python math/spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/evidence/main.py --output escape_floor.out
```

executed against the archived script with the output path redirected inside
this node's scratch fence. It printed `OVERALL=PASS` and, in the detailed
artifact, `622050` factor/residue checks with zero failures, `198` escape
windows, `10012` Lemma-Q checks, `1967` finite-floor certificates, and repair
controls `64<256`, `4=4`, period `(11,7)`, `1/0=+infinity`, and
`surviving_cap=eventual finite localization only`. Fresh detailed-output
SHA-256
`27254551c4c4ab691a2ed36edf58254bdc026100a1fa1335c0649ec586b83b52`
equals pinned `evidence/main.out` exactly. Reversing the exact repaired guard
`64<256` in a copy made the driver return 1.

One non-mathematical defect remains on that shared page: pinned
`evidence/run.log` ends before `[repair_controls]` and is not the current
driver's stdout (current stdout is only `OVERALL=PASS`), although the evidence
card calls it “Printed output of a fresh run.” Its SHA-256 is
`2ab58a60ea9e8e6ff2b0ff1f2667407b914e64bc82bd14a5cb3b9de6eba3c4a4`.
Repair shape: regenerate or remove `run.log`, and state exactly whether the
file is stdout or the `--output` artifact. This stale courtesy artifact does
not weaken the freshly rerun Theorem A import.

The final Execute gate exposed a second, exact artifact defect on the same
evidence card. `wiki update --path math --check` returned 1 and printed that it
would add the missing generated link
`[[.../evidence/main.out|main.out]]: ...` to
`escape_time_complexity_floor/evidence/_index.md`. The independent
`wiki lint --path math` run likewise returned 1 with exactly one issue
(`Requires update`) and 458 pre-existing notes. `tools reflint` and
`tools ledger --check` both returned 0. The verifier's write fence forbids the
required `math/` edit, so the final wiki gate remains open pending the claim
owner's regeneration; no mathematical verdict above relies on the missing
generated link.
