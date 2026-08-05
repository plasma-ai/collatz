---
name: wall/foundations/L586_recorded_transport_pair_form/evidence/verify/report
title: Fresh-context capacity verification report
desc: Fresh-context two-lot refutation report for the frozen L586 recorded-transport pair form and the six a-adic capacity claim surfaces.
created: 2026-07-30T00:34:59Z
updated: 2026-07-30T00:34:59Z
---

# Fresh-context capacity verification report

## Header block

**Outcome label: Partial result.** This is a candidate-verdict report, not a
tier move. The commissioning chain and the root countersigning grader own every
grading or tier act.

- Verify vehicle: `verify_capacity_l586`.
- Frozen author branch: `main.collatz.research`.
- Frozen commit:
  `a5b4ddfd544f175e325795dcfcf16897d5141646`.
- Lot B claim card:
  `math/wall/foundations/L586_recorded_transport_pair_form/_index.md`.
- Lot B proof:
  `math/wall/foundations/L586_recorded_transport_pair_form/_proof.md`.
- Lot B primary code tree:
  `math/wall/foundations/L586_recorded_transport_pair_form/evidence/`,
  including `main.py`, `_index.md`, `util/cyclic_probe.py`, and
  `util/full_interface_probe.py`.
- Lot B prior-pass context, not a target and not reused as a route:
  `math/wall/foundations/L586_recorded_transport_pair_form/verification_record.md`
  and
  `math/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/`.

- Lot B definitional context:
  `math/spine_potential/L526_no_nontrivial_t_cycles/doors/d1_d3_orbit_partition_enrichment/_index.md`
  and
  `math/spine_potential/L526_no_nontrivial_t_cycles/leads/one_object_reduction/_index.md`.

- Lot A page:
  `math/wall/foundations/L66_no_affine_linearization/leads/aadic_duality_orbit_transport/_index.md`.

Every frozen path above was read from a fresh `git archive` extraction of the
pinned commit, never from a working-tree copy. The lot-B target is the whole
`statement:` literal; A1--A6 are the six exact surfaces in the docket.

## Independence

The four required isolation facts, read from command output, are:

1. **Committed state/no merge.** At PREPARE, `git status` printed “nothing to
   commit, working tree clean,” and
   `git log --merges main.collatz.research..HEAD` printed no row. EXECUTE
   rechecked `MERGE_HEAD` as `NONE` and again found no merge row. Its initial
   short status named only the node's own permitted, untracked PREPARE/PLAN
   records; no project path was modified.
2. **Invariant merge-base.**
   `git merge-base HEAD main.collatz.research` printed
   `c1bb0c2292bc9bb5911e3a6a1aacc9bc9a062b42`, exactly the first-PREPARE
   baseline.
3. **Resolving pin.**
   `git cat-file -e
   a5b4ddfd544f175e325795dcfcf16897d5141646^{commit}` printed the explicit
   follow-up sentinel
   `PIN_OK a5b4ddfd544f175e325795dcfcf16897d5141646`.
4. **Committed-byte extraction.** A fresh directory under node scratch was
   populated with
   `git archive a5b4ddfd544f175e325795dcfcf16897d5141646 <the rooted frozen paths>
   | tar -x -C <fresh pin directory>`. The command printed all 15 extracted
   files and their SHA-256 values. In particular, the L586 card, proof, and
   lot-A page hashes were respectively
   `52e577b53463f2a0931b1151a143c27c4da25df80b7cc477773170eb23cfbef9`,
   `1b2bb55fe5f341ac68da1f7282d2ca0eb98d85e4c16eb4505ce2e0aee2bb3f91`,
   and
   `558c714841e0880e4a4eaddf8517c81dd90e02401945a336f2b9c489a645cd5a`.

`fractal radio subs --json` printed `[]`: the subscription table was EMPTY and
nothing was unsubscribed. Passive inbox metadata printed `0 unread (0 total)`
and `[]`; there are no arrival UUIDs. The inbox was never opened, replied to, or
acted on. No subscription was created. The node limits printed
`MAX_DEPTH=MAX_CHILDREN=MAX_DESCENDANTS=0`; no node was spawned.

The commissioning chain authored both lots. Accordingly, these are candidate
verdicts routed to both `main.collatz.research` and `main.collatz`; neither the
vehicle nor the commissioning parent may promote its own work.

## Lot B claim L586 — (a)–(e)

### (a) Restatement in my own words

For \(c=\pm1\), assign each integer its infinite shortcut-parity itinerary.
Two integers are in one weak functional-graph component exactly when their
itineraries agree after possibly deleting finite prefixes from each. Thus the
realized shift-tail classes label all components. Given \(c\) and such a class,
the actual integer component, all functional edges, signs, and multiplier
decorations can be reconstructed. An eventually periodic class is exactly a
cycle basin; its primitive periodic block is the cycle word and can be decoded
from \((E,k,\rho)\). The only extra marked coordinate is the global orientation
\(c\): negation identifies the two unmarked systems and flips that coordinate.
At fixed \(c\), it cannot distinguish two components. The theorem is
information-theoretic: it neither enumerates realized classes nor computes the
sign of an aperiodic class effectively.

### (b) Canonical audit checklist, item by item

| Checklist mode | Verdict |
|---|---|
| “almost all” quietly upgraded to “all” | **Not present.** The universal parts are proved pointwise; the finite probes are separately called corroboration. |
| Induction that presupposes termination | **Not present.** The affine induction is over a fixed finite word; no orbit-termination induction occurs. |
| Probabilistic or averaging heuristics presented as proofs | **Not present.** The proof is exact. |
| Circular use of a statement equivalent to Collatz | **Not present in L586.** Corollary A′ explicitly labels the connectedness formulation equivalent, not a reduction, and it is not used upstream. |
| Exceptional sets dropped from density arguments | **Not applicable.** No density argument occurs. |
| 2-adic conjugacy misuse | **Attack failed.** The L30 route only restricts an injective map set-theoretically, and the independent integer valuation proof supplies the same result without \(\mathbb Z_2\). |
| Finite verification cited beyond base-case coverage | **No mathematical overreach.** The card expressly denies extrapolation. A separate reproducibility overstatement is recorded below. |
| Relaxed/averaged convergence standing for an actual orbit | **Not applicable.** |
| Model-class transport instead of entailment | **Not applicable.** No axiom-system classification occurs. |
| Uniformity over an infinite family from finitely many instances | **Not present in the proof.** Sign purity and class equivalence are symbolic; finite bounds remain stated. |
| Consequence sentences are claim surfaces | **Audited.** The calibration fence, Corollaries A, A′, and B survive their stated fences. The claim's “bit equal to a sign” is a harmless \(\{\mathrm{false},\mathrm{true}\}\leftrightarrow\{-1,+1\}\) encoding abuse, not a changed conclusion. |
| Sequence quantifiers carry inventory bounds | **Pass.** The relevant inventory is explicitly \(\mathcal I_c\), the realized tail classes; global and component-local readings are separated. |
| Reproducibility notes are claims | **Finding.** The author's full run reproduces, but `full_interface_probe.py` prints “same component iff orbits merge iff shift-tail equivalent” while its pair loop only proves `same_comp == merge` and checks a finite equal-suffix witness when a merge exists. It never checks non-tail-equivalence for distinct resolved cycles. |
| Verdict words spelled in full | **Pass in this report:** `refutation-failed`. |
| Certified-bracket functions fail loudly | **Not applicable.** There is no capped enclosure routine. Both author orbit loops do raise on cap exhaustion. |
| Harness leg with no failing input is decoration | **Finding in author evidence.** The fifth “mutation” is literally `require(False is True, ...)`, so it rejects without exercising the component-equivalence implementation. The endpoint-plus-one germ mutation is also algebraically automatic. The underlying positive checks are nontrivial, but those mutation labels do not establish their sensitivity. |

The neighbouring evidence discipline was also checked: the statement's
universal clauses have symbolic proofs, while the author's finite leg does not
by itself test the negative direction of tail equivalence. The independent
harness below supplies exact period-side and integer-side tests, but remains
finite evidence.

### (c) The three weakest steps, re-derived

1. **Injectivity and complete class invariant.** If \(u\ne v\), let
   \(E=\nu_2(u-v)\). As long as their first \(j\) parity letters agree,
   subtraction of the two branch-affine formulas gives
   \[
   2^j(T_c^ju-T_c^jv)=3^{k_j}(u-v).
   \]
   At \(j=E\) the right side has valuation \(E\), so the iterate difference
   is odd. The two iterates then have opposite parity, contradicting agreement
   at letter \(E\). Hence \(\beta_c\) is injective. Separately, functional-graph
   connectedness equals eventual forward merge: this relation is transitive
   because two meeting points on one forward orbit are comparable. Therefore
   \[
   [\beta_c(u)]=[\beta_c(v)]
   \iff T_c^m u=T_c^i v
   \iff u,v\text{ lie in one component}.
   \]
   In particular, for a class \(K\in\mathcal I_c\), the non-oracular formula
   \(C_K=\{n\in\mathbb Z:[\beta_c(n)]=K\}\) reconstructs its numerical
   component from \(K\) and \(c\).
2. **Signs, cycles, and peeling.** The three sets
   \(\mathbb Z_{>0},\{0\},\mathbb Z_{<0}\) are forward invariant for
   \(c=\pm1\); because they partition the domain, a preimage of a point in one
   set must lie in that same set. Thus components are sign-pure. For a word
   \(w\),
   \[
   2^E T_c^E(n)=3^k n+c\rho_w,\qquad
   \rho_w=\sum_{i=1}^k3^{k-i}2^{j_i}.
   \]
   On a cycle,
   \((2^E-3^k)n=c\rho_w\). For \(k>0\), \(\rho_w>0\), giving the mark law.
   The least valuation of \(\rho_w\) is uniquely \(j_1\); subtracting
   \(3^{k-1}2^{j_1}\) and iterating reconstructs every \(j_i\). For \(k=0\),
   the equation forces \(n=0\), and the odd branch has no integral preimage of
   zero. The larger-\(|c|\) calibration is also exact: at \(c>0\),
   \(T_c(-1)=(c-3)/2\), and at \(c<0\),
   \(T_c(1)=(3+c)/2\); \(|c|=3\) lands on zero and \(|c|\ge5\) crosses.
3. **Full interface reconstruction and sharpness.** A germ \(g(x)=qx+b\)
   from named vertex \(n\) to \(m\) has \(b=m-qn\), so
   \(g=t_m\mu_qt_n^{-1}\); the intermediate translations telescope along
   paths. Modulo vertex translations, only the multiplier product remains.
   The reconstructed integer names reveal each source parity and hence each
   edge multiplier \(1/2\) or \(3/2\). Negation satisfies
   \(N T_c N=T_{-c}\) and preserves parity, so it identifies all unmarked
   class/edge/multiplier data and gives
   \(\mathcal I_{+1}=\mathcal I_{-1}\). The recorded orientation still reads
   \(c\), proving that coordinate sharp and global.

### (d) Strongest refutation attack and why it failed

The strongest mathematical attack was that “choose a realized representative”
might smuggle a realization oracle not contained in \((\mathcal I_c,c)\).
It fails because \(C_K=\{n:[\beta_c(n)]=K\}\) is a definition using only the
explicit map \(T_c\), \(c\), and the class \(K\); nonemptiness is part of
\(K\in\mathcal I_c\), injectivity gives unique realization per sequence, and
all realized sequences in \(K\) give the same \(C_K\). A second attack tried to
make an aperiodic class carry both signs; Lemmas 1 and 4 rule that out without
termination. A third tried to recover an extra affine intercept after quotient
by vertex translations; the coboundary identity removes it.

The evidence-description and mutation findings above are real defects, but
neither supplies a counterexample or missing load-bearing inference in the
symbolic statement.

### (e) Dependency check

The sanctioned live-ledger command was
`git show main.collatz.research:math/lemmas.md`. Its printed rows put L16, L30,
L146, and L147 at tier 1, with no stale mark. L16 is used for the negation
dictionary, L30 for the optional 2-adic injectivity route, and L146/L147 for
the affine/sign vocabulary; the proof also supplies direct integer derivations
of the needed formulas. L11 is explicitly kinship only, not consumed. Thus
contract part (e) passes for L586. The L586 row itself is tier 0 at filing time;
this report makes no tier assertion.

## Lot B — disjoint reproduction leg

The author's primary route is **integer-seed first**: iterate \(T_c\) forward
from every seed in a bounded interval, detect cycles, and compare bounded seed
pairs. The prior verifier's preserved route is also integer-orbit enumeration
and was not reused.

This vehicle's main route is **word first**: enumerate every binary word of
length \(E\le20\), form \((E,k,\rho_w)\), solve
\(n=c\rho_w/(2^E-3^k)\) exactly with `fractions.Fraction`, and only then test
integrality, parity realization, closure, primitivity, every phase, and the mark
law. It is complete for *all cycles of period at most 20*, independently of
their integer height. It found the five primitive rotation classes
`0,00011110111,01,011,1`, matching the author's inventory. A second
valuation-first leg decoded all 131070 words through length 16. A third leg
checked 5,762,400 integer pairs in \([-1200,1200]\) and 1280 constructed
differences of valuation up to 40. A fourth generated 2276 vertices by inverse
branches to depth 12 from the word-found cycles, rather than following seeds
forward. The enumeration direction and completeness parameter therefore cannot
share the author's seed-bound omission bug.

The author's exact full evidence was also rerun from pinned bytes:

```sh
python3 <fresh-pin>/math/wall/foundations/L586_recorded_transport_pair_form/evidence/main.py \
  --output-dir <node-scratch>/author_evidence_out
```

Its printed results were `cyclic_pair_form: PASS (exit 0)`,
`full_interface: PASS (exit 0)`, and `L586 ALL EVIDENCE LEGS PASSED`; the
logs reported 200001 seeds per sign, 131070 decoded words, and 870286
full-interface checks.

The durable independent harness is adopted at
`math/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/`. The
exact portable rerun command is:

```sh
python3 math/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/harness/run_all.py \
  --word-max-e 20 --peel-max-e 16 --pair-bound 1200 \
  --structured-max-e 40 --sign-bound 10000 --back-depth 12 \
  --cut-left -1013 --cut-right 2039 --class-parameter-bound 4096 \
  --period-max 12 --crt-pow2 6 --crt-pow3 4 \
  --collision-max-k 60 --run-max 100000 --step-cap 20000 \
  --per-leg-timeout 300
```

It uses only Python integers and `fractions.Fraction`; no floating-point or
tolerance occurs. Its source-isolation check rejects nonlocal imports. It
printed `VERIFY_CAPACITY_ALL_INDEPENDENT_LEGS_PASS`. Failing inputs are
explicit: word `11` rejects the wrong peeling coefficient order; pair
\((0,2)\) rejects the false strict bound \(D<\nu_2(u-v)\); \(c=3,n=-1\)
rejects “strictly across at \(|c|=3\)”; and every nonzero realized phase
rejects the reversed mark law.

## Lot B — verdicts

| Surface | Candidate verdict | Finding |
|---|---|---|
| L586 clause (i) | refutation-failed | Tail classes, numerical components, eventual periodicity, primitive words, and peeling survived. |
| L586 clause (ii) | refutation-failed | Sign purity, zero, cyclic mark, and information-theoretic aperiodic mark survived. |
| L586 clause (iii) | refutation-failed | Edge/germ reconstruction and global-vs-local scope survived. |
| L586 clause (iv) | refutation-failed | Negation and sharp global orientation survived. |
| L586 clause (v) | refutation-failed | Fixed-sign constancy follows formally and survived. |
| **Whole L586 statement** | **refutation-failed** | The symbolic proof survived; the primary evidence has a negative-direction coverage overstatement and a decorative mutation, neither load-bearing for the proof. |

## Lot A claim A1 — (a)–(e)

### (a) Restatement in my own words

Every named substitution in the recorded interface preserves the positive cut,
so \(P_+\) commutes with it, its adjoint, every diagonal and component
projection, the generated star algebra, and the weak closure. Because all
positive component projections strongly sum to \(P_+\), the projection is not
only in the commutant but central in that weak closure. Consequently
commutator cocycles vanish, commuting invertibles have zero compressed index,
and a defined relative index against a commuting projection has only block
dimension content.

### (b) Canonical audit checklist, item by item

| Checklist mode | Verdict |
|---|---|
| “almost all” upgraded to “all” | Not present; cut preservation is pointwise. |
| Termination-presupposing induction | Not applicable. |
| Probabilistic/averaging proof | Not present. |
| Circular Collatz-equivalent premise | Not present; sign preservation is elementary. |
| Dropped density exceptional set | Not applicable. |
| 2-adic conjugacy misuse | Not applicable. |
| Finite verification overreach | The operator proof is symbolic, not inferred from windows. |
| Relaxed convergence substitution | Not applicable. |
| Model-class transport | Not applicable. |
| Finite-to-infinite uniformity | Not present in the proof. |
| Consequence sentences | Audited: all three follow after centrality; “closed” is valid for this commuting algebra. |
| Sequence inventory drift | Not present; the generator inventory is named. |
| Reproducibility notes | **Finding:** the page asserts windows to 6144, sixty random words, and period-8 exhaustion, but the pinned directory contains only `_index.md`; `git grep` finds those phrases only on the page. No committed command can reproduce them. |
| Full verdict vocabulary | `refutation-failed`. |
| Certified brackets | Not applicable. |
| Decorative harness | No author harness exists to audit; this is covered by the reproducibility finding, not treated as corroboration. |

### (c) The three weakest steps, re-derived

For a substitution \(S\delta_n=\delta_{f(n)}\),
\[
P_+S\delta_n=1_{f(n)>0}\delta_{f(n)},\qquad
SP_+\delta_n=1_{n>0}\delta_{f(n)}.
\]
Thus cut preservation is exactly commutation. Taking adjoints preserves it.
Let \(M\) be the weak closure of the generated algebra. The commutant of
\(P_+\) is weakly closed, so \(M\subseteq\{P_+\}'\). Conversely, if \(Q_C\)
are the included component projections, sign purity gives the strong,
countable sum
\[
P_+=\sum_{C\subset\mathbb Z_{>0}}Q_C\in M.
\]
Hence \(P_+\in Z(M)\), filling the membership step omitted from the page.
Finally, an invertible \(a\in M\) restricts to an invertible on \(P_+H\),
so its compressed index is zero. For a commuting projection \(Q\), the
relative operator has kernel \(P_+H\cap(1-Q)H\) and cokernel
\(QH\cap(1-P_+)H\), giving the stated difference when finite.

### (d) Strongest refutation attack and why it failed

The strongest attack separated “commutes with the weak closure” from “is a
central projection in it.” Commutation alone would not give membership.
It failed because the generating inventory explicitly includes every component
projection, and their positive strong sum is \(P_+\). The missing sentence is
a proof-exposition gap, not a false theorem. The unreproducible finite
corroboration remains a real evidence-contract defect.

### (e) Dependency check

A1 consumes no external claim row: sign purity is proved directly from
\(T_c\), and the rest is elementary operator algebra. No tier-0 premise is
load-bearing. Contract part (e) passes.

## Lot A claim A2 — (a)–(e)

### (a) Restatement in my own words

Adding the bilateral translation to the profinite diagonal gives the
\(6^\infty\) odometer crossed product. Its \(K_1\) is one copy of
\(\mathbb Z\), generated by the translation. The positive-ray Fredholm module
pairs with that generator by \(-1\), hence has capacity exactly one integer:
it reads only the translation coordinate of a supplied \(K_1\)-class, not a
component datum it constructs.

### (b) Canonical audit checklist, item by item

| Checklist mode | Verdict |
|---|---|
| “almost all” upgraded to “all” | Not present. |
| Termination-presupposing induction | Not applicable. |
| Probabilistic/averaging proof | Not present. |
| Circular Collatz premise | Not present. |
| Dropped density exception | Not applicable. |
| 2-adic conjugacy misuse | Not present; density of \(\mathbb Z\) in the compact odometer is only used for minimality/faithfulness. |
| Finite verification overreach | Not present in the proof. |
| Relaxed convergence substitution | Not applicable. |
| Model-class transport | Not applicable. |
| Finite-to-infinite uniformity | Not present; the inverse-limit/PV computation is exact. |
| Consequence sentences | **Minor sign wording defect:** if \(x=k[u]\), the stated convention gives \(\langle[P_+],x\rangle=-k\), not \(k\). “The \(K_1\)-coefficient” must be read up to orientation or changed to “the negative of the coefficient.” The one-integer capacity conclusion is unchanged. |
| Sequence inventory drift | Not applicable. |
| Reproducibility notes | No A2-specific numerical coverage claim. |
| Full verdict vocabulary | `refutation-failed`. |
| Certified brackets | Not applicable. |
| Decorative harness | The independent shift/CRT leg has explicit failing mutations; no author leg is claimed here. |

### (c) The three weakest steps, re-derived

The diagonal embedding \(\mathbb Z\to\mathbb Z_2\times\mathbb Z_3\) is dense
by CRT and injective, so translation by \(1\) is minimal and free. The orbit
representation is nonzero; simplicity of the minimal free \(\mathbb Z\)
crossed product makes it faithful. For \(X=\varprojlim\mathbb Z/6^n\),
\(K_0(C(X))=C(X,\mathbb Z)\) and \(K_1(C(X))=0\). The PV sequence gives
\[
K_1(A)=\ker(1-\alpha_*)=\{\text{constant integer functions}\}\cong\mathbb Z.
\]
The coinvariants at level \(6^n\) are \(\mathbb Z\) under the sum map, with
connecting map multiplication by \(6\), hence \(K_0(A)=\mathbb Z[1/6]\).
Finally, \([P_+,u]\) is supported only at \(n=0\), sending
\(\delta_0\) to \(\delta_1\). On \(P_+H\), \(P_+uP_+\) is the unilateral
shift: kernel zero, cokernel one, index \(-1\).

### (d) Strongest refutation attack and why it failed

The strongest structural attack challenged faithfulness of the single-orbit
representation and the use of the PV kernel. It failed: the crossed product is
simple and the representation nonzero, while minimality forces invariant
continuous integer functions to be constant. The sign wording above is exact
but merely changes the chosen orientation of the coordinate; it does not add a
second capacity.

### (e) Dependency check

A2 invokes the classical simplicity theorem for a minimal topologically free
\(\mathbb Z\)-action and the Pimsner--Voiculescu exact sequence. Their
hypotheses were checked above. It consumes no corpus claim row and no tier-0
premise. Contract part (e) passes. A2 is audited before A5.

## Lot A claim A3 — (a)–(e)

### (a) Restatement in my own words

Whenever every commutator with \(P_+\) is compact, compression to the positive
ray is multiplicative modulo compact operators. The resulting map on \(K_1\),
followed by the Calkin Fredholm index, is one homomorphism to \(\mathbb Z\).
For a bounded-displacement permutation its value is the finite net number of
basis vectors crossing the cut. Involutions with Fredholm compression have
zero net index, while translation by \(k\) has index \(-k\).

### (b) Canonical audit checklist, item by item

| Checklist mode | Verdict |
|---|---|
| “almost all” upgraded to “all” | Not present. |
| Termination-presupposing induction | Not applicable. |
| Probabilistic/averaging proof | Not present. |
| Circular Collatz premise | Not present. |
| Dropped density exception | Not applicable. |
| 2-adic misuse | Not applicable. |
| Finite verification overreach | Not present; the flux formula is exact. |
| Relaxed convergence substitution | Not applicable. |
| Model-class transport | Not applicable. |
| Finite-to-infinite uniformity | The displacement bound explicitly makes the crossing sets finite. |
| Consequence sentences | Audited. “Every rcwa involution” is valid only under the paragraph's outer compact-commutator/Fredholm scope; negation \(n\mapsto-n\) shows that scope must not be dropped. Under the stated outer scope, the conclusion follows. |
| Sequence inventory drift | Pass after retaining the outer \(B\)-scope. |
| Reproducibility notes | The independent route reproduces all named calibrations exactly. |
| Full verdict vocabulary | `refutation-failed`. |
| Certified brackets | Not applicable. |
| Decorative harness | Reversed flux on \(u\) is a failing input; direct image and inverse-crossing counts agree. |

### (c) The three weakest steps, re-derived

Modulo compacts,
\[
PabP-PaPbP=Pa(1-P)bP
\]
is zero because \((1-P)bP=-(1-P)[P,b]P\) is compact. Thus compression is a
star homomorphism to the Calkin algebra. Its \(K_1\) index is the Fredholm
boundary map. For a permutation \(W\delta_n=\delta_{w(n)}\), compression has
basis kernel \(n>0,w(n)\le0\), while its cokernel consists of
\(m>0,w^{-1}(m)\le0\), proving the displayed formula. Bounded displacement
makes both sets finite. If \(w=w^{-1}\) and the compression is Fredholm,
\(\operatorname{ind}(w)=-\operatorname{ind}(w^{-1})\), so the index is zero.

### (d) Strongest refutation attack and why it failed

The strongest attack used the rcwa involution \(n\mapsto-n\), whose positive
compression is not Fredholm, against the sentence “every rcwa involution.”
It fails as a refutation only because the paragraph begins by quantifying over
algebras whose \(P_+\)-commutators are compact; negation lies outside that
scope. It demonstrates an essential scope condition. The broader rhetoric
“never a component-resolved family” is also read correctly only as saying the
fixed functional manufactures no classes: a component-indexed family can
still be produced by a component-indexed class-construction map, as A5 itself
states.

### (e) Dependency check

The Calkin six-term sequence and elementary Fredholm-index properties are the
only imported classical inputs. No corpus claim row is consumed. The G5
conclusion uses the stated definitional fact that its generators are class
transpositions and hence involutions, within the qualifying algebra. Contract
part (e) passes. A3 is audited before A5.

## Lot A claim A4 — (a)–(e)

### (a) Restatement in my own words

The section claims four index receptions fail: periodic profinite projections
give non-Fredholm pairs; component projections are outside that diagonal and
supposedly leave infinite global defect; the noninjective functional-graph
operator has infinitely many collision-kernel vectors and no useful
Breuer/Dixmier index; and the naive formula transporting \(P_+\) through an
imprimitivity tensor product is not balanced.

### (b) Canonical audit checklist, item by item

| Checklist mode | Verdict |
|---|---|
| “almost all” upgraded to “all” | **Finding:** “a nonzero component ... globally leaves an infinite defect” upgrades the valid same-ray/multiple-component case to all nonzero components. |
| Termination-presupposing induction | Not applicable. |
| Probabilistic/averaging proof | Not present. |
| Circular Collatz-equivalent premise | **Finding:** for the \(T_{+1}\) component of \(\{1,2\}\), ruling out zero defect is exactly ruling out one positive component, hence would imply the negation of Collatz. It is neither proved nor an admissible premise. |
| Dropped density exception | Not applicable. |
| 2-adic misuse | Not present. |
| Finite verification overreach | The finite truncation evidence cannot decide the missing \(T_{+1}\) case; this report does not extrapolate it. |
| Relaxed convergence substitution | Not applicable. |
| Model-class transport | Not applicable. |
| Finite-to-infinite uniformity | The collision family is symbolic and valid; the component-defect universal is not supplied by a finite check. |
| Consequence sentences | **Refuted proof surface:** “globally it leaves an infinite defect” does not follow from “not profinite diagonal.” |
| Sequence inventory drift | **Finding:** the proof silently needs a second infinite component in the same open ray, not merely a nonzero component somewhere. |
| Reproducibility notes | The page has no committed lot-A script; the independent collision/projection legs are recorded below. |
| Full verdict vocabulary | `refuted-as-stated`. |
| Certified brackets | Not applicable. |
| Decorative harness | Independent wrong-sign collision and nonproper-pattern mutations fail. |

### (c) The three weakest steps, re-derived

For a profinite diagonal projection, the restricted basis set is periodic.
Every nontrivial periodic set and its complement meet both directions
infinitely, and \(Q=0,1\) also give an infinite mismatch on one side; thus the
ASS pair is not Fredholm and \(P_+-Q\) is not compact.

For a component \(C\), sign purity proves \(Q_C\) is not profinite-periodic.
But the relative defect needs a case split. If \(C\subset\mathbb Z_{<0}\), it
is infinite and gives infinite mismatch. If
\(C\subset\mathbb Z_{>0}\), then
\[
P_+-Q_C=Q_{\mathbb Z_{>0}\setminus C}.
\]
The complement is either empty or infinite: if it were finite, doubling any
excluded \(n\) far enough lands in \(C\), and the halving edges then put \(n\)
in \(C\), a contradiction. For the \(\{1,2\}\) component at \(c=+1\), the
empty case is precisely the Collatz connectedness formulation. The pinned
proof simply deletes this case.

The collision mechanism does survive. Put \(y=3t-c\). Then
\[
T_c(2y)=y=T_c(2t-c),
\]
and \(2t-c\) is odd. Doubling a nonzero cycle point alternates the two nonzero
residues modulo \(3\), producing infinitely many disjoint collision pairs.
For the bimodule formula, balancedness would require
\((xa)\otimes P\xi=x\otimes P\pi(a)\xi\), while the balance relation gives
\((xa)\otimes P\xi=x\otimes\pi(a)P\xi\); fullness and nondegeneracy force
\([P,\pi(a)]=0\), contradicted by \(u\).

### (d) Strongest refutation attack and why it failed or succeeded

The attack on the component-projection paragraph **succeeded** as an audit
refutation: the asserted infinite defect has an unexcluded zero-defect case
equivalent to the positive connectedness question. The strongest attacks on
the other three receptions failed: periodicity gives literal infinite
mismatch, the collision vectors have disjoint supports, and balancedness
really does force commutation.

### (e) Dependency check

No external corpus claim is declared or needed for the calculations above;
sign purity is re-derived. Even with no tier defect, the missing same-ray
hypothesis is a direct proof failure. Contract part (e) otherwise passes.

**Candidate verdict: refuted-as-stated.** This refutes the pinned proof/package,
not Collatz and not the three surviving reception mechanisms.

## Lot A claim A5 — (a)–(e)

### (a) Restatement in my own words

Assuming L586's interface classification, a cycle-component-local class
construction can use only the reconstructed word/component data and \(c\);
the fixed \(P_+\)-index map then contributes one integer value but no new
coordinate. A construction allowed to inspect the whole interface factors
through the selected component together with the full realized-class inventory
and \(c\). Constructions using genuinely external, non-interface data remain
outside the closure.

### (b) Canonical audit checklist, item by item

| Checklist mode | Verdict |
|---|---|
| “almost all” upgraded to “all” | Not present within the explicit interface-fed scope. |
| Termination-presupposing induction | Not applicable. |
| Probabilistic/averaging proof | Not present. |
| Circular Collatz premise | Not present; the result is conditional on a classification, not on the desired cycle kill. |
| Dropped density exception | Not applicable. |
| 2-adic misuse | Not present; word reconstruction is finite valuation peeling. |
| Finite verification overreach | Not present. |
| Relaxed convergence substitution | Not applicable. |
| Model-class transport | Not applicable. |
| Finite-to-infinite uniformity | The full inventory is retained; no finite cycle census is substituted. |
| Consequence sentences | Audited. The “index contributes no coordinate” conclusion means the fixed functional does not construct classes; it does not deny component-indexed supplied classes. |
| Sequence inventory drift | Pass with one necessary reading: “realized-word inventory” must mean L586's full realized tail-class inventory \(\mathcal I_c\), including aperiodic classes. If it meant only finite primitive cycle words, the whole-interface sentence would not follow. |
| Reproducibility notes | No separate numerical coverage claim. |
| Full verdict vocabulary | `refutation-failed` as a conditional. |
| Certified brackets | Not applicable. |
| Decorative harness | The conditioning legs are those already audited for L586 and A2/A3. |

### (c) The three weakest steps, re-derived

For a linear cycle phase \(w\), \((E,k,\rho_w,c)\) reconstructs the word and
the unique integral cycle point, and inverse closure under the explicit map
reconstructs its whole component; rotation merely changes phase. Hence any
deterministic isomorphism-invariant construction fed only that local interface
is a function of this tuple. If it reads disconnected components too, L586
requires the entire \(\mathcal I_c\), so the correct global tuple is
\((w,\mathcal I_c,c)\). Finally, A3 supplies one fixed homomorphism
\(\lambda:K_1(B)\to\mathbb Z\); all variation of
\(\lambda(x_w)\) with \(w\) must enter through \(w\mapsto x_w\), not through a
different functional at each component.

### (d) Strongest refutation attack and why it failed

The strongest attack was phase ambiguity: \(\rho_w\) changes under rotation.
It fails because a phase-specific tuple reconstructs more, not less, than the
rotation class, while a component-local invariant must be constant on the
tuples for its phases. The second attack read “realized-word inventory” as
only finite cycle words, which would omit aperiodic components. L586's explicit
link and the phrase “entire disconnected interface” force the full
\(\mathcal I_c\) reading; the report records this as a necessary wording
clarification, not a counterexample.

### (e) Dependency check

Verification order is: whole L586 first; A2, then A3; then this conditional
surface. L586's live row is tier 0, but it appears here as the named condition,
not a consumed tier-\(\ge1\) premise. Under the current reading, the conditional
statement is: **if L586 holds**, then the factorization follows. A2 and A3
survive this report before A5 is graded; A2's coefficient-orientation nit is
not consumed. Under a hypothetical pending tier change for L586 the logic is
identical; under its current tier-0 state A5 remains conditional and makes no
promotion claim. Contract part (e) passes on that dual reading.

**Candidate verdict: refutation-failed (conditional on L586).**

## Lot A claim A6 — (a)–(e)

### (a) Restatement in my own words

The page asserts that any component containing a nonzero cycle has infinitely
many finite consecutive runs as soon as any other nonzero cycle component
exists, so both order-adjacency defect counts diverge. It then notes that a
finite set has equally many run starts and ends and contrasts the known three
\(3n-1\) positive components with a possible single \(3n+1\) positive
component.

### (b) Canonical audit checklist, item by item

| Checklist mode | Verdict |
|---|---|
| “almost all” upgraded to “all” | **Finding:** a valid same-ray statement is upgraded to a sign-blind universal. |
| Termination-presupposing induction | Not applicable. |
| Probabilistic/averaging proof | Not present. |
| Circular Collatz-equivalent premise | **Finding:** applying the conclusion to the positive \(\{1,2\}\) component of \(T_{+1}\) would prove it is not all positives, i.e. would prove Collatz false. No such result is available. |
| Dropped density exception | Not applicable. |
| 2-adic misuse | Not present. |
| Finite verification overreach | Finite runs cannot settle the \(T_{+1}\) positive component. The independent check through 100000 has one run, and is not extrapolated. |
| Relaxed convergence substitution | Not applicable. |
| Model-class transport | Not applicable. |
| Finite-to-infinite uniformity | **Finding:** growth of runs for the three known \(3n-1\) atoms cannot establish the sign-blind \(T_c\) quantifier. |
| Consequence sentences | **Finding:** “contradicting a disjoint infinite positive component” uses an object the stated hypothesis does not provide. |
| Sequence inventory drift | **Finding:** “another nonzero cycle component” must be “another infinite component in the same open ray.” |
| Reproducibility notes | No committed lot-A leg exists; the independent same-ray run leg is finite corroboration only. |
| Full verdict vocabulary | `refuted-as-stated`. |
| Certified brackets | Not applicable. |
| Decorative harness | A deleted-run-end mutation and the \(T_{+1}\) one-run boundary make the finite checker falsifiable. |

### (c) The three weakest steps, re-derived

The corrected run lemma is:

> If \(C\) is an infinite component in one open ray and another infinite
> component \(D\) lies in the same ray, then \(C\) has infinitely many maximal
> consecutive runs.

Indeed, a nonzero cyclic component is infinite by its doubling preimages. If
\(C\) had finitely many runs, one would be infinite; in the positive ray it
would contain a final segment, and in the negative ray an initial segment.
The doubling chain in \(D\) is unbounded in the relevant direction, a
contradiction. Therefore all runs are finite and infinitely many, so both
start and end counts diverge.

The pinned hypothesis does not give \(D\) in the same ray. At \(c=+1\), take
\(C\) to be the \(\{1,2\}\)-component and note the distinct fixed cycle
\(\{-1\}\). This satisfies “another nonzero cycle component exists,” but the
recorded proof's “disjoint infinite positive component” is absent. If
\(C=\mathbb Z_{>0}\), the conclusion is false: \(C\) has the single run
\([1,\infty)\). Whether that equality holds is exactly the positive
connectedness formulation of Collatz.

Finally, equality of starts and ends is automatic for the *truncated set*
\(C\cap[-N,N]\). It is not automatically the same as truncating the two
original defect sums while retaining membership in full \(C\); a run crossing
the window boundary can leave an imbalance. The page's stated “trivial reason”
therefore fixes one finite-section convention but does not regularize the
infinite pair.

### (d) Strongest refutation attack and why it failed or succeeded

The sign-inventory attack **succeeded**. The proof requires another component
in the same ray, but its hypothesis permits the known opposite-ray cycle. The
page's own final sentence acknowledges that a single positive \(T_{+1}\)
component would give \(Q_C=P_+\), directly exhibiting the unexcluded case.
Attacks on the corrected \(3n-1\) same-ray statement failed: the independent
finite leg found strictly increasing run counts
\[
160,1430,13166;\quad143,1350,13027;\quad151,1456,14004
\]
for the components of \(1,5,17\) through \(10^3,10^4,10^5\).

### (e) Dependency check

A6 consumes no ledger claim. Its failure is internal and cannot be repaired by
a dependency tier: the missing same-ray hypothesis is absent from the exact
surface. Contract part (e) otherwise passes.

**Candidate verdict: refuted-as-stated.**

## Lot A — disjoint reproduction leg

The frozen a-adic directory contains only `_index.md`; no author program exists
to rerun. The author's described route is symmetric windows through 6144,
sixty random interface words, and matrix-style periodic projections through
period 8. This vehicle instead uses:

- coordinate predicates on the asymmetric interval \([-1013,2039]\);
- algebraically certified permutations, with index computed independently
  from inverse cut-crossings and from the image of the compressed positive
  domain;
- direct residue counts for all 8166 nonconstant binary patterns through
  period 12, checked against the hand count
  \(Q=1_{2\mathbb Z}\) on \([-24,24]\): \((13,12,25)\);
- constructive CRT for all \(64\cdot81=5184\) residue pairs;
- the algebraic collision parameter \(y=3t-c\), not orbit collision search;
- memoized finite component fate only for the three \(3n-1\) run counts.

It printed 15265 cut cases, 25 flux cases, 8193 parameters of
\(\tau_{1(4),2(6)}\), 242 collision witnesses, and the run counts quoted
above. It also found every positive \(T_{+1}\) seed through 100000 in the
\(\{1,2\}\) component, so that checked prefix is one run and has zero
\(P_+-Q_C\) mismatch. That last observation is deliberately finite; it exposes
why A4/A6 need a proof of a second positive component rather than supplying one.

This route cannot share the described random-word or periodic-matrix bug class:
its projection primitive is closed-form residue counting, its flux primitive
is a certified partial permutation, and its collision witnesses are symbolic.
Mutation inputs are: bare translation at \(n=0\) for cut preservation;
\(u\) with the cokernel sign reversed; the all-ones boundary pattern for the
proper-periodic projection assertion; \((2y+c)/3\) for the collision branch;
and a deleted run end for the finite-run identity. Exact arithmetic is integers
and `fractions.Fraction` only, with no floats.

The rerun command and durable harness path are exactly those stated in the Lot
B reproduction section; one `run_all.py` invocation runs both lots and prints
one named pass/fail sentinel per leg.

## Lot A — verdicts

| Claim | Candidate verdict | Decisive disposition |
|---|---|---|
| A1 | refutation-failed | Centrality and its consequences survive; the claimed finite corroborations are not reproducible from the pinned tree. |
| A2 | refutation-failed | One-integer capacity survives; “coefficient” has the opposite sign in the declared \([u]\) orientation. |
| A3 | refutation-failed | The compact-commutator compression and net-flux theorem survive with its outer Fredholm scope retained. |
| A4 | **refuted-as-stated** | The universal “infinite global defect” for \(Q_C\) deletes the possible \(Q_C=P_+\) case and silently requires a second same-ray component. |
| A5 | refutation-failed | The conditional follows from L586 plus the surviving A2/A3 capacity results, reading inventory as full \(\mathcal I_c\). |
| A6 | **refuted-as-stated** | “Another nonzero cycle component” does not supply the same-ray component used by the proof; the missing case is Collatz-equivalent. |

## Attacks that failed

- L586's realized-representative choice looked nonfunctional; the explicit
  comprehension \(C_K=\{n:[\beta_c(n)]=K\}\) removed the oracle.
- L586's L30 citation looked like shift-to-integer transport; the direct
  \(\nu_2\) proof never leaves \(\mathbb Z\).
- L586's aperiodic mark looked circular; sign purity makes it a
  class-constant information-theoretically without asserting a formula or
  realization census.
- A1's centrality initially lacked \(P_+\in M\); the strong sum of included
  positive component projections supplies membership.
- A2's orbit representation looked potentially nonfaithful; simplicity of
  the minimal free odometer crossed product closes that gap.
- A3's rcwa sentence looked false under negation; negation is excluded by the
  paragraph's compact-commutator/Fredholm scope. The attack records why the
  scope may not be omitted.
- A4's collision-kernel and tensor-balance mechanisms resisted refutation.
- A5's phase ambiguity disappears because \(\rho_w\) pins a phase, and a
  component invariant is constant across the reconstructed phases.
- A6's corrected same-ray statement resisted attack and received exact finite
  corroboration; only the sign-blind quantifier fell.

## Verdict summary

**Candidate outcome:** Lot B's whole L586 statement is
**refutation-failed**. In lot A, A1, A2, A3, and conditional A5 are
**refutation-failed**; A4 and A6 are **refuted-as-stated**. The two decisive
errors have one generalized form: an opposite-ray component was allowed by the
claim text but a same-ray component was consumed by the proof, silently
assuming the unresolved positive-component alternative away.

The strongest non-decisive defects are also filed: L586's primary
full-interface evidence overstates its negative tail-equivalence coverage and
uses a hard-coded component mutation; lot A's advertised computations have no
committed rerun artifact; and A2's final “coefficient” sentence has the wrong
orientation sign. None of those three defects is used to inflate the decisive
candidate verdicts.
