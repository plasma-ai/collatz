# Demand-law-cluster verification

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
  - `math/spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary/_index.md`
    and its `evidence/` tree, compared with
    `math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/_index.md`
    and its `evidence/` tree;
  - `math/spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure/_index.md`
    and its `evidence/` tree;
  - `math/spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/_index.md`
    and its `evidence/` tree;
  - `math/g1_tower/L614_supply_side_positional_saturation/_index.md`,
    `_proof.md`, and its `evidence/` tree;
  - `math/spine_potential/L527_g1_tower_kill/leads/post_tape_entry_theorem/_index.md`
    and its `evidence/` tree;
  - `math/spine_potential/L527_g1_tower_kill/leads/clearance_conditioned_wall/_index.md`
    and its `evidence/` tree;
  - `math/spine_potential/L527_g1_tower_kill/leads/whole_history_weld_escape/_index.md`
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
  `harness/output/run_all.out`: `LEGS=11 FAILURES=0`. Expected
  counterexamples and proof gaps print explicitly inside passing detector
  legs.
- **Fresh author reruns:** commands and complete printed output are preserved
  under `harness/author_reruns/`, with exact bounded commands in its README.
  Every named driver was rerun. The THMACD atom table reproduced but
  contradicts its page's unqualified five-percent summary; other printed
  totals matched their stated finite scopes.
- **Structurally disjoint reproduction:** the precise route pair for every
  lot is recorded in `harness/README.md`. In summary, the verifier alternates
  raw lifting with carry congruences, word enumeration with residue
  enumeration, all-time replay with anchor jumps, three-case estimates with
  direct window hashes, whole-witness construction with symbolic recurrences,
  and BSGS with brute-force discrete logarithms.
- **Fleet-critical result:** C0CHAIN, PROPW, and THMQ each fall as filed.
  Immediate parent radios were sent as UUIDs `6C27FD67` and `8591C46C`.
- **Further findings:** THMACD was radioed as UUID `5635BC27`; spare findings
  were radioed as `0D5F2251`, `B8D04648`, `D4A9E948`, and `F760C756`.
  Narrow dependency-attribution corrections were sent as `E9D532EB` and
  `F0B17E7C`; no verdict changed.

## Independence

- At iteration 81.1, `git status --short --branch` showed the branch plus only
  the new node seed. At iteration 81.2, PREPARE printed
  `nothing to commit, working tree clean`; `MERGE_HEAD` was absent and
  `git log --merges main.collatz.g1..HEAD --oneline` printed nothing.
- `git merge-base HEAD main.collatz.g1` printed
  `b40581bb2e675df61fb426d9d386d31a85b0c12b`, unchanged from the reference
  recorded in the first PREPARE.
- `git cat-file -t 879fe71bb18eb0f708ab72ddedf2da16f55613b9`
  printed `commit`.
- Subject bytes were extracted by the path-scoped command
  `git archive 879fe71bb18eb0f708ab72ddedf2da16f55613b9 ... | tar -x`
  into `tmp/pin`; no subject was read from the mathematical working tree.
  The printed inventory contained only the authorized subject subtrees,
  verifier canon, and `math/lemmas.md`.
- The first radio metadata listing in both iterations showed zero unread and
  zero total messages. There are no inbox-arrival UUIDs. No inbox body or
  subscription feed was opened.
- The initial PREPARE found two seed-created automatic subscriptions
  (`269` to the parent's outbox and `270` to its public channel). Both were
  removed before any feed consumption. `fractal radio subs --json` then
  printed `[]`. The first 81.2 subscription check also printed `[]`, and the
  table remained empty through verdict filing.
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

## FIDELITY (a) Restatement

The pinned carrier note says, in relevant part:

> **Carrier.** The fence's THEOREM 1/(F) is THE carrier for this family's
> kill. Corollary 3 is the Π-subfamily specialization, not the family's
> carrier: the subsumption recorded on [the fence page] covers `W★` and the
> schedule family `𝒲` (`D ∈ Π`) … and those hypotheses fail on `M⁺`'s
> geometric members.

The pinned strata section then states:

> **(B1) The exact partition (unconditional, a dichotomy of the
> functional):** `𝒞 = 𝒞_fire ⊔ 𝒞_res` …
>
> This is the ONLY exact partition the fence supplies. The named cells below
> are overlapping SUFFICIENT subsets …; they do not partition `𝒞`.

For the exponential-height/positive-entropy cell it expressly withdraws the
old every-\(K\) CAP consequence and carries only an explicit memberwise
obstruction plus a corrected reach statement:

> every firing index [lies] in the window
> `(log₂(M·h_1 − 1), K_0(γ,h))`, `h_1 = H*_w(2)`, hence nonempty only if
> `M·h_1 < 2^{K_0} + 1` … the summary form
> `M < 2^{K_0}+1` is the `h_1 ≥ 1` relaxation of this.

The verification subject is only this surface weld: whether the carrier scope,
withdrawal, corrected window, conditional labels, and B1-only partition
discipline faithfully carry the pinned source surfaces. It does not assert or
re-prove the exclusion carrier's mathematical soundness.

## FIDELITY (b) Checklist

1. **`"almost all" quietly upgraded to "all";`** Not applicable. The surface
   does not infer a universal statement from an almost-everywhere statement.
2. **`induction that presupposes termination;`** Not applicable.
3. **`probabilistic or averaging heuristics presented as proofs;`** Not
   applicable to the transcription claim. Measured rows remain labeled as
   measurements or finite shadows.
4. **`circular use of a statement equivalent to Collatz;`** Not applicable.
   The exclusion law is carried conditionally rather than used to establish
   itself.
5. **`exceptional sets dropped from density arguments;`** Not applicable.
6. **`2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;`**
   Not applicable to the surface comparison.
7. **`finite verification (~2^71) cited as more than base-case coverage;`**
   Survived. The carrier note calls its finite degree table a shadow, and the
   strata text does not turn a finite census into a categorical fence.
8. **`convergence of a relaxed or averaged system standing in for the actual orbit.`**
   Not applicable.
9. **`Model-class transport instead of entailment`** — Not applicable. The
   subject compares explicit source and target sentences, not model classes.
10. **`Uniformity over an infinite family asserted from finitely many instances`**
    — Survived at the surface level. The note restricts the old subsumption to
    \(W^\star\) and \(D\in\Pi\), calls its finite table a shadow, and does not
    extend Corollary 3 to the geometric \(M^+\) schedules.
11. **`Consequence sentences are claim surfaces`** — Survived the direct
    attack. The old every-\(K\) consequence appears exactly once and is
    grammatically withdrawn; the corrected reach consequence carries its
    sharp \(h_1\)-dependent condition and separately labels
    \(M<2^{K_0}+1\) as a relaxation.
12. **`Sequence quantifiers carry inventory bounds in the claim text`** —
    Survived. The carrier inventory is explicitly \(W^\star\) plus
    \(D\in\Pi\); the geometric schedule is explicitly outside it. B1 is the
    only partition, and the remaining cells are expressly overlapping
    sufficient subsets.
13. **`Reproducibility notes are claims`** — Survived fresh reruns from the
    frozen bytes. The five target drivers printed, respectively,
    `CHECKS=52 FAILURES=0`, `CHECKS=118 FAILURES=0`,
    `CHECKS=15 FAILURES=0`, `CHECKS=25 FAILURES=0`, and
    `CHECKS=26 FAILURES=0`. The three quoted-source drivers printed
    `checks=76 mutations=6 failures=0`,
    `checks=25 mutations=2 failures=0`, and
    `checks=22 mutations=5 failures=0`, each followed by
    `ALL LEGS GREEN`.
14. **`Verdict words spelled in full`** — Satisfied in this report.
15. **`Certified-bracket functions fail loudly`** — Not applicable to the
    surface claim. The cited scripts' displayed sign decisions use exact
    integer or `Fraction` comparisons rather than cap-returned enclosures.
16. **`A harness leg with no failing input is decoration`** — Satisfied.
    `leg_fidelity_transcription.py` rejects five named mutations: broadening
    the carrier to all \(M^+\), changing “withdrawn” to “holds,” deleting
    \(\log_2(Mh_1-1)\), calling the named cells a partition, or deleting the
    candidate conditionality.

## FIDELITY (c) Weakest steps

1. The source's “Subsumption of the filed instance kills” names exactly
   \(W^\star\) and the schedule family \(\mathcal W\), every \(D\in\Pi\).
   The target repeats exactly those two classes and immediately supplies a
   geometric \(M^+\)-admissible schedule that violates \(\Pi\)'s
   eventual-unit-step condition. It therefore distinguishes the common
   carrier (F) from Corollary 3's narrower specialization.
2. The strata table does not silently preserve the source page's obsolete
   CAP sentence. It says “no categorical fence is claimed,” records the
   old every-\(K\) sentence only as the object being withdrawn, and then
   states the corrected finite window. The implication from the sharp
   nonemptiness condition to \(M<2^{K_0}+1\) uses only \(h_1\ge1\), so the
   latter is correctly weaker and is explicitly called a relaxation.
3. B1 is a tautological dichotomy of the nonnegative liminf:
   \(\liminf F=0\) versus \(\liminf F>0\). The target makes no claim that
   rows 1--5 refine this into disjoint cells; it says twice that the named
   sufficient subsets overlap and do not partition \(\mathcal C\).

## FIDELITY (d) Strongest attack

The strongest attack was a mutation-sensitive whole-surface comparison, not a
re-run of the author's carrier arithmetic. The verifier extracted the two
pages anew with a path-scoped `git archive`, checked the old source's exact
subsumption inventory against the target, counted the obsolete CAP formula's
occurrences and inspected its grammar, and required the exact sharp window,
relaxation label, B1 formula, overlap disclaimer, and candidate
conditionality. It then applied five adversarial text mutations to the same
predicates. All five mutations failed while the pinned bytes passed.

Thus the attempt to find a broadened scope, a live every-\(K\) assertion, an
unlabeled relaxation, a counterfeit partition, or an unconditional exclusion
failed. The preserved exact rerun is
`python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_fidelity_transcription.py --root .`.

## FIDELITY (e) Dependencies

Under the mission's binding surface-only reading, the fence, W3, THEOREM Q,
and the exclusion-law page are quotation or identification targets: the
verdict says that the pinned target faithfully labels and scopes what those
surfaces say, not that their mathematics is true. They are therefore not
load-bearing mathematical premises under part (e). The live ledger nevertheless
confirmed that the two ledger labels carried beside the note had not drifted:
L577 was `proved|1` and L260 was `proved|2`, with no stale mark.

For completeness, the alternative substantive reading is filed explicitly.
If the two “Explicit inhabitants” bullets are treated as new mathematical
assertions rather than source-identification sentences, they would consume the
batch-internal PROPW and THMQ surfaces. Both were refuted-as-stated earlier in
this report, so that enlarged reading would fail the batch-internal dependency
rule. The docket expressly excludes that enlarged reading by commissioning a
quotation-and-conditionality surface check.

## FIDELITY Verdict

**refutation-failed.** The pinned carrier note and strata section preserve the
narrow subsumption scope, withdraw rather than reassert the obsolete CAP
consequence, transcribe the corrected firing window and label its relaxation,
and reserve “partition” for B1 while calling the named cells overlapping
sufficient subsets. The underlying carrier's soundness was not adjudicated.

## THMACD (a) Restatement

On the pinned `deficit_correlation_closure` route, with
\(\Delta(w)=N-\operatorname{bitlength}(R_N(w))\), the filed package says:

> **THEOREM A (candidate proof; exhaustively machine-checked at N = 16
> and independently re-implemented at levels 4–15, all 32,760 words).**
> Conditioned on ANY event in the σ-algebra of the first r letters:
> \(P(\Delta\ge K)=2^{-K}\) EXACTLY for \(K\le N-r\), and for
> \(K>N-r\) the entire conditional mass is one atom per cylinder — the
> cylinder's own minimal lift.

It next says:

> **THEOREM C (rigidity; candidate proof).** Words with minimal lift
> \(<2^b\) correspond exactly to odd integers \(<2^b\) whose true orbits
> carry the grammar: post-horizon letters are orbit OUTPUTS, not design
> parameters.

Finally, THEOREM D says that, for its stated \(D\ge2\) scope, a periodic
design has residues obtained by truncating
\[
  x^\ast=\frac{c}{2^p-3^o},
\]
that its deficit is eventually periodic in the block count with capacity at
most \(\log_2 B_{\rm red}+2\), and that for the staircases
\((1^D0)^m\) this capacity is below the \(k=2\) demand \(2(D+1)\).
It expressly excludes \(D=1\) as the positive-cycle degeneracy. The same
surface also reports:

> Atom correlation of fixed-link grammars measured ≈ 0 (≤ 5% relative
> deviation over all level-21 cylinders).

The subject includes those labels and scope sentences and the complete
evidence pack. Two parts fall literally as filed: “ANY event” includes the
empty event, on which the displayed conditional probability is undefined;
and the unqualified five-percent empirical summary is contradicted by the
named driver's own level-21 table.

## THMACD (b) Checklist

1. **`"almost all" quietly upgraded to "all";`** Not applicable. No
   almost-everywhere premise is used.
2. **`induction that presupposes termination;`** Not applicable. The exact
   finite dictionary argument and rational-period argument do not induct on
   orbit termination.
3. **`probabilistic or averaging heuristics presented as proofs;`** Failure
   found on the adjacent evidence scope: the approximate atom-flatness
   measurement is summarized by a categorical five-percent parenthesis that
   its own full table violates. THEOREM A's positive-event part, by contrast,
   is an exact finite counting law rather than a heuristic.
4. **`circular use of a statement equivalent to Collatz;`** Survived this
   attack. The package uses finite cylinder identities and does not assume
   convergence of all positive orbits.
5. **`exceptional sets dropped from density arguments;`** Failure found in
   the literal event quantifier. The probability-zero event is not fenced out,
   even though conditional probability on it is undefined.
6. **`2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;`**
   Survived on the repaired positive-event reading. THEOREM C explicitly
   passes to the least nonnegative cylinder representative and its actual
   integer orbit; the disjoint verifier checked the realization, not merely a
   2-adic cardinality. The statement should nevertheless make the intended
   \(b\le N\) deficit regime explicit.
7. **`finite verification (~2^71) cited as more than base-case coverage;`**
   Failure found in a narrower form. The theorem's algebra is independently
   valid for every nonempty event, but the filed wording says the finite
   level checks establish “ANY event” and overlooks the empty-event boundary.
   The numerical atom claim likewise exceeds what the printed finite table
   supports.
8. **`convergence of a relaxed or averaged system standing in for the actual orbit.`**
   Not applicable to THEOREMS A/C/D. The atom paragraph is expressly a
   measurement, though its quantitative summary is false.
9. **`Model-class transport instead of entailment`** — Not applicable.
10. **`Uniformity over an infinite family asserted from finitely many instances`**
    — Survived for the algebraic positive-event and staircase laws, whose
    arguments are symbolic rather than extrapolations. The atom sentence
    fails already within its stated finite level, before any infinite-family
    issue arises.
11. **`Consequence sentences are claim surfaces`** — Failure found. “ANY
    event” and the five-percent parenthetical were attacked as independent
    surfaces rather than excused by the neighboring correct formulas.
12. **`Sequence quantifiers carry inventory bounds in the claim text`** —
    Failure found. THEOREM A omits the required nonempty/positive-probability
    inventory fence. THEOREM D does carry \(D\ge2\), and the \(D=1\)
    counterexample confirms that fence is load-bearing.
13. **`Reproducibility notes are claims`** — Failure found. All named drivers
    reran, but `atom_correlation.py` printed maximum relative deviations
    \(0.4207\) for G1@V=10, \(0.4338\) for G2@V=5, and \(2.1553\) for
    GW@V=5, contradicting the page's unqualified “≤ 5%” summary. The
    remaining outputs reproduced their advertised finite results.
14. **`Verdict words spelled in full`** — Satisfied in this report.
15. **`Certified-bracket functions fail loudly`** — Not applicable. The
    theorem checks use integers and rational arithmetic; no capped enclosure
    supplies a verdict.
16. **`A harness leg with no failing input is decoration`** — Satisfied.
    `leg_thmacd.py` names the empty event; the wrong-sign mutation on
    \(2^{24}-1\); the deleted \(D\ge2\) fence at \(D=1,m=2\); a
    \(2^{-K-1}\) tail mutation; and the G2@V=5 five-percent assertion.

## THMACD (c) Weakest steps

1. Fix \(N\ge r\) and a length-\(r\) prefix \(u\). The closed carry
   congruence gives its least residue \(R_r(u)\), and its length-\(N\)
   extensions have residues
   \[
     R_r(u)+t2^r,\qquad 0\le t<2^{N-r}.
   \]
   For \(0\le K\le N-r\), exactly \(2^{N-r-K}\) of these are below
   \(2^{N-K}\). Consequently every **nonempty** union \(E\) of \(r\)-prefix
   cylinders satisfies
   \[
     \Pr(\Delta\ge K\mid E)=2^{-K}.
   \]
   Above the boundary, a cylinder contributes either no residue or only its
   \(t=0\) residue. This proves the intended positive-event law. It does not
   define \(\Pr(\,\cdot\mid\varnothing)\): both numerator and denominator are
   zero.
2. In the intended \(b\le N\) regime, the map from a word to its least
   residue is a bijection, and no two distinct integers in
   \([0,2^b)\subset[0,2^N)\) are congruent modulo \(2^N\). Thus
   \[
     R_N(w)<2^b
       \quad\Longleftrightarrow\quad
     R_N(w)\text{ itself is an odd integer below }2^b
     \text{ whose first \(N\) orbit letters equal }w.
   \]
   This establishes the rigidity claim in the deficit regime without a
   2-adic-to-integer transport.
3. For \(u=1^D0\), one block acts affinely with
   \(p=D+1,\ o=D,\ c=3^D-2^D\), so uniqueness modulo \(2^{pm}\) gives
   \[
     R_{pm}(u^m)
       \equiv c(2^{D+1}-3^D)^{-1}\pmod {2^{pm}}.
   \]
   The reduced odd denominator makes its binary expansion eventually
   periodic. Direct modular inversion agreed with the carry dictionary in
   55 independently generated cases and checked the claimed capacity on
   2,816 blocks for \(2\le D\le12\). The excluded corner is exact:
   for \(D=1\), \(x^\ast=1\), \(R_{2m}=1\), and
   \(\Delta=2m-1\), so no bounded-capacity statement survives removal of
   the \(D\ge2\) fence.
4. The verifier's structurally disjoint leg enumerated words rather than
   seeds, computed residues from
   \(R_N=-C_N3^{-O_N}\pmod {2^N}\), exhausted all 32,760 odd words at
   levels 4--15, and exhausted all 255 nonempty unions of
   \(r=4\) cylinders at \(N=8\) (1,275 union-by-\(K\) checks, five
   \(K\) values per union). Its staircase path used rational modular
   inversion rather than triangular bit lifting. It also included
   \(2^N-1,2^N-3,2^N-5\) at \(N=24,32,40\).

## THMACD (d) Strongest attack

The strongest attack negated THEOREM A at its exact universal quantifier.
Take the event \(E=\varnothing\), which is an event in every
\(\sigma\)-algebra, including that generated by the first \(r\) letters.
Then
\[
  \Pr(\Delta\ge K\mid E)
   =\frac{\Pr(\{\Delta\ge K\}\cap E)}{\Pr(E)}
   =\frac00
\]
is undefined, whereas the filed theorem assigns it the real number
\(2^{-K}\). Neither the theorem block nor its same-section scope carries a
positive-probability fence. This is a direct counterexample to the words
“ANY event,” even though the theorem repairs immediately by replacing them
with “any event of positive probability.”

An independent attack also falsified the evidence summary. Using exact
`Fraction` arithmetic and regenerating the fixed-two-link G2@V=5 event
directly from all odd seeds below \(2^{21}\), the maximum relative deviation
over \(\beta=12,\ldots,21\) was
\[
  \frac{33303}{76777}> \frac1{20},
\]
at \(\beta=12\). The author driver freshly printed the same phenomenon
rounded as \(0.4338\). Thus “≤ 5% … over all level-21 cylinders” is not a
faithful summary of the evidence pack.

The preserved rerun is
`timeout 300 python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_thmacd.py --root .`.
Its output ends
`CHECKS=8 EXPECTED_FILED_DEFECTS=2 FAILURES=0`. The computation uses exact
integers and `Fraction`; its distinct enumeration direction and modular
primitives are stated in the script and in `harness/README.md`.

## THMACD (e) Dependencies

At verdict filing, the sanctioned parent-ledger read printed L577 and L578
as `proved|1`, but L600 and L601 as `proved|0`, with no stale marks. The page
expressly defines \(R_N\) through “the dictionary residue (L600),” says it
consumes L600's dictionary, and names L601 among its consumed rows. Thus the
package fails the dependency rule independently of the two direct
counterexamples: its load-bearing L600 dictionary source has not crossed the
required independent-verification rung in the live ledger. L601 is declared
in the route's consumed-row header but is not used in THEOREMS A/C/D and is
not counted as a load-bearing dependency here.

The page also labels the cited post-tape and whole-history results as open
candidate leads. Nothing in this verdict upgrades them, and none was used to
repair THEOREMS A/C/D. The exact live rows are preserved in
`harness/live_dependency_snapshot.txt`.

## THMACD Verdict

**refuted-as-stated.** The empty first-\(r\) event refutes THEOREM A's literal
“ANY event” quantifier; the level-21 G2@V=5 row refutes the unqualified
five-percent atom summary; and the live dependency check independently fails
at L600. The positive-probability conditional law, the intended
\(b\le N\) rigidity statement, and the explicitly \(D\ge2\) staircase law
survived the independent algebraic attacks. Those surviving repaired
statements do not rescue the pinned package. Dependency-attribution
correction radio: `E9D532EB`.

## S1-UNDERCUT (a) Restatement

This spare is the transcription lot on the pinned
`undercut_clearance_dictionary` lead. Its load-bearing conventions are:

- a \(K\)-local \(\Phi\)-anchor is pd and suffix-minimal through \(K\), with
  the L332 hypotheses \(h=a_p\ge2\), \(x_p\ge13\), and
  \(K\ge p+h-1\);
- for the containing run block,
  \(p=e_s-h\), \(h=\lceil Q_s/5\rceil\), and
  \(s_p=5h-Q_s\in\{0,1,2,3,4\}\);
- the first later anchor attaining \(Q_s\) is the repay \(k^\ast\), so the
  L336 EARLY case is empty on this more restricted terrain;
- with
  \[
    \beta=39-24\log_2 3,\qquad
    \delta_{13}=39-24\log_2(40/13)>0,
  \]
  the internal toll is at least \(\delta_{13}J_t\), not
  \(\beta J_t\), and \(J_t=0\) exactly when
  \(5D_t-4\le Q_t\le5D_t\);
- the pd-block dictionary is explicitly fenced to \(Q>0\) terrain, with
  exact score drop \(S(r)-S(r')=5J+s\), exact bank identity, and telescope.

The subject is fidelity of the \(\delta_{13}\), window, ceiling, and scope
conventions against the pinned L332/L334/L336 ledger statements, not a new
audit of those source claims.

## S1-UNDERCUT (b) Checklist

1. **`"almost all" quietly upgraded to "all";`** Not applicable.
2. **`induction that presupposes termination;`** Not applicable.
3. **`probabilistic or averaging heuristics presented as proofs;`** Not
   applicable. The audited formulas are exact identities or explicitly
   conditional inequalities.
4. **`circular use of a statement equivalent to Collatz;`** Survived. The
   page says explicitly that it neither bounds divergent-orbit resources nor
   closes L527.
5. **`exceptional sets dropped from density arguments;`** Not applicable.
6. **`2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;`**
   Not applicable to the transcription claim. Its sign mutation was tested
   against actual integer realization on the standing skeletons.
7. **`finite verification (~2^71) cited as more than base-case coverage;`**
   Survived. Battery counts are labeled machine checks; the displayed
   identities carry algebraic derivations.
8. **`convergence of a relaxed or averaged system standing in for the actual orbit.`**
   Not applicable.
9. **`Model-class transport instead of entailment`** — Not applicable.
10. **`Uniformity over an infinite family asserted from finitely many instances`**
    — Survived. The finite batteries are not offered as the proof of the
    universal identities.
11. **`Consequence sentences are claim surfaces`** — Survived the direct
    attack. The EARLY-empty conclusion carries all three L332 deep-window
    hypotheses, and the page expressly denies a global resource bound.
12. **`Sequence quantifiers carry inventory bounds in the claim text`** —
    Survived. The \(K\)-window endpoint, \(Q>0\) terrain, no-even-pd
    condition, and eventually-always interpretation are stated.
13. **`Reproducibility notes are claims`** — Survived. Fresh frozen-byte runs
    of `main.py`, `independent_converge_check.py`, and
    `pd_block_chain.py` printed the two promised PASS lines and the advertised
    counts: 1,719 sources, 1,145 undercuts, 2,377 pd pairs, and all named
    mutations firing.
14. **`Verdict words spelled in full`** — Satisfied in this report.
15. **`Certified-bracket functions fail loudly`** — Survived. The author
    output printed its rational bracket, while the independent verdict used
    the exact integer certificate
    \(40^{24}<13^{24}2^{39}\).
16. **`A harness leg with no failing input is decoration`** — Satisfied.
    `leg_s1_undercut.py` rejects replacing \(\delta_{13}\) by \(\beta\) at
    \(x=13,J=1\), lowering the \(x\)-threshold to 12, deleting the
    \(K\)-window or \(Q>0\) fences, reviving EARLY, and reversing the carry
    sign at \(2^{24}-1\).

## S1-UNDERCUT (c) Weakest steps

1. The pinned L332 row defines \(K\)-locality by comparison with every pd
   point in \([p,K]\) and states precisely
   \(h\ge2,\ x_p\ge13,\ K\ge p+h-1\). The target repeats all three
   hypotheses twice. L334 defines \(L=k^\ast-p\); L336's trichotomy uses
   the same repay \(k^\ast\) and exactly the inequalities
   \(p'<k^\ast,\ p'=k^\ast,\ p'>k^\ast\). No endpoint direction changed.
2. At the extremal permitted \(x=13\), the bridge correction is
   \(24\log_2(40/39)\). Hence
   \[
     \beta-24\log_2(40/39)
      =39-24\log_2(40/13)=\delta_{13}.
   \]
   Positivity is the exact integer inequality
   \[
     40^{24}
       =281474976710656000000000000000000000000
       <298407879296195459704416306334760173568
       =13^{24}2^{39}.
   \]
   This confirms both the constant and the page's warning that \(\beta\)
   itself is too large.
3. For \(1\le Q\le5D\), set \(h=\lceil Q/5\rceil\),
   \(s=5h-Q\), and \(J=D-h\). Then
   \(0\le s\le4\), \(J\ge0\), and
   \[
     5D-Q=5J+s,\qquad
     J=0\Longleftrightarrow 5D-4\le Q\le5D.
   \]
   The independent leg exhausted all 10,400 such pairs with
   \(1\le D\le64\). This also confirms that the positive-demand fence is
   essential to the chosen ceiling convention.

## S1-UNDERCUT (d) Strongest attack

The strongest surface attack independently extracted the lead and only the
three pinned ledger rows, normalized their typography, and tried six
load-bearing mutations. In particular, replacing the filed toll by
\(\beta J\) fails exactly at the stated extremal point: the positive bridge
correction makes the true change strictly smaller than \(\beta J\).
Deleting \(Q>0\) also destroys the last-pd ceiling dictionary in the
zero-demand terrain identified by the page.

No mutation was present in the pinned bytes. The structurally disjoint
verifier uses source/target predicates and symbolic integer arithmetic,
rather than the author's orbit/block census. Its exact rerun is
`timeout 180 python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_s1_undercut.py --root .`;
the output ends `CHECKS=4 MUTATIONS=6 FAILURES=0`.

## S1-UNDERCUT (e) Dependencies

The live parent ledger at filing printed L332, L334, L379, L577, L578,
L579, and L683 as `proved|1`, and L336 as `proved|0`, with no stale marks.
L336 is the transcription target for the window names, not a mathematical
premise: the lead re-states the trichotomy and derives the EARLY exclusion on
its narrower terrain. The page likewise says the bank and attainment
identities are re-derived rather than imported from L578/L579. No
batch-internal failed row is used.

## S1-UNDERCUT Verdict

**refutation-failed.** The pinned lead faithfully preserves the cited
L332/L334/L336 window directions and hypotheses, uses the correct
\(\delta_{13}\) toll rather than \(\beta\), retains the saturated-window and
positive-demand fences, and reproduced its evidence claims.

## S2-L614 (a) Restatement

L614 defines the infinite word
\[
  w=1^{d_0}0\,1^{d_1}0\,1^{d_2}0\cdots
\]
either by \(d_{i+1}=d_i+1,\ d_0\ge4\), or by
\(d_{i+1}=\lceil3d_i/2\rceil,\ d_0\ge18\). Clauses (a)--(d) assert that
every anchor is pd, \(Q_i=3d_{i+1}-2\), H1 holds in the TENDING form,
DIV\(^*\) holds, and
\[
  2^{d_{i+1}+1}<3^{d_i},
\]
so every realized hop has \(m_{i+1}>m_i\). Clause (e) states:

> For every \(W\ge1\) and every bank floor \(M\) there is a positive
> integer whose orbit realizes the first \(W\) blocks of \(w\) with
> \(m_0>M\).

COROLLARY 1 then claims that no instrument using the enumerated positional
displays together with the **global** predicates DIV\(^*\) and H1 can force
even one low-bank landing. Its proof says:

> Take (e)'s realization of the first \(W\ge i_0+1\) blocks … every
> finite-window input consumed is true of it, and the tail inputs are true
> of \(w\) itself.

COROLLARY 2 uses that no-go to eliminate the infinite-tail branch for
bank-level conclusions. The same card states that whether the unique 2-adic
seed \(\nu(w)\) is a nonnegative integer is open.

## S2-L614 (b) Checklist

1. **`"almost all" quietly upgraded to "all";`** Not applicable.
2. **`induction that presupposes termination;`** Not applicable.
3. **`probabilistic or averaging heuristics presented as proofs;`** Not
   applicable.
4. **`circular use of a statement equivalent to Collatz;`** Failure found.
   The missing full positive-integer realization is exactly the card's open
   integrality/TIF\(^*\) question. It cannot be supplied tacitly while
   proving the corollaries.
5. **`exceptional sets dropped from density arguments;`** Not applicable.
6. **`2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;`**
   Failure found. Clauses (a)--(d) are properties of an infinite parity word,
   while (e) supplies a different positive integer for each finite prefix.
   No positive integer carrying the whole word is exhibited.
7. **`finite verification (~2^71) cited as more than base-case coverage;`**
   Failure found in the proof, not in the driver's label: arbitrarily long
   finite realizations do not establish a single global integer realization.
8. **`convergence of a relaxed or averaged system standing in for the actual orbit.`**
   Not applicable.
9. **`Model-class transport instead of entailment`** — Failure found. The
   proof combines the finite-window properties of one object with the tail
   predicates of another. It does not produce a model satisfying their
   conjunction, so the advertised non-entailment does not follow.
10. **`Uniformity over an infinite family asserted from finitely many instances`**
    — Failure found at the quantifier bridge:
    \(\forall W\,\forall M\,\exists n_{W,M}\) is used as though it gave one
    \(n\) realizing every \(W\).
11. **`Consequence sentences are claim surfaces`** — Failure found.
    COROLLARY 1 and hence COROLLARY 2 have an unproved load-bearing step,
    even though clauses (a)--(e) individually survived.
12. **`Sequence quantifiers carry inventory bounds in the claim text`** —
    The finite \(W\) inventory in (e) is clear, but that very fence is lost
    when the corollary imports infinite-tail predicates. Failure found.
13. **`Reproducibility notes are claims`** — Survived as a finite claim.
    The frozen `evidence/main.py` freshly printed five `ALL TRUE` cases,
    all six controls, and `RESULT PASS`. The evidence page itself concedes
    that this proves only finite seams.
14. **`Verdict words spelled in full`** — Satisfied in this report.
15. **`Certified-bracket functions fail loudly`** — Not applicable; exact
    integer comparisons supply the thresholds.
16. **`A harness leg with no failing input is decoration`** — Satisfied.
    `leg_s2_l614.py` rejects the \(\forall W\exists n\) to
    \(\exists n\forall W\) exchange, \(d_0=3\) on the linear ray,
    \(d_0=17\) on the variant, and the wrong carry sign at \(2^{24}-1\).

## S2-L614 (c) Weakest steps

1. The finite word algebra is sound. The independent symbolic route checked
   95 linear and 23 variant hops: the anchor scores strictly decrease,
   \(Q_i=3d_{i+1}-2\le5d_i\), the score telescope holds, and
   \(2^{d_{i+1}+1}<3^{d_i}\). The boundary failures are exact:
   \(d_0=3\) fails on the linear ray and \(d_0=17\) fails on the variant.
2. Clause (e) also has the quantifiers it claims. A length-\(L\) parity
   cylinder is one residue class modulo \(2^L\), so it contains positive
   representatives above every floor. This establishes
   \[
     \forall W\,\forall M\,\exists n_{W,M}:
       n_{W,M}\text{ realizes the first \(W\) blocks}.
   \]
   It says nothing about the actual parity tail of \(n_{W,M}\).
3. COROLLARY 1 needs one object on which both types of premise hold:
   finite banks belong to an actual positive-integer orbit, while DIV\(^*\)
   and H1 quantify over its full parity tail. What the proof supplies is
   \[
     n_{W,M}\text{ has the finite banks},\qquad
     w\text{ has DIV}^\ast\text{ and H1}.
   \]
   Its own sentence “the tail inputs are true of \(w\) itself” exposes the
   splice. The missing assertion that one positive integer realizes all of
   \(w\) is precisely \(\nu(w)\in\mathbb Z_{\ge0}\), which the card calls
   open.

## S2-L614 (d) Strongest attack

The disjoint carry-congruence leg made the model splice concrete. For the
linear \(d_0=4\) word, the first four blocks have length \(L=26\). The two
lifts of its inverse-cylinder residue modulo \(2^{27}\) share those first
26 letters and have opposite next letters. Selecting the wrong-next-letter
lift and adding an even multiple of \(2^{26}\) produced
\[
  n=1000000000000000000000109201647>10^{30},
\]
which realizes all four blocks yet leaves \(w\) immediately at letter 27.
Thus “above every floor” does not repair the absent tail. The same split
occurs at every finite cylinder.

This does not disprove the possibility that some other theorem could
formalize a no-go; it shows that the displayed proof does not establish the
filed corollaries. A load-bearing step is missing, and supplying it would
resolve the integrality question the card expressly leaves open. The
preserved rerun is
`timeout 180 python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_s2_l614.py --root .`;
it ends `CHECKS=4 EXPECTED_PROOF_GAPS=1 FAILURES=0`.

## S2-L614 (e) Dependencies

The live parent ledger printed L30, L34, L326, L379, L577, and L578 as
`proved|1`; L600, L601, and L614 remained `proved|0`, without stale marks.
L600 THEOREM 2 is load-bearing in (e), and L601 supplies both global tail
predicates and the integrality interpretation used in the corollaries.
Their live status therefore independently blocks the claimed package under
the dependency rule. The exact rows are preserved in
`harness/live_dependency_snapshot.txt`.

## S2-L614 Verdict

**refuted-as-stated.** Clauses (a)--(e) survived their local algebraic and
finite-cylinder checks, but COROLLARY 1 splices a finite positive-integer
realizer with the global tail of a different object. The missing
\(\exists n\,\forall W\) bridge is exactly the open integrality question;
COROLLARY 2 therefore does not follow either. Finding radio UUID:
`0D5F2251`.

## S3-POSTTAPE (a) Restatement

LEMMA S states that for every \(m\ge5\), \(9\) generates the subgroup
\(\{u:u\equiv1\pmod8\}\subset(\mathbb Z/2^m\mathbb Z)^\times\), so there
is a unique odd \(j\bmod 2^{m-3}\) with
\(9^j\equiv-7\pmod{2^m}\), and
\[
  v_2(9^q+7)=3+v_2(q-j)
\]
whenever \(v_2(q-j)\le m-4\).

THEOREM W takes
\[
  D=\left\lceil\frac{V+7}{3}\right\rceil,\qquad
  q\equiv u^\ast+2^D\pmod{2^{D+1}},\qquad
  n=2^{2q}-1,
\]
and asserts W1--W6: the initial depth-\(2q\) anchor is the first pd anchor;
there is no intervening anchor before clock \(2q+3\); the anchor there has
depth exactly \(D\); \(Q_{p_0}\ge3D-6>V\); every other pd anchor is
post-tape; and the second pd anchor has depth at least \(D\). It expressly
does **not** control \(Q_{p_1}\).

COROLLARY C is conditional on the stated no-hijack event. Its executed
instance claims that \(q=1183\), \(n=2^{2366}-1\), realizes
\((1^3 0)^3\) post-tape and has designed anchors at clocks
2369, 2373, and 2377 with depths \(3,3,3\), pd statuses all true, and
clearances \(7,7,0\); hence exactly two post-tape anchors comply at \(V=1\).

## S3-POSTTAPE (b) Checklist

1. **`"almost all" quietly upgraded to "all";`** Not applicable.
2. **`induction that presupposes termination;`** Survived. The induction is
   on a modular exponent bit or a finite certificate, not on Collatz
   termination.
3. **`probabilistic or averaging heuristics presented as proofs;`** Not
   applicable.
4. **`circular use of a statement equivalent to Collatz;`** Survived. The
   theorem makes no divergence or H1 assertion and leaves the second-link
   pivot open.
5. **`exceptional sets dropped from density arguments;`** Not applicable.
6. **`2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;`**
   Survived the direct mathematical attack. The \(q\)-progression consists
   of positive integers and the executed witness was checked on its actual
   compressed integer orbit.
7. **`finite verification (~2^71) cited as more than base-case coverage;`**
   Survived. The finite evidence is labeled executed evidence; Lemma S and
   Theorem W have symbolic proofs.
8. **`convergence of a relaxed or averaged system standing in for the actual orbit.`**
   Not applicable.
9. **`Model-class transport instead of entailment`** — Survived. COROLLARY C
   keeps its no-hijack event as an explicit hypothesis and the \(q=1183\)
   row verifies it on an actual orbit.
10. **`Uniformity over an infinite family asserted from finitely many instances`**
    — Survived mathematically: the \(q\)-progression follows from the uniform
    2-adic valuation identity, not extrapolation from the listed \(V\)'s.
11. **`Consequence sentences are claim surfaces`** — Survived. W4--W6 and
    the constructed \(k=2\) consequence were attacked separately. The page
    explicitly denies a general-\(V\) witness.
12. **`Sequence quantifiers carry inventory bounds in the claim text`** —
    Survived. “First link,” “every other pd anchor,” and the conditional
    \(m\)-block inventory are fenced; no-hijack is not dropped.
13. **`Reproducibility notes are claims`** — Survived. The frozen author
    driver freshly printed every named family member, mutation, witness row,
    and `THEOREM W DRIVER PASS`.
14. **`Verdict words spelled in full`** — Satisfied in this report.
15. **`Certified-bracket functions fail loudly`** — Not applicable. Large
    members use modular exponentiation and exact valuations.
16. **`A harness leg with no failing input is decoration`** — Satisfied.
    `leg_s3_posttape.py` rejects the floor-for-ceiling mutation at \(V=4\),
    even \(q=2\), deletion of no-hijack, and the wrong carry sign at
    \(2^{24}-1\).

## S3-POSTTAPE (c) Weakest steps

1. The group of units congruent to 1 modulo 8 has \(2^{m-3}\) elements.
   The standard LTE computation gives
   \(\operatorname{ord}_{2^m}(9)=2^{m-3}\), so \(9\) generates it.
   Since \(-7\equiv1\pmod8\), its logarithm is unique; reduction modulo 16
   makes that exponent odd. If
   \(v_2(q-j)\le m-4\), the error in the congruence
   \(9^j\equiv-7\pmod{2^m}\) has strictly larger valuation than
   \(9^j(9^{q-j}-1)\), so LTE yields the displayed equality without
   cancellation. Independent exponent-bit lifting reproduced
   \(u^\ast\equiv599\pmod{2^{16}}\) and 4,481 such valuation cases.
2. For the Mersenne seed, the first \(2q\) steps are one maximal odd run.
   At its exit \(x_{2q}=9^q-1\), odd \(q\) gives valuation 3, so exactly
   three even steps precede
   \(y=(9^q-1)/8\). Lemma S gives \(v_2(y+1)=D\). Rebased from the first
   exit, that anchor contributes \(3D-6>V\) to \(Q_{p_0}\). The
   next-pd identity and the three-step lower bound then give
   \(3\delta_1=Q_{p_0}+2\tau_0\ge3D\).
3. For \(q=1183\), an anchor-to-anchor traversal used
   \[
     x_{\rm exit}=3^d\frac{x+1}{2^d}-1
   \]
   followed by division by the full even gap. Across 4,779 anchors it
   independently recovered the three claimed rows
   \((2369,3,\mathrm{pd},7)\),
   \((2373,3,\mathrm{pd},7)\), and
   \((2377,3,\mathrm{pd},0)\).

## S3-POSTTAPE (d) Strongest attack

The strongest mathematical attack targeted three places where a fence could
silently disappear: cancellation in Lemma S, the three-even prelude in W2,
and the no-hijack condition in COROLLARY C. The verifier constructed the
2-adic logarithm by unique bit lifts rather than the author's scan, used
modular valuations for the family, and traversed only maximal-run anchors
rather than replaying every shortcut step. All three attacks failed. In
particular, even \(q\) immediately changes the prelude valuation, and
removing no-hijack is not licensed anywhere on the page.

The exact rerun is
`timeout 300 python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_s3_posttape.py --root .`;
its output ends `CHECKS=4 MUTATIONS=4 FAILURES=0`.

## S3-POSTTAPE (e) Dependencies

At filing, L30, L34, L379, L577, and L578 printed `proved|1`, while L600
printed `proved|0`, with no stale marks. L600 is load-bearing:
its THEOREM 1 supplies the post-tape realization used by COROLLARY C, and
its tape dictionary is part of the setting. Under the mandatory dependency
rule, that citation fails this audit outright even though the local
mathematics survived. Exact rows are in
`harness/live_dependency_snapshot.txt`. L601 was included in the broad live
snapshot but is not a dependency of this row.

## S3-POSTTAPE Verdict

**refuted-as-stated.** Lemma S, W1--W6, the conditional no-hijack chain,
and the constructed \(q=1183\) witness survived fresh disjoint attacks, but
the filed package consumes the live author-only L600 row. Its
mandatory dependency check therefore fails. Finding radio UUID:
`B8D04648`; dependency-attribution correction UUID: `F0B17E7C`.

## S4-CLEARWALL (a) Restatement

LEMMA 1 says that for every odd \(3\)-adic unit \(z\), exactly two
exponents \(e\in\{2,\ldots,7\}\) give
\[
  z^-=\frac{2^e z-1}{3}
\]
as a positive odd \(3\)-adic unit with \(T^e(z^-)=z\); moreover
\(v_2(z^-+1)=1\). LEMMA 2 iterates those blocks. If their total length is
\(s_J\), then
\[
  n_J<\frac{2^{s_J}y}{3^J},
\]
so \(3^J>y\) implies \(\operatorname{bitlength}(n_J)\le s_J\), while the
entire suffix at \(y\) is unchanged.

The restricted wall theorem states that for every \(V,W,L,A\) there is a
terminating positive seed with \(L+3\) consecutive late pd anchors,
supporting all listed finite CG clauses and gauge \(>W\), while every tape
digit across that block is zero. Its corollary is explicitly restricted to
finite demands supported on **one late consecutive block**. The BANK note
adds that on the \(g=1,\ d_{i+1}=d_i+1\) schedule the banks strictly rise
and can start above any fixed floor. Its cheaper completion is explicitly
marked pre-tape and not a post-tape substitute.

## S4-CLEARWALL (b) Checklist

1. **`"almost all" quietly upgraded to "all";`** Not applicable.
2. **`induction that presupposes termination;`** Survived. The backward
   construction is finite, and termination is built by an exact completion.
3. **`probabilistic or averaging heuristics presented as proofs;`** Not
   applicable.
4. **`circular use of a statement equivalent to Collatz;`** Survived. Every
   wall witness terminates, and the page disclaims progress on L527.
5. **`exceptional sets dropped from density arguments;`** Survived. The
   depth-one prelude is exhibited as the obstruction to unrestricted scope,
   not discarded.
6. **`2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;`**
   Survived locally. The reverse blocks, completions, and tape bits are all
   checked on positive integer orbits.
7. **`finite verification (~2^71) cited as more than base-case coverage;`**
   Survived. The two large examples are evidence; the universal mechanism is
   the modular/backward construction.
8. **`convergence of a relaxed or averaged system standing in for the actual orbit.`**
   Not applicable.
9. **`Model-class transport instead of entailment`** — Survived. The same
   transplanted integer carries both the suffix data and the exhausted tape.
10. **`Uniformity over an infinite family asserted from finitely many instances`**
    — Survived the symbolic attack. The mod-9 partition and schedule
    inequalities are uniform; constants do not come from the two examples.
11. **`Consequence sentences are claim surfaces`** — Survived. The
    block-supported corollary and BANK addendum were attacked separately;
    neither claims whole-history cofinality or post-tape support from the
    cheap completion.
12. **`Sequence quantifiers carry inventory bounds in the claim text`** —
    Survived. “One late consecutive block” is repeated and called
    load-bearing; the unrestricted form is expressly left open.
13. **`Reproducibility notes are claims`** — Survived. Fresh author runs
    printed `CLEARANCE-CONDITIONED WALL EVIDENCE PASS` with zero failures
    and `CHECKS=13 FAILURES=0` for the BANK leg.
14. **`Verdict words spelled in full`** — Satisfied in this report.
15. **`Certified-bracket functions fail loudly`** — Not applicable. All
    verdict-bearing comparisons are exact integers or `Fraction`.
16. **`A harness leg with no failing input is decoration`** — Satisfied.
    `leg_s4_clearwall.py` rejects the strict-score claim at \(d_0=2\),
    deletion of block support, use of the cheap completion as post-tape, and
    the wrong carry sign at \(2^{24}-1\).

## S4-CLEARWALL (c) Weakest steps

1. For a unit class \(z\bmod9\), integrality selects exponents of one parity.
   Among its three candidates, exactly one makes \(3\mid z^-\), leaving the
   two displayed exponents. Also
   \[
     z^-+1=2\frac{2^{e-1}z+1}{3},
   \]
   with the quotient odd, proving depth exactly one. The independent
   smallest-exponent census checked 3,334 reverse blocks and recovered the
   exact six-class table.
2. Each reverse step gives \(z^-<2^ez/3\); multiplication proves Lemma 2.
   Once \(3^J>y\), positivity gives \(n_J<2^{s_J}\), hence tape exhaustion.
   Because the new prefix lands exactly at \(y\), all future-defined
   quantities agree after the uniform clock shift.
3. For the schedule
   \(d_{i+1}=\min\{d:3^{d_i}\le2^d\}\), one has
   \(d_{i+1}<d_i\log_2 3+1\); therefore
   \(3d_{i+1}-5d_i-2<1-(5-3\log_2 3)d_i<0\) for \(d_i\ge5\).
   The gauge block map
   \[
     H_d(u)=\frac{3^d}{2^{d+1}}(u+1)-\frac12
   \]
   strictly increases \(u\) for \(d\ge2\). Exact symbolic checks covered
   252 schedule blocks; a brute-force discrete logarithm independently
   completed \(1^4 0\,1^5 0\) with \(E=8828\) and reproduced the bank-bit
   rise \(8821<8822\).

## S4-CLEARWALL (d) Strongest attack

The strongest attack tried to remove each scope device that could be hiding
the conclusion. The \(Q>V\) theorem remained valid on the symbolic
near-critical schedules; the reverse construction really did exhaust the
tape; and the BANK completion really did terminate. But the unrestricted
reading failed exactly as the page warns: every reverse prelude block has
depth one, so its pd members cannot meet high clearance thresholds. The
cheap \(3^O\)-completion likewise leaves the designed word pre-tape. Thus
neither device broadens the theorem beyond its filed block-supported scope.

The verifier route—small exhaustive reverse blocks, symbolic rational gauge,
and brute-force rather than BSGS completion—is structurally disjoint from
the author's two whole-orbit constructions. Rerun:
`timeout 300 python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_s4_clearwall.py --root .`;
output: `CHECKS=5 MUTATIONS=4 FAILURES=0`.

## S4-CLEARWALL (e) Dependencies

The live ledger printed L379, L577, and L578 as `proved|1`, while L600 and
L601 remained `proved|0`, without stale marks. The page expressly consumes
L600's inverse-cylinder dictionary and L601's gauge/tail statement; these
are load-bearing in the theorem and its “one tail” fence. The dependency
contract therefore fails outright despite the local construction surviving.

## S4-CLEARWALL Verdict

**refuted-as-stated.** The restricted theorem, its two lemmas, the
block-support limitation, and the BANK note survived independent
mathematical attacks and fresh evidence reruns. The package nevertheless
fails mandatory dependency part (e) at L600/L601. Finding radio UUID:
`D4A9E948`.

## S5-WELDESCAPE (a) Restatement

This spare is PROPOSITION \(\Delta\) only. For \(N\ge1\), it considers all
\(2^{N-1}\) length-\(N\) parity words with \(w_0=1\). The filed dictionary
map sends them bijectively to the odd residues \(R_N\bmod2^N\). With
\[
  \Delta(w)=N-\operatorname{bitlength}(R_N(w)),
\]
it claims, for \(0\le K\le N-1\),
\[
  \#\{w:\Delta(w)\ge K\}
    =\#\{R<2^{N-K}:R\text{ odd}\}
    =2^{N-1-K}.
\]
Thus \(\Pr(\Delta\ge K)=2^{-K}\) exactly. The surrounding consequence is
carefully marginal-only: it says nothing about the conditional law given a
grammar shape.

## S5-WELDESCAPE (b) Checklist

1. **`"almost all" quietly upgraded to "all";`** Not applicable; the
   finite family is exhaustive.
2. **`induction that presupposes termination;`** Not applicable.
3. **`probabilistic or averaging heuristics presented as proofs;`** Survived.
   The probability is normalized exact counting.
4. **`circular use of a statement equivalent to Collatz;`** Not applicable.
5. **`exceptional sets dropped from density arguments;`** Survived. The
   sample space is precisely the \(w_0=1\) family.
6. **`2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;`**
   Survived mathematically. The finite bijection is checked against actual
   odd integer residues, with no infinite-orbit conclusion.
7. **`finite verification (~2^71) cited as more than base-case coverage;`**
   Survived locally. The formula follows from the finite bijection and an
   elementary count, not extrapolation from \(N=12,14\).
8. **`convergence of a relaxed or averaged system standing in for the actual orbit.`**
   Not applicable.
9. **`Model-class transport instead of entailment`** — Not applicable.
10. **`Uniformity over an infinite family asserted from finitely many instances`**
    — Survived. The proof is uniform in \(N,K\).
11. **`Consequence sentences are claim surfaces`** — Survived. The
    marginal-only consequence and the conditioned-family reconciliation were
    checked separately; no conditional grammar law is asserted.
12. **`Sequence quantifiers carry inventory bounds in the claim text`** —
    Survived. The range \(0\le K\le N-1\) is explicit and load-bearing.
13. **`Reproducibility notes are claims`** — Survived. The frozen driver
    freshly reproduced the \(N=12,14\) bijections, exact tails, conditioned
    histograms, and final PASS line.
14. **`Verdict words spelled in full`** — Satisfied in this report.
15. **`Certified-bracket functions fail loudly`** — Not applicable.
16. **`A harness leg with no failing input is decoration`** — Satisfied.
    `leg_s5_propdelta.py` rejects \(K=N\) at \(N=8\), inclusion of even
    residues, promotion to a conditional grammar law, and the wrong carry
    sign at \(2^{24}-1\).

## S5-WELDESCAPE (c) Weakest steps

1. Enumerate odd residues \(R\in[0,2^N)\) rather than words. The first
   \(N\) shortcut parities give a word beginning in 1. Distinct residues
   cannot give the same word because the inverse cylinder congruence has a
   unique solution modulo \(2^N\). Equal finite cardinalities then give the
   bijection.
2. The condition \(\Delta\ge K\) is exactly
   \(\operatorname{bitlength}(R)\le N-K\), equivalently
   \(R<2^{N-K}\). There are exactly \(2^{N-1-K}\) positive odd integers
   below that power of two. The endpoint \(K=N-1\) leaves only \(R=1\);
   extending to \(K=N\) would leave none and is correctly excluded.
3. The disjoint verifier generated orbit words from every odd residue at
   levels 1--18, inverted each by the carry formula, and checked all 171
   tail equalities. Conditioning additionally on the last word letter
   produced 25 deviations across 40 checks, confirming rather than erasing
   the stated sample-space distinction.

## S5-WELDESCAPE (d) Strongest attack

The strongest attack reversed the author's enumeration direction. Instead
of enumerating words and computing residues, the verifier enumerated every
odd residue, ran the actual shortcut map for \(N\) letters, rejected any
word collision, and then reconstructed the residue by the closed carry
congruence. It separately tried both boundary mutations: adding even
residues doubles the sample space, while extending the displayed formula to
\(K=N\) predicts a nonintegral count and contradicts the empty set.

Both mutations failed and the pinned proposition survived. Exact rerun:
`timeout 300 python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_s5_propdelta.py --root .`;
output: `CHECKS=3 MUTATIONS=4 FAILURES=0`.

## S5-WELDESCAPE (e) Dependencies

At verdict filing L600 remained `proved|0`, with no stale mark. The filed
proof expressly cites L600's unique finite dictionary residue and says the
bijection is “cited not re-proved.” That assertion is load-bearing, so the
mandatory dependency rule fails outright even though the independent
reverse-direction argument verified the mathematical proposition.

## S5-WELDESCAPE Verdict

**refuted-as-stated.** PROPOSITION \(\Delta\) itself survived every direct
attack, including all boundary and sample-space checks. Its filed proof,
however, consumes the live author-only L600 dictionary row, so part (e)
fails. Finding radio UUID: `F760C756`.

## Batch ordering

The rows were adjudicated in the binding order C0CHAIN, PROPW, PSILOCK, THMQ,
FIDELITY, THMACD.
No passing batch-internal citation was used to rescue an earlier row; the
Ψ-description row's finite-scale warrant was judged in C0CHAIN, while W3's
residual witness was judged separately in PROPW. PSILOCK and THMQ do not rely
on a preceding row's verdict. FIDELITY was judged under the commissioned
surface-only reading; THMACD was then given the required fresh adversarial
cycle. All live-ledger readings were made from the parent branch's committed
bytes, not by merge.

The six-row core docket is discharged. Spares
**undercut_clearance_dictionary (s1)**, **L614 (s2)**, and
**post_tape_entry_theorem (s3)**, and
**clearance_conditioned_wall (s4)** were then discharged in order. The
final spare, **whole_history_weld_escape — Proposition Δ (s5)**, was then
discharged. No docket row or spare remains unadjudicated. The priority-7
report-ready signal is UUID `C877F812`.
