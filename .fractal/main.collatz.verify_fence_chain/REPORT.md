# Independent adversarial verification report: fence chain docket #5

**Vehicle:** `main.collatz.verify_fence_chain` (non-author verify steward)  
**Verifier branch:** `main.collatz.verify_fence_chain`  
**Author/commissioner branch:** `main.collatz`  
**Freeze:** `e6870cdc2986eeecde8f1314de3e7c2674313b85`  
**Research outcome label:** **Disproved**  
**Verification order:** lot 2 first, because the pinned lot-1 exclusion cites
lot 2's Corollary 3; then lot 1.  
**Lot-2 verdict:** **refuted-as-stated**. This is a whole-page verdict. It does
not say that the core height-complexity exclusion is false: that core survived
the attacks below, but two mathematical claim surfaces, multiple
reproducibility claims, and one rung-label surface of the frozen page did not.
**Lot-1 verdict:** **refuted-as-stated**. The schedule-family theorem's
mathematics survived the attacks below; the frozen evidence leg nevertheless
accepts a bounded schedule while claiming to test unboundedness and H1
divergence, and its proof pointer names a nonexistent frozen file. Thus this is
an evidence/reproducibility refutation of the pinned lot, not a counterexample
to the analytic family theorem.

All frozen material was read from the committed bytes at the freeze, not from a
working tree. The rooted frozen surfaces read were:

- `math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/_index.md`;
- its complete code tree
  `math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/`;
- the schedule-family section of
  `math/spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/_index.md`;
- its evidence leg
  `math/spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/evidence/family_certificate.py`
  and evidence card;
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index.md`;
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/_index.md`;
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/_index.md`;
- `math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/_index.md`;
- `math/g1_tower/L601_tape_infinitude_form/_index.md`;
- `math/g1_tower/L614_supply_side_positional_saturation/_index.md`;
- the cited-row context in `math/lemmas.md` at the freeze.

The sole live surface was the dependency ledger
`math/lemmas.md`, read without a merge as
`git show main.collatz:math/lemmas.md`; the final read resolved
`main.collatz` to `5b452fa9fb5e61463189df82519fdd0ab2ec0603`.
The verifier harnesses are
`.fractal/main.collatz.verify_fence_chain/harness/lot2/verify_lot2.py` and
`.fractal/main.collatz.verify_fence_chain/harness/lot2/mutation_teeth.py`,
and `.fractal/main.collatz.verify_fence_chain/harness/lot1/verify_lot1.py`
and `.fractal/main.collatz.verify_fence_chain/harness/lot1/mutation_teeth.py`.

## Lot 2 — (a) Restatement

### Coordinates, height, and universal ceiling

The frozen page works with the shortcut Collatz map
\[
T(x)=\begin{cases}(3x+1)/2,&x\ \text{odd},\\x/2,&x\ \text{even}.\end{cases}
\]
For every infinite binary word \(w=(\omega_0,\omega_1,\ldots)\) and every
\(N\geq0\), it defines
\[
O_N=\sum_{k<N}\omega_k,\quad P_N=\frac{3^{O_N}}{2^N},\quad
C_{N+1}=3^{\omega_N}C_N+\omega_N2^N,\quad
S_N=\frac{C_N}{3^{O_N}},
\]
with \(C_0=0\), and
\[
H_w(N)=P_N(1+S_N)=\frac{3^{O_N}+C_N}{2^N},\qquad
H_w^*(N)=\max_{0\leq m\leq N}H_w(m).
\]
If a nonnegative integer \(M\) realizes \(w\), then
\(T^N(M)=P_N(M+S_N)\). The inherited positional predicate is
\(\mathrm{DIV}^*(w)\iff H_w(N)\to\infty\); \(H1\) is the inherited
present-dominated-depth predicate. The constants are
\(\lambda=\log_2(3/2)\) and \(\kappa=1/\lambda\).

**Lemma 1**, labelled *Proved (own chain), tier 0*, says that for every word
and every \(N\),
\[
H_w(N)+1\leq 2(3/2)^N,
\]
or equivalently \(3^{O_N}+C_N+2^N\leq2\cdot3^N\). The all-one word attains
equality. The proof uses \(U_N=H_w(N)+1\): a one multiplies \(U\) by \(3/2\),
whereas a zero sends it to \((U+1)/2\leq U\).

### Factor-height block

Every clause in this block is labelled *Proved (own chain), tier 0*, except
the final F1-face interpretation, which is labelled *prose judgment*.

**Lemma 1′** says, for every word and \(N\),
\[
H_w^*(N)+1\leq 2(3/2)^{O_N},
\qquad
1+\log_2(H_w^*(N)+2)\leq3+O_N\log_2(3/2).
\]

**Lemma 2′** says that for every word, every \(N\), and every factor \(v\) of
\(w[0..N)\), including the empty factor,
\[
H_w^*(N)+1>\frac{3^{O(v)}}{2^{|v|}}.
\]
Equivalently, with
\[
E_w(N)=\max_{0\leq i\leq j\leq N}
\big((O_j-O_i)\log_2 3-(j-i)\big)\geq0,
\]
one has \(\log_2(H_w^*(N)+1)>E_w(N)\).

**Corollary R′** says that a factor \(1^t\) in \(w[0..N)\) forces
\[
H_w^*(N)>(3/2)^t-1.
\]

For **Corollary F′**, let \(s(v)\) be the first-occurrence start of a
length-\(K\) factor, put
\[
R_w(K)=1+\max_v s(v),\qquad h_K=R_w(K)+K.
\]
The convention itself includes \(p_w(K)\leq R_w(K)\). If
\(p_w(K)=2^K\), then \(1^K\) occurs in \(w[0..h_K)\), and therefore
\[
H_w^*(h_K)>(3/2)^K-1,\qquad
1+\log_2(H_w^*(h_K)+2)>1+K\log_2(3/2).
\]
The page also carries the analogous Lemma-2′ inequality at \(h_K\) for
every factor present there.

**Theorem D′**, called “D″” in the commissioning docket but “D′” in the
frozen artifact, says for every word and every \(N\),
\[
\frac12\,2^{E_w(N)}
\leq H_w^*(N)
\leq(1+O_N)2^{E_w(N)}. \tag{D′}
\]
Equivalently,
\(\log_2H_w^*(N)=E_w(N)+\theta_N\) with
\(-1\leq\theta_N\leq\log_2(1+O_N)\).
Its upper half uses the exact expansion
\[
H_w(j)=2^{\varepsilon(0,j)}
  +\frac12\sum_{\substack{k<j\\\omega_k=1}}2^{\varepsilon(k+1,j)}.
\]
Its lower half is explicitly routed through Lemma 2′, not through this
expansion. The page fences that distinction using \(0^m1\), \(m\geq3\),
where the per-time lower bound fails although the running-maximum lower bound
holds.

The block then asserts two quantitative consequences:

1. the displayed chain
   \[
   E_w(N)\to\infty\Longrightarrow\mathrm{DIV}^*(w)
   \Longrightarrow E_w(N)+\log_2(1+O_N)\to\infty;
   \tag{C-D}
   \]
2. if \(H_w^*(N)\leq\Phi(N)\), every prefix factor obeys
   \(O(v)\log_2 3\leq |v|+1+\log_2\Phi(N)\), so every one-run, and hence
   every pd depth, is \(O(\log\Phi(N))\). Its contrapositive is a uniform
   supercritical-window ceiling. The inequality is labelled *Proved*; its
   identification with L261's F1 face is only *prose judgment*.

The first implication in (C-D) is false; this is the first decisive
refutation below.

### The positional fence and its branches

**Theorem 1**, labelled *Candidate proof, tier 0, own chain*, quantifies over
every word \(w\) satisfying \(\mathrm{DIV}^*(w)\) and
\[
\liminf_{K\to\infty}\frac{H_w^*(p_w(K))}{2^K}=0. \tag{F}
\]
It concludes that no nonnegative integer realizes \(w\); equivalently, the
least cylinder representatives are unbounded and the 2-adic seed
\(\nu(w)\) has infinitely many nonzero binary digits. A hypothetical
realizer \(M\geq1\) has
\[
T^N(M)\leq M H_w(N)\leq M H_w^*(N),
\]
and divergence makes its orbit values pairwise distinct. The collision
firing inequality is then
\[
2^K+2\leq M H_w^*(p_w(K))+1\qquad(K\geq1),
\]
contradicting (F) along a subsequence.

**Proposition 2**, labelled *Proved (own chain), tier 0*, states the exactness
of (F): it holds if and only if, for every integer \(M\geq1\), the set of
\(K\) for which that firing inequality fails is infinite.

The page labels **Corollaries 3–6** *Candidate proofs, tier 0*:

- If \(\mathrm{DIV}^*(w)\), \(H_w^*(N)=O(N^D)\) for a fixed \(D\geq0\),
  and \(p_w(K)=2^{o(K)}\), then (F) holds and no nonnegative integer
  realizes \(w\).
- If \(\mathrm{DIV}^*(w)\) and
  \(\liminf_Kp_w(K)/K<\kappa\), the universal height ceiling implies (F),
  again excluding a nonnegative realizer.
- The intermediate interpolation says
  \(H_w^*(N)\leq c2^{N^\theta}\), \(0<\theta<1\), together with
  \(p_w(K)=o(K^{1/\theta})\), implies (F).
- Restricted to the L527 supply class \(\mathrm{DIV}^*\wedge H1\), either
  the polynomial-height/subexponential-complexity hypotheses or the
  sub-\(\kappa\) hypothesis therefore gives TIF\(^*\)'s tape-infinitude
  conclusion. \(H1\) is used only for membership in that supply class.

The alternate Theorem-A reading is also part of the frozen statement:
for a distinct positive orbit,
\(p_w(N)\geq\tau(N)=\min\{j:x_j+1>2^N\}\). Thus, for \(D>0\), an orbit bound
\(x_j\leq cj^D\) gives the exponential floor
\[
p_w(N)\geq2^{N/D}/c^{1/D}
\]
up to the displayed integer endpoint, whereas the positive growth-rate
grading gives only a linear floor. The page identifies polynomial height as
the previously skipped \(G=0\) branch and Corollary 4 as the already filed
published \(\kappa\)-slope, not new mathematics.

The page identifies the exact residual of this mechanism as
\[
\left\{w:\mathrm{DIV}^*(w)\wedge H1(w),\
\liminf_K\frac{H_w^*(p_w(K))}{2^K}>0\right\}.
\]
On the memberwise exponential-height and memberwise
exponential-complexity part, the corrected cap law supplies only a
\(K_0(\gamma,h)\) such that the collision cannot fire for \(K\geq K_0\).
It leaves \(1\leq K<K_0\) undischarged. The page expressly denies that this
is a residual fence, a closure of L527, or a reduction.

The pinned W★ and schedule-family instances are presented as applications of
Corollary 3: W★ has \(H^*(n)=O(n^{8/5})\) and
\(p(K)\leq13K^2\); every schedule-family member has
\(H^*(n)=O(n^{A\lambda+1})\) and
\(p(K)\leq256(K+1)^2\). The page claims only to subsume their kill step,
not their construction or membership proofs. It states that the positional
envelope loses at most a factor \(M\) relative to the realizer-aware
\(S\)-term, with a claimed firing-depth cost at most \(\log_2M\); its measured
positional versus realizer-aware depths at one family member are
\((52,52),(74,54),(158,137)\) for
\(M=1,2^{20},2^{100}\).

L614's saturation word is a fenced non-instance: it has exponential height,
is outside both branches, and is reported to fail (F). The finite evidence
prints log-ratios \(-3,2,10,24,42,65\) at
\(K=8,12,16,20,24,28\), and no firing failure at those tested \(K\) when
\(M=2^{64}\). These are *Computational evidence*, not asymptotic proofs.

### Inhabitation and the single-zero shape

The page records the classical Sturmian identity \(p(K)=K+1\) as cited
background, with finite-prefix measurements labelled *computational
evidence*. Slopes above \(1/\log_2 3\) give exponentially growing positional
height and inhabit the sub-\(\kappa\) branch, but bounded run lengths keep
Sturmian words outside \(H1\).

For single-zero words
\[
w=1^{d_0}0\,1^{d_1}0\,1^{d_2}0\cdots
\]
with geometric run growth, the page presents as exact the condition
\[
3d_{i+1}<5d_i+2
\]
for decreasing anchor scores, pd anchors, and \(H1\), summarized
as the strict ceiling \(c<5/3\). It reports exact checks for six sampled
rates below \(5/3\), measured linear factor complexity and a measured slope
plateau near \(1.9141\), while correctly labelling those finite ranges
*computational evidence*. It also explicitly records as refuted its earlier
conjecture \(p(K)\geq L(K)\), with listed counterexamples. The sharpened
question—whether some \(\kappa_{H1}>\kappa\) lower-bounds
\(\liminf p_w(K)/K\) on every \(\mathrm{DIV}^*\wedge H1\) word, possibly
with \(19/10\) as the constant—is labelled open. The asserted strict “exactly
when” condition is false at the rounded boundary; this is the second decisive
refutation below.

### The \(19/10\) floor

Let \(\mathcal S\) consist of all single-zero words above whose run values
are eventually strictly increasing.

- The **score-ceiling lemma**, labelled *Proved, elementary*, says that if
  a word has at least one pd time, then
  \(A^*(w)=\sup_k(3v_k-2k)\) is finite and attained, and a run of value
  \(d\) starting at \(r\) satisfies \(3d-2r\leq A^*\).
- The **mass floor**, labelled *Proved*, says that after enumerating the
  distinct tail run values \(v_1<v_2<\cdots\), for every
  \(\varepsilon>0\) there is \(C_\varepsilon\) such that
  \[
  \sum_{v_\ell<v_j}v_\ell\geq
  (3/2-\varepsilon)v_j-C_\varepsilon
  \]
  for every \(j\).
- The **factor count**, labelled *Proved*, gives, for \(K\) beyond twice the
  finite pre-tail length,
  \[
  p_w(K)\geq1+K+
  \sum_{\substack{j\geq2\\v_j\leq K-2}}
  \left(\min(v_{j-1},K-2-v_j)+1\right).
  \]
- The displayed **\(19/10\) theorem** is explicitly labelled
  *Candidate proof, tier 0, own chain*: every \(w\in\mathcal S\) with a pd
  time satisfies
  \[
  \liminf_{K\to\infty}\frac{p_w(K)}K\geq\frac{19}{10}.
  \]
  Neither \(\mathrm{DIV}^*\) nor the full strength of \(H1\) is used.
- The rounded recurrence
  \(d_0=21,\ d_{i+1}=\lfloor(5d_i+2)/3\rfloor\) is labelled
  *Candidate proof + computational evidence* for exactness: its exact
  factor formula has liminf \(19/10\), approached from below at
  \(K_i=d_i+2\), and its claimed interior-phase maximum is \(1+15/16\).
  The page also states the general-\(c<5/3\) phase formula
  \[
  1+\min_\phi\left[
    \min(\phi/c,1-\phi)+\frac{\phi}{c(c-1)}
  \right].
  \]

The section heading nevertheless says the floor is “proved”, and its
stratum-vacuity consequence is also labelled “proved”. Those labels exceed
the displayed theorem's candidate-proof rung. This is a rung-label defect:
the consequence is conditional on the candidate theorem until that theorem
is independently promoted.

The bounded-gap extension is only a *candidate-proof remark*; unbounded gaps
remain an open boundary. No general \(\kappa_{H1}\), no realizer, no L260,
and no firing claim is consumed in the \(19/10\) section. The page expressly
leaves prior-art/novelty grading owed. It identifies its proposed additions as
the \(G=0\) exponential floor, the positional \(M\)-uniform form (F) with
Proposition 2, and the class-level Corollary 6, while disclaiming novelty for
the filed collision mechanism and the sub-\(\kappa\) slope. This report makes
no novelty claim.

### Evidence fences

The five frozen drivers claim the following finite scopes:

- `main.py`: 76 checks, 6 internal mutations, five structured/pseudorandom
  height words, six integer seeds, five family parameter choices at three
  seed scales, finite Sturmian and L614 probes;
- `vacuity_probe.py`: 25 checks, 2 mutations, six sub-\(5/3\) rates and
  prefixes of at most 400,000 letters;
- `slope_floor_probe.py`: 22 checks, 5 mutations, finite exact factor counts,
  a discretized mass-floor DP, and boundary probes;
- `fhi_main.py`: 9 summary checks, seven test words, run lengths through 64,
  and its purported “least-good-\(q\)” rows for \(2\leq K\leq7\);
- `fhi_dictionary.py`: 10 summary checks on ten words, exact Fractions, and
  the \(0^m1\) routing regression.

The advertised “123 checks” is exactly \(76+25+22\) for the three main
drivers; the two `fhi_*` scripts print another \(9+10\) summary checks. If
“123” is intended as an all-five total it is false (the total is 142);
the evidence card needs that scope made explicit. The advertised 13 mutations
across the three main drivers is exactly \(6+2+5\).

The evidence card also says “every verdict an integer or Fraction
comparison.” That is false. `slope_floor_probe.py` converts exact ratios to
`float` and uses decimal thresholds in verdict predicates for the extremal
tail, interior phase, theoretical phase grid, discretized DP, bounded-gap
comparison, and boundary probes. `vacuity_probe.py` rounds exact slopes to
binary floats before its final sweep comparisons. Printing a float would not
violate the claim; making pass/fail depend on it does.

Tables and finite measurements have only the *Computational evidence* rung.
The mathematical displays above have the individual *Proved (own chain)* or
*Candidate proof* labels stated above; the page as a whole is tier 0.

## Lot 2 — (b) Checklist verdicts

### Canonical failure modes

1. **“Almost all” upgraded to “all”: not applicable / no instance found.**
   Universal statements here are argued algebraically or are separately
   labelled conjectural/computational. The failures below are not
   almost-all/all substitutions.
2. **Induction presupposing termination: not applicable / no instance
   found.** The only load-bearing induction checked here is the cap-law
   propagation after a chosen \(K_0\); its induction parameter strictly
   increases and its base is explicit.
3. **Probabilistic or averaging heuristic presented as proof: pass.** No
   probability is used. Finite sweeps and the DP are labelled computational
   evidence. The \(19/10\) theorem has a deterministic LP proof, albeit only
   the candidate-proof rung.
4. **Circular use of a Collatz-equivalent statement: pass.** The exclusion
   proves a conditional no-realizer statement from a word property and the
   parity-residue collision. It does not assume L527 or Collatz. L527 is only
   the target/supply class.
5. **Exceptional sets dropped from density arguments: not applicable / no
   instance found.** No measure-density conclusion is used.
6. **2-adic conjugacy misuse: pass on the surviving theorem.** The
   cylinder-representative implication was checked directly; no
   true-in-\(\mathbb Z_2\) assertion is transported to nonnegative integers
   without eventual constancy of the compatible representatives.
7. **Finite verification cited beyond its scope: fail.** The frozen
   `fhi_main.py` calls its rows the *least* good \(q\), but it begins near a
   heuristic \(q_0\) and checks at most 250 smaller values. Exhaustive upward
   exact search refutes the printed minima for \(K=4,5,6,7\). The sampled
   strict-\(5/3\) evidence also does not test the rounded equality boundary
   on which the prose's “exactly when” fails.
8. **Relaxed/averaged system substituted for the actual orbit: not
   applicable / no instance found.** Heights are exact rational recurrences
   and orbit checks use the actual shortcut map.

### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Infinite-family uniformity from finitely many members: pass for the
   lot-2 theorems.** Lemmas 1, 1′, 2′, D′, Theorem 1, and Corollaries 3–5
   quantify over all words through algebraic proofs; their constants are
   displayed. The schedule family itself is lot 1 and is not adjudicated in
   this iteration. The bounded-gap \(O(\bar G/K)\) remark is only candidate
   prose and is not established by its cited finite \(g=2\) probe; the stated
   mass-floor argument visibly gives only an \(o(1)\) loss without further
   work.
3. **Consequence sentences: fail.** The claim
   \(E_w(N)\to\infty\Rightarrow\mathrm{DIV}^*(w)\) is false. The correct
   conclusion from D′ is \(H_w^*(N)\to\infty\), not
   \(H_w(N)\to\infty\). The “H1 ceiling exactly when \(<\)” sentence is also
   false at rounded equality. Finally, “stratum vacuity … proved” outruns the
   candidate \(19/10\) theorem it consumes.
4. **Sequence quantifiers carry inventory bounds: pass.** The
   \(19/10\) theorem fences its inventory to \(\mathcal S\), eventual strict
   increase, and existence of a pd time; the residual uses memberwise
   exponential hypotheses and says only eventual finite localization.
5. **Reproducibility notes are claims: fail.** All five commands ran and
   printed their advertised summary counts, but `fhi_main.py`'s
   “LEAST GOOD q” specification and table are false for four of six default
   rows. Exact counterrows appear in part (d). Also, “123 checks” is correct
   only for the three non-FHI drivers, not as a total for all five; the frozen
   card does not make that denominator explicit. Finally, the claimed
   integer/`Fraction`-only verdict discipline is contradicted by source-level
   floating-point pass/fail predicates.
6. **Verdict words spelled in full: pass for this report.** The verdict is
   written only as **refuted-as-stated**. The frozen page did not itself carry
   a verifier verdict.
7. **Certified-bracket functions fail loudly: not applicable.** No
   load-bearing capped bracket routine is used. All verifier comparisons are
   exact integers or `Fraction`s.
8. **Harness leg with no failing input: pass.** Every independent leg prints
   the precise bitmask, recurrence transition, LP tuple, \(q\), or cap-law row
   that would make it fail. Five copied frozen drivers were also subjected to
   one-token/one-constant mutations, all of which printed `FAIL` and returned
   nonzero.

### Pointed-home disciplines

- `wiki/approach_vetting.md`'s dedupe-before-testing rule: not applicable;
  no orbit-ensemble significance claim is made.
- `wiki/nodes/node_authoring.md`'s evidence-tests-its-own-clauses rule:
  **fail where it bites**. No frozen evidence leg tests the false
  \(E\to\mathrm{DIV}^*\) implication; the strict boundary schedule is omitted;
  the purported least-\(q\) driver cannot establish minimality with its
  bounded downward scan; and the exact-arithmetic warrant is not self-tested.

The catches were generalized across the page: every “hence/so”, displayed
rung, finite-range note, and first/least/exact adjective was rechecked. No
additional false universal dictionary bound or \(19/10\) extremal violation
was found.

## Lot 2 — (c) Weakest steps re-derived

The commission names four steps, so all four are re-derived even though the
generic charter ordinarily caps this section at three.

### 1. D′ lower bound: Lemma 2′ is load-bearing

For a window \([i,j)\), set
\[
M(i,j)=\frac{3^{O_j-O_i}}{2^{j-i}}=2^{\varepsilon(i,j)}.
\]
Lemma 2′ follows directly from \(U_n=H_w(n)+1>1\): across a one,
\(U\) is multiplied by \(3/2\), and across a zero it is
\((U+1)/2>U/2\). Thus
\[
U_j\geq M(i,j)U_i>M(i,j),
\]
and taking the maximum over the prefix gives
\(H_w^*(N)+1>2^{E_w(N)}\).

If \(2^{E_w(N)}\geq2\), then
\[
H_w^*(N)>2^{E_w(N)}-1\geq\tfrac12\,2^{E_w(N)}.
\]
If \(2^{E_w(N)}<2\), then
\(H_w^*(N)\geq H_w(0)=1>\tfrac12\,2^{E_w(N)}\).
This proves the lower half of D′.

The expansion cannot replace this argument. For
\(w=0^m1\), \(m\geq3\), at \(N=m+1\),
\[
H_w(N)=\frac{3}{2^{m+1}}+\frac12<\frac34
=\frac12\,2^{E_w(N)},
\]
because the maximizing factor is the terminal one and \(2^{E_w(N)}=3/2\).
Yet \(H_w^*(N)=1\), so D′ remains valid. The independent harness checked
this exactly for \(3\leq m\leq12\). This confirms the frozen proof's stated
routing through Lemma 2′ and refutes an expansion-only proof.

For completeness, the upper half is valid: the exact expansion at each
\(j\leq N\) has at most \(1+O_j\) nonnegative terms, each no larger than
\(2^{E_w(N)}\), so
\[
H_w(j)\leq(1+O_N)2^{E_w(N)}
\]
and maximization gives the claimed upper bound.

### 2. F′ and the \(R\)-convention

For each distinct length-\(K\) factor \(v\), its first-occurrence start
\(s(v)\) is a distinct integer. By definition every \(s(v)<R_w(K)\).
Therefore the map \(v\mapsto s(v)\) injects the \(p_w(K)\) factors into
\(\{0,\ldots,R_w(K)-1\}\), proving
\[
p_w(K)\leq R_w(K).
\]
If \(p_w(K)=2^K\), all binary length-\(K\) factors occur, including \(1^K\).
Its first occurrence starts at most at \(R_w(K)-1\), so it ends strictly
before \(R_w(K)+K=h_K\). Hence it lies in \(w[0..h_K)\), and Corollary R′
gives F′. There is no off-by-one failure: \(R=1+\max s(v)\) is exactly the
convention needed for both \(p\leq R\) and containment. Exhaustive finite
words through length 12 gave 14,716 full-language cases with no violation.

### 3. The \(19/10\) LP

The score ceiling puts a run of value \(d\) no earlier than
\((3d-A^*)/2\). Before a tail run \(v_j\), position equals prior run mass
plus the number of single-zero gaps and a fixed pre-tail offset. Distinct
positive run values make the gap count \(O(\sqrt{\text{mass}})\). Absorbing
that sublinear term gives, for every \(\varepsilon>0\),
\[
\sum_{\ell<j}v_\ell\geq(3/2-\varepsilon)v_j-C_\varepsilon.
\]

Put \(L=K-2\), let \(u\) be the largest tail value at most \(L/2\), let
\(u<w_1<\cdots<w_t\leq L\), and let \(m_u\) be the mass through \(u\).
For all sufficiently large \(K\), such a \(u\) exists: applying the mass
floor to the smallest tail value makes that value bounded.
After division by \(L\), and suppressing the
\(\varepsilon,C_\varepsilon/L\) errors, the hereditary and closing mass
floors are
\[
\widehat m_u\geq\tfrac52\widehat u,\qquad
\widehat m_u\geq\tfrac32\widehat w_1,\qquad
\widehat m_u+\widehat w_1\geq\tfrac32\widehat W_2,
\]
where \(\widehat W_2=\widehat w_2\) if \(t\geq2\), and \(1\) otherwise.
The factor count reduces to a lower bound for
\[
F(K)=\sum_{v_j\leq L}\min(v_{j-1},L-v_j).
\]

If \(t=0\), apply the closing mass floor to the next value beyond \(L\):
\(\widehat m_u\geq3/2\), while \(\widehat u\leq1/2\). Hence
\(F/L\geq\widehat m_u-\widehat u\geq1\).

Assume now \(t\geq1\).
If \(\widehat u\leq1-\widehat w_1\), the \(w_1\) contribution cancels
the \(-u\) term and
\[
\frac FL\geq \widehat m_u+1-\widehat W_2
\geq
\max\!\left(\tfrac32\widehat w_1,
\tfrac32\widehat W_2-\widehat w_1\right)+1-\widehat W_2.
\]
The maximum is minimized at
\(\widehat w_1=3\widehat W_2/5\), giving
\[
F/L\geq1-\widehat W_2/10\geq9/10.
\]
If \(\widehat u>1-\widehat w_1\), then
\[
F/L\geq\widehat m_u-\widehat u+1-\widehat w_1.
\]
For \(\widehat u\leq3\widehat w_1/5\), use
\(\widehat m_u\geq3\widehat w_1/2\); for
\(\widehat u>3\widehat w_1/5\), use
\(\widehat m_u\geq5\widehat u/2\). Both cases give
\(F/L\geq1-\widehat w_1/10\geq9/10\), strictly in the second subcase
before taking limits. Restoring the error and sending
\(\varepsilon\downarrow0\) proves the displayed asymptotic floor, conditional
only on the preceding mass and factor lemmas.

Independent integer-grid minimization attained exactly \(9/10\) at every
tested scale, and a suffix automaton independently reproduced the extremal
factor formula. These checks did not find a mathematical counterexample to
the candidate \(19/10\) theorem; they do not promote its rung.

### 4. Corrected residual and cap-law scope

The ratio in (F) is nonnegative, so within
\(\mathrm{DIV}^*\wedge H1\) the complement of (F) is exactly the displayed
positive-liminf residual. Under fixed *memberwise* lower bounds
\[
\Phi(n)\geq2^{\gamma n},\qquad p_w(K)\geq2^{hK},
\qquad\gamma,h>0,
\]
choose \(K_0\) so that
\(\gamma2^{hK_0}>K_0+1\) and
\(2^h\geq(K_0+2)/(K_0+1)\). The latter ratio decreases with \(K\), so
induction yields \(\gamma2^{hK}>K+1\) for every \(K\geq K_0\). Hence
\[
\Phi(p_w(K))\geq2^{\gamma2^{hK}}>2^{K+1}\geq2^K+2
\]
for all sufficiently large \(K\). Thus the *reverse* strict inequality
needed to fire the exclusion is impossible there.

This localizes possible firing to the finite set \(1\leq K<K_0\); it does
not make that set empty. The pinned carrier explicitly supplies the control
\(\Phi(n)=2^n,\ p(K)=2^K\), where \(K=1\) gives equality \(4=4\), not the
strict inequality required by the old all-\(K\) reading. The corrected
residual paragraph matches this scope exactly and does not resurrect that
withdrawn cap.

## Lot 2 — (d) Strongest attack

### Decisive mathematical counterexample: unbounded \(E\) does not imply DIV*

Take the explicit infinite word
\[
w=\prod_{i=1}^{\infty}1^i0^{2i+2}.
\]
After the \(i\)-th one-run, the prefix contains \(1^i\), so
\[
2^{E_w(N)}\geq(3/2)^i
\]
at all later prefixes. Since \(E_w\) is a prefix maximum,
\(E_w(N)\to\infty\).

At the start of each block, inductively \(H\leq1\). Across its \(i\) ones,
\[
H_{\rm after\,ones}+1=(3/2)^i(H_{\rm before}+1)
\leq2(3/2)^i.
\]
After the following \(2i+2\) zeros,
\[
H_{\rm block\,end}
\leq\frac{2(3/2)^i}{2^{2i+2}}
=\frac12(3/8)^i\longrightarrow0.
\]
Thus \(H_w(N)\) has a subsequence tending to zero, so it does not tend to
infinity: \(\mathrm{DIV}^*(w)\) is false. The frozen consequence at
`math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/_index.md:208-209`
is therefore false.

**Repair shape:** replace
\(E_w(N)\to\infty\Rightarrow\mathrm{DIV}^*(w)\) by
\(E_w(N)\to\infty\Rightarrow H_w^*(N)\to\infty\). Retain the valid
one-way implication
\(\mathrm{DIV}^*(w)\Rightarrow
E_w(N)+\log_2(1+O_N)\to\infty\), and weaken the metadata's statement that
DIV* “is” a window-density condition.

### Decisive boundary counterexample to the strict H1 ceiling

Use the page's own extremal recurrence
\[
d_0=21,\qquad d_{i+1}=\left\lfloor\frac{5d_i+2}{3}\right\rfloor .
\]
It is eventually strictly increasing and the page asserts it is in
\(\mathrm{DIV}^*\wedge H1\). Its anchor-score difference is
\[
B_{i+1}-B_i=3d_{i+1}-5d_i-2\leq0,
\]
but equality occurs, for example, at
\[
(d_i,d_{i+1})=(35,59),(59,99),(275,459).
\]
The exact score drops begin \(2,0,0,2,2,0,\ldots\); nevertheless all anchors
remain pd and \(d_i\to\infty\). Hence strict decrease is sufficient, not
necessary. The correct anchor condition is
\[
3d_{i+1}\leq5d_i+2,
\]
with the equality/rounding behavior handled explicitly. The frozen
“exactly when” claim at
`math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/_index.md:388-395`
contradicts the page's own extremal at
`math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/_index.md:511-518`.

**Repair shape:** change “exactly when \(<\), asymptotically \(c<5/3\)” to a
statement distinguishing strict geometric ratios from rounded boundary
schedules. Nonincreasing anchor scores (\(\leq\)) are the relevant pd
condition; together with the separately required depth/clearance divergence,
they support \(H1\).

### Decisive reproducibility counterexample: the \(q\)-rows are not least

The frozen driver specifies “the smallest \(q\)” and says it scans down “to
find the true least”, but its code starts at
\(q_0=\lfloor1000L/1585\rfloor\) and checks at most 250 smaller values
(`math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/fhi_main.py:156-183`).
An independent upward scan from \(q=1\),
using rolling \(K\)-bit masks and the same exact height test, found:

| \(K\) | actual first good \(q\) | frozen printed “least” \(q\) |
|---:|---:|---:|
| 2 | 3 | 3 |
| 3 | 3 | 3 |
| 4 | 4 | 73 |
| 5 | 15 | 658 |
| 6 | 27 | 2172 |
| 7 | 63 | 5968 |

Thus four default rows are false as minima even though every printed row is
itself a good \(q\).

**Repair shape:** scan exhaustively from \(q=1\) for these bounded rows, or
rename the field and prose to “good \(q\) found after a bounded local
search”; remove “least”, “smallest”, and “true least”.

### Reproducibility counterexample: verdicts are not exact-only

The source audit preserved at
`.fractal/main.collatz.verify_fence_chain/tmp/execute/prev/84.1_lot2/float_verdict_audit.out`
exhibits pass/fail predicates that contradict the frozen card's
“every verdict an integer or Fraction comparison” claim. Examples include:

```sh
BASE=.fractal/main.collatz.verify_fence_chain/tmp/frozen/math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence
nl -ba "$BASE/slope_floor_probe.py" |
  sed -n '163,203p;242,260p;294,316p;347,366p'
nl -ba "$BASE/vacuity_probe.py" | sed -n '223,258p'
```

- `math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/slope_floor_probe.py:170-180`,
  which applies `float` to exact ratios before testing decimal bounds
  \(1.899,1.9,0.02\);
- `math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/slope_floor_probe.py:195-202`,
  which converts the exact phase-grid values to float before the \(0.05\) and
  \(0.001\) checks;
- `math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/slope_floor_probe.py:242-260`,
  where `/` creates floats before the DP bracketing verdicts;
- `math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/slope_floor_probe.py:311-316`
  and `math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/slope_floor_probe.py:362-365`,
  where bounded-gap and open-boundary verdicts use float slopes and decimal
  constants;
- `math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/vacuity_probe.py:230-252`,
  where exact `Fraction` slopes are rounded to floats and those rounded values
  drive the sweep and mutation verdicts.

These comparisons happened to have comfortable margins on the frozen run;
this finding does not reverse their printed pass/fail values. It refutes the
reproducibility warrant that those values were decided solely by exact
integers/Fractions. The failing input for this attack leg would be a captured
source in which every `float`/decimal operation occurs only after, rather than
inside, the predicate; the printed lines exhibit the opposite.

**Repair shape:** retain `Fraction` values through every predicate and use
rational constants (for example \(1899/1000\), \(19/10\), \(1/50\)); restrict
float conversion and rounding to display formatting after the verdict.

### Factor/window and extremal hunts that did not refute their targets

The dictionary hunt exhaustively checked every binary word of lengths
0 through 11: 4,095 words and 45,057 prefix checks. No violation of Lemma 1,
Lemma 1′, Lemma 2′, or either D′ bound occurred. The mandatory
\(0^m1\) regression did refute a per-time expansion route, exactly as the
page says, while preserving the running-maximum theorem.

The \(19/10\) hunt enumerated exact integer versions of all three normalized
LP constraints at \(L=10,20,30,40,60,80,100,120\). Every minimum was
exactly \(9/10\); no feasible tuple with \(10F<9L\) was found. A suffix
automaton, structurally different from the author's substring-set
enumeration, matched the stated extremal formula at twelve \(K\)-values
through 512. The extremal ratios rose from below to within \(10^{-8}\) of
\(19/10\). This is reproducible computational support, not a rung promotion.

### Structurally disjoint reproduction leg

**Author route:** selected structured words, materialized substring sets,
a heuristic-\(q_0\) search with a 250-step downward cap, and the frozen
mass-floor DP.  
**Verifier route:** exhaustive bitmasks for every short word, direct exact
window multipliers, a suffix automaton for factor counts, an independent
integer-LP enumeration, and an upward rolling-mask \(q\)-search from 1.
These routes do not share the author's word-selection, substring-set,
heuristic-start, or DP bug classes. No randomness is used: the verifier's
seed domain is the exhaustive bitmask set, rather than the author's selected
orbit seeds.

Rerun from the repository root:

```sh
.fractal/main.collatz.verify_fence_chain/tmp/venv/bin/python \
  .fractal/main.collatz.verify_fence_chain/harness/lot2/verify_lot2.py
```

Printed output, read from
`.fractal/main.collatz.verify_fence_chain/tmp/execute/prev/84.1_lot2/lot2_reproduction.out`:

```text
== R1: exhaustive height/factor dictionary ==
PASS all binary words of lengths 0..11 satisfy Lemmas 1/1'/2' and both D' bounds -- failing input: a bitmask/prefix whose exact Fraction comparison violates one displayed bound
EXHAUSTIVE_WORDS=4095 PREFIX_CHECKS=45057
== R2: 0^m1 routing regression and R convention ==
PASS per-time all-window lower bound fails on every 0^m1 tested, while H* lower holds -- failing input: an m in 3..12 for which H_N >= 2^E/2 or H*_N < 2^E/2
REGRESSION_ROWS=[(3, '11/16', '3/4', '1'), (4, '19/32', '3/4', '1'), (5, '35/64', '3/4', '1'), (6, '67/128', '3/4', '1'), (7, '131/256', '3/4', '1'), (8, '259/512', '3/4', '1'), (9, '515/1024', '3/4', '1'), (10, '1027/2048', '3/4', '1'), (11, '2051/4096', '3/4', '1'), (12, '4099/8192', '3/4', '1')]
PASS R=1+max first-occurrence start gives p<=R and h=R+K contains 1^K -- failing input: a finite full-language word of length <=12 with p>R or the 1^K factor ending after h
R_CONVENTION_FULL_LANGUAGE_CASES=14716
== R3: consequence-sentence counterexample E -> infinity but not DIV* ==
PASS exhibited word has unbounded prefix-max window multiplier but H has a subsequence to 0 -- failing input: a block i for which 1^i is absent, (3/2)^i fails to increase, or H_end exceeds (1/2)(3/8)^i
E_NOT_DIV_ENDPOINTS_HEAD=[(1, '3/2', '1/8', '3/16'), (2, '9/4', '49/2048', '9/128'), (3, '27/8', '40235/4194304', '27/1024'), (4, '81/16', '275888795/68719476736', '81/8192')]
E_NOT_DIV_ENDPOINTS_CHECKED=20 LAST_MULTIPLIER=3486784401/1048576 LAST_BOUND=3486784401/2305843009213693952
REFUTATION consequence `E_w(N) -> infinity implies DIV*(w)`: E is a prefix maximum and only forces H*_w(N) -> infinity
== R4: strict 5/3 ceiling counterexample from the page's own extremal ==
PASS boundary schedule has nonincreasing anchor scores and depths tending upward despite equality steps -- failing input: a transition with a score rise, no equality 3d_{i+1}=5d_i+2, or a non-increasing depth
EQUALITY_TRANSITIONS_HEAD=[(1, 35, 59), (2, 59, 99), (5, 275, 459), (10, 3542, 5904), (13, 16400, 27334)] SCORE_DROPS_HEAD=[2, 0, 0, 2, 2, 0, 2, 2, 2, 1, 0, 2]
REFUTATION strict H1 condition: nonincrease (<=), not strict decrease (<), is enough; equality occurs in the displayed W_{5/3} schedule
== R5: 19/10 LP and suffix-automaton extremal count ==
PASS independent integer-grid enumeration satisfies the LP floor F/L>=9/10 -- failing input: integers L,u,w1,w2,m obeying all three mass constraints with 10F<9L
LP_MINIMA=[(10, '9/10', (0, 6, 10, 9)), (20, '9/10', (0, 12, 20, 18)), (30, '9/10', (0, 18, 30, 27)), (40, '9/10', (0, 24, 40, 36)), (60, '9/10', (0, 36, 60, 54)), (80, '9/10', (0, 48, 80, 72)), (100, '9/10', (0, 60, 100, 90)), (120, '9/10', (0, 72, 120, 108))]
PASS suffix-automaton exact factor counts agree with the extremal closed form -- failing input: a listed K for which SAM_count(K) differs from 1+K+the displayed sum
SUFFIX_AUTOMATON_ROWS=[(16, 17, 17), (23, 24, 24), (37, 39, 39), (61, 85, 85), (64, 91, 91), (101, 161, 161), (128, 215, 215), (167, 287, 287), (256, 465, 465), (279, 501, 501), (465, 855, 855), (512, 949, 949)]
PASS extremal ratios at K_i=d_i+2 rise from below to within 1e-8 of 19/10 -- failing input: an index i>=6 with a decreasing ratio, a ratio >=19/10, or terminal deficit >=1e-8
EXTREMAL_RATIO_HEAD_TAIL=['847/461', '1429/767', '2399/1277', '6576393821/3461259911', '10960656373/5768766517', '18267760627/9614610861']
== R6: independent rolling-mask least-good-q attack ==
PASS upward q scan reproduces the actual first good q for K=2..7 -- failing input: a K in 2..7 whose upward first satisfying q differs from the displayed verifier table
PASS frozen least-good-q rows are refuted at K=4,5,6,7 -- failing input: failure to find a good q below the frozen printed row at any of K=4..7
LEAST_GOOD_Q_ROWS=[(2, 3, 3), (3, 3, 3), (4, 4, 73), (5, 15, 658), (6, 27, 2172), (7, 63, 5968)]
REFUTATION reproducibility claim: the frozen search starts near q0 and checks at most 250 lower q, so its K=4..7 rows are not minima
== R7: corrected cap-law scope ==
PASS cap law is eventual only: equality at K=1, strict non-firing for K>=2 in the control -- failing input: Phi(n)=2^n, p(K)=2^K failing equality at K=1 or strict dominance at a tested K>=2
CAP_ROWS=[(1, 4, 4, False), (2, 16, 6, True), (3, 256, 10, True), (4, 65536, 18, True)]

checks=11 failures=0
LOT2_REPRODUCTION_VERDICT=refuted-as-stated
```

All ten `REGRESSION_ROWS` entries are exact Fractions. The harness SHA-256 at
filing was
`c89684c0a783ca8a79acaab24d131a47a2f668e740a16673e3f2ca5ab4a7fa14`.

### Frozen evidence reruns

The frozen tree was extracted by:

```sh
git archive e6870cdc2986eeecde8f1314de3e7c2674313b85 \
  math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence |
  tar -xf - -C .fractal/main.collatz.verify_fence_chain/tmp/frozen
```

Each command below was judged from its printed artifact, not its exit code.

**`fhi_dictionary.py`.**

```sh
.fractal/main.collatz.verify_fence_chain/tmp/venv/bin/python \
  .fractal/main.collatz.verify_fence_chain/tmp/frozen/math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/fhi_dictionary.py
```

Printed terminal line:

```text
CHECKS=10 FAILURES=0
```

The output also printed both D′ bounds, the failed per-time \(0^m1\) control,
and the surviving \(H^*\) control. Full output:
`.fractal/main.collatz.verify_fence_chain/tmp/execute/prev/84.1_lot2/fhi_dictionary.out`.
A printed `FAIL`, any nonzero failure count, or loss of either routing control
would falsify this leg.

**`fhi_main.py`.**

```sh
.fractal/main.collatz.verify_fence_chain/tmp/venv/bin/python \
  .fractal/main.collatz.verify_fence_chain/tmp/frozen/math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/fhi_main.py
```

Printed terminal line:

```text
CHECKS=9 FAILURES=0
```

Full output:
`.fractal/main.collatz.verify_fence_chain/tmp/execute/prev/84.1_lot2/fhi_main.out`. The rows
themselves satisfy the richness/height checks, but the output's
“least_good_q” interpretation is
refuted by the independent smaller inputs \(q=4,15,27,63\) at
\(K=4,5,6,7\), respectively.

**`main.py`.**

```sh
.fractal/main.collatz.verify_fence_chain/tmp/venv/bin/python \
  .fractal/main.collatz.verify_fence_chain/tmp/frozen/math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/main.py
```

Printed tail:

```text
checks=76 mutations=6 failures=0
ALL LEGS GREEN
```

Full output:
`.fractal/main.collatz.verify_fence_chain/tmp/execute/prev/84.1_lot2/main.out`. A failing
height identity, ceiling, realizer envelope, family/Sturmian firing row, or an
internal mutation not firing would falsify the leg.

**`vacuity_probe.py`.**

```sh
.fractal/main.collatz.verify_fence_chain/tmp/venv/bin/python \
  .fractal/main.collatz.verify_fence_chain/tmp/frozen/math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/vacuity_probe.py
```

Printed tail:

```text
checks=25 mutations=2 failures=0
ALL LEGS GREEN
```

Full output:
`.fractal/main.collatz.verify_fence_chain/tmp/execute/prev/84.1_lot2/vacuity_probe.out`. The
sampled rates pass, but a rounded \(5/3\)-boundary recurrence with an equality
score transition is the missing input that refutes the page's global
“exactly when \(<\)” gloss.

**`slope_floor_probe.py`.**

```sh
.fractal/main.collatz.verify_fence_chain/tmp/venv/bin/python \
  .fractal/main.collatz.verify_fence_chain/tmp/frozen/math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/slope_floor_probe.py
```

Printed tail:

```text
checks=22 mutations=5 failures=0
ALL LEGS GREEN
```

Full output:
`.fractal/main.collatz.verify_fence_chain/tmp/execute/prev/84.1_lot2/slope_floor_probe.out`.
A feasible mass profile below \(9/10\), factor-count disagreement,
non-extremal boundary schedule, or silent mutation would falsify this leg;
none was printed. The source audit nevertheless refutes the separate
exact-arithmetic warrant: several of these verdicts use binary floats. The
verifier's disjoint LP and extremal legs use only integers and `Fraction`s.

### Independent mutation teeth

The verifier mutated copies only; frozen bytes were not changed.

```sh
.fractal/main.collatz.verify_fence_chain/tmp/venv/bin/python \
  .fractal/main.collatz.verify_fence_chain/harness/lot2/mutation_teeth.py \
  --root . \
  --frozen-evidence \
  .fractal/main.collatz.verify_fence_chain/tmp/frozen/math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence \
  --work .fractal/main.collatz.verify_fence_chain/tmp/execute/mutations
```

Printed output:

```text
PASS MUTATION main.py: Lemma 1 ceiling constant 2 replaced by 1; returncode=1; first_failure=FAIL L2 family a=1,b=20 (= W-star): ceiling holds at every N <= 600 -- violated at N=0
  failing input: the named one-token/one-constant mutation must make the copied driver print FAIL and return nonzero
PASS MUTATION vacuity_probe.py: H1 ceiling 5/3 replaced by 3/2; returncode=1; first_failure=FAIL V1 c=3/2 (below 5/3): anchor scores decrease on the tail iff c < 5/3 -- decreasing=True, expected=False, tail diffs head=[-119, -175, -263, -388]
  failing input: the named one-token/one-constant mutation must make the copied driver print FAIL and return nonzero
PASS MUTATION slope_floor_probe.py: 19/10 extremal target tightened below the printed exact ratio; returncode=1; first_failure=FAIL p(K_i)/K_i ascends to 19/10 from below at the worst phase (finite-ladder deficit ~(3/5)^m; the floor is asymptotic) -- head=1.8373 tail=1.900000
  failing input: the named one-token/one-constant mutation must make the copied driver print FAIL and return nonzero
PASS MUTATION fhi_dictionary.py: running-max dictionary lower coefficient 1/2 replaced by 1; returncode=1; first_failure=FAIL running-max dictionary LOWER: (1/2)*2^{E(N)} <= H*_w(N), all factors, every N
  failing input: the named one-token/one-constant mutation must make the copied driver print FAIL and return nonzero
PASS MUTATION fhi_main.py: ones-count ceiling constant 2 replaced by 1; returncode=1; first_failure=FAIL ceiling: H*_w(N) + 1 <= 2 (3/2)^{O_N}, all test words
  failing input: the named one-token/one-constant mutation must make the copied driver print FAIL and return nonzero
mutation_drivers=5 failures=0
MUTATION_TEETH=all-fired
```

For each row, the failing input is the named mutation returning zero or
printing no `FAIL`; none did. Full output:
`.fractal/main.collatz.verify_fence_chain/tmp/execute/prev/84.1_lot2/mutation_teeth.out`.
Harness SHA-256:
`faa0bc0ee12f3e71a1aa7c3e81c842b7973e239141e5215afd1a95facab70f20`.

## Lot 2 — (e) Dependency check

The final live-ledger read was:

```text
git rev-parse main.collatz
5b452fa9fb5e61463189df82519fdd0ab2ec0603
git show main.collatz:math/lemmas.md
```

The named rows had no `standing: stale` marker:

| Row/surface | Live standing | Role in the frozen lot-2 page | Verdict |
|---|---:|---|---|
| L260 | proved, tier 2 | parity words of length \(K\) determine residues mod \(2^K\), the sole external premise in the collision argument | admissible and load-bearing |
| L261 | proved, tier 2 | F1/F2 face vocabulary and contextual comparison only | not a proof edge |
| L313, L362, L441 | proved, tier 1 | novelty/context comparison to the CF-ladder mechanism | not proof edges |
| L527 | open, no tier | theorem target and supply-class identifier | not a premise |
| L601 | proved, tier 0 | binding definitions of \(P,S,\mathrm{DIV}^*,H1,\nu\), as directed by the commission | definitional inheritance only; its unproved global assertions were not imported |
| L614 | proved, tier 0 | boundary exhibit and measured non-instance | not a premise |

The repaired pinned `escape_time_complexity_floor` states the exact
pigeonhole/collision inequality and derives it from L260(T1); it also states
the corrected cap as eventual finite localization. The pinned
`band_to_digit_transfer` carrier agrees: its former all-\(K\) and categorical
residual readings are expressly withdrawn, and its cap law leaves the finite
initial range open. The residual paragraph in lot 2 faithfully uses the
corrected version.

The frozen `height_complexity_collision` citation resolves into the
`band_to_digit_transfer` flank, and all three cited lead pages are tier-0
surfaces rather than live ledger rows. Under the **literal imported-lead
reading**, treating the collision or cylinder-equivalence lead as an
unproved premise would fail clause (e). Under the **proof-content reading**,
used for the mathematical audit above, both needed facts are re-derived:

1. the firing inequality follows in four lines from L260(T1), positivity,
   and distinctness;
2. compatible least representatives satisfy
   \(R_{N+1}\in\{R_N,R_N+2^N\}\), so boundedness is equivalent to eventual
   constancy and hence to a nonnegative integer realizer.

On that reading the surviving core has only the tier-2 L260 proof edge.
This dual reading is filed because the charter requires it when classification
of a tier-0 citation as context versus premise is in doubt. It does not change
the whole-page **refuted-as-stated** verdict, already forced by explicit
counterexamples. The local representative argument does not adjudicate
L601's global L527/TIF\(^*\) equivalence or its H1 positionality claim; those
remain inherited tier-0 target vocabulary exactly as commissioned.

The page's prior-art paragraph openly leaves novelty grading owed. This pass
therefore certifies no novelty claim and does not use the reported web sweep
as a proof dependency.

## Lot 2 — Independence

The attack list was fixed first at
`.fractal/main.collatz.verify_fence_chain/tmp/execute/prev/84.1_lot2/attack_list.md`. No
`audit.md` was read. No `.fractal` directory other than this verifier's own
directory was read, and no subscription was created.

The four isolation facts, each copied from command output, are:

1. **Committed-clean / no merge.**

   ```text
   COMMAND: git status --short --branch; git diff --name-only; git rev-parse -q --verify MERGE_HEAD; git log --merges main.collatz..HEAD
   ## main.collatz.verify_fence_chain
   ?? .fractal/main.collatz.verify_fence_chain/
   TRACKED_DIFF_BEGIN
   TRACKED_DIFF_END
   MERGE_HEAD_ABSENT
   MERGE_COMMITS_BEGIN
   MERGE_COMMITS_END
   ```

   The sole untracked path was this node's own write surface; there was no
   tracked corpus change, `MERGE_HEAD`, or merge commit.

2. **Merge-base unmoved from the first-iteration baseline.**

   ```text
   COMMAND: git merge-base HEAD main.collatz
   e6870cdc2986eeecde8f1314de3e7c2674313b85
   ```

   The parent later advanced to `5b452fa9...`, but the merge-base remained
   the recorded baseline/freeze; no upstream bytes entered this branch.

3. **Pinned commit resolves.**

   ```text
   COMMAND: git show -s --format='%H %s' e6870cdc2986eeecde8f1314de3e7c2674313b85
   e6870cdc2986eeecde8f1314de3e7c2674313b85 docket #4 intake + FROZEN corrections, SPI dead-route filings (fence FHI/dictionary sharpening + signed_presentation_inequality dead lead), display-gate repairs (1.16 REVIEW)
   ```

4. **Artifact read by archive from the pin.**

   ```text
   COMMAND: git archive e6870cdc2986eeecde8f1314de3e7c2674313b85 math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence | tar -tvf -
   drwxrwxr-x  0 root   root        0 Jul 30 22:41 math/
   drwxrwxr-x  0 root   root        0 Jul 30 22:41 math/spine_potential/
   drwxrwxr-x  0 root   root        0 Jul 30 22:41 math/spine_potential/L527_g1_tower_kill/
   drwxrwxr-x  0 root   root        0 Jul 30 22:41 math/spine_potential/L527_g1_tower_kill/leads/
   drwxrwxr-x  0 root   root        0 Jul 30 22:41 math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/
   -rw-rw-r--  0 root   root    32036 Jul 30 22:41 math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/_index.md
   drwxrwxr-x  0 root   root        0 Jul 30 22:41 math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/
   -rw-rw-r--  0 root   root     4779 Jul 30 22:41 math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/_index.md
   -rw-rw-r--  0 root   root    10931 Jul 30 22:41 math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/fhi_dictionary.py
   -rw-rw-r--  0 root   root    10234 Jul 30 22:41 math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/fhi_main.py
   -rw-rw-r--  0 root   root    19216 Jul 30 22:41 math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/main.py
   -rw-rw-r--  0 root   root       69 Jul 30 22:41 math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/requirements.lock
   -rw-rw-r--  0 root   root    14581 Jul 30 22:41 math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/slope_floor_probe.py
   -rw-rw-r--  0 root   root    11092 Jul 30 22:41 math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/vacuity_probe.py
   ```

The subscription command printed a header and no rows:

```text
COMMAND: fractal radio subs
sub_id,node,target,channel,created_at
```

PREPARE saw no inbox messages. At EXECUTE's mandated radio-first check, one
commissioner arrival was read: UUID `A404A1EC`, priority 8, from
`main.collatz`. It resolved a stale secondary PREPARE-template pin in favor
of the mission's explicit freeze `e6870cdc...` and instructed this verifier
to proceed. No author argument, sibling verdict, or route narrative was
received. The inbox otherwise remained sealed.

## Lot 1 — (a) Restatement

### Schedule inventory and greedy construction

The frozen family section fixes
\[
\lambda=\log_2(3/2),\qquad \gamma=3-\log_2 3
\]
and lets \(\Pi\) be the class of all integer sequences
\(D=(D_i)_{i\geq0}\) satisfying all three inventory fences:

1. \(D_i\geq21\) for every \(i\), \(D_i\) is nondecreasing, and
   \(D_i\to\infty\);
2. there is an \(I=I(D)\) such that
   \(D_{i+1}-D_i\in\{0,1\}\) for every \(i\geq I\);
3. there exist finite, member-dependent \(A,B>0\) such that
   \(D_i\leq A\log_2(i+2)+B\) for every \(i\).

For each \(D\in\Pi\), start with \(N_0=O_0=0\). At block \(i\), take
\[
m_i=\max\{m\in\mathbb Z_{\geq0}:
 3^{O_i+D_i+m}\geq2^{N_i+D_i+1+3m}\},
\]
append
\[
1^{D_i}0(100)^{m_i},
\]
and update length and one-count to obtain \(N_{i+1},O_{i+1}\). The resulting
infinite word is \(W(D)\). The positive decrease
\(\gamma=3-\log_2 3>0\) makes the displayed maximum finite, while
\(D_i\geq21\) and the maintained boundary band make its set nonempty.

The map convention is the shortcut map
\[
T(x)=
\begin{cases}
(3x+1)/2,&x\text{ odd},\\
x/2,&x\text{ even}.
\end{cases}
\]
The positional predicates \(\mathrm{DIV}^*\), \(H1\), the pd score, and
\(\nu(W)\) are inherited from L601/L527 as explicitly stated vocabulary.
The sign site is \(v_k=v_2(x_k+1)\), using
\(T(x)+1=3(x+1)/2\) on an odd step; the page expressly does not identify this
with the \(3x-1\) twin.

### The family theorem and its uniformity fences

The **SCHEDULE-FAMILY THEOREM**, labelled *Candidate proof, tier 0, own
chain*, quantifies over every \(D\in\Pi\) and asserts:

\[
\mathrm{DIV}^*(W(D))\wedge H1(W(D)),
\]
\[
H^*_{W(D)}(n)\ \text{is bounded by a polynomial in }n,
\qquad
p_{W(D)}(K)\leq256(K+1)^2\quad(K\geq1),
\]
and no \(M\in\mathbb Z_{\geq0}\) realizes \(W(D)\) under \(T\). Equivalently,
the compatible least cylinder representatives are unbounded and
\(\nu(W(D))\) has infinitely many nonzero binary digits.

Only the complexity constant \(256\) and its exponent \(2\) are uniform over
\(\Pi\). If \(A,B\) witness clause 3, the displayed height proof uses
\[
C_B=2^{\gamma+\lambda B},\qquad
P_n\leq C_B(n+2)^{A\lambda},
\]
so the height constant and exponent depend on the member. The first
contradictory firing depth also depends on \(A,B\) and on the hypothetical
realizer \(M\). The theorem explicitly disclaims a parameter-uniform firing
depth.

The proof extends the page's *Proved (own chain), tier 0* rotation/complexity
lemmas as follows.

- **Lemma A, band/rotation.** At a block boundary,
  \(\beta_i=\log_2(3^{O_i}/2^{N_i})\), \(c_d=\lambda d-1\), and
  \[
  m_i=\left\lfloor\frac{\beta_i+c_{D_i}}{\gamma}\right\rfloor,\qquad
  \beta_{i+1}=(\beta_i+c_{D_i})\bmod\gamma.
  \]
  With \(q_d=\lfloor c_d/\gamma\rfloor\) and
  \(\xi_d=(q_d+1)\gamma-c_d\in(0,\gamma)\), a constant-depth stretch is the
  two-arc coding
  \(m_i=q_d+[\beta_i\geq\xi_d]\) of one fixed rotation. Unlike the special
  W-star schedule, general schedules may put stretch transitions
  arbitrarily.
- **Lemma B, cylinders.** On one constant-\(d\) stretch, at most \(2\ell\)
  distinct length-\(\ell\) \(m\)-words occur, independently of phase and
  stretch length.
- **Lemma C, spanning trichotomy.** A length-\(K\) window meeting at least
  three alternating run/gap segments contains a complete middle segment.
  The resulting complete run or gap implies a relevant depth
  \(d\leq K+5\).
- **Lemma D, local windows.** Across the entire word, factors meeting at most
  two segments contribute at most \(2K+3\).
- **Lemma E, uniform spanning count.** Transition-crossing windows contribute
  at most \(K(K+5)\). For each constant depth \(d\leq K+5\), same-stretch
  windows contribute at most \(32K+126\), even at a stretch end: the fixed
  rotation may be continued only to name a tuple, while every letter of the
  actual window remains pre-transition. Consequently
  \[
  p_{W(D)}(K)
  \leq2K+3+K(K+5)+(K+5)(32K+126)
  =33K^2+293K+633
  \leq256(K+1)^2.
  \]

For height and class membership, the theorem states that \(P_n\geq1\) at
every position, each block contributes more than
\(1/(3\cdot2^\gamma)=1/8\) to the nondecreasing sum \(S_n\), and therefore
\(S_n\to\infty\) and \(\mathrm{DIV}^*\) holds. The exact power comparisons
\(3^7>2^{11}\) and \(3^{17}<2^{27}\) give
\[
\frac{2d}{5}-2<m_i<\frac{5d}{12}+1.
\]
On the eventual unit-step tail, with block start \(s_i\),
\[
B_i=3D_i-2s_i,\qquad
h_i=3D_{i+1}-6m_i-2,
\]
the anchor scores \(B_i\) strictly decrease, no gap position is pd, and
\[
s_i+j\text{ is pd}
\iff
5j\leq5D_i-3D_{i+1}+6m_i+2
\quad(0\leq j<D_i).
\]
Since \(h_i>D_i/2-8\) and \(D_i\to\infty\), the least pd depth
\(\lceil h_i/5\rceil\) tends to infinity, proving \(H1\).

For exclusion, \(M=0\) is rejected because \(W(D)\) begins with a one. If
\(M\geq1\) realized the word, \(\mathrm{DIV}^*\) would make the orbit
unbounded and hence pairwise distinct, while
\[
\Phi_M(n)=C_B(n+2)^{A\lambda}(M+n/3)+1
\]
would be a nondecreasing height envelope. The positional
height-complexity fence would require
\[
2^K+2\leq\Phi_M(p_{W(D)}(K))
\]
for every \(K\), contrary to exponential-versus-polynomial growth for large
\(K\). The cylinder equivalence supplies the two tape formulations. The page
explicitly says that it does not use “rational tape implies eventually
periodic.”

### Continuum clause, retained residual, and rung labels

For \(a>0\) and integer \(b\geq20\), the page defines
\[
D_i(a,b)=b+\lceil a\log_2(i+2)\rceil.
\]
Every such schedule lies in \(\Pi\), and
\(W^\star=W(D(1,20))\). If \(a<a'\), then for large \(i\),
\((a'-a)\log_2(i+2)>1+|b-b'|\), so the schedules differ; equal \(a\) and
unequal \(b\) differ everywhere. The word determines the ordered schedule
because its maximal runs of at least two ones are exactly the \(1^{D_i}\)
runs; the gap ones are isolated. Thus \((a,b)\mapsto W(D(a,b))\) is
injective and its image has cardinality continuum. The page correctly fences
cardinality as weak coverage and instead claims the structural coverage:
every greedy rotation-coded word whose long-run schedule belongs to \(\Pi\),
including arbitrary allowed stretch-transition positions.

The retained residual says precisely what is not covered: \(a=0\) has bounded
run depths and fails \(H1\); L614 has linear depths, single-zero gaps, and
exponential height, so it is not in this family; genuine memberwise
exponential lower bounds only localize possible firing to finitely many
\(K<K_0\) under the corrected cap law, not to no \(K\); and there is no claim
about all quadratic-complexity words, all of
\(\mathrm{DIV}^*\wedge H1\), L527 map-gap closure, class density, or a
reduction.

The rung inventory is internally honest. The original named Lemmas A--E and
W-star complexity calculation are labelled *Proved (own chain)* only at tier
0; their extension uniformly over arbitrary schedules is part of the
*Candidate proof* schedule-family theorem, not a separately promoted lemma.
The family class membership and exclusion are likewise *Candidate proof*,
tier 0; finite tables and driver rows are *Computational evidence* only at
their stated ranges; the coverage/residual interpretation is read as a
tier-0 *prose judgment*. The analytic theorem deserves no promotion from this
verifier because the frozen evidence and reproducibility claims fail below.

## Lot 1 — (b) Checklist verdicts

The pinned lot-1 verdict is **refuted-as-stated**. The decisive defects are
not a mathematical counterexample to the family theorem: they are a false
frozen proof pointer and an exhibited bounded-schedule mutation that the
frozen driver reports as passing its named unboundedness/H1 checks.

### Canonical failure modes

1. **“Almost all” upgraded to “all” — pass.** The universal quantifier is
   analytic over the explicitly fenced class \(\Pi\). Eventual unit steps
   are used only after a member-dependent threshold; finite exceptions are
   retained.
2. **Induction presupposes termination — pass.** The band induction is over
   finite block indices. The greedy maximum exists because its affine
   log-score decreases by \(\gamma>0\), not because an orbit terminates.
3. **Probability or averaging as proof — not applicable.** Rotation
   partitions and factor counts are deterministic; no probability statement
   is used.
4. **Circular Collatz-equivalent premise — pass.** The construction proves
   properties of prescribed words and then conditionally excludes integer
   realizers. It does not assume the nonexistence of divergent Collatz
   orbits or L527's target.
5. **Exceptional sets dropped from density — not applicable.** No
   measure/density conclusion carries the family theorem. The eventual tail
   and its finite prefix are separated explicitly.
6. **2-adic conjugacy misuse — pass.** The least-representative argument is
   the compatible-cylinder criterion, not shift-space transport to ordinary
   integers, and no rational/eventually-periodic converse is invoked.
7. **Finite verification overreach — fail on the evidence surface.** The
   analytic proof does not infer family uniformity from samples, but the
   frozen driver calls a finite test
   `D_i nondecreasing and unbounded on certificate` when its predicate is
   merely “nondecreasing on the built prefix and last depth exceeds first.”
   Capping the schedule at \(b+5\) leaves all five schedules bounded yet
   prints 102 passes. Its separately named “H1 divergent schedule lower
   envelope” check also passes the bounded mutation.
8. **Relaxed or averaged system substituted for the orbit — not
   applicable.** Every parity word and firing comparison is for the shortcut
   map itself.

### Named patterns

1. **Model-class transport instead of entailment — not applicable.** No
   axiomatic extension is classified.
2. **Infinite-family uniformity from finitely many instances — pass for the
   mathematics, fail for the evidence warrant.** Lemmas A--E produce the
   uniform \(256(K+1)^2\) analytically and state all
   member-dependent constants. The five frozen samples are not the proof.
   Nevertheless, the driver overstates which infinite-inventory property its
   finite checks monitor.
3. **Consequence sentences are claim surfaces — pass mathematically, fail
   reproducibly.** The no-realizer, cylinder, continuum, and residual
   consequences survive re-derivation. The driver consequence “proof is in
   `FAMILY_THEOREM.md`” is false in the scoped frozen tree, and its named
   unboundedness consequence is not entailed by the predicate it executes.
4. **Sequence inventory bounds in claim text — pass.** All three defining
   conditions of \(\Pi\), including unboundedness, eventual unit increments,
   and memberwise logarithmic witnesses, precede the universal quantifier.
5. **Reproducibility notes are claims — fail.** The exact frozen command does
   print `checks=102 failures=0`, but the proof file named in the driver's
   opening docstring does not exist at the freeze, and the bounded-schedule
   mutation is an input on which the claimed clause coverage remains green.
6. **Verdict words spelled in full — pass.** This report uses
   **refuted-as-stated** for the pinned lot and
   **refutation-failed** for the analytic theorem's mathematical attack.
7. **Certified-bracket functions fail loudly — pass/not applicable.** The
   only capped search relevant here, the firing-depth loop, raises when its
   cap is exhausted. No numerical bracket is returned as certified.
8. **Harness leg with no failing input — fail for two frozen clause legs,
   pass for the independent harness.** A bounded schedule is the concrete
   input that should turn the frozen unboundedness and H1-divergence rows red
   but does not. Every independent leg prints its own falsifying input.

### Pointed-home disciplines

The dedupe-before-testing rule is not applicable: no orbit-ensemble statistic
is used. The evidence-tests-its-own-clauses discipline **fails** at
`family_certificate.py` lines 206--209 and 282--285: finite growth of a prefix,
plus one remote finite comparison, does not test \(D_i\to\infty\). The repair
is either to rename both rows as finite consistency probes and leave
unboundedness explicitly analytic, or add a formula-level certificate and a
bounded-cap mutation that must fail. The proof pointer at line 4 must name the
parent `_index.md` schedule-family section (or the promised file must actually
be committed).

## Lot 1 — (c) Weakest steps re-derived

### Lemma A: family-uniform band and rotation

At a block boundary write
\[
\beta_i=O_i\log_2 3-N_i\in[0,\gamma).
\]
After \(1^{d}0(100)^m\), the log-height change is
\[
c_d-\gamma m,\qquad c_d=\lambda d-1.
\]
Thus the greedy inequality is exactly
\(\beta_i+c_d-\gamma m\geq0\). Since \(\gamma>0\), its largest integer
solution is
\[
m_i=\left\lfloor\frac{\beta_i+c_d}{\gamma}\right\rfloor
\]
and maximality gives
\[
0\leq\beta_{i+1}=\beta_i+c_d-\gamma m_i<\gamma.
\]
This proves the band by induction for every schedule; transition locations
never enter. Because \(\beta_i\in[0,\gamma)\), the floor is \(q_d\) or
\(q_d+1\), separated at
\(\xi_d=(q_d+1)\gamma-c_d\). If \(\xi_d\) were an endpoint then
\(c_d/\gamma\in\mathbb Q\), which rearranges to
\(\log_2 3\in\mathbb Q\), impossible because \(2^r=3^s\) has no positive
integer solution. Hence the two-arc rotation model is uniform.

### Lemma B: family-uniform \(2\ell\) cylinders

On a maximal constant-\(d\) stretch, a length-\(\ell\) \(m\)-tuple is
determined by which sides of the two arc endpoints
\(0,\xi_d\) contain
\(\beta,R_d\beta,\ldots,R_d^{\ell-1}\beta\). Pulling all endpoints back to
the initial phase yields at most the \(2\ell\) points
\[
R_d^{-j}(0),\ R_d^{-j}(\xi_d),\qquad0\leq j<\ell.
\]
Their left-closed cells make the coding constant, so there are at most
\(2\ell\) tuple names. No equidistribution, stretch length, initial phase, or
schedule parameter is used.

### Lemma C: family-uniform depth localization

A window meeting three alternating \(U,V,U\) or \(V,U,V\) segments contains
the middle segment completely. A complete run \(U_j=1^{D_j}\) gives
\(D_j\leq K\). A complete gap
\(V_j=0(100)^{m_j}\) gives \(1+3m_j\leq K\). The exact lower estimate
\[
m_j>\frac25D_j-2
\]
then gives
\[
D_j<\frac52(m_j+2)
\leq\frac56(K+5)<K+5.
\]
Monotonicity transfers this bound to any earlier starting block that lies in
the same no-transition case. For a transition-crossing case, if the complete
middle block is after the transition, its monotonic pre-depth is bounded by
\(K+5\); if before, the window must swallow the transition block, giving the
stronger \(D_t\leq K\). This is the precise step that prevents an
arbitrarily late transition from multiplying the count.

### Lemma D: family-uniform local factors

A factor meeting at most two segments is one of: \(1^K\); one of at most four
gap-interior phases (including the leading zero convention); a run-to-gap
factor fixed by the run suffix length \(a\in\{1,\ldots,K-1\}\); or a
gap-to-run factor fixed by the gap suffix length
\(\ell\in\{1,\ldots,K-1\}\). For \(\ell\leq3m\), that suffix is a suffix of
\((100)^\infty\); for \(\ell=3m+1\), its length determines \(m\). Hence the
union over all depths and schedules has at most
\[
1+4+(K-1)+(K-1)=2K+3
\]
names.

### Lemma E: family-uniform spanning count

There is at most one depth transition with a given pre-depth because \(D\) is
nondecreasing and its eventual increments are \(0\) or \(1\). Lemma C shows
only pre-depths \(d\leq K+5\) are reachable, and a fixed transition can occur
in at most \(K\) length-\(K\) windows. This gives \(K(K+5)\).

In a no-transition stretch of depth \(d\leq K+5\), the power comparison
\(\lambda<\gamma\) implies \(m_i\leq d\), so block lengths are between
\(d+1\) and \(4d+1\). A window meets fewer than
\[
\ell=\left\lceil\frac K{d+1}\right\rceil+2
\]
blocks. Its first-block offset has at most \(4d+1\) values and Lemma B gives
at most \(2\ell\) tuple names. If the stretch ends too early, continuing the
same rotation only supplies a name for the actual tuple prefix; it supplies
no post-transition letter. Thus
\[
2(4d+1)\left(\left\lceil\frac K{d+1}\right\rceil+2\right)
\leq32K+126.
\]
Summing over at most \(K+5\) depths, then adding Lemma D and transition
windows, gives \(33K^2+293K+633\). Finally
\[
256(K+1)^2-(33K^2+293K+633)
=223K^2+219K-377,
\]
which is \(65\) at \(K=1\) and strictly increases for \(K\geq1\).

### Height, DIV*, and H1 uniformity

Inside a `100` group, if \(y\) is the incoming log-height, the three
successive values are
\(y+\lambda,y+\lambda-1,y-\gamma\); since
\(\lambda+\gamma=2\), the group end is its minimum. Therefore the boundary
band proves \(P_n\geq1\) everywhere. The block peak satisfies
\[
\log_2P_{\rm peak}=\beta_i+\lambda D_i
<\gamma+\lambda(A\log_2(i+2)+B),
\]
and \(N_i\geq i\) gives the asserted memberwise polynomial envelope.
At each block start, a one contributes
\[
\frac1{3P_{N_i}}>\frac1{3\cdot2^\gamma}=\frac18
\]
to \(S\). Infinitely many blocks therefore force \(S_n\to\infty\), and
\(P_n(1+S_n)\to\infty\).

For the pd step, \(3^7>2^{11}\) is equivalent to
\(\lambda/\gamma>2/5\), while \(3^{17}<2^{27}\) is equivalent to
\(\lambda/\gamma<5/12\). Applying the floor in Lemma A yields
\[
\frac25d-2<m_i<\frac5{12}d+1.
\]
On the unit-step tail,
\[
B_i-B_{i+1}=5D_i-3D_{i+1}+6m_i+2
\geq2D_i-1+6m_i>0.
\]
The next anchor beats the first gap-one and gap-zero by respectively
\(h_i-1\) and \(h_i\), where
\[
h_i=3D_{i+1}-6m_i-2>D_i/2-8\geq5/2.
\]
The run score drops by five per step, yielding the displayed exact pd
criterion. Moreover
\[
A_k=3v_k-2k\leq3(A\log_2(k+2)+B)-2k\to-\infty,
\]
so each suffix maximum is attained even though run lengths are unbounded.
Thus no hidden existence assumption enters, no gap point is pd eventually,
and \(\lceil h_i/5\rceil\to\infty\).

### Exclusion and injectivity

If \(M\geq1\) realizes \(W(D)\), then
\(x_n\geq P_n(1+S_n)\to\infty\); a repeated orbit value would make the
subsequent orbit periodic and bounded, so the values are distinct. Also
\(S_n\leq n/3\), giving the stated polynomial envelope. The surviving
lot-2 firing lemma (or directly L260 plus the local four-line pigeonhole
argument) would require
\[
2^K+2\leq\Phi_M(p(K))
\leq\Phi_M(256(K+1)^2)
\]
for all \(K\), impossible because the right side is a fixed polynomial for
that \(D,M\). This is memberwise and makes no uniform-\(K\) assertion.

For injectivity, suppose \((a,b)\ne(a',b')\). Equal slopes and unequal
offsets differ at every index. If \(a<a'\), choose \(i\) with
\((a'-a)\log_2(i+2)>1+|b-b'|\); the ceiling errors are each less than one, so
the two depths differ. Finally, each gap \(0(100)^m\) has only isolated ones,
whereas \(D_i\geq21\); therefore the maximal one-runs of length at least two
recover \(D_0,D_1,\ldots\) in order. Distinct schedules give distinct words,
so the continuum assertion is exact.

## Lot 1 — (d) Strongest attack

### Decisive frozen evidence counterexample

The frozen driver defines the sampled schedules solely through:

```python
def schedule_depth(i: int, p: int, q: int, b: int) -> int:
    return b + ceil_rational_log2(i + 2, p, q)
```

Its row named `D_i nondecreasing and unbounded on certificate` actually checks
only that the built finite prefix is nondecreasing and its last value exceeds
its first. Its H1 row checks finite \(h_i\) inequalities and one comparison at
\(i=10^6\). To test whether those legs have teeth for the asymptotic clauses,
the verifier changed a copied source, never the pin, to

```python
return min(b + ceil_rational_log2(i + 2, p, q), b + 5)
```

Every resulting schedule is bounded by \(b+5\), so it is not in \(\Pi\), and
the proof's \(h_i\to\infty\) conclusion is unavailable. Yet the frozen driver
returned zero, emitted no `FAIL`, and wrote `PASS`. The independent mutation
harness below reproduces the result. Its exact printed decisive line is:

```text
REFUTATION SILENT MUTATION schedule formula capped at b+5; replacement_count=1; returncode=0; json_result=PASS; json_checks=102; printed_FAIL_count=0; D_head_tail=[[21, 25], [21, 25], [22, 25], [28, 30], [23, 25]]
```

The failing input is exactly the copied capped schedule function returning
zero and reporting `PASS`. This refutes the frozen evidence leg's named
unboundedness/H1 clause coverage. It does not refute the family theorem,
because the theorem assumes unboundedness and proves H1 analytically from it.

### Decisive proof-pointer counterexample

The frozen driver's line 4 says:

```text
The mathematical proof is in FAMILY_THEOREM.md.
```

The path-scoped probe was:

```sh
git ls-tree -r --name-only e6870cdc -- \
  math/spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach
```

The complete scoped result is preserved at
`.fractal/main.collatz.verify_fence_chain/tmp/execute/family_theorem_path_probe.out`;
its filename search printed:

```text
MATCHES FOR FAMILY_THEOREM.md WITHIN THE FROZEN LOT:
<none>
```

The proof is instead in the schedule-family section of the parent
`_index.md`. The repair is a one-line pointer correction, not a mathematical
change.

### Mathematical counterexample hunt that failed

Before either defect was used as a verdict carrier, the verifier tried to
break the analytic statement with seven schedules:

- the shallow ray \(a=1/32,b=20\);
- W-star \(a=1,b=20\);
- \(a=3/2,b=20\);
- a 512-block plateau followed by logarithmic growth;
- irregular, non-dyadic transition locations;
- an unbounded log-log schedule designed to remain nearly flat on long
  prefixes;
- an allowed finite jump \(21\to502\) followed by unit-step logarithmic
  growth.

For each word it attacked the greedy maximum, boundary band, two-valued
coding, both exact \(m\)-bounds, the \(P\)-floor, block contribution to
\(S\), memberwise height envelope, pd equality boundary, gap exclusion,
actual rotation cylinders, schedule recovery, and the exclusion
exponential/polynomial comparison. It used a suffix automaton to count every
factor length \(K=1,\ldots,1024\) on each 50,000+-letter prefix. No
schedule, factor/window, pd boundary, or injectivity counterexample was found.

### Structurally disjoint reproduction leg

**Author route:** incremental greedy-\(m\) walking, materialized substring
sets at six selected \(K\)'s, and five rational-log rays.  
**Verifier route:** doubling plus bisection for the exact greedy maximum, a
suffix automaton for all \(K\leq1024\), seven schedules including arbitrary
transition locations and a finite giant jump, and a direct residue-to-parity
dictionary. These routes do not share the author's incremental-search,
substring-set, or schedule-selection bug classes. There is no randomness:
“seeds” below means the seven explicit exact schedules, not a pseudorandom
seed.

Rerun from the repository root:

```sh
.fractal/main.collatz.verify_fence_chain/tmp/venv/bin/python \
  .fractal/main.collatz.verify_fence_chain/harness/lot1/verify_lot1.py
```

The full 151-line output was read at
`.fractal/main.collatz.verify_fence_chain/tmp/execute/lot1_reproduction.out`.
Its verdict-determining printed summary is:

```text
PASS power certificates and generic combinatorial arithmetic -- difference=223K^2+219K-377 has value 65 at K=1 and then increases
PASS independent residue-to-parity dictionary -- rows=[(1, 2), (2, 4), (3, 8), (4, 16), (5, 32), (6, 64), (7, 128), (8, 256), (9, 512), (10, 1024)]
PASS boundary_ray_a=1/32_b=20: Pi inventory certificate -- unit_from=0 D0=21 far=[21, 21, 22, 24] reason=ceil((1/32)log2(i+2)) is unbounded
PASS W-star_ray_a=1_b=20: Pi inventory certificate -- unit_from=0 D0=21 far=[41, 52, 84, 148] reason=ceil(log2(i+2)) is unbounded
PASS ray_a=3/2_b=20: Pi inventory certificate -- unit_from=0 D0=22 far=[51, 68, 116, 212] reason=ceil((3/2)log2(i+2)) is unbounded
PASS constant_then_late_growth: Pi inventory certificate -- unit_from=0 D0=21 far=[41, 53, 85, 149] reason=the post-512 ceil-log staircase is unbounded
PASS irregular_transition_locations: Pi inventory certificate -- unit_from=0 D0=21 far=[40, 52, 84, 148] reason=threshold r is finite for every r and tends to infinity
PASS near_flat_loglog_growth: Pi inventory certificate -- unit_from=0 D0=22 far=[25, 26, 27, 28] reason=floor(log2(floor(log2(i+4)))) is unbounded
PASS allowed_finite_giant_jump: Pi inventory certificate -- unit_from=1 D0=21 far=[521, 532, 564, 628] reason=the tail 500+ceil(log2(i+2)) is unbounded
PASS boundary_ray_a=1/32_b=20: independent finite-prefix factor hunt -- letters=50010 sam_states=74789 selected=[(8, 17), (16, 33), (32, 54), (64, 86), (128, 150), (256, 278), (512, 534), (1024, 1046)]
PASS W-star_ray_a=1_b=20: independent finite-prefix factor hunt -- letters=50001 sam_states=99936 selected=[(8, 17), (16, 33), (32, 122), (64, 599), (128, 1639), (256, 3337), (512, 6059), (1024, 9763)]
PASS ray_a=3/2_b=20: independent finite-prefix factor hunt -- letters=50006 sam_states=99919 selected=[(8, 17), (16, 33), (32, 108), (64, 724), (128, 2308), (256, 4738), (512, 8480), (1024, 14499)]
PASS constant_then_late_growth: independent finite-prefix factor hunt -- letters=50009 sam_states=85443 selected=[(8, 17), (16, 33), (32, 132), (64, 630), (128, 1703), (256, 3375), (512, 5994), (1024, 10348)]
PASS irregular_transition_locations: independent finite-prefix factor hunt -- letters=50027 sam_states=99965 selected=[(8, 17), (16, 33), (32, 132), (64, 622), (128, 1737), (256, 3359), (512, 6103), (1024, 10033)]
PASS near_flat_loglog_growth: independent finite-prefix factor hunt -- letters=50051 sam_states=99793 selected=[(8, 17), (16, 33), (32, 79), (64, 253), (128, 593), (256, 1239), (512, 2087), (1024, 3623)]
PASS allowed_finite_giant_jump: independent finite-prefix factor hunt -- letters=50886 sam_states=101706 selected=[(8, 17), (16, 33), (32, 73), (64, 150), (128, 278), (256, 534), (512, 1070), (1024, 4030)]
PASS W-star first six blocks match letter-for-letter -- head=[(21, 7), (22, 9), (22, 8), (23, 9), (23, 9), (23, 9)]
PASS continuum subfamily parameter injectivity
checks_failed=0
LOT1_MATHEMATICAL_ATTACK_VERDICT=refutation-failed
```

Every printed PASS in the full output is immediately followed by the exact
kind of input that would make that leg fail. In particular, a raw
tuple/suffix-automaton disagreement or any \(K\leq1024\) exceeding either
quadratic bound fails the factor leg; a schedule descent, bad tail increment,
or violated power-form logarithmic bound fails an inventory leg; and distinct
parameter pairs without a separation witness fail injectivity. The harness
uses integers and `Fraction` only. Its SHA-256 at filing is
`7785f1472e64f60aa962e2345c74b0a1a6c40bdea75ced0c56e56d8a7c2bcaca`.

### Frozen evidence rerun

The frozen lead and evidence were extracted from the pin by the scoped archive
recorded in Independence. The exact rerun was:

```sh
.fractal/main.collatz.verify_fence_chain/tmp/venv/bin/python \
  .fractal/main.collatz.verify_fence_chain/tmp/frozen_lot1/pd_ladder/evidence/family_certificate.py \
  .fractal/main.collatz.verify_fence_chain/tmp/execute/family_certificate.json
```

The command printed 102 PASS rows and ended:

```text
PASS sampled parameters produce distinct words
PASS W-star head cross-pin -- [(21, 7), (22, 9), (22, 8), (23, 9), (23, 9), (23, 9)]

checks=102 failures=0 output=.fractal/main.collatz.verify_fence_chain/tmp/execute/family_certificate.json
```

The JSON was then read, not inferred from the process code. It printed
`result=PASS`, `checks=102`, `failures=[]`, `mutation_controls=16`, and
`all_mutations_rejected=True`. Full stdout is
`.fractal/main.collatz.verify_fence_chain/tmp/execute/family_certificate.out`.
An ordinary identity error, bad finite factor row, or non-firing internal
mutation would print `FAIL`; the bounded schedule is the exhibited false input
that does not.

### Mutation teeth

The verifier mutated copied source only. Exact rerun:

```sh
.fractal/main.collatz.verify_fence_chain/tmp/venv/bin/python \
  .fractal/main.collatz.verify_fence_chain/harness/lot1/mutation_teeth.py \
  --source \
  .fractal/main.collatz.verify_fence_chain/tmp/frozen_lot1/pd_ladder/evidence/family_certificate.py \
  --work .fractal/main.collatz.verify_fence_chain/tmp/execute/mutations
```

Printed output:

```text
PASS MUTATION boundary lower inequality >= replaced by >; replacement_count=1; returncode=1; first_failure=FAIL a=1/2,b=20: boundary band 1 <= P < 8/3 -- 1279 boundaries
  failing input: this named copied-source mutation returning zero or printing no FAIL/exception
PASS MUTATION generic quadratic constant 256 replaced by 32; replacement_count=1; returncode=1; first_failure=FAIL generic combinatorial count <= 256(K+1)^2
  failing input: this named copied-source mutation returning zero or printing no FAIL/exception
PASS MUTATION eventual unit-step inventory {0,1} replaced by {0}; replacement_count=1; returncode=1; first_failure=FAIL a=1/2,b=20: eventual unit-step threshold is exact -- I=0
  failing input: this named copied-source mutation returning zero or printing no FAIL/exception
PASS MUTATION pd boundary comparison <= replaced by <; replacement_count=1; returncode=1; first_failure=FAIL a=1/2,b=20: exact pd run criterion at every certified tail block -- 1277 blocks
  failing input: this named copied-source mutation returning zero or printing no FAIL/exception
REFUTATION SILENT MUTATION schedule formula capped at b+5; replacement_count=1; returncode=0; json_result=PASS; json_checks=102; printed_FAIL_count=0; D_head_tail=[[21, 25], [21, 25], [22, 25], [28, 30], [23, 25]]
  failing input: a copied exact schedule_depth capped at b+5 still returning zero and reporting PASS for the driver's claimed unbounded-schedule and H1-divergence checks
caught_mutations=4 silent_clause_mutations=1 audit_failures=0
MUTATION_TEETH=refutation-confirmed
LOT1_FROZEN_EVIDENCE_VERDICT=refuted-as-stated
```

Thus the ordinary mutation teeth fire, while the clause-directed mutation
exhibits the missing tooth. Full output is
`.fractal/main.collatz.verify_fence_chain/tmp/execute/mutation_teeth.out`.
Harness SHA-256:
`a4c11170a9c3fa5c070b92723982754b8b86e9baa73d8de3a4f455e71c3e1eb8`.

## Lot 1 — (e) Dependency check

The sanctioned live read was:

```sh
git rev-parse main.collatz
git show main.collatz:math/lemmas.md
```

It resolved the parent to
`5b452fa9fb5e61463189df82519fdd0ab2ec0603`. The named rows, copied to
`.fractal/main.collatz.verify_fence_chain/tmp/execute/live_dependency_rows.out`,
were:

| row | live status | live tier | use in this lot |
|---|---|---:|---|
| L260 | proved | 2 | parity-word/residue bijection and one-step cylinder lift; the only surviving load-bearing external edge under the local-proof reading |
| L261 | proved | 2 | shared shortcut-map convention/context; no theorem from L261 is consumed |
| L527 | open | none | target and binding pd definition, not a truth premise |
| L601 | proved | 0 | names \(\mathrm{DIV}^*\), \(H1\), \(\nu\), and the positional coordinates; its global L527/TIF* equivalence is not adjudicated or consumed |
| L614 | proved | 0 | retained residual/boundary exhibit only, not a premise |

No named row carried `standing: stale`.

There are two dependency readings, and they must be separated.

**Literal citation reading — fails (e).** The family exclusion says that the
firing condition of the tier-0
`height_complexity_collision` lead forces the key inequality, then identifies
the step as an instance of the same-batch positional
height-complexity fence. The former is only a stub pointing to another tier-0
lead. The latter receives a whole-page **refuted-as-stated** verdict in this
report. Under the verify charter's literal claim-edge and batch-internal rules,
neither is an eligible tier-\(\geq1\) premise. On this reading the analytic
family claim also fails dependency audit independently of its evidence defect.

**Local proof-content reading — the mathematical core survives.** The only
needed firing fragment can be derived directly from L260's tier-2
prefix-residue bijection. Put \(P=p_w(K)\). Among positions
\(0,\ldots,P\), two have the same length-\(K\) factor; L260 makes their orbit
values congruent modulo \(2^K\). Pairwise distinctness gives
\(2^K\leq|x_j-x_i|\), while positivity, monotonicity of \(\Phi\), and
\(j\leq P\) give
\[
|x_j-x_i|\leq\max(x_i,x_j)-1\leq\Phi(P)-2.
\]
This is exactly \(2^K+2\leq\Phi(p_w(K))\). The cylinder equivalence is likewise
re-derived locally: compatibility gives
\(R_{N+1}\in\{R_N,R_N+2^N\}\), so boundedness is equivalent to eventual
constancy and hence to a nonnegative integer realizer. On this reading L601
supplies only well-defined notation, L527 is the target, and the proof edge is
L260 at tier 2. This reading does not rescue the pinned evidence/reproducibility
surface, so the lot verdict remains **refuted-as-stated**.

The corrected cap law was checked against its pinned carrier
`band_to_digit_transfer`, not remembered from the residual prose. Its exact
scope is eventual finite localization: memberwise exponential lower bounds
imply non-firing for every \(K\geq K_0(\gamma,h)\), leaving
\(1\leq K<K_0\) unresolved. The family residual repeats precisely that scope;
it does not assert every-\(K\) non-firing or transport finite-word cardinality
to memberwise complexity.

No novelty theorem is consumed. The family section makes no novelty claim,
and this pass performed no literature adjudication beyond checking the pinned
dependency chain.

## Lot 1 — Independence

The independent attack list was fixed before any grading surface was read at
`.fractal/main.collatz.verify_fence_chain/tmp/execute/attack_list.md`. The
frozen lot contains no `audit.md`, so none was read. No `.fractal` directory
other than this verifier's own directory was read, no subscription was
created, no merge occurred, and every corpus/archive search was scoped to the
two lot paths, their named dependencies, or `math/lemmas.md`.

The four PREPARE isolation facts, copied from
`.fractal/main.collatz.verify_fence_chain/tmp/execute/isolation_output.txt`,
are:

1. **Committed-clean / no merge.**

   ```text
   --- committed-clean/corpus fence ---
   ?? .fractal/main.collatz.verify_fence_chain/plans/2026-07-31T06:01:39.922Z-84.2-lot1_schedule_family_verdict.md
   --- merge head ---
   MERGE_HEAD absent
   --- merge commits after base ---
   ```

   The only initial status entry was this node's own current plan. There was
   no tracked corpus diff, `MERGE_HEAD`, or merge commit above the base.

2. **Merge-base unchanged.**

   ```text
   --- merge-base ---
   e6870cdc2986eeecde8f1314de3e7c2674313b85
   ```

   The node's sole commit above that base was its prior lot-2 report commit;
   no parent bytes entered the blind branch.

3. **Pinned commit resolves.**

   ```text
   --- governing pin ---
   e6870cdc2986eeecde8f1314de3e7c2674313b85
   ```

4. **Artifact read by archive from the pin.**

   ```text
   --- archive listing from governing pin ---
   math/lemmas.md
   math/spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/_index.md
   math/spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/evidence/_index.md
   math/spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/evidence/family_certificate.py
   math/spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/_index.md
   math/spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/_index.md
   math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/_index.md
   ```

   The complete archive listing, including the evidence and dependency
   members, is in the cited isolation artifact. The extraction was from
   `e6870cdc...`, never a working tree.

The subscription probe printed:

```text
sub_id,node,target,channel,created_at
```

so there were zero subscriptions. The mandated radio-first check printed
`0 unread (1 total; --all shows everything)` and an empty unread JSON list.
The sole historical commissioner message had already been disclosed in the
lot-2 section: it resolved the governing freeze only and contained no author
argument, sibling verdict, or attack narrative. The inbox otherwise remained
sealed.

## Cross-lot composition

The batch order is lot 2 before lot 1 because the family section identifies
its exclusion as an instance of the positional height-complexity fence. The
exact interface supplied by the family proof, for each \(D\in\Pi\), is:

\[
\mathrm{DIV}^*(W(D)),\qquad H1(W(D)),\qquad
H^*_{W(D)}(n)=O_D(n^{A\lambda+1}),\qquad
p_{W(D)}(K)\leq256(K+1)^2=2^{o(K)}.
\]

Those are precisely the hypotheses of lot 2's Corollary 3 exclusion
interface, so that fragment would conclude that \(W(D)\) has no nonnegative
realizer. The family proof does **not** consume lot 2's false
\(E_w(N)\to\infty\Rightarrow\mathrm{DIV}^*(w)\) sentence, its false strict
\(5/3\) gloss, its nonminimal \(q\)-table, the \(19/10\) floor, or the
corrected cap law as a positive firing theorem. Its residual consumes only the
cap law's surviving eventual-finite-localization wording.

Both whole pinned lots are **refuted-as-stated**, for different reasons:
lot 2 has mathematical and reproducibility counterexamples; lot 1 has the
bounded-schedule evidence counterexample and missing proof pointer. At the
fragment level, the positional height-complexity exclusion and all four
family outputs survived independent mathematical attack. Under literal
batch-dependency grading, however, a surviving fragment of a refuted page is
not a passing whole-claim edge. Under the local-proof reading, the same
interface is re-derived from L260 and does not consume the failed lot-2
surfaces. This report records that interface and the two readings; it does not
promote either pinned lot.
