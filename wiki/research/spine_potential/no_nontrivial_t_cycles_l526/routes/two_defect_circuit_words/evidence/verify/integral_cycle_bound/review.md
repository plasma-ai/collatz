---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/review
desc: "Complete frozen g0 review at its exact qualified scope."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound/review

## Subject

**Reviewer:** independent surveyor, gpt-6-astra. This was a fresh,
isolated examination by neither an author of nor a collaborator on the
subject, under a charge to refute its whole conclusion. No earlier review or
author working context was supplied. The mathematics under examination is
credited to Plasma AI.

**Frozen subject and examination date:** 2026-10-20 UTC. The subject is
`wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound.md`,
from “Statement and conventions” through the mathematical argument,
consequences, relaxation family and evidence description. The supplied
extraction, including its explicit cuts, is preserved verbatim at
[assets/subject/integral_cycle_bound.md](../../assets/integral_cycle_bound_verification_2026_10_20/frozen_review/assets/subject/integral_cycle_bound.md).
The evidence comprises the same route's `evidence/_index.md`, `main.py`,
`integral_cycle.py`, `bounded_defect.py` and `uniform_width.py`, preserved in
[assets/evidence](../../assets/integral_cycle_bound_verification_2026_10_20/frozen_review/assets/evidence). Exact original paths and extraction
selections are recorded in [assets/source_map.json](../../assets/integral_cycle_bound_verification_2026_10_20/frozen_review/assets/source_map.json).
This report covers those frozen bytes, not later corrections.

**Scope:** bound (G), the all-\(r\) finite parameter reduction, the
published-floor-dependent exclusion through seventeen defects, all their
integer-orbit and period interfaces, both signs of the repeated conductor,
and the stated six-defect relaxation family. The supplied finite evidence
assertions are examined as finite assertions. The earlier universal
two-defect Wronskian-divisibility exclusion is not the theorem under review.

**Independent material:** [derivations.md](../../assets/integral_cycle_bound_verification_2026_10_20/frozen_review/derivations.md) gives the complete
consequential derivations and counterexample attempts.
[independent_checks.py](../../assets/integral_cycle_bound_verification_2026_10_20/frozen_review/independent_checks.py) and
[census_checks.py](../../assets/integral_cycle_bound_verification_2026_10_20/frozen_review/census_checks.py) contain the independent exact
calculations and their complete input generators.
[run_controls.py](../../assets/integral_cycle_bound_verification_2026_10_20/frozen_review/run_controls.py) reruns both programs and their failing
inputs. [README.md](../../assets/integral_cycle_bound_verification_2026_10_20/frozen_review/README.md) gives ordinary-clone reruns and the precise
scope of the preserved supplied-evidence launcher.

**Verdict:** **refutation-failed** for the height bound and finite reduction,
using the stated L328 interface and its published source assumption;
**refutation-failed** for the seventeen-defect exclusion conditional on the
additional published all-cycle floor; **refutation-failed** for the
relaxation-family distinction and the finite evidence assertions at their
stated scope. No tier, grade or acceptance is asserted by this report.

## Independence and read depth

The examination used a preparer-supplied, frozen extraction with a closed
read set. The subject identity matched the commission and rendered charter.
All supplied mathematical and operating identities checked against their
manifests; no subject change was detected. Those custody checks establish
which bytes were used, not their mathematical correctness.

The actual mathematical reads were:

| Material | Depth and use |
| --- | --- |
| Frozen `integral_cycle_bound.md` extraction | Entire statement, conventions, proof, numerical consequences, source-version discussion, relaxation family and evidence description |
| Frozen evidence index and all four evidence programs | Complete readable source, including input generators, controls, conditional coverage and limitations |
| `wiki/theory/g1_tower/L328_rhin87_effective_measure/_index.md` | Supplied complete statement and selected metadata, with the exact L328 rows from `wiki/standing.md` and `wiki/lemmas.md`; no unrelated card body or ledger rows |
| The same L328 folder's `_proof.md` | Supplied notation, result, published proposition and qualification, normalization/window, case split and strictness interface; not the independent evidence or Rhin's source proof |
| Source-interface specification and constrained live-dependency reader | Complete permitted text and helper source |
| `library/hercher_2023_no_mcycles_91/hercher_2023_no_mcycles_91.md` | Supplied arXiv-v3 extracts only: Definition 1, Definitions 4–5, Corollary 24, Table 1 and its supplied proof passage |
| Hercher's JIS article 23.3.5 | Complete supplied statement extract checked against the four supplied primary page images, printed pages 1, 2, 3 and 16; no unseen pages or linked sources |

These are all sixteen readable mathematical/source entries in the manifest.
The twenty-five named repository runtime modules were checked for custody
and imported, but not read as source. The prepared locked environment was
used without installation or synchronization. The mandated evidence
launcher removed the editable checkout from the import path and confined
repository imports to the frozen runtime. New mathematical checks import no
supplied implementation or repository package.

The operating reads were the required repository README, the relevant
Claims/Evidence/Tiers/Naming/Collatz-specific portions of `docs/anatomy.md`,
complete `docs/verification.md`, `docs/evidence.md`,
`docs/approach_vetting.md`, `campaign/AGENTS.md` and
`campaign/guides/verification.md`, the Reading section of
`campaign/guides/research.md`, and the commissioned administrative
configuration, steps and applicable native operating instructions. Their
links did not enlarge the mathematical read set.

Subscription queries at the initial and subsequent boundaries returned empty
tables. The examination remained sealed. No inbox, author memory, sibling
output, previous verdict, repository-wide search, raw mathematical corpus
page, broad process listing, web search or new source was read. No author
communication or mathematical steering was received. No requests or
mathematical exchanges occurred during preparation or attack; the final
delivery notice is outbound only. No unexpected exposure or unresolved
boundary defect was identified. These are the reviewer's isolation facts;
an independent grader determines their sufficiency.

## (a) Restatement and scope of each conclusion

The labels below distinguish conclusions of one frozen argument; they do
not create new corpus claims.

Let \(r\) be any integer at least one. A circuit \((k,h)\), with positive
integer \(k,h\), denotes the exponent word \(1^{k-1},h+1\). Fix such a
circuit \(C\), and positive-integer circuits
\(C_i=(k_i,h_i)\ne C\), \(0\le i<r\). The defects may equal each other.
Choose arbitrary integers \(s_i\ge0\) with \(n=\sum s_i\ge1\), and form
\[
 w=C_0C^{s_0}\cdots C_{r-1}C^{s_{r-1}},\qquad
 S=\sum k_i,\quad K=nk+S.
\]
For its literal exponent word \(e_0,\ldots,e_{K-1}\), put
\[
 A=\sum e_i,\quad E_i=\sum_{j<i}e_j,\quad
 \rho=\sum_{i=0}^{K-1}3^{K-1-i}2^{E_i},\quad
 \Delta=2^A-3^K.
\]
Assume \(\Delta>0\) and \(\Delta\mid\rho\). No circuit parameter, run
length, total number of circuits, or least period is bounded in these
hypotheses.

| Conclusion | Exact assertion and qualification |
| --- | --- |
| H: height | For every such tuple, \(K<11(64/25)^r(10+14\log_2K)\), using the stated effective logarithmic separation. This holds for either sign of \(D=2^{k+h}-3^k\). |
| F: finite reduction | Under the same hypotheses, \(K<2^{2r+11}\) and \(A<2K\). For each fixed \(r\), every \(k,h,k_i,h_i,s_i\) is bounded and there is a finite exact decision procedure. No execution of all those finite searches is claimed. |
| C: qualified exclusion | If the published floor of more than \(7.20\cdot10^{10}\) odd members for every nontrivial positive cycle is assumed, then no such integral quotient exists for any \(1\le r\le17\). The traversal need not be primitive. |
| R: relaxation distinction | For all sufficiently large even \(k\), the specified six-defect family below satisfies both valuation-strengthened magnitude inequalities while failing the actual integer-entrance requirement. This asserts neither divisibility nor an integer cycle. |
| E: finite evidence | The finite domains, exact counts, identities, numerical endpoints and concrete witness predicates stated in the supplied evidence are finite, reproducible checks. They do not establish the infinite statements by sampling or verify the published floor's computation. |

For R, the parameters are
\[
 C=(k,1),\quad
 \ell=(0,1,3,9,23,50),\quad s_i=\ell_{i+1}\ \text{cyclically},
\]
\[
 (k_i)=k(3/2,3,13/2,15,75/2,2),\quad
 K=303k/2,\quad A=\lceil(\log_2 3)K\rceil,
\]
\[
 (h_i)=(1,1,1,1,1,A-K-91).
\]
Here \(r=6,n=86\). With the subject's \(R_i,p,N\), the relaxed
inequalities are \(2^kN^{\ell_i}<R_i\) and
\(2^{k_i}<R_ip^{\ell_i}\); nevertheless its positive rational return
point has \(y_0<2^{3k/2}\), contrary to an actual integral entrance.
The explicit \(k=200,400\) witnesses are separate finite assertions.

## (e) Consumed premises and the live dependency reading

Premises were derived from the complete frozen argument, including its
consequence sentences. The only consumed project claim is L328:
\[
 \left|\log_2 3-\frac pq\right|>
 \frac{1}{360q^{143/10}}\qquad(p\in\mathbb Z,\ q\ge1).
\]
It is used at \((p,q)=(a,k)\) and \((A,K)\), with \(a=k+h\).
Multiplication by the denominator changes the exponent to \(133/10\);
confusing these two exponents would change the proof. The consumed
interface is two-sided and strict, not a bound restricted to convergent
denominators. The elementary window \(79/50<\log_2 3<8/5\) was also
checked by \(2^{79}<3^{50}\) and \(3^5<2^8\).

At verdict filing, the permitted no-argument reader was run on
**2026-10-20 at 06:33:19 UTC**. It resolved one revision and returned
only the selected L328 metadata, complete statement, allowed proof
interface and exact L328 rows from these four paths:

- `wiki/theory/g1_tower/L328_rhin87_effective_measure/_index.md`
- `wiki/theory/g1_tower/L328_rhin87_effective_measure/_proof.md`
- `wiki/standing.md`
- `wiki/lemmas.md`

The current reading was **proved, tier 1, no stale mark**, with an empty
declared dependency list. Every selected metadata field, the complete
statement, both rows and the consumed proof interface agreed with the
frozen premise. No pending or prospective grade was substituted for that
reading. The resolved revision and raw output are retained privately.

| Conclusion | Consumed premise and depth | Finding |
| --- | --- | --- |
| H | L328 at both integer pairs; its supplied normalization and case split were read | The live interface supplies the separation actually used. Rhin's published proposition remains the explicit source assumption exposed in that interface. |
| F | H plus the integer bridge and elementary tail/parameter arguments | These are internal derivations checked here, not appeals to another unreviewed claim. No additional external premise. |
| C | H/F, nontriviality and least-period passage, plus the published all-cycle floor | The first three links were rederived; the floor is an additional explicit source assumption, not an independently recomputed fact. |
| R | L328's polynomial width bound and elementary asymptotic estimates | The asymptotic margins and the rational-versus-integer entrance distinction were rederived. |
| E | Exact finite integer/rational calculations and the specified runtime | No published cycle floor or unbounded exclusion is inferred from these computations. |

The floor's source is **Hercher, JIS 26 (2023), article 23.3.5,
Corollary 24, Table 1, final all-\(m\) row, printed page 16**.
The supplied primary pages confirm the shortcut map, the odd-entry/o-step
count and that row. The caption uses a strict inequality; the adjacent
prose's weaker “at least” reading would also contradict \(K<2^{36}\).
The journal's Definition 4 uses \(695\cdot2^{60}\); the supplied arXiv-v3
extract uses \(704\cdot2^{60}\). They were not mixed. The printed proof
attributes the final row to earlier \(m\)-independent results and the
published verification floor, not to Theorem 21 or Corollary 19.
The primary source is [the JIS article](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf).
It was read from supplied images, without network acquisition.

No proof of Rhin's published proposition, independent evidence for L328,
or computation behind Hercher's floor was audited. Those limits do not
silently become premises certified by this report. L717, the earlier
two-defect exclusion, L4's raised floor, an \(m\ge92\) hypothesis and a
\(2^{71}\) verification premise are not consumed. Linked universal
arguments outside the supplied extraction were not read or adopted.

## (c) Weakest steps and independent derivation

### 1. Actual integer objects, nonzero carriers and source conventions

The affine return formula alone describes rational points. Starting from
the integral fixed point, however, every intermediate point is dyadic.
Once its 2-adic valuation became negative, every prescribed positive
exponent would strictly decrease it, preventing return to an integer.
An even intermediate integer would make the next point nonintegral.
Thus all points are positive odd integers and all exponents are exact.
The circuit entrance then has \(v_2(x+1)=k\), giving
\(2^k\le x+1\). This closes the realizability gap without assuming
termination or invoking a 2-adic shift conjugacy.

For \(D=2^{k+h}-3^k\), direct expansion of the pair Wronskian gives
valuation \(\min(k,k_i)\) when \(k\ne k_i\), and
\(k+\min(h,h_i)\) when \(k=k_i\). The first pair in a composite has
strictly smaller valuation than every later nonzero term. The carrier
cannot vanish, even with equal adjacent defects or empty intervening
runs. Removing the trailing run and using
\(\gcd(3,\Delta)=1\) yields the nonzero integer
\(j_i=W_i/\Delta\) and the exact transfer
\[
 D(x_i+1)=2^{k+h}-2^k+3^{k\ell_i}j_i,\quad
 \ell_i=s_{i-1}.
\]

These facts matter separately for H/F and C. The least odd period divides
the traversal length; expanding it into shortcut steps preserves its
number of odd entries. The trivial orbit would require every circuit to
be \((1,1)\), excluded by \(n\ge1\) and \(C_i\ne C\). Consequently
the source floor applies to a nontrivial least cycle with \(K_0\le K\),
without imposing a primitive-word convention or a bound on local minima.
See derivations §§1–2.

For R the same rational upper-bound calculation is valid without
asserting \(j_i\) is an integer. Its use is solely to prove failure of
the integer entrance. The six logarithmic limiting rates are
\(\alpha+\beta(0,3/2,11/2,15,39,199/2)\), where
\(\alpha=\log_2 3,\beta=\alpha-1\). At \(\alpha=79/50\), the two sets of
strict margins are
\[
 (29/50,9/20,77/100,7/25,1/5,829/100),
 \quad
 (2/25,3/100,1/100,1/2,1/25,8629/100).
\]
Every margin is positive. Meanwhile \(y_0<Q_0=O(k^{14})\), below
\(2^{3k/2}\) eventually. This is an all-sufficiently-large argument,
not extrapolation from the two checked values; see derivations §6.

### 2. The negative conductor and the first nonempty run

This was the most vulnerable indexing and growth step in H. The
backward suffixes must use \(u_i=p_i p^{s_{i-1}}\), not the following
run. Explicitly expanding a removed-tail composite gives exactly those
suffixes. Their equations are
\[
 R_{i+1}=T+u_iR_i,\qquad Q_{i+1}=\tau+u_iQ_i.
\]
The first additive constant is \(T\), because \(BT(1-P)=T\).
It is not \(BT\). The signed carrier estimates give
\[
 N^{\ell_i}<R_i,\qquad y_i<Q_ip^{\ell_i}.
\]
At the first nonempty preceding run \(q\), actual entrance into that run
gives \(2^k<Q_q\) and \(k<u^q(2L+\log_2r)\), with \(u=8/5\).
The first \(q\) empty transitions cost exponent \(u\); later ones can
be bounded with \(u^2\). Termwise comparison of the mixed exponents
proves
\[
 H_{r,q}\le J_r,\qquad u^{q+1}H_{r,q}\le u^rH_r
\]
for every \(r\ge1\) and \(0\le q<r\), including both endpoints.
Summing the resulting run and depth bounds proves (N). See derivations
§4, including the explicit suffix indexing and sign-sensitive
substitution.

The positive conductor was also rederived, rather than inferred by
analogy. A cyclic minimum bounds the initial height; the longest run
forces a positive integer carrier. Positive pair upper bounds are
inserted before internal contraction factors are discarded, avoiding a
sign error on negative summands. This proves (P); see derivations §3.

### 3. Uniform constants, the entire tail and finite consequences

Neither a finite table of \(r\)'s nor one endpoint comparison proves
the all-\(r\) reduction. The uniform estimates reduce the coefficients
of \((64/25)^r L\) to \(361/42\) and \(226/21\), both below 11.
The inequality \(r\le(8/5)^r\) is proved by induction, with no
termination premise.

At \(M_r=2^{2r+11}\), the right side of (G) is smaller than \(M_r\):
the comparison starts at \(r=1\), and its successive ratio is below
4, whereas \(M_r\)'s ratio is 4. For every \(K\ge M_r\), the
right side's derivative is below 1. The positive gap therefore persists
on the whole tail. Multiplying the actual odd-step equations gives
\(2^A=\prod(3+1/x_i)<4^K\), since equality would be the trivial
orbit. Finally
\[
 K=nk+\sum k_i,\qquad A-K=nh+\sum h_i
\]
bounds every parameter, not merely \(K\).

For C the separate endpoint is
\[
 11(64/25)^{17}<95823515,\quad
 95823515\cdot514=49253286710<2^{36},
\]
\[
 28\cdot95823515=2683058420<2^{36}.
\]
The same increasing-gap argument proves \(K<2^{36}=68719476736\)
for \(r\le17\). This contradicts the assumed floor for \(K_0\le K\).
The calculation does not extend this endpoint certificate to \(r=18\).
See derivations §5.

For E the numerical extremum was checked in its own coordinates:
the maximum exact ratio \(2^A/(2^A-3^K)\) over the specified 8,191
first positive cells occurs at \((7621,12079)\), strictly between
1024 and 2048. No floating logarithm or proxy margin determined that
maximum. Its finite range supplies no general-height proof.

## (d) Strongest attacks and exact witnesses

| Target | Attack and result |
| --- | --- |
| H: actual objects | Tried to replace integral entrances by rational affine returns. The dyadic-denominator argument closes the integer bridge; the six-defect ray demonstrates why the weaker magnitude system cannot replace it. **Refutation-failed** for H. |
| H: negative branch | Shifted the preceding-run index or replaced the additive \(T\) by \(BT\). At base \((2,1)\), defects \((1,2),(3,3)\), runs \((0,1)\), either mutation fails an exact recurrence. The frozen proof has the correct index and constant; the all-\(r\) mixed-exponent proof includes \(q=0,r-1\) and \(r=1\). **Refutation-failed**. |
| H/F: boundary hypotheses | At \(x=3\), \(x+1=4\) has exact depth 2, disproving the stronger \(2^{k+1}\) entrance bound. Allowing an unused base (\(n=0\)), or allowing defects equal to \(C=(1,1)\), admits the trivial cycle and defeats strict \(A<2K\). These inputs violate explicit hypotheses; no hidden strengthening is needed. **Refutation-failed** for the stated H/F. |
| F: unbounded tail | Tried to interpret an endpoint check as a tail proof and to leave heights or individual runs unbounded. The derivative argument and both total-sum identities close those gaps for all \(r\). **Refutation-failed**. |
| C: sign and period | The word \((1,1,1,2,1,1,4)\) has \((K,A,\Delta,\rho)=(7,11,-139,2363)\) and integral fixed point \(-17\). It demonstrates why positivity is indispensable, but has \(\Delta<0\). Repeated traversals do not escape the floor, since \(K_0\le K\). **Refutation-failed** under the stated published premise. |
| C: source transport | Checked the shortcut-map convention, odd-step count, least-versus-traversed period, all-\(m\) scope and two source versions. No \(m\ge92\), raised floor, or arXiv cutoff was substituted. **Refutation-failed**, conditional on the published floor. |
| R: apparent counterexample | The unbounded family passes the relaxed predicates yet has \(y_0=O(k^{14})<2^{3k/2}\). Its actual entrance fails; it is a counterexample to sufficiency of those relaxed predicates, not to H. The explicit limiting margins prove the eventual assertion. **Refutation-failed** for R. |
| Map transport | The word \((3,1,2)\) has \((\Delta,\rho)=(37,49)\). Scaling its rational return gives the exact \(3x+37\) cycle \(49\to23\to53\to49\). At its \((2,1)\) entrance, \(v_2(23+1)=3\), not 2; the appropriate coordinate is \(x+37\), and additive terms scale by 37. This invalidates an attempted transfer of the proof to that affine system, without refuting its stated \(3x+1\) domain. |
| E: finite tests and full moduli | Reversed census generation, independently composed inverse maps, solved cyclic equations by elimination, and used failure inputs for indexing, depth, exact width, relaxed windows and full conductors. The independent finite results agreed. In particular 308 is divisible by 7 but not 49; a real tuple's numerator 31315 passes 5 but fails 115 with residue 35. These controls prevent replacing the full conductor by a prime projection or radical. **Refutation-failed** for the finite assertions. |

The negative cycles and relaxation witnesses are preserved as successful
attacks on stronger, excluded statements. None is reported as a
counterexample satisfying the commissioned theorem's hypotheses.

## Exact computational evidence and controls

The main theorem was checked by derivation. Computation addresses the
supplied finite assertions and concrete attempts to break its interfaces.

The supplied full entry point executed freshly and returned
**1,770 checks**, including under `-O`. Quick mode returned **1,739**;
the standalone integral-cycle module returned **1,539**.
Tuple mode on `(1,3,3,2,5,3,0,1)` returned **18**, and on
`(5,2,5,4,2,1,0,1)` returned **25**. These executions used the
commissioned isolated launcher with the frozen programs and runtime.
The original command's mathematical entry point and arguments were kept;
its launch mechanism was replaced as expressly required by the commission.
The raw direct-root import route was not used or certified.

The independent routes are structurally different:

| Leg | Supplied route | Independent route, exact domain and result |
| --- | --- | --- |
| Circuit carries and return points | Literal exponent prefix-sum carries and forward affine fixed points | Grouped inverse circuit matrices, cross-checked with inverse letters; cyclic rational linear equations solved by Gaussian elimination. The exact seven-circuit deterministic generator gives 336 patterns, 208 positive whole conductors, repeated-conductor signs 176/32 and 707 readings. |
| Realized integer entrances | Forward cylinder construction and depth checks | Solve an odd endpoint congruence modulo \(3^K\), then reconstruct every positive odd predecessor backwards, checking exact exponents. This covers all 208 positive patterns. Direct shortcut iteration independently covers odd starts 1 through 4095; three expanding repeated-run inputs are \((k,h,\ell)=(2,1,1),(3,1,2),(4,1,3)\). |
| Cyclic finite box | Literal-word transfers and suffix formulas | Inverse grouped carries at every rotation, leading valuation and tail-removal transfer. Circuits are \((1,1),(2,1),(3,2),(4,1),(5,3)\); defects differ from the base, \(r=1,2,3\), runs in \(0,1,2\), positive total. Counts are 40, 640, 8,320; positive whole cells have repeated-conductor signs 2,776/578. |
| Width | Iterate \(K\), using the bit length of \(3^K\) | Sweep successive binary cells and assign ternary powers as they cross; compare exact Fractions. All \(1\le K<8192\) are covered, with the exact maximum described above. |
| Constants and six-defect ray | Finite sums and suffix evaluation | Closed rational geometric sums, independent mixed-exponent lists for 153 pairs \((r,q)\), exact integer endpoint comparisons, and cyclic linear solves at \(k=200,400\). The all-\(r\) and eventual claims have separate derivations. |
| Full two-defect census | Generate 44,100 raw tuples, then normalize | Generate normalized tuples first, then all raw preimages and their literal rotations. The domain has \(k,k',k''\in1..5\), \(h,h',h''\in1..3\), \(s,t\in0..3\), distinct-from-base defects and positive run total. It yields 35,280 normalized tuples, 21,826 positive normalized cells and two negative integral hits; all declared aggregate sign, valuation, class and window tables are reconstructed. |
| Fixed witnesses | Supplied literal-record evaluator | Inverse maps and Fraction inequalities reconstruct the all-positive size witness, both large-\(m\) depth exclusions, all three width-relaxation witnesses, and the literal full-conductor rejection. Every input is embedded in `census_checks.py`; no rounded large integer is an input. |

The two negative integral census hits are
\[
 C=(3,3),\ C'=C''=(4,1),\ s=t=1,\ x=-17,
\]
\[
 C=(4,1),\ C'=C''=(3,3),\ s=t=1,\ x=-41.
\]
Each is checked as a signed integer orbit with exact prescribed exponents.
There is no positive integral hit, and no positive W-divisible instance
in the specified cyclic box. Thus conditional integer-cycle assertions
there have no positive-cycle instance. The independent finite positive
segments exercise the local entrance statements without pretending to be
cycles.

The large-\(m\) witness inputs are
`(1,5,1643,221,74,311,103,4)` and
`(3,2,130,770,1312,51,0,92)`. Their dimensions are respectively
\((m,K,A)=(109,1824,2891)\) and \((94,1718,2723)\), and opposite
readings supply the depth exclusion. The weaker-window survivors are
`(1,1,2,1,66,2,45,45)`, `(1,1,1,3,106,2,70,70)` and
`(1,1,2,1,66,3,45,45)`; the last is separately rejected by the
far-regime \(R=2\) window. These are individual finite witnesses.

Inverse composition is not a second copy of the prefix-sum carry
algorithm. Gaussian elimination does not assume the cyclic suffix formula
whose indexing it tests. Backward endpoint congruences test forward
cylinder generation without using it. Normalized-first enumeration can
detect raw-normalization multiplicity or rotation errors. Binary-cell
sweeping tests the first-positive-cell boundary without computing a
floating logarithm or using the author's bit-length enumeration.
Agreement still supplies finite coverage only.

The retained runner executes both independent programs normally and under
`-O`, then requires **exit 1 and the exact expected mathematical
diagnostic**, not merely any failure, for these fifteen controls:

| Control | Concrete false obligation |
| --- | --- |
| `branch` | Use word \((1,5)\) for circuit \((2,3)\), whose last exponent is 4 |
| `depth` | Require \(2^3\le4\) at entrance \(x=3\) |
| `recurrence` | Replace \(T\) by \(BT\) in the negative \(R\) recurrence |
| `run_index` | Replace preceding run by following run in the \(Q\) recurrence |
| `coverage` | Demand 337 patterns from the exact 336-pattern generator |
| `ray` | Demand actual integral entrance of the \(k=200\) rational relaxation witness |
| `width` | Require width below 2 at \(K=1,A=2\), where width is 4 |
| `width_maximum` | Move the exact maximum's key from \(K=7621\) to 7620 |
| `endpoint` | Extend the \(2^{36}\) endpoint certificate from \(r=17\) to 18 |
| `bridge_domain` | Demand strict \(A<2K\) for a repeated trivial word |
| `cyclic_run` | Add one to the removed trailing-run exponent in the transfer |
| `rotation` | Shift a raw-preimage literal rotation by one extra letter |
| `conductor` | Replace the full modulus 49 by its radical 7 for numerator 308 |
| `large_depth` | Reverse the first large-\(m\) witness's exact depth-exclusion result |
| `relaxation` | Demand the actual-conductor window of a witness that only passes its relaxation |

All four baselines completed, and all **thirty** control executions
failed at their intended predicates. The shared supplied Checker was
also given a deliberately false obligation and returned a nonzero exit.
No check relies on Python `assert`, a cached result, randomness or
statistical independence. The portable replay launcher's runtime custody
preflight was exercised; its preserved mathematical programs were executed
through the separately mandated examination launcher, as distinguished in
the rerun instructions.

## (b) Canonical failure-mode verdicts

Every row applies to H/F, C, R and E as specified. “Not applicable”
identifies an absent mechanism, not an omitted examination.

| Canonical mode | Verdict and reason |
| --- | --- |
| “Almost all” upgraded to “all” | **Not found.** H/F and C use pointwise hypotheses; R proves an eventual even-\(k\) statement with strict limiting margins. E retains its exact finite domains. No density-one result is used. |
| Induction presupposes termination | **Not found.** The only induction needed for the all-\(r\) reduction is an elementary coefficient comparison. The integer bridge uses an assumed finite return, not eventual termination of arbitrary orbits. |
| Probability or averaging as proof | **Not applicable.** None of H/F, C or R is inferred statistically; E uses deterministic exact enumeration and arithmetic. Cyclic normalization is a pointwise minimum argument. |
| Circular equivalent claim | **Not found.** H is proved from the exposed measure, realizability and transfers; F follows by elementary tail estimates; C adds an explicit external floor. R and E do not assume the claimed exclusion. No simultaneous promotion or cycle-exclusion premise is used to prove H. |
| Exceptional sets dropped from density arguments | **Not applicable as a density mechanism.** Domain exceptions were nevertheless tested: \(r=1\), empty runs, equal defects, both conductor signs, nonprimitive traversal, signed returns and the trivial orbit. |
| Finite verification overreach | **Not found.** H/F have uniform derivations; C has a tail proof plus an explicit published premise; R has an asymptotic proof. E is neither a completed fixed-\(r\) search nor an infinite exclusion. |
| Relaxed or averaged objects replace actual objects | **Not found.** The entrance proof is about positive integers. R and the fixed weak-window survivors expose the failure of the relaxed implication. The altered affine-map witness shows why transport would be invalid. |
| 2-adic conjugacy misuse | **Not found.** Valuations are used directly on finite dyadic itineraries and integer entrances. No property of the full 2-adic shift is transferred to the positive integers. This covers the H/F-to-C interface and the distinction in R. |

## (b) Named-pattern verdicts

| Named pattern | Verdict and coverage |
| --- | --- |
| Model-class transport instead of entailment | **Not applicable** to classifying axiom-system or certificate-class extensions: none is proposed. The relevant actual-map transport was attacked separately by the \(3x+37\) witness and rejected. |
| Uniformity over an infinite family from finite instances | **Not found.** H and F retain arbitrary \(r\) and unbounded parameters; the two coefficient estimates and induction are uniform. R's constants and polynomial/exponential comparison are explicit. E's finite tests do not supply either proof. |
| Extrema in the claim's own units | **Not found.** E's width maximum is an exact rational ratio at its exact \((K,A)\), not a minimum slack or exit-code surrogate. H/F's coarse bounds and C's endpoint are not claimed sharp. R asserts strict limiting inequalities, whose margins were computed. |
| Consequence sentences as claim surfaces | **Examined; no defect found.** \(K<2^{2r+11}\), strict \(A<2K\), boundedness of every parameter, \(r\le17\), period passage and the relaxation distinction each have separate derivations or attacks. No \(r=18\) exclusion was silently added. |
| Carry hypotheses used by quantified arguments | **Not found.** Positivity, integral quotient, \(n\ge1\), \(r\ge1\), positive circuit parameters and distinct-from-base defects remain explicit. R omits integrality deliberately; E states every finite inventory. No lower bound on the total circuit count is smuggled into H. |
| Composition inherits unproved premises | **No undisclosed inherited premise found.** L328's live interface meets the required standing. Its published source assumption and C's additional published floor remain exposed. The period and integer interfaces were proved here rather than attributed to an unseen source. |
| Reproducibility notes are claims | **Examined with the commissioned launch adaptation.** Full, optimized, quick, tuple and integral-module runs reproduced their outputs. Independent code, exact inputs and failure diagnostics are retained. Direct-root import behavior and unseen linked universal proofs are not certified. |
| Verifier quotations are claims | **Not applicable to this blind subject.** Standing and previous-review characterizations were excluded. Their reconciliation belongs to an independent grader or integrator; no prior ruling is inferred here. |
| Full verdict words | **Satisfied.** The report uses **refutation-failed**, and distinguishes excluded-input counterexamples from a disproof or a defective proof. It asserts no tier. |
| Certified brackets fail loudly | **Not applicable to the verdict-bearing mathematics.** No capped numerical enclosure or phase-window routine certifies a bound here. Logs are handled by inequalities or integer powers; widths and endpoints are exact. Runtime-only helper internals were not source-audited or used as an unexamined numerical proof. |
| Harness leg with no failing input | **No such leg supports the verdict.** Every independent computational group has a stated false input/mutation; exact rejection diagnostics were checked in both optimization modes. Zero conditional-positive coverage is explicitly disclosed. The supplied Checker's false-obligation control also fails. |
| Gate reads caches instead of rerunning | **Not applicable to a repository gate:** no gate was commissioned or relied upon. **No cache substitution in the evidence:** every mathematical execution reruns its generators, and the retained control runner invokes fresh processes. Stored summaries are not accepted as checks. |

The two neighboring disciplines were also applied. No statistical inference
is drawn from the deterministic or correlated samples, so no independence
assumption or confidence estimate is warranted. Under the evidence contract,
each proof and computation is limited to the coverage stated above:
uniform theorem derivation, exact finite calculation, source-statement
fidelity, or published premise. None substitutes for another.

## Coverage, limitations and final verdicts

The complete selected mathematical argument and all permitted interfaces
were read and attacked. No missing input, unfinished mathematical case,
counterexample satisfying the theorem's hypotheses, or defective
load-bearing inference was identified.

- **H and F: refutation-failed.** This is the height theorem and finite
  parameter reduction using the stated L328 measure with its published
  source assumption. It is not an exhaustive search of the resulting
  finite parameter sets.
- **C: refutation-failed, conditional on the published all-cycle floor.**
  Source-statement fidelity and the map/count/period interfaces were
  checked; the underlying external computations were not rerun.
- **R: refutation-failed.** The eventual six-defect relaxation family and
  its failed integer entrance have a derivation independent of its two
  finite examples. It supplies no integral quotient.
- **E: refutation-failed at its finite scope.** The fresh supplied runs
  and independent routes reconstruct the declared finite results and
  controls. They neither prove Collatz nor warrant the older universal
  Wronskian-divisibility exclusion outside this commission.

There was no Lean or kernel examination, source-proof reconstruction of
Rhin, audit of L328's independent evidence, or verification of the
published floor's implementation. No conclusion here removes those
explicit qualifications, grades this report, promotes a claim, or covers
bytes written after the frozen subject. Filing and the separate
independent grade remain outside this review's authority.
