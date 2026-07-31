# Wave 1 demand-law-cluster verification

## Header

- **Verify vehicle:** `main.collatz.g1.verify_demand_cluster`, an isolated
  verify steward.
- **Branch:** `main.collatz.g1.verify_demand_cluster`.
- **Frozen commit:** `879fe71bb18eb0f708ab72ddedf2da16f55613b9`.
- **Authoritative subject paths read from that commit:**
  - `math/spine_potential/L527_g1_tower_kill/leads/descriptive_axis_wall/_index.md`
    and its `evidence/` tree;
  - `math/spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index.md`,
    restricted to “The bar, Ψ-form (operative),” and the named
    `evidence/psi_lock_on_real_orbits.py` and
    `evidence/seed_digits_of_cell_words.py`;
  - `math/spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/_index.md`
    and its `evidence/` tree;
  - the cited rows of `math/lemmas.md`.
- **Live dependency source:** the committed bytes of
  `main.collatz.g1:math/lemmas.md`, read with
  `git show "${CURRENT_BRANCH%.*}":math/lemmas.md` at verdict filing.
- **Preserved verifier harness:**
  `.fractal/main.collatz.g1.verify_demand_cluster/harness/`. The exact rerun is
  `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/run_all.py`.
  It uses Python's standard library only. Every verdict-bearing comparison is
  over integers or `fractions.Fraction`; logarithmic comparisons are converted
  to integer-power comparisons. The fresh aggregate output is
  `harness/output/run_all.out`: `LEGS=4 FAILURES=0`.
- **Fresh author reruns:** commands and complete printed output are preserved
  under `harness/author_reruns/`. The five named scripts printed, respectively,
  `CHECKS=33 FAILURES=0`, `CHECKS=5 FAILURES=0`,
  `CHECKS=7 FAILURES=0`, `CHECKS=13 FAILURES=0`, and
  `CHECKS=8 FAILURES=0`. No recorded-output mismatch was found.
- **Structurally disjoint reproduction:** for lot A, the verifier used direct
  binary lifting/raw orbit simulation, direct factor enumeration, and
  anchor-to-anchor suffix-record reconstruction rather than the author's
  cylinder/carry accounting. For lot B, the verifier directly generated the
  word and censused its windows rather than deriving their number from the
  author's three-case classification. Thus the principal reproduction legs do
  not share the corresponding author-side bug classes.
- **Fleet-critical result:** C0CHAIN, PROPW, and THMQ each fall as filed.
  Immediate parent radios were sent as UUIDs `6C27FD67` and `8591C46C`.

## Independence

- `git status --short --branch` showed the branch plus only the untracked node
  seed; no tracked change or conflict was present before this node's work.
  `git log --merges main.collatz.g1..HEAD --oneline` printed nothing.
- `git merge-base HEAD main.collatz.g1` printed
  `b40581bb2e675df61fb426d9d386d31a85b0c12b`, unchanged from the reference
  recorded in the first PREPARE.
- `git cat-file -t 879fe71bb18eb0f708ab72ddedf2da16f55613b9`
  printed `commit`.
- Subject bytes were extracted by the path-scoped command
  `git archive 879fe71bb18eb0f708ab72ddedf2da16f55613b9 ... | tar -x`
  into `tmp/pin`; no subject was read from the mathematical working tree.
  The printed inventory contained only the three authorized subject subtrees
  and `math/lemmas.md`.
- The first radio metadata listing showed zero inbox messages. There are no
  inbox-arrival UUIDs. No inbox body or subscription feed was opened.
- The initial PREPARE found two seed-created automatic subscriptions
  (`269` to the parent's outbox and `270` to its public channel). Both were
  removed before any feed consumption. `fractal radio subs --json` then
  printed `[]`, and the table remained empty at verdict filing.
- No merge, upstream read outside the sanctioned live-ledger command,
  subscription, child agent, or working-tree subject read occurred.

## C0CHAIN (a) Restatement

The pinned lead states:

> **(W1) — L601's card, cited verbatim in substance, not a clause of this
> page.** … some `M ∈ Z≥0` realizes `w` ⟺ `(R_N)` eventually constant ⟺
> `(R_N)` bounded ⟺ `ν(w) ∈ Z≥0`, and `R_N → ∞` is EQUIVALENT to TIF\*'s
> conclusion on `w`.

It then states:

> **(W2) (candidate proof).** If `M` realizes `w` then
> `K(w↾N) ≤ log₂(M+1) + a·log₂N` for a machine constant `a`, so
> `dim(w) = 0`. Hence `{w : dim(w) > 0}` contains no realizable word.

The door's Ψ ledger carries the corresponding finite-scale warrant:

> `Ψ_desc(w,N) = 2^{K(w↾N) − a·log₂N} − 1` — description length
>
> proved (the coding inequality
> `K(σ) ≤ log₂(R_N(σ)+1) + a·log₂N`).

In verifier terms, W1 identifies bounded nested least residues with a
terminating nonnegative 2-adic seed. W2 tries to encode a prefix by the pair
`(N,R_N)`, specialize `R_N` to a fixed realizing integer after its binary
length, and conclude zero lower constructive dimension. The Ψ row rearranges
the same coding inequality into a lower bound on cylinder supply. The
dimension conclusion is asymptotically correct, but the two displayed
all-\(N\) inequalities omit an additive code constant and are false at their
smallest cylinder.

## C0CHAIN (b) Checklist

1. **`"almost all" quietly upgraded to "all";`** Not applicable: no
   measure-one premise occurs.
2. **`induction that presupposes termination;`** Not applicable: the proof is
   an encoding argument, not an induction on a terminating orbit.
3. **`probabilistic or averaging heuristics presented as proofs;`** Not
   applicable.
4. **`circular use of a statement equivalent to Collatz;`** Survived this
   attack. W1 explicitly labels the unbounded-residue statement as the target,
   not as a proof of it; W2's computability conclusion does not assume TIF\*.
5. **`exceptional sets dropped from density arguments;`** Not applicable.
6. **`2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;`**
   Survived this attack. The nested least representatives distinguish
   termination in \(\mathbb Z_{\ge0}\) from a general 2-adic word. The W1
   summary is faithful to the pinned L601 ledger row.
7. **`finite verification (~2^71) cited as more than base-case coverage;`**
   Survived. The page calls the finite residue and seed tables evidence; its
   displayed argument is the purported warrant.
8. **`convergence of a relaxed or averaged system standing in for the actual orbit.`**
   Not applicable.
9. **`Model-class transport instead of entailment`** — Not applicable.
10. **`Uniformity over an infinite family asserted from finitely many instances`**
    — The finite evidence is not used for uniformity. The universal formula
    nevertheless fails for a direct boundary reason, not a finite-sample
    extrapolation.
11. **`Consequence sentences are claim surfaces`** — Failure found. The
    Ψ-ledger's “proved” coding warrant and W2's displayed bound were attacked
    independently and both fail at \(N=1,R_1=0\). The later
    \(\dim(w)=0\) consequence survives after repair.
12. **`Sequence quantifiers carry inventory bounds in the claim text`** —
    Failure found. The formula is presented without the necessary
    \(N\ge2\) boundary fence (or an additive constant).
13. **`Reproducibility notes are claims`** — Survived. The named wall script
    freshly printed `CHECKS=33 FAILURES=0`; the two door scripts also
    reproduced their `5/0` and `7/0` totals.
14. **`Verdict words spelled in full`** — Satisfied in this report.
15. **`Certified-bracket functions fail loudly`** — Not applicable: no capped
    numerical enclosure is used in this subject.
16. **`A harness leg with no failing input is decoration`** — Satisfied.
    `leg_c0chain.py` turns red on the zero-carry mutation at
    `(word=(1),N=1)`, on the non-strict stabilization mutation at
    `(M=8,N=3)`, and detects the filed boundary failure at
    `(N=1,R_1=0)`.

## C0CHAIN (c) Weakest steps

1. The pinned L601 row supplies compatible residues, and the quoted lift law
   has \(R_{N+1}=R_N+\eta_N2^N\) with \(\eta_N\in\{0,1\}\). Hence \(R_N\) is
   nondecreasing. It is bounded iff it is eventually constant. If an integer
   \(M\ge0\) realizes the word, uniqueness modulo \(2^N\) gives
   \(R_N=M\) whenever \(2^N>M\). Conversely, an eventually constant least
   representative is that nonnegative integer. The direct binary-lifting
   harness independently recovered every residue for \(N\le10\), and
   stabilization for every \(M\le256\).
2. Put \(\ell=\lceil\log_2(R_N+1)\rceil\). A genuine self-delimiting pair code
   can encode \(N\) and \(\ell\), then the \(\ell\) data bits of \(R_N\).
   Since \(R_N<2^N\), this costs
   \[
     \ell+O(\log N)+O(1).
   \]
   For \(N\ge2\), the constants can be absorbed into \(a\log_2N\). At
   \(N=1,R_N=0\), however, the filed right side is zero for every \(a\).
   A universal prefix-free machine cannot have an empty program in its domain:
   if it did, prefix-freeness would forbid every other program. Thus
   \(K(0)\ge1\), contradicting the displayed inequality.
3. For a fixed realizer \(M\), the repaired estimate is
   \(K(w{\upharpoonright}N)\le K(N)+O_M(1)=O(\log N)\). Dividing by \(N\)
   proves \(\dim(w)=0\). If instead \(\liminf K(w{\upharpoonright}N)/N>c>0\),
   then the definition of liminf gives an eventual linear lower bound, and
   the repaired coding inequality forces exponential \(R_N\). This
   asymptotic conclusion does not rescue the literal all-\(N\) displays.

## C0CHAIN (d) Strongest attack

The strongest attack was the zero-data boundary, chosen because any
self-delimiting accounting that survives \(C_N=0\) risks charging no bits for
a nonempty output. The all-zero word is realized by \(M=0\); at \(N=1\),
\(R_1=0\), so the filed right side is
\(\log_2(1)+a\log_2(1)=0\), while prefix-free universality forces positive
complexity. This attack did not fail: it refutes both displayed inequalities.

The stronger attempt to refute the dimension conclusion did fail. Adding
\(O(1)\), replacing \(\log N\) by \(\log(N+1)\), or restricting the explicit
formula to \(N\ge2\) restores the standard computability proof.

## C0CHAIN (e) Dependencies

The live parent ledger recorded L260 as `proved|2` with no stale mark, so the
parity-word/residue bijection clears the dependency check. It recorded L601 as
`proved|0`, also with no stale mark. W1 is explicitly an L601 citation, and
W2's stabilization step says “By (W1)”; the proof's validity therefore rides
on L601 rather than merely borrowing notation. Under report-contract part
(e), that is a load-bearing dependency failure in its own right. The direct
reproduction of the elementary nested-residue identity cannot change the
filed citation's ledger standing.

## C0CHAIN Verdict

**refuted-as-stated.** The frozen coding inequalities have the explicit
\((N,R_N)=(1,0)\) counterexample, and the displayed chain also has a
load-bearing `proved|0` dependency. The asymptotic zero-dimension conclusion
is locally repairable and is not disproved.

## PROPW (a) Restatement

The pinned statement is:

> **(W3) (candidate proof).** Let `d_0 ≥ 4` and
> `w* = 1^{d_0} 0 1^{d_0+1} 0 1^{d_0+2} 0 …` (L614's saturation word). Then
> `w*` is computable, `DIV*(w*) ∧ H1(w*)` holds with H1 in the TENDING form,
> and `F_{w*}(K) → +∞`, so `w* ∈ C_res`. Consequently, for every `f` with
> `f(N)/log N → ∞`, the demand "`K(w↾N) ≥ f(N)` eventually" fails at a
> residual-cell word; no complexity-, effective-dimension- or
> randomness-type demand law can be implied by residual-cell membership.

Its displayed proof includes:

> Conversely each block with `2d_i + 2 ≤ K` contributes `d_i+1` starts whose
> factors contain two 0s … so … `p_{w*}(K) > K²/8` for large `K`.

and:

> `log₂F_{w*}(K) > 0.3·K²/8 − K = K²/26.7 − K → +∞`.

In verifier terms, the increasing-run word does satisfy the two membership
conditions, is computable, and has quadratic factor complexity and a
superexponentially large residual functional at its complexity address. But
the pinned proof contains a false endpoint count and a false decimal equality.
The theorem can be repaired by adding a factor family not present in the
displayed proof.

## PROPW (b) Checklist

1. **`"almost all" quietly upgraded to "all";`** Not applicable: the witness
   is explicit.
2. **`induction that presupposes termination;`** Not applicable.
3. **`probabilistic or averaging heuristics presented as proofs;`** Not
   applicable.
4. **`circular use of a statement equivalent to Collatz;`** Survived. The
   claim constructs a word and does not assert that an integer realizes it.
5. **`exceptional sets dropped from density arguments;`** Not applicable.
6. **`2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;`**
   Survived. The scope explicitly denies realizability.
7. **`finite verification (~2^71) cited as more than base-case coverage;`**
   Survived. The table is labeled a shadow; the displayed proof, not the
   finite sample, is offered for the limit.
8. **`convergence of a relaxed or averaged system standing in for the actual orbit.`**
   Not applicable.
9. **`Model-class transport instead of entailment`** — Not applicable.
10. **`Uniformity over an infinite family asserted from finitely many instances`**
    — Survived this named pattern. The proof is asymptotic and the finite
    census is not used as its uniform warrant.
11. **`Consequence sentences are claim surfaces`** — The quantified demand-law
    consequence was attacked separately and survives the repaired witness
    proof. The displayed proof surface itself falls at the two quoted lines.
12. **`Sequence quantifiers carry inventory bounds in the claim text`** —
    Survived for H1: it is explicitly the eventually-always TENDING form,
    read past the first anchor. The complexity count is not an orbit-inventory
    assertion.
13. **`Reproducibility notes are claims`** — Survived. The named script
    freshly printed `CHECKS=33 FAILURES=0`, with the finite ranges and
    floating height-shadow qualification matching the page.
14. **`Verdict words spelled in full`** — Satisfied in this report.
15. **`Certified-bracket functions fail loudly`** — Not applicable to the
    verdict-bearing exact harness; the author labels its floating log-space
    rows as shadows.
16. **`A harness leg with no failing input is decoration`** — Satisfied.
    `leg_propw.py` detects `d=4,K=10,offset=0`; it also rejects the
    constant-depth mutation because its clearance does not tend to infinity.

## PROPW (c) Weakest steps

1. At anchor \(r_i\), \(d_i=d_0+i\) and
   \(r_{i+1}=r_i+d_i+1\), so
   \[
   B_{i+1}-B_i=3(d_i+1)-3d_i-2(d_i+1)=1-2d_i<0.
   \]
   L577's suffix-record criterion then makes every anchor pd. The suffix
   maximum is the next anchor and
   \(Q_i=3d_{i+1}-2\to\infty\), giving H1 in the required TENDING form.
   At block endpoints, \(P\) is multiplied by
   \(3^{d_i}/2^{d_i+1}>1\), and inside each block it is larger than the
   preceding endpoint value. Hence \(P_N\to\infty\), and so
   \(H_N=P_N(1+S_N)\to\infty\). These two inline membership proofs do not use
   L614's asserted clauses.
2. The two-zero count has an endpoint defect. A length-\(K\) factor starting
   at offset zero in
   \(1^d0\,1^{d+1}0\) contains the second zero only when
   \(K\ge2d+3\), not \(K\ge2d+2\). With the corrected fence the number is
   \[
     T(K)=\sum_{d=4}^{\lfloor(K-3)/2\rfloor}(d+1).
   \]
   This alone is \(K^2/8-O(K)\), not the printed strict lower bound. There
   are, however, \(K+1\) further pairwise-distinct factors with at most one
   zero, disjoint from the two-zero family. For \(K=2q\),
   \(T(K)=q(q-1)/2-10\), and the repaired total exceeds \(K^2/8\) by
   \(3q/2-9>0\) for \(K\ge14\). For \(K=2q+1\),
   \(T(K)=q(q+1)/2-10\), and the excess is
   \(2q-65/8>0\) for \(K\ge13\).
3. The endpoint multipliers give
   \(\log_2H^*(N)>0.3N\) eventually. With the repaired
   \(p(K)>K^2/8\),
   \[
     \log_2F(K)> \frac{0.3}{8}K^2-K
                 > \frac{K^2}{26.7}-K\longrightarrow\infty.
   \]
   The second relation is a strict inequality:
   \(0.3/8=3/80>10/267=1/26.7\); the equality printed on the page is false.
   Finally, the run-length generator is total and explicit, so
   \(K(w^*{\upharpoonright}N)\le K(N)+O(1)=O(\log N)\).

## PROPW (d) Strongest attack

The direct factor enumeration attacked the sole quantitative bridge from
linear height growth to residual placement. It found that for
\(d=4,K=10\), offset zero ends at index \(9\), while the second zero is at
index \(10\). Thus the claimed \(d+1\) two-zero factors do not exist under the
filed fence. The subsequent exact coefficient check found
\(0.3/8\ne1/26.7\). These attacks did not fail: both are real errors in the
frozen displayed proof.

The attempt to refute W3's mathematical conclusion failed. The extra
\(K+1\) one-or-zero factors repair the lower bound for every \(K\ge13\), and
the correct strict coefficient inequality is in the favorable direction.
Direct factor sets through \(K=128\), exact height powers, and the analytic
count all support the repaired theorem.

## PROPW (e) Dependencies

The live ledger recorded L577 as `proved|1` with no stale mark; its exact
anchor/H1 criterion is the only external asserted clause consumed. L614 was
`proved|0`, but W3 quotes only its explicit word construction and re-proves
DIV\* and H1 inline. L601 supplies notation whose formulas are displayed and
well-defined independently; no L601 theorem is needed for the two inline
membership derivations. Thus L614 and L601 are quoted construction or
definitional material, not load-bearing assertions for this row. No
batch-internal result is consumed.

## PROPW Verdict

**refuted-as-stated.** The pinned proof contains a concrete off-by-one that
invalidates its stated counted family and a false decimal equality. The W3
statement itself has an explicit local repair, recorded above; that repair is
not part of the frozen subject.

## PSILOCK (a) Restatement

The pinned theorem states:

> Let `w ∈ DIV*∧H1` and let `M ≥ 1` realize `w`. At every pd anchor `r`
> with clearance `Q_r > 0`,
> `M ≥ Ψ_lock(w,r) := (2^{⌈Q_r/5⌉} − 1)/H_w(r)`.

The neighboring observation states:

> **Observation Z (prose judgment on the axis, not a theorem).** … So
> `sup_r Ψ_lock = ∞` requires anchors whose mantissa bank stays bounded —
> exactly the face L579 excludes for divergent orbits (bounded gaps with a
> bounded mantissa bank is impossible past an explicit depth `d*(G,M)`; the
> surviving face is unbounded bank, unbounded gaps, or sparse non-consecutive
> recurrences).

The calibration claims 28,133 pd anchors with \(Q_r>0\) over seeds
\(1,\ldots,4000\), no lock or cap violation, maximum
\(\Psi_{\rm lock}/M=1/7\) at seed \(7\), and the stated 557/10,077 mantissa
subcounts. In verifier terms, the pointwise lock inequality is algebraically
correct and its calibration reproduces. The filed dependency chain does not
clear part (e), and the prose “exactly”/“closes” reading exceeds L579's
consecutive bounded-gap, bounded-bank scope.

## PSILOCK (b) Checklist

1. **`"almost all" quietly upgraded to "all";`** Not applicable.
2. **`induction that presupposes termination;`** Not applicable.
3. **`probabilistic or averaging heuristics presented as proofs;`** Survived
   for the theorem. The orbit census is labeled calibration, not a proof.
4. **`circular use of a statement equivalent to Collatz;`** Not applicable to
   the pointwise inequality. Observation Z is a route judgment, not a proof
   of TIF\*.
5. **`exceptional sets dropped from density arguments;`** Not applicable.
6. **`2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;`**
   Not applicable: the theorem starts with an integer realizer.
7. **`finite verification (~2^71) cited as more than base-case coverage;`**
   Survived. The 28,133 anchors are explicitly calibration.
8. **`convergence of a relaxed or averaged system standing in for the actual orbit.`**
   Not applicable.
9. **`Model-class transport instead of entailment`** — Not applicable.
10. **`Uniformity over an infinite family asserted from finitely many instances`**
    — Survived for the lock. Its universal warrant is the displayed algebra,
    not the finite orbit census.
11. **`Consequence sentences are claim surfaces`** — Failure found. “The cap
    is lethal exactly on the face L579 has already closed” and “closes the
    LOCK axis” do not follow from L579's narrower theorem.
12. **`Sequence quantifiers carry inventory bounds in the claim text`** —
    The lock itself passes: it says every pd anchor with \(Q_r>0\), for a
    fixed realizer \(M\ge1\). Observation Z fails the inventory discipline in
    its first “bounded bank” reading: L579 additionally requires bounded gaps
    and a consecutive tail; sparse bounded-bank recurrence is not excluded.
13. **`Reproducibility notes are claims`** — Survived. The fresh exact
    `Fraction` run printed `CHECKS=5 FAILURES=0`, exactly 28,133 anchors,
    maximum \(1/7\), and counts 557 and 10,077. The seed-digit script also
    freshly printed `CHECKS=7 FAILURES=0`.
14. **`Verdict words spelled in full`** — Satisfied in this report.
15. **`Certified-bracket functions fail loudly`** — Not applicable: the
    calibration's verdict comparisons are exact fractions, not capped
    enclosures.
16. **`A harness leg with no failing input is decoration`** — Satisfied.
    `leg_psilock.py` rejects the mutation replacing
    \(\lceil Q/5\rceil\) by \(Q\) at seed \(27\), anchor \(r=14\),
    \(d=3,Q=10\); it also explicitly rejects the reading that the cap alone
    invokes all of L579.

## PSILOCK (c) Weakest steps

1. With \(S_r\ge0\) and \(M\ge1\),
   \[
     M+S_r\le M(1+S_r).
   \]
   The cited cylinder identity then gives
   \(x_r=P_r(M+S_r)\le M P_r(1+S_r)=M H_w(r)\).
2. At the anchor's own run point, the pd criterion gives
   \(5a_r\ge Q_r\), so
   \(a_r\ge\lceil Q_r/5\rceil\). Since
   \(x_r+1=2^{a_r}m_r\) and the odd mantissa satisfies \(m_r\ge1\),
   \[
     x_r\ge2^{a_r}-1\ge2^{\lceil Q_r/5\rceil}-1.
   \]
   Combining this with the preceding upper bound and dividing by positive
   \(H_w(r)\) proves the displayed lock.
3. Observation Z's exact algebra gives
   \[
   \Psi_{\rm lock}(w,r)
     \le\frac{x_r+1}{m_rH_w(r)}
     \le\frac{M}{m_r}+\frac1{m_rH_w(r)}.
   \]
   DIV\* makes the last term \(o(1)\). This shows why large mantissa suppresses
   the lock along a realized orbit. It does not identify the entire
   bounded-bank inventory with L579's excluded inventory. L579 excludes an
   infinite **consecutive** anchor tail satisfying both \(g_n\le G\) and
   \(m_n\le M_0\); bounded banks with unbounded gaps or sparse recurrences are
   expressly outside that conclusion.

## PSILOCK (d) Strongest attack

The strongest mathematical attack reconstructed anchors directly from raw
shortcut-orbit jumps, recomputed suffix-record pd status and clearance, and
formed \(P,S,H\) independently. It found all 28,133 author rows and no lock
violation; the exact maximum and mantissa subcounts also agreed. Thus the
attack on the pointwise inequality failed because each of its two inequalities
is exact.

The dependency and scope attacks did not fail. The proof explicitly invokes
L601's cylinder identity while that row is `proved|0` in the live ledger, and
the prose consequence claims an exact closure not supplied by L579.

## PSILOCK (e) Dependencies

The live ledger recorded L577, L578, and L579 as `proved|1`, with no stale
marks. Their pd inequality and bounded-recycling scope were checked faithfully.
It recorded L601 as `proved|0`. The first sentence of the displayed proof
explicitly consumes “L601's cylinder identity”; this is not merely terminology,
because it is the bridge from \(M+S_r\) to the actual value \(x_r\). Part (e)
therefore fails outright. Under the alternative reading that the displayed
identity is elementary definitional algebra re-derived locally, the lock
theorem itself passes, but Observation Z's stronger closure sentence still
does not follow from L579.

## PSILOCK Verdict

**refuted-as-stated.** The exact lock inequality survives independent
reproduction, but its filed proof has a load-bearing `proved|0` dependency,
and the adjacent consequence overstates the inventory L579 excludes.

## THMQ (a) Restatement

The pinned complexity section states:

> **(Q1) The rotation-coding law.** Within stage `j`: every recovery length
> equals `d = ⌈(j − x)/λ⌉ ∈ {D_j − 1, D_j}` … and the cycle-start coordinates
> evolve by the rigid rotation `x ← (x − j) mod λ` … . The choice … is the
> coding of `x` by a partition of the circle into TWO arcs.

> **(Q2) The two-arc coding count.** For any circle rotation `R` and any
> partition `P` of the circle into two arcs, the number of distinct coding
> words of length `m` … is at most `2m`.

> **(Q3) The height envelope, both sides.** During stage `j`:
> `log₂H_w(N) ≤ j + log₂j + 3`; and stage `j` starts at a position
> `N ≥ (8/3)Σ_{4≤j'<j}j'² − O(j²) = (8/9)j³(1 − O(1/j))`. Hence
> `log₂H*_w(N) ≤ ((9/8)N)^{1/3} + (1/3)log₂N + O(1)`.

It concludes:

> **THEOREM Q.** `p_w(K) = O(K²)`; the count below gives
> `p_w(K) ≤ 25K²` for every `K ≥ 8`.

and:

> **COROLLARY.**
> `log₂F_w(K) ≤ 3.05·K^{2/3} − K + O(log K) → −∞`, so `F_w(K) → 0` and the
> greedy strip witness lies in `C_fire`.

The corollary proof contains the intermediate bound

> `log₂H*_w(p_w(K)) ≤ 1.04·(25K²)^{1/3} + …`.

In verifier terms, Q1--Q3, the quadratic statement, and the final \(3.05\)
corollary are repairably correct. The displayed proof nevertheless uses an
unproved approximate summation for its all-\(K\) constant and a false rounded
upper coefficient \(1.04\).

## THMQ (b) Checklist

1. **`"almost all" quietly upgraded to "all";`** Not applicable.
2. **`induction that presupposes termination;`** Not applicable.
3. **`probabilistic or averaging heuristics presented as proofs;`** Survived.
   The rotation argument is deterministic and uses no equidistribution.
4. **`circular use of a statement equivalent to Collatz;`** Not applicable.
5. **`exceptional sets dropped from density arguments;`** Not applicable.
6. **`2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;`**
   Not applicable. This is a word-complexity calculation and explicitly
   claims no realization.
7. **`finite verification (~2^71) cited as more than base-case coverage;`**
   Survived the stated scope. Both scripts label their finite outputs as
   shadows. The missing all-\(K\) algebra is a proof gap, not an asserted
   consequence of the sample.
8. **`convergence of a relaxed or averaged system standing in for the actual orbit.`**
   Not applicable.
9. **`Model-class transport instead of entailment`** — Not applicable.
10. **`Uniformity over an infinite family asserted from finitely many instances`**
    — No finite-to-infinite inference is stated, but the claimed uniform
    \(25K^2\) bound is not established by the printed “≈” summation. The
    verifier supplied a separate exact all-\(K\) certificate.
11. **`Consequence sentences are claim surfaces`** — Failure found in the
    displayed corollary proof: \(1.04\) is not an upper bound for
    \((9/8)^{1/3}\). The final \(3.05\) consequence survives a different
    exact comparison.
12. **`Sequence quantifiers carry inventory bounds in the claim text`** —
    Survived. Stages \(j\), windows \(K\ge8\), stage-crossing cases, and the
    single-witness scope are stated explicitly.
13. **`Reproducibility notes are claims`** — Survived. Fresh runs printed
    `CHECKS=13 FAILURES=0` and `CHECKS=8 FAILURES=0`, including the recorded
    stage-36 endpoint and stage/window shadows.
14. **`Verdict words spelled in full`** — Satisfied in this report.
15. **`Certified-bracket functions fail loudly`** — Not applicable to the
    exact recovery search and integer-power comparisons used by the verifier.
16. **`A harness leg with no failing input is decoration`** — Satisfied.
    `leg_thmq.py` catches the exact \(1.04=26/25\) coefficient and rejects the
    mutated \(0.7K^2\) bound at \(K=64\); replacing the witness by the
    \(2^{16}-3\) boundary orbit also fails the identity control.

## THMQ (c) Weakest steps

1. Let \(\lambda=\log_2(3/2)\). After a zero run of length \(j\), minimal
   recovery is
   \(d=\lceil(j-x)/\lambda\rceil\). As \(x\in(0,\lambda]\), the argument of
   the ceiling lies in a length-one interval, so only \(D_j-1,D_j\) occur.
   Equality at a forbidden endpoint would imply \(3^A=2^B\) with \(A\ge1\).
   The new coordinate is \(x-j+d\lambda=(x-j)\bmod\lambda\). Pulling back the
   two partition endpoints through \(m\) rotations gives at most \(2m\)
   refinement endpoints and hence at most \(2m\) half-open atoms/coding
   words. This completes Q1--Q2 without equidistribution.
2. Each cycle in stage \(j\) contributes at most
   \[
     \frac13\,2^j\sum_{i\ge0}(2/3)^i=2^j
   \]
   to \(S\). Thus \(S\le\sum_{t\le j}t2^t\le j2^{j+1}\), while \(P<3/2\),
   giving \(\log_2H\le j+\log_2j+3\). Also
   \(D_j-1>(5/3)j-1\), so a cycle has length at least
   \((8/3)j-1\). Summing the \(j\) cycles in each earlier stage yields the
   stated \((8/9)j^3-O(j^2)\) position lower bound and Q3.
3. For the interior-window count, use
   \[
   m_j\le \frac{3K}{7j}+3,\qquad j\ge4,
   \]
   because \(8j-3\ge7j\) and \(\lceil y\rceil\le y+1\). Then
   \[
   \sum_{j=4}^{K-1}\left(\frac{38}{7}j+2\right)2m_j
     \le \frac{1047}{49}K^2+12K.
   \]
   Adding the deep and stage-end cases gives
   \[
     p_w(K)\le\frac{1096}{49}K^2+13K+2<25K^2
   \]
   for every \(K\ge8\), since the numerator of the gap is
   \(129K^2-637K-98\), positive at \(K=8\) and strictly increasing
   thereafter. This exact certificate is absent from the page's
   “≈ \(4.1K^2\)” and “≈ \(16.3K^2\)” sentence. For the corollary,
   \[
     (225/8)^{1/3}<61/20=3.05
   \]
   because \(225\cdot20^3<8\cdot61^3\). In contrast,
   \((26/25)^3<9/8\), so the filed \(1.04\) intermediate upper bound is
   false. Its deficit is a positive constant times \(K^{2/3}\), so it cannot
   be absorbed by either the displayed \(O(1)\) or \(O(\log K)\) remainder.

## THMQ (d) Strongest attack

The direct-census attack generated the greedy word by exact power comparisons
and counted raw length-\(K\) substrings, sharing no classification logic with
the author proof. It stabilized between stages 80 and 96 and found
\(p(64)=2988\), safely below \(25\cdot64^2\); Q1--Q3 also survived exact
tests. Thus the attempt to refute the theorem statement by a window
counterexample failed.

The proof audit did not fail. The page replaces the leading Q3 coefficient by
\(1.04\), but
\[
  8\cdot26^3<9\cdot25^3,
\]
so \(1.04<(9/8)^{1/3}\), the wrong direction for an upper bound. Its
coefficient error grows like \(K^{2/3}\), rather than being an absorbable
constant. Its classification sum also gives only decimal approximations where
an all-\(K\) inequality is needed. Both are filed-proof defects, although the exact
\(3.05\) and \(25K^2\) repairs above validate the intended conclusions.

## THMQ (e) Dependencies

The section declares that it consumes only elementary arithmetic and the
construction's definition. L577 membership facts are context, not premises of
Q1--Q3 or the \(C_{\rm fire}\) calculation. The odd-step identity
\(\Delta S=1/(3P)\), although attributed to L601, follows immediately from
the displayed definitions of \(S\) and \(P\); under part (e) it is admissible
definitional material rather than an asserted L601 clause. The later
exclusion-law consequence is explicitly conditional and was not upgraded by
this audit. No external load-bearing ledger row or batch-internal verdict is
needed for the complexity and \(C_{\rm fire}\) statements.

## THMQ Verdict

**refuted-as-stated.** The frozen corollary proof contains a false numerical
upper bound, and the displayed universal summation omits its exact certificate.
Independent derivations repair both defects and support THEOREM Q and the final
\(C_{\rm fire}\) conclusion, but those repairs are not the pinned proof.

## Batch ordering

The rows were adjudicated in the binding order C0CHAIN, PROPW, PSILOCK, THMQ.
No passing batch-internal citation was used to rescue an earlier row; the
Ψ-description row's finite-scale warrant was judged in C0CHAIN, while W3's
residual witness was judged separately in PROPW. PSILOCK and THMQ do not rely
on a preceding row's verdict. All live-ledger readings were made from the
parent branch's committed bytes, not by merge.

Wave 1 ends here. The remaining docket, still unadjudicated and carrying no
verdict in this report, is **FIDELITY**, then **THMACD**. Only after those rows
come the unreached spares, in order:
**undercut_clearance_dictionary (s1)**, **L614 (s2)**,
**post_tape_entry_theorem (s3)**, **clearance_conditioned_wall (s4)**, and
**whole_history_weld_escape — Proposition Δ (s5)**.
