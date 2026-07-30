---
name: report
desc: |
  Fresh-context refutation report for the frozen PINCH and ESSCOUNT
  candidate-proof packages, including exact disjoint reproduction legs.
tags: []
sources: []
created: 2026-07-30T08:52:32Z
updated: 2026-07-30T08:52:32Z
---

# report

## Header block

- **Verify vehicle:** `main.collatz.research.verify_pinch_ess`.
- **Frozen branch:** `main.collatz.research`.
- **Pinned commit:** `08f1556588380fb110b797138c74492811307853`.
- **Lot A claim page:** `math/g1_tower/L580_bounded_bank_sunit_exclusion/leads/two_completion_bank_pinch/_index.md`.
- **Lot A code tree:** `math/g1_tower/L580_bounded_bank_sunit_exclusion/leads/two_completion_bank_pinch/evidence/`, including `main.py`, its output, and `verify/main.py` with its output.
- **Lot B claim page:** `math/g1_tower/L580_bounded_bank_sunit_exclusion/leads/ess_uniform_count/_index.md`.
- **Lot B code tree named by the docket:** `math/g1_tower/L580_bounded_bank_sunit_exclusion/leads/ess_uniform_count/evidence/`. This path does **not** exist at the pin; `git ls-tree -r` prints only the Lot B `_index.md`.
- **Context pages read:** `math/g1_tower/L580_bounded_bank_sunit_exclusion/_index.md`, `math/g1_tower/L328_rhin87_effective_measure/_index.md`, `math/wall/foundations/L29_divergence_dichotomy/_index.md`, and `math/g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/_index.md`.
- **Published sources read from pinned bytes:** `math/library/diophantine/linear_forms/bugeaud_laurent_1996_padic_distance_powers.pdf` and `math/library/diophantine/s_unit/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group.pdf`.

Every item was extracted with
`git archive 08f1556588380fb110b797138c74492811307853 <path> | tar -x -C <scratch>`.
The Lot A and Lot B lead hashes are respectively
`e20022195724e84a0f03c6dba24df470dbdb639011bbb40eb7ebd9900d834127`
and
`6f0f83abc9cbf9ad165cd609eb04ee0989f6108575912f77f2fde4e91039516e`.

The lots were checked in the required order, A then B. They are independent:
neither cites the other, and Lot A's census is not used in Lot B's count.

## Independence

- **Committed-clean/no-merge boundary:** `git status --short --branch` printed the branch header and only the node's own initially untracked seed directory; no tracked or foreign modification, conflict marker, or `MERGE_HEAD` existed. At verdict filing it printed the same one node-local path. `git log --merges main.collatz.research..HEAD` printed nothing.
- **Invariant merge-base:** `git merge-base HEAD main.collatz.research` printed `08f1556588380fb110b797138c74492811307853`, exactly the first recorded value. The parent tip later advanced independently, but no parent byte was merged.
- **Resolving pin:** `git cat-file -t 08f1556588380fb110b797138c74492811307853` printed `commit`.
- **Archived artifact:** the extraction inventory and SHA-256 manifest were printed from the `git archive` tree. No target or context page was read from a working tree.
- **Subscriptions:** `fractal radio subs --json` printed `[]` at the initial check and at verdict filing. Nothing was auto-wired or consumed, and no subscription was created.
- **Inbox arrivals:** `fractal radio messages --all --json` printed `[]`. There are no arrival UUIDs; no inbox body was opened.

The live-ledger read used only the sanctioned command
`git show main.collatz.research:math/lemmas.md`. At verdict filing the parent
tip was `4b84f126a9d5265fdd6117e69889b6a649116db7`.

## Lot A claim PINCH — (a)–(e)

### (a) Restatement in my own words

Assume L580's anchor coordinates and THEOREM U. If a hop goes from source
mantissa \(m\) to \(m'=3^k m\), then with
\(A=d'+g\) and \(q=d-k\),

\[
\Lambda=A\log 2-q\log 3
=\log\!\left(1+\frac{2^g-1}{m3^d}\right)>0.
\]

The claim squeezes this positive two-log form between L328's lower bound and
an LTE/BL96 upper bound for \(g=v_2(m3^d-1)\). A monotone explicit margin then
excludes all sufficiently large depths. On the sixteen ordered cells with
odd \(m,m'\le 15\) and \(m'/m\) a power of \(3\), exhaustive search below the
cutoffs leaves exactly six hops:

\[
(1,1,1,1,1),\ (1,1,2,3,1),\ (1,3,4,4,1),\
(3,1,1,3,1),\ (3,3,3,4,1),\ (9,3,2,4,1),
\]

where a tuple is \((m,m',d,g,d')\). Their source anchors are
\(1,3,15,5,23,35\), all of which reach \(1\). Consequently none can occur on
a divergent positive shortcut-\(T\) orbit. Nothing is asserted outside
adjacent hops, fixed banks, or the 3-power-ratio slice.

### (b) Item-by-item audit-checklist verdicts

| Canonical failure mode or named pattern | Verdict |
| --- | --- |
| **"almost all" quietly upgraded to "all"** | Not present. The analytic cutoff covers every depth at or above it and the finite search covers every smaller positive depth. |
| **induction that presupposes termination** | Not applicable. No orbit-termination induction proves the census. |
| **probabilistic or averaging heuristics presented as proofs** | Not present. All inequalities and searches are deterministic and exact. |
| **circular use of a statement equivalent to Collatz** | Not present. The package is conditional on L580 plus independent Diophantine inputs; its final exclusion uses only the six finite trajectories and divergence distinctness. |
| **exceptional sets dropped from density arguments** | Not applicable. There is no density argument. |
| **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers** | Not present. The 2-adic input is an integer valuation \(v_2(m3^d-1)\), not a shift conjugacy. |
| **finite verification (~2^71) cited as more than base-case coverage** | Not present. Finite enumeration is joined to a proved all-depth cutoff; the orbit-simulation leg is only corroboration. |
| **convergence of a relaxed or averaged system standing in for the actual orbit** | Not applicable. |
| **Model-class transport instead of entailment** | Not applicable; no axiom or certificate class is classified. |
| **Uniformity over an infinite family asserted from finitely many instances** | Not present. The page states per-cell cutoffs on exactly sixteen cells, and the all-depth part is analytic. It explicitly disclaims general bank-ratio and moving-bank uniformity. |
| **Consequence sentences are claim surfaces** | Attacked separately and survived. The six sources reach \(1\), so determinism forbids their occurrence on a divergent orbit; the conclusion does not exceed the sixteen-cell/adjacent-hop fence. |
| **Sequence quantifiers carry inventory bounds in the claim text** | Passed. The inventory is the sixteen fixed ordered cells and all positive depths; the cutoff plus below-cutoff search covers it. |
| **Reproducibility notes are claims** | Passed for Lot A. Both pinned scripts were rerun from archived bytes, printed their stated sentinels and counts, and regenerated byte-identical JSON outputs. |
| **Verdict words spelled in full** | Passed in this report: `refutation-failed` is used without abbreviation. |
| **Certified-bracket functions fail loudly** | Passed. The author cutoff raises on cap exhaustion; its log intervals are certified rational enclosures. The independent exponential-series bracket routine also raises if separation or its cutoff certificate fails. |
| **A harness leg with no failing input is decoration** | Passed. The author leg rejects an inflated valuation ceiling; the independent leg rejects a fabricated seventh hop and any failed margin, order, modular, or exact-equality check. |

### (c) The three weakest steps, re-derived

1. **Pinch identity, sign, and the \(q\ge1\) seam.** Substituting
   \(m'=3^k m\) in THEOREM U and dividing by \(m3^d\) gives the displayed
   logarithm exactly. An actual hop cannot have \(q\le0\): if \(k\ge d\),
   then
   \[
   m3^k2^A-m3^d\ge m3^d,
   \]
   while \(2^g\mid(m3^d-1)\) gives
   \(2^g-1\le m3^d-2\), a contradiction. Hence \(q\ge1\), and
   \(\Lambda>0\) implies \(A/q>\log_2 3\). L328 therefore yields
   \[
   \Lambda=q\log2\,(A/q-\log_2 3)
   >\frac{\log2}{360q^{13.3}}.
   \]
   This closes the strongest apparent missing-hypothesis attack.

2. **2-adic ceiling and margin propagation.** For \(m=3^s\), LTE gives
   \(g=1\) when \(d+s\) is odd and
   \(g=2+v_2(d+s)\) when it is even. Otherwise BL96 Theorem 3 applies to
   \((\alpha_1,\alpha_2,b_1,b_2)=(3,1/m,d,1)\):
   \[
   v_2(3^d-1/m)=v_2(m3^d-1).
   \]
   The inputs are 2-adic units; over \(\mathbb Q\), \(D=f=g=1\);
   \(A_1=3,A_2=m\) meet the height floors; and multiplicative
   independence fails exactly for the power-of-3 cases already sent to LTE.
   Corollary 1 gives the coefficient \(48/(\log2)^4\). Combining the lower
   and upper bounds gives
   \[
   \log m+d\log3+\log\log2
   <\log360+13.3\log q+g\log2.
   \]
   Since \(q\le d+|k|\), replacing it and \(g\) by upper majorants is
   conservative. For the chosen majorant, after its max switches,
   \((\log(d+1)+0.04)/(d+1)\) decreases, while the other derivative terms
   increase. Exact independent brackets certify positive margin and
   positive derivative at the common \(D=65536\) for all sixteen cells, so
   exclusion propagates for every \(d\ge D\).

3. **Census completeness and consequence.** The cells are the eight
   diagonals plus both directions of \(1\leftrightarrow3\),
   \(1\leftrightarrow9\), \(3\leftrightarrow9\), and
   \(5\leftrightarrow15\): \(8+8=16\). The reverse exact census covers every
   \(1\le d<65536\) and finds exactly the six tuples above. Direct shortcut
   trajectories are
   \(1\to2\to1\),
   \(3\to5\to8\to4\to2\to1\),
   \(5\to8\to\cdots\),
   \(15\to23\to35\to53\to80\to40\to20\to10\to5\to\cdots\),
   \(23\to35\to\cdots\), and \(35\to53\to\cdots\).
   Thus every source reaches \(1\). No divergent orbit can contain one and
   remain divergent. The result stays inside the stated slice.

### (d) Strongest attack and why it failed

The strongest attack was the unstated sign condition on
\(q=d-k\). As written, “\(\Lambda>0\) forces \(A/q>\log_2 3\)” would be
invalid if \(q\le0\), and the cells \(1\to3\), \(1\to9\), \(3\to9\), and
\(5\to15\) present five such small-depth corners before any asymptotic
cutoff. The attack failed because the hop identity itself rules out
\(q\le0\) by the opposing size bounds above. Independently, the reverse
census explicitly checked all five corners and found no solution.

A second serious attack tested whether BL96 was being applied to
\(3^d/m-1\) rather than \(m3^d-1\). The primary theorem uses the difference
\(\alpha_1^{b_1}-\alpha_2^{b_2}\); multiplying by the odd \(m\) preserves
the 2-adic valuation, so the specialization is correct.

### (e) Dependency check and dual reading

The live parent ledger records L328 as proved at tier 1 and L29 as proved at
tier 1, with no stale mark. L580 is proved at tier 0 and is outside this
docket. The BL96 theorem is a published import whose specialization was
checked directly.

- **Current-tier reading:** if L580 were treated as an unconditional consumed
  premise, clause (e) would fail because L580 is tier 0.
- **Commissioned named-condition reading:** given L580's anchor coordinates,
  THEOREM U, and stated identities, L580 is the named condition rather than a
  tier-\(\ge1\) premise. On this reading the direct premises L328 and L29 pass
  clause (e), and the PINCH package survives.
- **Pending-tier reading:** if L580 itself passes its independent grade and
  stands at tier \(\ge1\) without a stale mark, clause (e) passes
  unconditionally as well.

L315 was read only as program context and is not consumed. No same-batch
dependency exists.

## Lot A — disjoint reproduction leg

The preserved command is:

```sh
python3 .fractal/main.collatz.research.verify_pinch_ess/memory/harness/lot_a/check.py \
  --depth-cutoff 65536 \
  --output .fractal/main.collatz.research.verify_pinch_ess/memory/harness/lot_a/results.json
```

It uses Python `int` and `Fraction` only. Logarithms are bracketed by rational
Taylor enclosures for \(\exp\) followed by exact bisection; this is distinct
from the author's atanh log series.

The author's cutoff route scans each source depth and constructs its
THEOREM-U successor. The author's verify route scans forward shortcut-map
orbits. This leg instead:

1. proves/uses \(\operatorname{ord}_{2^h}(3)=2^{h-2}\) and Hensel-lifts the
   unique exponent class to partition every depth by exact \(g\);
2. generates possible target exponent \(A\) from certified Archimedean
   brackets;
3. tests the reverse equation
   \(m'2^A=m3^d+2^g-1\) modulo \(2^{127}-1\);
4. checks every modular survivor by full integer equality.

It printed:

- 16/16 positive cutoff margins with positive propagated slopes;
- 5,242,722 reverse candidates and exactly six modular survivors;
- five \(q\le0\) corners and zero solutions;
- the exact six claimed hops;
- `LOT_A_REVERSE_CENSUS_PASS`.

The output hash is
`f610f5e3f41f210c2e55bafcb7807b3fb365a22b338e39dec4ff91da1dd9704c`.
A fabricated seventh hop makes the set comparison fail. The route therefore
cannot share either a successor-construction bug or a forward-orbit sampling
bug with the frozen scripts.

Under the evidence-tests-its-own-clauses discipline, this leg watches the
six-hop list, the sixteen-cell coverage, the all-depth cutoff, the \(q\) corner,
and the arithmetic mode. No ensemble statistic is used, so the
dedupe-before-testing discipline is not applicable.

## Lot A — verdicts

**PINCH candidate verdict: refutation-failed**, conditional on L580 in the
commissioned sense. The \(q\)-sign attack, BL96 hypothesis audit,
margin/monotonicity audit, exact reverse census, and consequence attack found no
counterexample or load-bearing gap.

This is a candidate verdict only. It makes no tier move.

## Lot B claim ESSCOUNT — (a)–(e)

### (a) Restatement in my own words

For each positive hop count \(W\), normalize L580(b)'s endpoint-only bridge
identity by its nonzero base term. The remaining \(n=2W+1\) coordinates form
the image of a homomorphism from the \(2W+1\) exponent-word parameters into
\((\overline{\mathbb Q}^{\,*})^n\), so the image rank is at most \(2W+1\).
L580's no-proper-subsum condition gives ESS nondegeneracy, and term ratios
recover the whole word. ESS Theorem 1.1 then bounds the number of words for
each fixed ordered endpoint-mantissa pair by

\[
B_W=\exp\!\big((6(2W+1))^{3(2W+1)}(2W+2)\big).
\]

There are \(\lceil M/2\rceil^2\) ordered odd endpoint pairs. A word and its
source mantissa fix the source anchor, which a divergent orbit visits at most
once. Summing \(1\le W\le K\) gives the displayed bound. It is cardinality
only, not a height or location bound.

The five filed steps check as follows:

1. Dividing by \(m_0 3^{D_0}\ne0\) produces one terminal coefficient
   \(m_W/m_0\), \(W\) coefficients \(-1/m_0\), and \(W\) coefficients
   \(+1/m_0\).
2. Every 2- and 3-exponent is a homogeneous integer-linear form in
   \((d_0,\ldots,d_W,g_0,\ldots,g_{W-1})\); the image rank is therefore at
   most \(2W+1\).
3. A zero left-hand subsum would be a proper subsum of the original
   \(2W+2\)-term identity, because it omits the normalized base term.
4. The four ratio families recover all \(W\) gaps and all \(W+1\) depths.
5. Grouping by \(W,m_0,m_W\), applying ESS, and summing gives exactly the
   stated coefficient and no missing multiplicity factor.

### (b) Item-by-item audit-checklist verdicts

| Canonical failure mode or named pattern | Verdict |
| --- | --- |
| **"almost all" quietly upgraded to "all"** | Not present. ESS counts all nondegenerate solutions in the stated group. |
| **induction that presupposes termination** | Not applicable. No orbit-termination induction is used. |
| **probabilistic or averaging heuristics presented as proofs** | Not present. |
| **circular use of a statement equivalent to Collatz** | Not present. L580 is an explicit named condition; ESS and the counting map do not assume orbit convergence. |
| **exceptional sets dropped from density arguments** | Not applicable. |
| **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers** | Not applicable. |
| **finite verification (~2^71) cited as more than base-case coverage** | Not present. The general \(W\) rank and recovery argument is symbolic; the \(W\le4\) computation is corroboration only. |
| **convergence of a relaxed or averaged system standing in for the actual orbit** | Not applicable. |
| **Model-class transport instead of entailment** | Not applicable. |
| **Uniformity over an infinite family asserted from finitely many instances** | Passed. ESS is coefficient-uniform by its theorem statement, and the explicit constant depends on \(W\). The final sum is only over the finite inventory \(1\le W\le K\). |
| **Consequence sentences are claim surfaces** | Attacked separately and survived. Counting tuples counts words by recovery, and word plus \(m_0\) counts at most one orbit occurrence. No height consequence is asserted. |
| **Sequence quantifiers carry inventory bounds in the claim text** | Passed. The text states \(M,K\ge1\), odd endpoint mantissas \(\le M\), and \(1\le W\le K\). |
| **Reproducibility notes are claims** | The exact quoted package contains no rerun count or command. The docket names a Lot B evidence home and the page says “probed,” but no such tree exists at the pin. This is an artifact/reproducibility finding, not a counterexample to the five mathematical steps. |
| **Verdict words spelled in full** | Passed in this report: `refutation-failed` is used without abbreviation. |
| **Certified-bracket functions fail loudly** | Not applicable to the frozen Lot B derivation. |
| **A harness leg with no failing input is decoration** | Passed for the required independent leg: reversing one bridge sign or adding one affine exponent offset makes it fail. |

### (c) The three weakest steps, re-derived

1. **Normalization and rank.** Put
   \(P_i=2^{A_i}3^{D_{i+1}}\) and
   \(N_i=2^{A_i+g_i}3^{D_{i+1}}\). The bridge identity is
   \[
   m_W2^{A_W}-m_03^{D_0}-\sum_iN_i+\sum_iP_i=0.
   \]
   Dividing by \(m_03^{D_0}\) and moving the base term gives
   \[
   \frac{m_W}{m_0}x_*-\frac1{m_0}\sum_i x_{i,-}
   +\frac1{m_0}\sum_i x_{i,+}=1.
   \]
   Here all \(x\)'s are pure \(2^a3^b\) monomials, and \(a,b\) are
   homogeneous integer-linear forms in exactly \(2W+1\) variables. Extending
   the positive word cone to \(\mathbb Z^{2W+1}\) therefore gives a subgroup
   of rank at most \(2W+1\). No mantissa leaks into a coordinate.

2. **Nondegeneracy and injection.** A vanishing subsum of the normalized
   left side multiplies back to a nonempty proper subsum of the original
   \(2W+2\) terms; it cannot contain the omitted base term. Thus L580's
   named no-proper-subsum condition is exactly the ESS condition. Moreover,
   \[
   \frac{x_{i,-}}{x_{i,+}}=2^{g_i},\quad
   \frac{x_{i+1,+}}{x_{i,-}}=(2/3)^{d_{i+1}},\quad
   x_{0,+}=3^{-d_0},\quad
   \frac{x_*}{x_{W-1,-}}=2^{d_W}.
   \]
   Unique factorization recovers every parameter, so tuple equality implies
   word equality.

3. **ESS arithmetic and orbit multiplicity.** ESS Theorem 1.1 has
   \(\exp((6n)^{3n}(r+1))\). With \(n=2W+1\) and
   \(r\le2W+1\), monotonicity in \(r\) gives exactly the filed \(B_W\).
   At \(W=1\), the exponent is \(4\cdot18^9=793437161472\).
   There are \(\lceil M/2\rceil\) positive odd mantissas at each endpoint.
   A word includes \(d_0\), so with \(m_0\) it fixes
   \(2^{d_0}m_0-1\). For the map convention, a shortcut-\(T\) orbit is a
   subsequence of the charter-\(C\) orbit: an odd \(T\)-step equals two
   \(C\)-steps, and an even step equals one. Divergence transfers, so L29(i)
   gives one visit. Each ordered occurrence pair has a unique positive hop
   separation \(W\); summing introduces no missing factor.

### (d) Strongest attack and why it failed

The strongest attack tried to break the ESS instance rather than its enormous
constant: look for an endpoint mantissa hidden in a coordinate, a constant
offset that destroys the group homomorphism, a normalized subsum not covered
by L580, or two distinct words with one tuple. Writing every coordinate's
\((v_2,v_3)\)-vector exposed none. The symbolic matrices have rank
\(2W+1\) for \(W=1,2,3,4\), their zero word maps to the identity, and the
four ratios recover a basis of all word parameters. The subsum direction is
also correct because the ESS left side omits the base term.

The counting-factor attack also failed: endpoint mantissas contribute the
square, \(W\) contributes the finite sum, and the source occurrence
contributes no further factor by L29(i).

### (e) Dependency check and dual reading

The live parent ledger records L29 as proved at tier 1 with no stale mark.
L580 is proved at tier 0 and is the named condition outside this docket. ESS
2002 Theorem 1.1 was checked directly from the pinned primary PDF.

- **Current-tier reading:** treating L580 as an unconditional consumed
  premise fails clause (e), because L580 is tier 0.
- **Commissioned named-condition reading:** given L580(b)'s bridge identity,
  nondegeneracy, and recovery, the only corpus premise consumed independently
  is L29, which passes clause (e). On this reading ESSCOUNT survives.
- **Pending-tier reading:** if L580 stands at tier \(\ge1\) without a stale
  mark, clause (e) passes unconditionally.

There is no batch-internal citation and no cycle. Lot A is not an input.

## Lot B — disjoint reproduction leg

The preserved command is:

```sh
python3 .fractal/main.collatz.research.verify_pinch_ess/memory/harness/lot_b/check.py \
  --max-seed 10000 --max-w 4 --step-cap 1000 \
  --output .fractal/main.collatz.research.verify_pinch_ess/memory/harness/lot_b/results.json
```

The frozen Lot B artifact is a prose derivation and contains no evidence code.
The independent leg uses Python `int` and `Fraction` only and takes two
structurally different routes:

1. raw shortcut-map parity runs generate real chains without the bridge
   identity, after which full subset enumeration checks every proper subsum,
   the integer bridge, normalized Fraction equation, and recovery ratios;
2. an independent symbolic compiler constructs every coordinate's
   prime-exponent matrix and Gaussian-eliminates it over \(\mathbb Q\).

It checked 5,000 distinct chains for each \(W=1,2,3,4\); found ranks
\(3,5,7,9\); recomputed the exact \(B_W\) exponents; rejected a reversed
bridge sign and a planted constant exponent offset; and printed
`LOT_B_ESS_STRUCTURE_PASS`. The output hash is
`e930ca4bf1e2cc11fe0f668c842d3dbf84ad3460fcab0a767ada13d0a5782ec2`.

The finite chain battery is not used to assert general-\(W\) uniformity; that
comes from the displayed symbolic formulas and ESS. Under the
evidence-tests-its-own-clauses discipline, the independent leg watches each
of the five corpus-side seams. No ensemble inference is made, so
dedupe-before-testing is not applicable.

## Lot B — verdicts

**ESSCOUNT candidate verdict: refutation-failed**, conditional on L580 in the
commissioned sense. The primary-theorem check, normalization, homogeneous
rank map, nondegeneracy transfer, word recovery, and multiplicity accounting
survived.

The missing Lot B evidence home is a genuine artifact/reproducibility
discrepancy to correct at grading; it is not a mathematical refutation of the
quoted closed-form package. This report makes no tier move.

## Attacks that failed

- **PINCH \(q\)-sign attack:** failed because an actual hop forces \(d-k\ge1\).
- **PINCH wrong-BL-object attack:** failed because BL96 uses
  \(3^d-1/m\), whose valuation equals that of \(m3^d-1\) for odd \(m\).
- **PINCH cutoff extrapolation attack:** failed because the derivative sign
  propagates analytically beyond a certified positive common cutoff.
- **PINCH census attack:** a reverse dlog-stratified enumeration found the
  same six and no others.
- **PINCH consequence attack:** all six source anchors have explicit finite
  trajectories to \(1\); no out-of-slice conclusion was found.
- **ESSCOUNT coefficient-leak attack:** failed; mantissas occur only in fixed
  coefficients.
- **ESSCOUNT affine-offset/rank attack:** failed; the exponent map is
  homogeneous and has rank at most \(2W+1\) (indeed full rank in the symbolic
  battery).
- **ESSCOUNT subsum-direction attack:** failed; a normalized left subsum is a
  proper original subsum.
- **ESSCOUNT injection/multiplicity attack:** failed by the four recovery
  ratios and the one-visit argument.

## Verdict summary

| Lot | Candidate verdict | Condition | Separate finding |
| --- | --- | --- | --- |
| A — PINCH | **refutation-failed** | Given L580's stated anchor coordinates and THEOREM U; current direct premises L328 and L29 stand at tier 1. | None fatal. The implicit \(q\ge1\) step was supplied and independently checked. |
| B — ESSCOUNT | **refutation-failed** | Given L580(b)'s stated bridge identity, nondegeneracy, and recovery; L29 stands at tier 1. | The docket-named Lot B evidence home is absent at the pin, so the “probed”/reproduction-reference surface lacks an author artifact. |

Both verdicts are candidate verdicts for the commissioning parent and
countersigning root. Under the dual reading, unconditional clause-(e) status
waits on L580's grade; neither verdict asserts or changes a tier.
