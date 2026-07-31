# Independent verification report: L568 windowed coset-minimum reduction

- **Vehicle:** `main.collatz.verify_l568_coset`, isolated verify steward.
- **Branch:** `main.collatz.verify_l568_coset`.
- **Frozen commit:** `363fde285d4b853069cfe1c820ea5d7b50278498`.
- **Verdict:** **refuted-as-stated**.
- **Scope of the refutation:** the elementary zero-run/twin/sieve mathematics
  and all 18 ruled integer cells survived. The pinned whole statement fails at
  its finite-data/reproducibility surface: its formal `statement:` omits three
  material table filters that its door says are pinned, and it asserts a live
  independent exact recomputation whose exact aggregate rerun exits 1 at the
  frozen commit.

Frozen pages and code read from committed bytes:

- `math/g2_divergence/L568_coset_minimum_reduction/_index.md`;
- its three door cards under
  `math/g2_divergence/L568_coset_minimum_reduction/doors/`;
- its complete `evidence/` tree, including the elementary `main.py` and every
  file under `evidence/windowed_table_independent/`;
- the evidence-required L568 attachments
  `leads/window_zone_localization/_index.md`,
  `leads/ladder_step_closure/_index.md`, and
  `routes/descend_to_base_sampling/_index.md`;
- the exact L419 route/lead pages and scripts named by
  `windowed_table_independent/convention_audit.py`;
- the L545 card read by the elementary evidence leg;
- pinned consumer cards
  `math/g2_divergence/L566_carry_four_gap_reduction/_index.md` and
  `math/g2_divergence/L567_deep_funnel_identification/_index.md`;
- the L568 row of `math/lemmas.md` at the pin.

The dependency verdict separately reads the live parent-branch
`math/lemmas.md`, as required. No author plan, author memory, foreign verifier
report, or `.fractal` directory other than this node's was opened.

## Restatement

Let \(D\ge3\) be odd and let \(b\) be a unit modulo \(D\). Write
\[
C=b\langle2\rangle=\{b2^i\bmod D:i\in\mathbb Z\},
\]
using representatives in \((0,D)\), and let \(m(C)\) be its least
representative. An S-unit conductor has the form
\(D=|2^A-3^K|\). The map convention is the shortcut Collatz map \(T\), together
with its \(3n-1\) twin.

The **unconditional elementary dictionary**, quantified over every such
\((D,b)\), says:

1. In the least-significant-first 2-adic expansion of \(-b/D\), the zero block
   opened at recurrence state \(b_t\) has length exactly \(v_2(b_t)\). Over one
   full period,
   \[
   z_{\max}=\left\lfloor\log_2\frac{D}{m(C)}\right\rfloor,
   \]
   and maximal-by-inclusion zero blocks correspond bijectively to the closing
   odd states \(\{y\in C:y\text{ odd},\,2y<D\}\).
2. Replacing \(b\) by \(-b\) negates the coset, giving the twin geometry
   \(-C\); \(C=-C\) exactly when \(-1\in\langle2\rangle\bmod D\).
3. If \(C\) is nonprincipal, no integer divisor \(q>1\) of \(m(C)\) has residue
   in \(\langle2\rangle\); otherwise \(m(C)/q\) would be a smaller
   representative in \(C\).

The **conditional reduction** asserts no inventory theorem. It says only:
if a new theorem gives an exhaustive bidirectional inventory from a precisely
stated residual class to signed, indexed, anchored windows in a recursive
family \(C_{k,s}\) at \(D_k=|2^{A_k}-3^{K_k}|\), preserves the integer lift and
window anchor at every rung, and supplies the required 2/3-prime
identification, then a lower bound on those window minima transfers to exactly
that inventoried class. It asserts neither existence, exhaustiveness,
uniqueness, nor growth without those hypotheses. There is no standalone
two-prime minimum theorem at this pin; the 2/3 identification is a hypothesis
of this implication.

The **finite-data reading** consists of 18 cells: both signs on the nine-rung
spine
\[
(3,2),(5,3),(8,5),(19,12),(27,17),(46,29),(65,41),(84,53),(149,94).
\]
At each nondegenerate rung the ruled anchor is
\(\sigma 3^0D_{k-1}^{-1}\pmod {D_k}\); offsets are doubling exponents
\(0\le t<200000\); candidates are the odd chain heads \(y\) with \(2y<D_k\);
heads are deduplicated within each sign/rung cell; and this is only the
\(\langle2\rangle\)-side, index-\(b=0\) family. The two \(D=1\) boundary cells
are explicitly empty. These are data, not a uniform statement over other
indices, primes, windows, or rungs. The unwindowed strengthening is genuinely
false terrain: at \(D=7153\) the plus hover coset is principal, with minimum
\(1\) at offset \(370\) of period \(1705\).

This last paragraph is the only faithful whole-object restatement. The frozen
frontmatter sentence itself preserves \(b=0\), doubling,
\([0,200000)\), and nine rungs, but does **not** say “chain-head,”
“deduplicated,” or “per-prime.” Those omitted fences are supplied only by the
door/evidence reading above.

## Checklist verdicts

Canonical modes from `wiki/nodes/verify.md`:

1. **“Almost all” upgraded to “all” — not applicable.** No density or
   almost-everywhere premise is used.
2. **Induction presupposing termination — not applicable.** The elementary
   argument is finite periodic coset algebra; the all-rung inventory is an
   explicit hypothesis, not an induction.
3. **Probabilistic/averaging heuristic as proof — survived.** The table is
   labeled finite data, and the universal dictionary has a direct proof.
4. **Circular use of a Collatz-equivalent statement — survived.** The
   conditional transfer is implication by an explicitly assumed inventory; it
   does not claim that inventory or a Collatz kill.
5. **Exceptional sets dropped from density arguments — not applicable.**
6. **2-adic conjugacy misuse — survived.** The zero-run calculation is made in
   the rational digit recurrence and positive section representatives; no
   shift theorem is transferred to positive integers.
7. **Finite verification sold as more than base coverage — survived
   mathematically, refuted at reproducibility wording.** The 18 cells are
   explicitly finite data and the small-\(D\) sweeps are not used to prove the
   universal identities. But the statement's claim that the live independent
   exact recomputation exists as a runnable leg is false at the pin.
8. **Relaxed/averaged convergence substituted for the orbit — not
   applicable.**

Named patterns:

1. **Model-class transport instead of entailment — survived.** The transfer
   conclusion is conditioned on an actual bidirectional, lift/anchor-preserving
   inventory, not syntactic similarity.
2. **Infinite-family uniformity from finitely many instances — survived.**
   Universality of the elementary layer follows from the derivation below; the
   nine-rung data are fenced as finite.
3. **Consequence sentences as claim surfaces — refuted.**
   `doors/windowed_table_pass/_index.md:46-54` says “the statement's pinned form
   fixes” the chain-deduped, per-prime, least-chain-head shape. The frozen
   `statement:` does not contain those filters. Its additional consequence
   “with an independent exact recomputation in the live evidence tree” also
   fails its exact rerun.
4. **Sequence quantifiers without inventory bounds — survived.** The
   conditional clause explicitly requires a precisely stated residual class,
   an exhaustive bidirectional inventory, every-rung lift/anchor carriage, and
   2/3 identification.
5. **Reproducibility notes are claims — refuted.** The README aggregate command
   exits 1 at this pin; details and output are below. Separately,
   `evidence/main.py:39` says every verdict uses exact integer arithmetic while
   line 137 calls floating-point `math.log2(d_mod / m_c)`. Its adjacent integer
   bracket protects the tested Boolean, but the description is false.
6. **Verdict words spelled in full — survived in this report.** The verdict is
   `refuted-as-stated`, never abbreviated.
7. **Certified-bracket functions fail loudly — survived.** The bounded subgroup
   routine raises on cap exhaustion. The float-log defect is descriptive and
   avoidable, not a returned cap artifact.
8. **Harness leg with no failing input — survived sensitivity audit.** The
   verifier leg rejects the exact mutation “rung 5, sign \(+1\), expected
   minimum \(40\)” because it independently obtains \(39\). Frozen controls
   also fire on anchor, boundary, and sign mutations. The frozen aggregate
   currently fails on the stale chain-head phrase, an actual failing input.

The two home-page disciplines were also checked. Merged-orbit deduplication is
not used for a significance claim; within the table, sets deduplicate heads,
and the exact duplicate \(1\) at offsets \(0,4\) for \(D=5\) demonstrates the
rule. The evidence-tests-each-clause discipline fails at the whole-statement
surface: the integer clauses are sensitive, but the claimed live aggregate is
red and the formal finite-data sentence omits filters the generators silently
take as inputs.

## Weakest steps re-derived

1. **Zero blocks, longest run, and census.** Write
   \[
   -\frac bD=\sum_{j<t}d_j2^j-2^t\frac{b_t}{D}.
   \]
   Clearing denominators forces
   \(d_t\equiv b_t\pmod2\) and
   \(b_{t+1}=(b_t+d_tD)/2\). While \(b_t\) is even the digit is zero and
   the state is exactly halved, so the block length is \(v_2(b_t)\).
   The least coset representative \(m\) is odd, since otherwise \(m/2\)
   is smaller in the same coset. If \(y=2^zu\in C\) with \(u\) odd, then
   \(u\in C\), hence \(2^zm\le y<D\). Conversely, every unreduced
   \(2^zm<D\) lies in \(C\). Therefore the maximum \(z\) is the largest
   integer with \(2^zm<D\), namely
   \(\lfloor\log_2(D/m)\rfloor\). Equality \(D=2^zm\) is impossible:
   \(\gcd(D,m)=1\) would force \(m=1\), contradicting odd \(D\ge3\) being
   a power of two. A zero block closes at odd \(y\) precisely when its
   predecessor is the positive even representative \(2y<D\); reversing this
   construction gives the census bijection, including wraparound blocks.

2. **Twin and sieve.**
   \((-b)\langle2\rangle=-C\), and because \(b\) is invertible,
   \(C=-C\) iff \(-1\in\langle2\rangle\). If \(m=qr\), \(q>1\), and
   \(q\bmod D\in\langle2\rangle\), then
   \(r\equiv m q^{-1}\pmod D\) lies in \(C\) and satisfies \(0<r<m\).
   This contradicts minimality; if \(q=m\), then \(1\in C\), contradicting
   nonprincipality.

3. **Conditional/two-prime transfer.** Let the hypothesized inventory send each
   residual event \(g\) to a signed/indexed/anchored window \(w\), preserving
   the integer represented, its anchor/rung, and the 2/3 identification.
   Substitute \(w\) into any proved window-minimum inequality. Preservation
   gives the same inequality for \(g\), and exhaustiveness/bidirectionality
   identifies exactly the inventoried class. No independent two-prime theorem
   follows; that identification is one of the hypotheses.

## Strongest attack

The attack list was fixed before any audit surface was opened, at
`.fractal/main.collatz.verify_l568_coset/tmp/verify/attack_list.md`. The frozen
archive contains no `audit.md`, and no prior verifier report was read.

The strongest mathematical hunt found **no** eligible inside-window value below
any pinned minimum. It did exhibit every load-bearing filter with exact
integers:

- window: \(39@143853\) becomes \(13@202742\) when the window is removed at
  \(D=5077565\);
- chain heads: the \(D=5\) value inventory \([1,2,4,3]\) becomes only
  \(1@0\);
- dedup: head \(1\) occurs at offsets \(0\) and \(4\);
- index: rung-five plus \(b=0\) has \(39@143853\), while \(b=1\) has
  \(47@111581\);
- prime family: the same finite \(\langle3\rangle\)-offset probe has
  \(421@162861\), not the \(\langle2\rangle\)-side \(39@143853\).

Because the formal finite-data sentence omits chain-head, per-prime, and dedup
while the proof/evidence needs them, this is the docket's “silently needed
filter” defect. The independent aggregate then supplies a second, executable
refutation of the formal reproducibility clause.

The verdict-carrying structurally disjoint command was:

```sh
PY=.fractal/main.collatz.verify_l568_coset/tmp/venv_l568_59_1/bin/python
ART=.fractal/main.collatz.verify_l568_coset/tmp/verify/frozen
"$PY" .fractal/main.collatz.verify_l568_coset/harness/main.py \
  --artifact "$ART" \
  --max-odd-modulus 255 \
  --window-offset 0 --window-length 200000 \
  --full-period-max-steps 1200000 \
  --output .fractal/main.collatz.verify_l568_coset/tmp/verify/disjoint_results.json
```

Its printed output was:

```text
DICTIONARY_LONG_DIVISION PASS max_odd_D=255 unit_pairs=13230 period_digits=909774 maximal_zero_runs=227902 split_pairs=7250 nonsplit_pairs=5980 failing_input=(D,b,t,state) on first law mismatch
CENSUS_WRAP_EDGE PASS D=3 b=1 start=1 length=1 failing_input=(D,b,run_start,run_end,y) on first bijection mismatch
CELL PASS rung=1 A=3 K=2 D=1 sign=+1 minimum=EMPTY witness=EMPTY chains=0 effective=0
CELL PASS rung=1 A=3 K=2 D=1 sign=-1 minimum=EMPTY witness=EMPTY chains=0 effective=0
CELL PASS rung=2 A=5 K=3 D=5 sign=+1 minimum=1 witness=0 chains=1 effective=4
CELL PASS rung=2 A=5 K=3 D=5 sign=-1 minimum=1 witness=2 chains=1 effective=4
CELL PASS rung=3 A=8 K=5 D=13 sign=+1 minimum=1 witness=9 chains=3 effective=12
CELL PASS rung=3 A=8 K=5 D=13 sign=-1 minimum=1 witness=3 chains=3 effective=12
CELL PASS rung=4 A=19 K=12 D=7153 sign=+1 minimum=1 witness=370 chains=421 effective=1705
CELL PASS rung=4 A=19 K=12 D=7153 sign=-1 minimum=11 witness=820 chains=421 effective=1705
CELL PASS rung=5 A=27 K=17 D=5077565 sign=+1 minimum=39 witness=143853 chains=50200 effective=200000
CELL PASS rung=5 A=27 K=17 D=5077565 sign=-1 minimum=101 witness=191353 chains=50200 effective=200000
CELL PASS rung=6 A=46 K=29 D=1738366812781 sign=+1 minimum=10214057 witness=63905 chains=50010 effective=200000
CELL PASS rung=6 A=46 K=29 D=1738366812781 sign=-1 minimum=19344295 witness=71736 chains=50011 effective=200000
CELL PASS rung=7 A=65 K=41 D=420491770248316829 sign=+1 minimum=3555093065917 witness=194712 chains=49872 effective=200000
CELL PASS rung=7 A=65 K=41 D=420491770248316829 sign=-1 minimum=2455724781931 witness=55079 chains=49872 effective=200000
CELL PASS rung=8 A=84 K=53 D=40432553845953101497907 sign=+1 minimum=199097097608492725 witness=51809 chains=50102 effective=200000
CELL PASS rung=8 A=84 K=53 D=40432553845953101497907 sign=-1 minimum=502051553714121177 witness=89445 chains=50103 effective=200000
CELL PASS rung=9 A=149 K=94 D=6658797337875234031939788887132653648015943 sign=+1 minimum=5130111581206483321944110452938511917 witness=108286 chains=49870 effective=200000
CELL PASS rung=9 A=149 K=94 D=6658797337875234031939788887132653648015943 sign=-1 minimum=15563961925511031216580155813956458821 witness=159890 chains=49870 effective=200000
WINDOW_TABLE_DIRECT_POW PASS cells=18 window=[0,200000) failing_input=(rung,sign,offset,value,eligibility) on first mismatch
FILTER_EXHIBIT window_drop {"D": 5077565, "full_period_minimum": 13, "full_period_witness": 202742, "outside_offset": 202742, "outside_value": 13, "period": 1001140, "ruled_window": [0, 200000], "window_minimum": 39, "window_witness": 143853}
FILTER_EXHIBIT principal_hover_unwindowed {"D": 7153, "minimum": 1, "period": 1705, "witness": 370}
FILTER_EXHIBIT chain_head_drop {"D": 5, "all_value_count": 4, "all_values": [1, 2, 4, 3], "chain_head_count": 1, "eligible": [{"offset": 0, "value": 1}], "excluded": [{"offset": 1, "value": 2}, {"offset": 2, "value": 4}, {"offset": 3, "value": 3}], "rung": 2, "sign": 1}
FILTER_EXHIBIT dedup_drop {"D": 5, "offsets": [0, 4], "ruled_chain_count": 1, "value": 1}
FILTER_EXHIBIT index_drop {"b0_minimum": 39, "b0_witness": 143853, "b1_minimum": 47, "b1_witness": 111581, "rung": 5, "sign": 1}
FILTER_EXHIBIT prime_drop {"rung": 5, "sign": 1, "three_side_minimum": 421, "three_side_witness": 162861, "two_side_minimum": 39, "two_side_witness": 143853}
MUTATION_CONTROL PASS failing input inside-window table: rung=5, sign=1, field=minimum, observed=39, expected=40
L568_DISJOINT_REPRODUCTION PASS output=.fractal/main.collatz.verify_l568_coset/tmp/verify/disjoint_results.json failing_input=any exact dictionary tuple, table cell, filter exhibit, or mutated expectation named above
```

Disjointness is structural. The frozen elementary leg uses inverse-doubling
states; this harness obtains the bits of \(-b/D\) by modular-inverse rational
division. The frozen table legs update states by forward doubling or reverse
halving; this harness calls modular exponentiation independently at every
offset. It imports no claim code.

The frozen elementary evidence full command was:

```sh
PY=.fractal/main.collatz.verify_l568_coset/tmp/venv_l568_59_1/bin/python
PINNED_TOOLS=.fractal/main.collatz.verify_l568_coset/tmp/verify/pinned_tools/tools
MAIN=.fractal/main.collatz.verify_l568_coset/tmp/verify/frozen/math/g2_divergence/L568_coset_minimum_reduction/evidence/main.py
PYTHONPATH="$PINNED_TOOLS" "$PY" "$MAIN"
```

It printed:

```text
  [ok] live relocation target L404 -> L545 exists at its own tier and map
  [ok] zero-run law: run length = v_2(opening state) at 1500 conductors
  [ok] z_max = floor(log2(D/m(C))) with m(C) odd, bracketed exactly
  [ok] census: maximal runs <-> run-closing odd coset elements (2y < D)
  [ok] sieve: nontrivial coset minima have no divisor > 1 in <2>
  [ok] twin geometry = negated coset (digit-stream identity)
  [ok] identity clauses at ladder rungs D = |2^A - 3^K| on +-(D_prev)^{-1}<2>
  [ok] split criterion evaluated at every tested rung (twin data priced)
ALL CHECKS PASS (8 checks)
EXIT_CODE=0
```

The independent table aggregate was rerun against the commissioned pin with
the README's arguments. It printed the following first failure and exited 1:

```text
Traceback (most recent call last):
  File ".../evidence/windowed_table_independent/convention_audit.py", line 318, in <module>
    raise SystemExit(main())
  File ".../evidence/windowed_table_independent/convention_audit.py", line 117, in main
    require(card_text, "the odd elements below D/2", "chain-head section")
  File ".../evidence/windowed_table_independent/convention_audit.py", line 63, in require
    raise AssertionError(f"missing frozen convention pin: {label}")
AssertionError: missing frozen convention pin: chain-head section
$ .../bin/python .../evidence/windowed_table_independent/convention_audit.py --artifact .fractal/main.collatz.verify_l568_coset/tmp/verify/frozen --output .fractal/main.collatz.verify_l568_coset/tmp/verify/author_independent_output/convention_ledger.json
subcommand failed with status 1: [...]
EXIT_CODE=1
```

The failure is not a numeric mismatch: the repaired card now says
`\{y in C : y odd, 2y < D\}`, while the frozen convention audit still requires
the deleted literal “the odd elements below D/2.” Running the six sublegs
individually produced:

```text
LEG_A_FORWARD_DOUBLING PASS rows=18 nonempty=16 window=[0,200000) sha256=0a54b76dee8e9d2e541540b56c2757ad07b8fb58300a670d391c037e9684b126
EXIT_CODE=0
LEG_B_REVERSE_HALVING PASS rows=18 window=[0,200000) sha256=0a54b76dee8e9d2e541540b56c2757ad07b8fb58300a670d391c037e9684b126
EXIT_CODE=0
LEG_A_FORWARD_DOUBLING PASS rows=18 nonempty=16 window=[0,200000) sha256=d382f3905ff30935f7df73828e3a6fe1360fe1fa7a4ce700e91c470b2217cc01
EXIT_CODE=0
ALTERNATIVE_HALVING PASS rows=18 window=[0,200000)
EXIT_CODE=0
MUTATION_CONTROLS PASS controls=3 anchor=(5130111581206483321944110452938511917, 108286)->(38670678345764250768615151470437896385, 13929) boundary=(33363, 4)->(319433, 0) sign=(1, 370)->(11, 820)
EXIT_CODE=0
CONSISTENCY_RIDERS PASS subgroup_rows=8 scale_rows=10 window_sieve_counterexample=39/3=13@202742
EXIT_CODE=0
BYTE_COMPARE PASS (leg_a, leg_b, b=1, halving alternative, mutations, consistency: 6/6)
```

Repair belongs to the claim owner: preserve the old verify leg, add a maintained
new leg (or a new convention leg) whose semantic pin recognizes the current
clause and whose README freezes the current commit; explicitly restore the
chain-head/per-prime/dedup filters to `statement:`. Replace the float logarithm
with the exact bit-length formula or weaken its arithmetic description. No
frozen artifact was edited here.

## Dependency check

The sanctioned live command was
`git show main.collatz:math/lemmas.md`; at parent tip
`77fe4b8304f45bb94eb23b21da2a21d18b096cc3` it showed:

- L568: `proved`, tier 0, no stale mark;
- L419: `refuted`, tier 0;
- L260/L261: `proved`, tier 2;
- L545/L566/L567: tier 0.

L568 declares `depends_on: []`. Its elementary proof consumes no claim. Its
conditional clause assumes a future inventory theorem rather than citing a
current row. L419 is quoted as superseded predecessor/context, not as a
premise. L260/L261 supply map conventions at tier 2. L566/L567 point downstream
and are consumers, not foundations.

Primary contract-(e) verdict: **pass**; there is no consumed tier-0 premise.
Conservative dual reading: the elementary script's first, mathematically
irrelevant metadata check reads L545 at tier 0. If that relocation check is
classified as a substantive premise rather than definitional bookkeeping,
contract (e) would fail. It enters no inference in clauses (1)--(3), so the
primary classification is context, not consumption.

The parent branch advanced after the freeze, but
`git merge-base HEAD main.collatz` remained
`363fde285d4b853069cfe1c820ea5d7b50278498`; no live bytes were merged.

## Consumer interfaces

**Transport-package consumer (L566), pinned
`math/g2_divergence/L566_carry_four_gap_reduction/_index.md:25-31`:**

> If \((d_i)\) is unbounded, assume a proved inventory map from every relevant
> deep event to an admissible signed, anchored \(\langle2\rangle\)-coset window
> at an S-unit conductor; assume the missing L548-to-L568 conductor/subgroup
> weld; and assume a consumer-strength windowed-minimum inequality which,
> together with a separately proved local funnel-consumption implication,
> contradicts that event inventory. Then \(O\) cannot exist.

Thus L566 consumes the signed/anchored S-unit \(\langle2\rangle\)-window object
and a consumer-strength minimum inequality, behind its separately named
inventory, weld, and local-funnel hypotheses. This interface is reported, not
adjudicated.

**Transfer consumer (L567), pinned
`math/g2_divergence/L567_deep_funnel_identification/_index.md:21-33`:**

> Suppose a new theorem supplies, for every event in a stated DEEP/kernel
> stratum, (i) a signed admissible L568 rung and anchored window, (ii) a
> bidirectional conductor transport or valid index-3 descent identifying the
> event's representative with that window, and (iii) preservation of the
> consumer inequality. Then a lower bound for those L568 windowed minima gives
> the corresponding lower bound on that stated stratum.

Thus L567 consumes exactly a lower bound on the identified L568 windowed
minima, after its own three transport hypotheses. This interface is reported,
not adjudicated.

## Independence

The four PREPARE isolation results, reproduced from command output:

1. **Committed-clean/no-merge state.**

   ```text
   COMMAND: git status --short --branch
   ## main.collatz.verify_l568_coset
   ?? .fractal/main.collatz.verify_l568_coset/
   MERGE_HEAD_ABSENT .../.git/worktrees/main.collatz.verify_l568_coset/MERGE_HEAD
   COMMAND: git log --merges main.collatz..HEAD --oneline
   NO_MERGE_COMMITS
   ```

   The only untracked surface was this commissioned node's own seed, the
   authorized report/harness home.

2. **Invariant merge-base.**

   ```text
   COMMAND: git merge-base HEAD main.collatz
   363fde285d4b853069cfe1c820ea5d7b50278498
   COMMAND: git rev-parse HEAD
   363fde285d4b853069cfe1c820ea5d7b50278498
   ```

   The same merge-base printed again at dependency-check time after the parent
   moved.

3. **Resolving pin.**

   ```text
   COMMAND: git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498^{commit}
   PIN_RESOLVES 363fde285d4b853069cfe1c820ea5d7b50278498
   ```

4. **Artifact extracted by `git archive`, never read from a worktree.**

   ```text
   COMMAND: git archive --format=tar --output=.../L568_frozen.tar \
     363fde285d4b853069cfe1c820ea5d7b50278498 \
     math/g2_divergence/L568_coset_minimum_reduction
   COMMAND: tar -tf .../L568_frozen.tar
   ARCHIVE_ENTRY_COUNT
   144
   ARCHIVE_SHA256
   6256d13295f48042cc130e2d52079e89b57090278f9b475716ec4b529b6437fb
   ```

Subscription isolation:

```text
COMMAND: fractal radio subs
sub_id,node,target,channel,created_at
```

PREPARE found two auto-wired parent subscriptions (public id 194, outbox id
193) and removed both before any feed read. No messages were consumed. The
inbox listing printed `0 unread (0 total)` at EXECUTE entry; no UUID arrivals
exist to log. The inbox stayed sealed.

The attack list's first line is `59.1`. The 144-entry archive listing contains
no `audit.md`. No other `.fractal` directory was searched or opened, no merge
was run, and no push was attempted.

**Final verdict: refuted-as-stated.** The refutation is confined to the pinned
whole-statement/reproducibility surface. The elementary dictionary, conditional
implication, and exact 18-cell values survived this pass.
