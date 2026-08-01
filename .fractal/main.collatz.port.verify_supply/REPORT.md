# Supply-persistence docket adversarial verification

The mathematics of C1--C3 was independently reproduced and every attack on
the pinned statements failed; their declared load-bearing foundations stand at
tier 0 at filing — a part (e) finding filed plainly for the commissioning
chain to classify. C4 survived the attacks and its dependencies stand at tier
2. This report warrants verdicts only; it asserts no tier.

## Header block

- **Verify vehicle:** `main.collatz.port.verify_supply`, a blind leaf with no
  children.
- **Branch under judgment:** `main.collatz.port`.
- **Frozen pin:** `9818ec89463d2e2796cc35b5d878cdad6de4158e`.
- **Docket map:** C1, C2, C3, C4 below are D1, D2, D3, D4 respectively.
- **Rooted claim/proof page:**
  `math/g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/_index.md`;
  its proof is inline. Only docket clauses 1--4 were graded. Clauses 2a/2b,
  the rewritten measured-converse paragraph, the clause-4 closing cross-link,
  and `near_critical_read_supply` were visible but out of docket.
- **Rooted code tree:**
  `math/g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/evidence/`.
  The dispatcher ran both `cv_*` drivers, but their out-of-docket content was
  not used or graded.
- **Rooted claim/proof page:**
  `math/g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/_index.md`;
  its derivations are inline and the whole card is in docket.
- **Rooted code tree:**
  `math/g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/evidence/`.
- **Independent runnable harness:**
  `.fractal/main.collatz.port.verify_supply/harness/`, with entry point
  `run_all.py` and rerun instructions in `README.md`.

All subject bytes came from `git archive` at the frozen pin. The author's
routes were iterated carry recurrence, 12-bit-head enumeration, embedded factor
tables with bespoke Pohlig--Hellman/CRT, direct orbit walking, and closed-form
J-block counting. The structurally disjoint verifier routes were:

1. direct modular-inverse evaluation `B_h = b*2**(-h) mod D`, with no carry
   recurrence;
2. a finite-state transfer DP for the 1968 count, with no head enumeration in
   that leg; and
3. fresh factor certificates, SymPy prime-power discrete logs, and a separately
   coded generalized-CRT compatibility test, sharing neither factor data nor
   the author's discrete-log implementation.

Orbit walking was used only where C3 quantifies over actual orbits; its read
oracle remained the disjoint modular-inverse one. All decisions used exact
integers or modular arithmetic. Every sign compared `3**K` with `2**A`;
`log2(3)` decided nothing.

## Independence

The following facts were read from command output.

1. **Committed-clean isolation surface and no merge commit.** At PREPARE,
   `git status --porcelain` showed no tracked modification and only this node's
   pre-first-commit seed directory as untracked; `MERGE_HEAD` did not exist and
   `git log --merges main.collatz.port..HEAD` was empty. At filing, status again
   listed only this node's seed/deliverable paths and the merge query remained
   empty. No foreign path or merge entered.
2. **Merge-base unchanged.** The initial and filing-time merge-base of `HEAD`
   against `main.collatz.port` was the frozen pin
   `9818ec89463d2e2796cc35b5d878cdad6de4158e`. The parent independently
   advanced to `8fc7f06748198eec979b5969894cc5707efafd1a`; the artifact and
   blind vehicle did not move.
3. **Pin resolves.** Filing-time `git cat-file -e` took the explicit success
   branch for the pin.
4. **Archive-only artifact.** PREPARE extracted both rooted trees by
   `git archive`. A fresh filing-time extraction contained 62 files and was
   byte-identical; combined manifest digest:
   `dfec00bb01a30f33fd8b7498aff79ba63d60f3cafda05760c8bffd277c519ee2`.
   No working-tree card or evidence file was an audit subject.

**Subscription check.** First PLAN found two auto-wired parent subscriptions,
`public` and `outbox`. Before removal, one passive feed-metadata listing exposed
subjects only; no body was opened and no receipt was written. Both were
removed. The filing-time subscription table had a header and no rows. No
subscription was added.

**Inbox arrivals.** The sealed inbox was listed as metadata at radio-first and
filing time. Both listings printed `0 unread (0 total)` and `[]`. Arrival UUIDs:
**none**. No body was opened, replied to, or acted upon.

## C1 (a) restatement

Let `v ≥ 1`, `A ≥ 1`, `D` be odd, and `m = 2^A + R` with
`0 < R < 2^A`. For `h0 = v_2(R)`, the tape clause ending at `h0` is automatic
whenever the readability clip `h0 ≥ v` permits it. If `h0` is a read, then

`(2^(v+1) - 1) D < 2^A`.

Thus at `v=6`, `127D ≥ 2^A` forbids a read at a state's own lowest set bit.
On the nine-rung spine this fails only at `(84,53)`. There the card's choice
`x' = 2D-1` gives `h0=6`, carry 1, and reads exactly at `6,35,57`, making the
hypothesis sharp as a uniform no-read condition.

The docket summary also says the construction is re-witnessed at `(233,147)`,
although that sentence is absent from the authoritative card. Without enlarging
the card verdict, I checked it: exact comparison gives `3^147 < 2^233`,
`127D < 2^233`, and the construction reads at `6,173`, with carry 1 at `h0=6`.

## C1 (b) checklist verdicts

| checklist item (verbatim) | verdict |
|---|---|
| "almost all" quietly upgraded to "all" | **Not triggered.** The implication is symbolic; the spine assertion is exactly nine cells. |
| induction that presupposes termination | **Not applicable.** No induction or termination premise occurs. |
| probabilistic or averaging heuristics presented as proofs | **Not applicable.** The bounds are pointwise integer inequalities. |
| circular use of a statement equivalent to Collatz | **Not triggered.** Only finite modular/tape semantics occur. |
| exceptional sets dropped from density arguments | **Not applicable.** No density argument occurs; `R=0` is explicitly outside C1. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Not triggered.** The stated integer residue/carry coordinate itself is tested. |
| finite verification (~2^71) cited as more than base-case coverage | **Not triggered.** Exhaustion attacks but does not replace the general derivation. |
| convergence of a relaxed or averaged system standing in for the actual orbit | **Not applicable.** No convergence claim occurs. |
| **Model-class transport instead of entailment** | **Not applicable.** No model class is classified. |
| **Uniformity over an infinite family asserted from finitely many instances** | **Not triggered.** The `v`-dependent constant is derived; the finite spine is not generalized. |
| **Consequence sentences are claim surfaces** | **Checked.** The equivalent no-read form, sharpness, sole spine failure, and blocked construction were separately attacked. |
| **Sequence quantifiers carry inventory bounds in the claim text** | **Not applicable.** The only sequence inventory is the listed nine-rung spine. |
| **Reproducibility notes are claims** | **Checked.** The frozen dispatcher printed `PASS legs=7 failed=none`; the independent harness passed. |
| **Verdict words spelled in full** | **Compliant.** Complete charter words are used. |
| **Certified-bracket functions fail loudly** | **Not applicable.** No bracket decides a claim; displayed decimals are exact integer truncations. |
| **A harness leg with no failing input is decoration** | **Checked.** Both boundary sides were exercised; a false coefficient-128 strengthening died on 46 actual reads. |

The pointed statistical discipline does not bite because no ensemble
significance is claimed. Under the evidence-tests-its-own-clauses discipline,
the tape, clip, parity, strict bound, spine, and witness each have a red-capable
leg; all seven author mutations died.

## C1 (c) weakest steps

1. **Lowest-bit normalization.** Write `R=2^h0 rho`, with `rho` odd. Then
   `X=2^h0 x'`, where `x'=[D rho] mod 2^(A-h0)` is odd and
   `0 < x' < 2^(A-h0)`. Bits below `h0` vanish and bit `h0` is one. If
   `h0<v`, the clip forbids a read.
2. **Parity/size pinch.** At `h0`, write the canonical carry `B=jD-x'`,
   `0 ≤ B < D`. If `D` divides `x'`, then `B=0`. Otherwise odd `D,x'` make
   `B` odd exactly when `j` is even. A dip forces `j≥2` and `B<D/2^v`, so
   `x' > 2D-D/2^v = (2^(v+1)-1)D/2^v`. Readability also gives
   `x' < 2^(A-h0) ≤ 2^(A-v)`. The strict inequalities give the claim.
3. **Sharp witness.** If `2D-1 < 2^(A-v)`, choose
   `rho = (2D-1)D^(-1) mod 2^(A-v)` and `R=2^v rho`. Then `x'=2D-1` and
   `B_v=1`. Direct endpoint evaluation recovers `(84,53)` and the docket's
   `(233,147)` extension.

## C1 (d) strongest attack

A recurrence-free sweep checked 7,853,206 states over every `R` at a hostile
grid of odd conductors through `A=18`, straddling `2^A/127`, with clip,
divisibility, and near-boundary cases. It found zero forbidden reads under
`127D ≥ 2^A`, actual reads on the permitted side, and 46 inputs killing the
coefficient-128 mutation. This modular-inverse route cannot share an
iterated-update bug with the author's carry recurrence. The mathematical attack
failed. The tier-0 dependency finding is filed in part (e) for the
commissioning chain to classify.

## C1 (e) dependency check

At filing, parent committed bytes at
`8fc7f06748198eec979b5969894cc5707efafd1a` show L568 as `proved | 0`, with
no stale mark. C1 declares L568's unconditional elementary coset dictionary and
the `endpoint_height_reach` read/dip/tape coordinate as load-bearing; the latter
is also author-recorded at tier 0. They are premises, not names. L260/L261 stand
`proved | 2` but supply context only.

The report contract requires every consumed premise to stand at tier at least
1 and makes a tier-0 load-bearing citation an outright audit failure. The
independent fragment reproduction does not promote or verify either whole
dependency. C1 therefore cannot satisfy part (e) at the strict clause while
those rows stand at tier 0; per the seed, the finding is filed plainly and
the commissioning chain classifies.

## C2 (a) restatement

For `q in [2^11,2^12)`, put `m_A(q)=q*2^(A-11)`. A set bit `j` of `q`
gives the tape-eligible endpoint `A-11+j` exactly when no set bit lies in the
six positions immediately below it, subject to the separate clip `h≥6`. If
every consecutive set-bit gap is at most six, only the lowest set bit is
eligible. C1 therefore makes the state read-free at every rung satisfying
`127D ≥ 2^A`; the corner `q=2048` is separately read-free because its base and
all carries are zero. Exactly 1968 heads qualify, including the eleven listed
pure-run rays.

Across cumulative depths 3--6, the exact rows

`(100,92,75,1973), (37,33,79,1969), (4,4,80,1968), (2,2,80,1968)`

record, respectively, keyhole-admissible, zero-read admissible, reading threads
among 2048, and ambient zero-read. Three added rungs remove 98 of 100 admissible
threads by the sheet filter but create only five new reading threads. The
depth-six survivors are exactly `3072,3584`; the conditional fractions
`92/100,33/37,4/4,2/2` are not monotone.

## C2 (b) checklist verdicts

| checklist item (verbatim) | verdict |
|---|---|
| "almost all" quietly upgraded to "all" | **Not triggered.** `1968/2048`, all six rungs, and every qualifying head are separately quantified. |
| induction that presupposes termination | **Not applicable.** The depth rows are finite nested filters, not induction to infinite depth. |
| probabilistic or averaging heuristics presented as proofs | **Not triggered.** `98`, `5`, and all census entries are exact. |
| circular use of a statement equivalent to Collatz | **Not triggered.** No divergent-orbit premise or conclusion enters C2. |
| exceptional sets dropped from density arguments | **Not triggered.** The `q=2048` corner and `(46,29)` merged sheet are retained. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Not triggered.** Tape bits are actual integer bits; `H` and `-H` are separately computed. |
| finite verification (~2^71) cited as more than base-case coverage | **Not triggered.** The census is explicitly finite; rung uniformity rides on C1's symbolic condition. |
| convergence of a relaxed or averaged system standing in for the actual orbit | **Not applicable.** C2 is a designated-state census and claims no convergence. |
| **Model-class transport instead of entailment** | **Not applicable.** No formal extension or model class occurs. |
| **Uniformity over an infinite family asserted from finitely many instances** | **Not triggered.** Rung uniformity carries `127D≥2^A`; the census names six rungs. |
| **Consequence sentences are claim surfaces** | **Checked.** Filter-not-read-extinction, `-98/+5`, ambient counts, nonmonotonicity, and survivors were attacked separately. |
| **Sequence quantifiers carry inventory bounds in the claim text** | **Not triggered.** The depth inventory is listed and “every rung” carries its exact inequality. |
| **Reproducibility notes are claims** | **Checked.** Both frozen dispatchers and the independent harness reproduced the advertised rows. |
| **Verdict words spelled in full** | **Compliant.** Complete words are used. |
| **Certified-bracket functions fail loudly** | **Not applicable.** No bracket or float enters a decision. |
| **A harness leg with no failing input is decoration** | **Checked.** Gap-5 DP gives 1856; gap-7 widening admits 240 actual reader cells; merged-sheet priority has a concrete `(46,29)` catch. |

No statistical significance is inferred, so orbit-ensemble deduplication is
not evidence here. Separate eligibility, DP, read, sheet, ambient, and survivor
legs satisfy the own-clauses discipline.

## C2 (c) weakest steps

1. **Eligibility translation.** Shifting `q` by `A-11` translates its interval
   `[j-6,j]` exactly to the state's interval ending at `A-11+j`. Thus the tape
   block is `0^6 1` precisely at a set bit with no set bit in the six positions
   below. Direct scanning agreed in all 12,288 head/rung cells.
2. **Independent count.** The transfer DP fixes the top bit and remembers zeros
   since the last one. Up to five zeros, another one returns to state zero;
   after the sixth, it enters an absorbing all-zero tail because any later one
   would create a gap at least seven. It counts 1968 independently of the scan.
3. **Sheet intersection.** Fresh prime factors multiply back and pass primality
   tests. Membership in `<2>` is tested in every prime-power unit group, then
   local discrete-log congruences must agree modulo pairwise order gcds.
   Intersections over the named rungs give `100,37,4,2` without embedded factor
   data or author discrete-log code.

## C2 (d) strongest attack

The strongest attack combined three nonshared primitives: transfer DP instead
of head enumeration, modular-inverse reads instead of carry recurrence, and
CRT-side sheets over new factor certificates instead of embedded
factors/bespoke Pohlig--Hellman. It reproduced the 1968 set, eleven rays, four
census rows, ambient sequence, five-reader delta, two survivors, 296 full-window
joint rows (`190+40+66`), and the merged sign site. Widened-gap mutations gave
concrete counterinputs. The mathematics survived; the part (e) dependency finding stands beside it.

## C2 (e) dependency check

C2 uses C1 batch-internally, so C1 must pass first; C1's pinned statement
survived attack, and its own part (e) finding awaits the same chain
classification. Independently,
C2 declares the same L568 dictionary and tier-0 `endpoint_height_reach`
coordinate load-bearing. At filing L568 is `proved | 0` and the coordinate lead
is tier 0, neither stale. Both fall below the required tier 1. L260/L261 are
tier-2 context only. Thus C2 cannot satisfy part (e) at the strict clause
while those rows stand at tier 0, and its batch-internal C1 citation rides
the same classification; the C1-before-C2 ordering is stated and no citation
cycle exists. Per the seed, the finding is filed plainly and the commissioning
chain classifies.

## C3 (a) restatement

Let `F={N=2M : 2^19 ≤ M < 2^20, 2^8 divides M}`. Writing `M=q*2^8`
identifies it with the same 2048 heads. Its designated states
`M,M/2^6,M/2^7` lie at heights `19,13,12` and are joined by actual halving.
Exactly 100 threads are principal-sheet admissible. Exactly 92 have no read at
the three designated states; after walking every admissible actual `T`-orbit
and checking every visit to those heights, exactly 83 have no read. The
quantifiers differ on nine explicit heads.

Therefore the universal mandatory-read lower bound on this family is exactly
zero under either quantifier. The all-plus seed `1090048` and all-twin seed
`3*2^19=1572864` are read-free at every required-height visit and reach 1 in
90 and 24 shortcut steps. The full three-window tables retain 296 nonzero joint
rows.

## C3 (b) checklist verdicts

| checklist item (verbatim) | verdict |
|---|---|
| "almost all" quietly upgraded to "all" | **Not triggered.** The 92 designated and 83 every-visit quantifiers are distinct and checked on all 100 admissible threads. |
| induction that presupposes termination | **Not triggered.** Every finite-family termination and both witnesses are computed, not assumed inductively. |
| probabilistic or averaging heuristics presented as proofs | **Not applicable.** Counts and witnesses are exact. |
| circular use of a statement equivalent to Collatz | **Not triggered.** No universal termination or divergent orbit is assumed. |
| exceptional sets dropped from density arguments | **Not triggered.** All 2048 heads, 100 admissible threads, visits, and nine difference heads remain inventoried. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Not triggered.** Visits are actual positive `T`-states; sign sheets are not collapsed. |
| finite verification (~2^71) cited as more than base-case coverage | **Not triggered.** The conclusion is exactly this finite family's lower bound; wider scope is disclaimed. |
| convergence of a relaxed or averaged system standing in for the actual orbit | **Not triggered.** The exact shortcut map is walked. |
| **Model-class transport instead of entailment** | **Not applicable.** No axiom/certificate model class is classified. |
| **Uniformity over an infinite family asserted from finitely many instances** | **Not triggered.** Nothing is concluded beyond the named family and heights. |
| **Consequence sentences are claim surfaces** | **Checked.** Zero under either quantifier, both signs, 296 rows, and witness identities were separately verified. |
| **Sequence quantifiers carry inventory bounds in the claim text** | **Checked.** “Every visit” ranges over terminating orbits of the explicit 100-thread inventory and three heights. |
| **Reproducibility notes are claims** | **Checked.** The mandatory dispatcher printed `PASS legs=5 failures=none`; designated-only died as required. |
| **Verdict words spelled in full** | **Compliant.** Complete words are used. |
| **Certified-bracket functions fail loudly** | **Not applicable.** The walker raises on cap exhaustion and returned no cap artifact. |
| **A harness leg with no failing input is decoration** | **Checked.** Designated-only returns 92 instead of 83; nine concrete heads witness failure. |

No significance statistic is claimed. The all-visits clause has its own
red-capable leg rather than borrowing the designated-state leg.

## C3 (c) weakest steps

1. **Family identity.** `M=q*2^8` and `N=2M=q*2^9` give exactly 2048 heads.
   The states are `q*2^8,q*2^2,q*2`, at the claimed heights, with actual
   halving transitions.
2. **Quantifier separation.** Designated reads use only those three states.
   Every-visit reads scan every orbit state of height 19, 13, or 12. Their zero
   sets have sizes 92 and 83; the exact difference is
   `2089,3433,3757,3862,3911,3927,4039,4091,4095`.
3. **Sharp zero.** One zero-read member makes the nonnegative universal lower
   bound attain zero. Here both signs occur: `q=2129` has four all-plus
   read-free required-height visits; `q=3072` has three all-twin read-free
   visits. Their orbits terminate in 90 and 24 steps.

## C3 (d) strongest attack

The primary attack deliberately collapsed the two quantifiers and searched for
83 using only designated states. That mutation reproducibly returns 92 and
dies. I then walked every admissible orbit and used the modular-inverse oracle
at every actual required-height visit, obtaining the nine-head strict
difference and both pinned witnesses. The 296 nonzero joint rows also
recomputed. The mathematical claim survives; the part (e) dependency finding stands
beside it.

## C3 (e) dependency check

C3's keyhole sheets, base/carry relation, dip, read, and tape semantics consume
L568's unconditional dictionary and the tier-0 `endpoint_height_reach`
coordinate. The filing-time row for L568 is `proved | 0`, with no stale mark;
the coordinate lead is tier 0. Thus C3 cannot satisfy part (e) at the strict
clause while those rows stand at tier 0, irrespective of the exact finite
reproduction; per the seed, the finding is filed plainly and the commissioning
chain classifies. Its identity with C2's family is a cross-check, not a
load-bearing batch citation. L260/L261 are tier-2 context only.

## C4 (a) restatement

L582 says every finite parity word containing at least one `1` is the prefix of
a positive shortcut orbit that subsequently reaches a power of two and
converges. Hence any nonempty predicate determined by a fixed finite parity
prefix and containing a nonzero word has a convergent member; it cannot alone
imply membership in a class whose members diverge. The all-zero cylinder has
the explicit convergent power-of-two member and, in the docket's local family,
is also excluded by keyhole admissibility because its base is zero and nonunit.

Under L260's coordinate convention, length-`l` words and residues modulo
`2^l` are equivalent, so “parity/residue proxy” means a finite 2-power-residue
proxy. The body itself says “fixed finite parity proxy.” No arbitrary-modulus
claim is included. Thus a theorem meant to identify a nonempty divergent
residual population cannot obtain that selection from a fixed finite
parity/2-power-residue condition: its selection condition must contain
genuinely nonlocal information, establish nonvacuity independently, and not
assume nontermination or the desired read conclusion.

## C4 (b) checklist verdicts

| checklist item (verbatim) | verdict |
|---|---|
| "almost all" quietly upgraded to "all" | **Not triggered.** L582 covers every nonzero finite word; the all-zero cylinder is handled separately. |
| induction that presupposes termination | **Not applicable.** Convergent completions come from live proved L582. |
| probabilistic or averaging heuristics presented as proofs | **Not applicable.** This is a witness/counterimplication argument. |
| circular use of a statement equivalent to Collatz | **Not triggered.** It exhibits convergent members and forbids inserting nontermination. |
| exceptional sets dropped from density arguments | **Not triggered.** The nonzero hypothesis and all-zero exception are explicit; no density occurs. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Not triggered.** L582 supplies positive integers and L260 the integer residue/word bijection. |
| finite verification (~2^71) cited as more than base-case coverage | **Not triggered.** The inference uses L582's theorem, not bounded Collatz verification. |
| convergence of a relaxed or averaged system standing in for the actual orbit | **Not triggered.** L582 completions are actual positive shortcut orbits. |
| **Model-class transport instead of entailment** | **Not applicable.** No model class or syntactic extension is compared. |
| **Uniformity over an infinite family asserted from finitely many instances** | **Not triggered.** Universality is imported from L582, not extrapolated from the finite attack. |
| **Consequence sentences are claim surfaces** | **Checked.** “Hence no fixed finite proxy” and “must be nonlocal/nonvacuous” were attacked separately, including residue scope and zero word. |
| **Sequence quantifiers carry inventory bounds in the claim text** | **Not triggered.** The proxy is fixed and finite; the conclusion concerns divergent/all-scale selection. |
| **Reproducibility notes are claims** | **Checked.** Live rows were re-read; enumeration through length 12 is an attack, not a substitute for L582. |
| **Verdict words spelled in full** | **Compliant.** Complete words are used. |
| **Certified-bracket functions fail loudly** | **Not applicable.** No bracket or numerical cap proves the inference. |
| **A harness leg with no failing input is decoration** | **Checked.** Omitting the all-zero case leaves a concrete uncovered cylinder; arbitrary-modulus scope is explicitly rejected. |

No ensemble statistic occurs. Nonzero word, zero word, residue coordinate, and
consequence each have a separate logic/evidence leg.

## C4 (c) weakest steps

1. **Cylinder logic.** Let `P` be a nonempty property determined by a
   length-`N` word and choose `u in P`. If `u` is not all-zero, L582 supplies a
   convergent positive orbit in its cylinder; if it is all-zero, `2^N` is a
   convergent member. Thus `P` is not contained in a genuinely divergent class.
2. **Residue scope.** L260 identifies length-`N` words with residues modulo
   `2^N`, transferring the argument to 2-power residues. It says nothing here
   about arbitrary moduli, and the card body's narrower “parity proxy” prevents
   that upgrade.
3. **Nonlocality consequence.** A sufficient condition whose role is to
   identify a nonempty divergent population cannot be merely one of these
   finite proxies, since each nonempty proxy contains a convergent member. The
   claim does not forbid finite information from helping prove a read; it bars
   finite information alone from performing divergent selection.

## C4 (d) strongest attack

The strongest attack read “residue” as arbitrary modulus and separated the
consequence sentence from L582. Under that enlarged reading L582 would not
entail it. The attack fails against the pinned page's defined scope: the body
says parity proxy, L582 names parity-cylinder coordinates, and L260 supplies
exactly residues modulo powers of two. I reject the arbitrary-modulus upgrade
rather than attribute it to the card.

A second attack used the all-zero word, excluded by L582; the explicit
power-of-two convergent member closes it, while `q=2048` is nonunit locally. A
third asked whether the consequence forbids all finite-local read lemmas. It
does not in context: it forbids a finite proxy from doing the divergent
selection work. No circular divergence premise, finite-verification overreach,
or nonvacuity smuggling was found.

## C4 (e) dependency check

At filing, L582 stands `proved | 2` with no stale mark. Its part (iv) is exactly
the premise used: every finite nonzero parity word has a convergent positive
integer realization. Its parity-word/residue coordinate cites L260(T1), which
stands `proved | 2` with no stale mark. L261 is tier-2 context only. L568 and
the tier-0 read coordinate are not needed for the core no-proxy inference; the
displayed nondegenerate witnesses illustrate but do not carry it. C4 therefore
satisfies part (e).

## Verdicts

- **C1 / D1 — refutation-failed.** The lemma and sharpness survived attack,
  including the docket's `(233,147)` extension. Part (e) finding, filed
  plainly: the consumed L568 dictionary and reading-coordinate semantics
  stand at tier 0 at filing — the commissioning chain classifies.
- **C2 / D2 — refutation-failed.** Every count and filter claim survived
  attack and reproduced. Part (e) finding, filed plainly: the same tier-0
  rows are consumed, and the batch-internal C1 citation rides the same
  classification — the commissioning chain classifies.
- **C3 / D3 — refutation-failed.** The `100/92/83` split, nine-head delta,
  296 rows, and witnesses survived attack and reproduced. Part (e) finding,
  filed plainly: the same tier-0 rows are consumed — the commissioning chain
  classifies.
- **C4 / D4 — refutation-failed.** The parity-cylinder inference, 2-power
  residue reading, zero-word case, nonlocal-selection consequence, and live
  tier-2 dependencies survived attack.

These are component verdicts under the charter, not tier assertions.
