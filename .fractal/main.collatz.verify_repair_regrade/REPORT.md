# Repair-regrade pooled verification report

## Header block

- **Vehicle:** `main.collatz.verify_repair_regrade`, an independent verify
  steward commissioned by `main.collatz`.
- **Frozen branch:** `main.collatz`.
- **Pinned commit:** `e6870cdc2986eeecde8f1314de3e7c2674313b85`.
- **Frozen artifact paths read:**
  - `math/lemmas.md`;
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index.md`;
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/`
    (the complete pinned code tree);
  - `math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/_index.md`;
  - `math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/evidence/`
    (the complete pinned code tree);
  - the cited dependency pages
    `math/spine_potential/L528_g2_prime_top_density_kill/leads/garcia_tal_floor_import/_index.md`,
    `math/spine_potential/L683_garcia_tal_floor/_index.md`,
    `math/spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/_index.md`,
    `math/g2_divergence/div/L325_divclose_equivalence_package/_index.md`,
    `math/g1_tower/L379_break_rewrite_dissolved/_index.md`,
    `math/spine_potential/L528_g2_prime_top_density_kill/routes/face_freeze_anchor_form/_index.md`,
    `math/g2_divergence/b1/L10_parity_words_above_floor/_index.md`,
    `math/models_computation/L115_bounded_excess_fragments/_index.md`,
    `math/g2_divergence/zeta/L268_chi_completeness_rotation/_index.md`,
    `math/g2_divergence/zeta/L440_truncated_explicit_formula/_index.md`, and
    `math/wall/wallb/d1/L260_schedule_rigidity/_index.md`.
- **Live governing/read-only paths:** `wiki/anatomy.md`,
  `wiki/nodes/verify.md`, and the live parent ledger
  `main.collatz:math/lemmas.md` at each verdict.

## Independence

The PREPARE isolation record and a fresh EXECUTE check gave the following
command outputs.

1. Committed-clean/no-merge:

   ```text
   $ git status --porcelain=v1
   ?? .fractal/main.collatz.verify_repair_regrade/
   $ git rev-parse -q --verify MERGE_HEAD
   [exit 1: no MERGE_HEAD]
   $ git log --format='%H %s' --merges main.collatz..HEAD
   [no output]
   ```

   Thus the only untracked surface was this verifier's own node directory;
   there were no staged or modified repository files and no merge on the
   branch.

2. The first-iteration merge base was unmoved:

   ```text
   $ git merge-base HEAD main.collatz
   e6870cdc2986eeecde8f1314de3e7c2674313b85
   ```

3. The true pin resolved:

   ```text
   $ git cat-file -e e6870cdc2986eeecde8f1314de3e7c2674313b85^{commit}
   [exit 0]
   ```

4. The artifact was extracted from the pin, not read from the working tree:

   ```text
   $ git archive e6870cdc2986eeecde8f1314de3e7c2674313b85 math/lemmas.md | tar -tf -
   math/
   math/lemmas.md
   [pipeline exit 0]
   ```

   The docket extraction used the same `git archive` mechanism and printed
   every extracted lot-1 and lot-2 page/evidence path.

The blind subscription check printed only its header:

```text
$ fractal radio subs
sub_id,node,target,channel,created_at
```

At PREPARE the inbox contained zero messages. The verifier sent the
pin-discrepancy notice `6FF7A12C` outward without reading any author material.
At EXECUTE's mandated radio-first check, the sole arrival was the
commissioning-parent directive `077F7D02`, priority 8. It confirmed
`e6870cdc2986eeecde8f1314de3e7c2674313b85` as the freeze and identified the
`363fde285d4b853069cfe1c820ea5d7b50278498` literal as a stale step-template
defect. It contained no mathematical verdict or expected outcome. No other
`.fractal` node directory was read, no merge was performed, and no
subscription was added.

## Lot 1: floor_forced_word_law

Rooted frozen paths:
`math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index.md`
and
`math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/`.

### (a) Restatement

This is an **open lead, tier 0 (author-recorded)**, not a claim row and not a
proof of L528 or Collatz. Its map is the positive shortcut map
\(T(x)=(3x+1)/2\) at odd \(x\), \(T(x)=x/2\) at even \(x\). For every
hypothetical divergent positive orbit, consecutive anchors satisfy

\[
x_{r_j}+1=2^{d_j}m_j,\quad A_j=3^{d_j}m_j,\quad
g_j=v_2(A_j-1),\quad u_j=\frac{2^{g_j}-1}{A_j},
\]

with \(D_j=\sum_{i<j}d_i\), \(E_j=\sum_{i<j}g_i\),
\(\rho_j=(\log_2 3-1)D_j-E_j\), and
\(P^{\rm ev}_N=\prod_{j<N}(1+u_j)\).
The owning-front fence keeps PACKAGE outside the held post-FLOOR residual,
admitting it only as an optional prover hypothesis; the separate
post-FLOOR counting-fence witnesses also satisfy PACKAGE, so PACKAGE alone
does not separate words.

The tier-1 FLOOR carrier L683 says that on every such orbit the reciprocal
sum over all odd points, and even the full orbit reciprocal sum, converges.
The page asserts the following **PACKAGE** at that carrier's standing:

- the anchor sum is a subseries and each odd run has reciprocal mass between
  \(1/x_{r_j}\) and \(3/x_{r_j}\);
- \(\sum_j u_j<\infty\), \(P^{\rm ev}_\infty<\infty\), and the exact
  factorisation
  \[
  x_{r_j}+1=(x_{r_0}+1)2^{\rho_j}P^{\rm ev}_j
  \]
  yields \(\sum_j2^{-\rho_j}<\infty\);
- because \(u_j\le2^{g_j}/A_j\le2u_j\),
  \(\sum_j2^{g_j}/A_j<\infty\);
- L325(c) supplies its odd-clock product, renormalised-value,
  \(R_p=3^p/2^{e_p}\), reciprocal-ratio, and dyadic-occupancy convergence
  clauses; L325(e) supplies, for every fixed \(W\), only finitely many
  \(W\)-tame times. At an odd point \(p\), \(W\)-tameness is exactly
  \(R_p\le2^W\), so \(R_p\to\infty\): the page calls this **NT**, or “no
  divergent positive orbit is cofinally tame.” No L393 clause is consumed.

Independently, \(\sum_j2^{-\rho_j}<\infty\) forces
\(\rho_j\to\infty\) at anchors; since the within-block slope excess is
minimised at a block endpoint, the same runaway holds on the full clock.
This is the page's second route to NT.

Thus an anchor grammar word with
\(\sum2^{-\rho_j}=\infty\) cannot be realised by a divergent positive orbit.
The converse is explicitly not asserted. The target-\(1/2\) old word is
excluded this way; a Family-N extension is excluded only conditionally on the
named tier-0 fence and only on its stated subfamily.

The moved corner is a **depth/gap grammar object**, not an orbit. With
\(g_j=1\), \(d_j\in\{1,2\}\),
\(\alpha=\log_2(9/8)\), \(\beta=\log_2(4/3)\), and
\(\tau_j=2\log_2(j+2)\), take \(d_j=2\) for \(j<74\) and then use the greedy
rule \(d_j=2\) iff \(\rho_j<\tau_j\). The four exact base/step certificates
are
\[
9^{73}<8^{73}75^2,\quad 9^{74}>8^{74}76^2,\quad
8\cdot77^2<9\cdot76^2,\quad2\cdot77^2<3\cdot76^2.
\]
They prove \(|\rho_j-\tau_j|<1\) for every \(j\ge74\). If \(p_j\) is the
anchor position and \(S_j=3d_j-2p_j\), then
\(S_j-S_{j+1}=5d_j+2-3d_{j+1}\ge1\), the next-anchor clearance
\(Q_j=3d_{j+1}-2\) is in \(\{1,4\}\), and the depth-one interior margin is
also in \(\{1,4\}\). Hence this formal word has NT, H2 at \(V=1\), and a
convergent ledger series. The constant \((d,g)=(2,1)\) word and a filed
fence-witness stream are deeper, non-near-critical ledger satisfiers of the
same conjunction.

The page further states a universally quantified **Band lemma**: for every
nondecreasing target \(\tau\) whose increments lie in \((0,\alpha)\) from
some \(J_0\) and satisfy
\(\sum_{j\ge J_0}(\alpha-\Delta_j)=\infty\), an all-depth-two prefix up to the
first \(J\ge J_0\) with \(\rho_J\ge\tau_J\), followed by the same greedy rule,
has \(|\rho_j-\tau_j|<1\) for every \(j\ge J\). It applies this to every
\(\tau_j=c\log_2(j+2)\), \(c>0\), and claims the exact grammar threshold:
\(c\le1\) gives a divergent ledger series and therefore no divergent
positive realisation; \(c>1\) gives a convergent ledger series, NT, suffix
record anchors and H2 at \(V=1\). Slowly varying log-corrected targets are
also asserted to approach the boundary. Every member remains only a grammar
word.

The page distinguishes its two “banks.” For a hypothetical divergent
realisation of the bounded-depth family,
\(m_j=(x_{r_j}+1)/2^{d_j}\ge(x_{r_j}+1)/4\to\infty\), while at gap one
\(u_j=1/(3^{d_j}m_j)\) is summable and the even-factor bank is finite. No
L579 bounded-recycling clause is used. With
\(\epsilon_j=\log_2(1+u_j)\), the exact mantissa telescope has
\(\sum_{j<N}\epsilon_j=\log_2P^{\rm ev}_N\), uniformly bounded on every
divergent orbit; consequently a mantissa-bank spike \(S\) at hop \(N\)
certifies accumulated depth deficit at least
\[
S-\log_2m_0-\frac{\sum_j u_j}{\ln2},
\]
with no \(N\)-dependent loss. This is the same factorisation in the other
coordinate, not a new L579 premise.

For any hypothetical positive realisation of the \(c=2\) witness, the
mantissa layer is exact:

\[
2^{g_j+d_{j+1}}m_{j+1}
 =3^{d_j}m_j+(2^{g_j}-1),\qquad
2^{H_N}m_N=3^{D_N}m_0+C_N.
\]

Every finite \(N\)-hop word has exactly one odd \(m_0\)-class modulo
\(2^{1+H_N}\); an infinite word has one \(2\)-adic point, and positive
realisation is exactly that point being a positive rational integer. For the
gap-one \(c=2\) witness, \(C_N/3^{D_N}=S_N\), the ratio
\(3^{D_N}/2^{H_N}\) lies strictly between
\((N+2)^2/2\) and \(4(N+2)^2\) for \(N\ge74\), the positive tail of \(S_N\)
is below \(1/[3(N+1)]\), and every positive realisation has
\(m_N=\Theta(N^2)\), hence is genuinely divergent. This is consistency, not
existence.

The sign is not transported: on \(3x-1\) the carry is negative; the constant
\((d,g)=(2,1)\) word has plus-lane seed \(-1\) but twin seed \(+1\), realised
by the \(5\)-cycle. Every eventually periodic corner word is asserted to have
no divergent positive realisation: its period affine map forces an integer
realiser to the unique rational fixed point, which is negative in the
expanding case and periodic/bounded if positive integral in the contracting
case. The corner's live enemy is therefore aperiodic.

For all \(N\), the complete gap-one depth-\(\{1,2\}\) inventory has exact
cylinder masses
\[
\sum_w2^{-H_N}=2(3/8)^N,\qquad
\sum_w2^{-(d_0+H_N)}=(3/4)(3/8)^N,
\]
and
\[
\#\{\text{odd seeds}<M\text{ keeping }N\text{ hops}\}
\le M(3/4)(3/8)^N+2^{N+1}.
\]
Balancing gives only
\(O(M^{1/\log_2(16/3)})=O(M^{0.4141\ldots})\); this seed-counting estimate
excludes no individual realiser, and L205 is historical context rather than
a proof edge.

Finally, for the specific \(c=2\) witness, its unique \(2\)-adic point is
\[
m_*=-S_\infty=-\sum_{k\ge0}\frac{2^{H_k}}{3^{D_{k+1}}}
\quad\text{in }\mathbb Q_2.
\]
Real convergence of the positive partial sums does not identify the two
completions, and positive realisation is precisely
\(m_*\in\mathbb Z_{>0}\). Let \(r_N\) be the least positive representative
of the length-\(N\) cylinder. The page asserts
\[
r_{N+1}=r_N+2^{H_N+1}t_N,\qquad t_N\in\mathbb Z_{\ge0},
\]
so \(r_N\) is nondecreasing, and positive-integer realisation is equivalent
to boundedness of \((r_N)\). The executed \(N=6000\) value is \(16298\) bits,
forcing \(m_0\ge2^{16297}\) and \(x_{r_0}>2^{16298}\); genuine-orbit controls
stabilise sharply at their true mantissas. The exact stall
\[
r_{75}=r_{76}
=50549900000907449615000653288161807513069645792263573402069269217279
\]
forbids a strict-rise reading. The endpoint residue
\(b_N=[C_N2^{-H_N}]_{3^{D_N}}\) gives eventual equality \(m_N=b_N\) under a
realisation, so \(\limsup b_N/N^2=\infty\) would exclude the word. Yet no
finite truncation can fire: successive cylinder seeds change their endpoint
by \(2\cdot3^{D_N}\), and on the sole candidate below \(3^{D_N}\) the equality
\(m_N=b_N\) is an identity. The remaining obligation is exactly
unboundedness of \((r_N)\), explicitly left open.

On the twin, the factor and Mersenne carry change sign. The page derives the
corresponding elementary factor bracket but files no twin FLOOR; its twin
driver is only a finite sign-safety control. Conditional on a future twin
FLOOR, the signed decrements would be summable and its tail product would
converge absolutely to a nonzero limit, but the plus-lane bank/divergence
equivalence and L325 package are not transported. The grammar itself is
sign-blind. No twin FLOOR, moved-corner kill, L528 conclusion, or Collatz
conclusion is asserted; L393(d), lot 2, and `band_to_digit_transfer` are
aiming/context rather than premises.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all”: not found.** FLOOR's “every divergent
   orbit” quantifier is imported from L683; the page's seed-count estimate is
   explicitly not an individual exclusion.
2. **Induction presupposing termination: not found.** The greedy construction
   does prove a crossing when started below target with divergent cumulative
   gain. Its actual defect is a missing base fence when \(J=J_0\), filed under
   the consequence/uniform-quantifier checks below, not an assumption of orbit
   termination.
3. **Probabilistic/averaging heuristic as proof: not found.** The union bound
   is exact and explicitly described as non-excluding.
4. **Circular use of Collatz-equivalent content: not found.** Infinite-word
   positive integrality remains the open obligation; the rationality shortcut
   is explicitly refuted rather than used.
5. **Exceptional sets dropped from a density argument: not found.** The whole
   gap-one word inventory is retained in the mass sum, and the measure-zero
   caveat is stated.
6. **2-adic conjugacy misuse: not found.** Finite cylinder realisation,
   existence of one \(2\)-adic infinite-word point, and positive-integer
   realisation are separated clause by clause.
7. **Finite verification overreach: not found in the surviving clauses.**
   Every author driver labels its finite scope. The false Band lemma purports
   to rest on an analytic induction, not on the finite replay; that induction
   fails at its base.
8. **Relaxed/averaged convergence substituted for an orbit: not found.**
   Grammar words, algebraic bank models, hypothetical realisations, and actual
   orbits are consistently fenced.
9. **Model-class transport instead of entailment: not-applicable.** No
   axiom-system or certificate-class novelty claim occurs.
10. **Infinite-family uniformity from finite members: refuted at the stated
    universal target family.** The finite \(c\)-ladder is not itself cited as
    proof, but the analytic Band lemma omits control of the initial error and
    is false for an admissible \(\tau\). The exhibited witness is in (d).
11. **Consequence sentences as claim surfaces: refuted.** The consequence
    “Then \(J\) exists and \(|\rho_j-\tau_j|<1\) for every \(j\ge J\)” fails
    at \(j=J=J_0\).
12. **Sequence quantifiers carry inventory bounds: passed.** Orbit claims
    quantify over divergent positive \(T\)-orbits; grammar claims state their
    \((d,g)\) inventory; mantissa claims are conditional on positive
    realisation. The Band lemma's failure is an initial-error fence, not an
    omitted orbit inventory.
13. **Reproducibility notes: passed.** All four pinned commands were rerun
    verbatim from frozen bytes; their printed verdicts and fresh mutation
    fields matched the advertised counts.
14. **Verdict words spelled in full: passed.** This lot uses
    `refuted-as-stated`.
15. **Certified-bracket functions fail loudly: not-applicable.** The fixed
    depth seed-floor run returns exact representatives, not a convergence
    enclosure under an exhaustion cap.
16. **Harness leg with no failing input: passed.** The independent harness
    confirms that the proposed initial-base repair excludes its counterexample
    and rejects the wrong cylinder-mass coefficient \(1/2\) and sign-flipped
    carries on \(100\) greedy prefixes and \(6\) verifier-chosen seeds.

Under the neighbouring evidence-tests-its-own-clauses discipline, the finite
target ladder did not include the admissible \(J=J_0\) initial-overshoot
family, so no author leg would turn red on the false universal Band clause.
The orbit-ensemble deduplication discipline is not applicable: no statistical
significance claim over merged orbits is made.

### (c) Weakest steps re-derived

**1. FLOOR to PACKAGE and NT.** Along an odd run beginning at anchor \(x\),
\(T^s(x)+1=(3/2)^s(x+1)\), hence \(T^s(x)>(3/2)^s x\). Therefore
\[
\frac1x\le\sum_{\text{run}}\frac1{T^s(x)}<\frac3x.
\]
L683's all-odd reciprocal convergence gives anchor convergence. L379's exact
hop has
\[
x_{r_{j+1}}+1
 =\frac{3^{d_j}}{2^{d_j+g_j}}(x_{r_j}+1)(1+u_j),
\quad
0<u_j<1/x_{r_{j+1}},
\]
so \(\sum u_j<\infty\), the product converges, and multiplication gives the
displayed factorisation. Inverting it gives
\[
2^{-\rho_j}
=\frac{(x_{r_0}+1)P^{\rm ev}_j}{x_{r_j}+1},
\]
whose sum converges. Since \(g_j\ge1\),
\((2^{g_j}-1)\le2^{g_j}\le2(2^{g_j}-1)\), giving the carry-mass sum. At odd
point \(p\), elapsed time is \(e_p\) and odd count is \(p\), so
\(W\)-tameness is \(3^p\le2^{e_p+W}\), exactly \(R_p\le2^W\). L325(e), whose
hypothesis is L683 verbatim, therefore gives \(R_p\to\infty\). The labels
L683, L379, L325(c), and L325(e) match their pinned statement surfaces.

**2. Greedy band induction and its failed base.** A depth-two/gap-one block
adds \(\alpha\) to \(\rho\); a depth-one/gap-one block subtracts \(\beta\).
If \(e_j=\rho_j-\tau_j\in(-1,0)\), the up step gives
\(e_{j+1}=e_j+\alpha-\Delta_j\in(-1,\alpha)\). If
\(e_j\in[0,1)\), the down step gives
\(e_{j+1}=e_j-\beta-\Delta_j\in(-1,1)\), since
\(\beta+\Delta_j<\beta+\alpha=\log_2(3/2)<1\). Thus the invariant is correct
*once* \(e_J\in[0,\alpha)\). A genuine first crossing from a controlled
below-target predecessor supplies that base. The page's hypotheses do not:
when \(J=J_0\), \(e_{J_0-1}\) is outside the controlled range and
\(e_J\) can be arbitrarily large. Section (d) gives an exact admissible
counterexample.

**3. Cylinder, growth, periodic closure, and coset floor.** Iterating the
local hop gives
\[
2^{H_N}m_N=3^{D_N}m_0+C_N,\qquad
C_{j+1}=3^{d_j}C_j+2^{H_j}(2^{g_j}-1).
\]
Because \(3^{D_N}\) is odd, terminal oddness selects one class for \(m_0\)
modulo \(2^{H_N+1}\); nested classes give one \(2\)-adic point. At gap one,
division by \(3^{D_N}\) gives the positive series \(S_N\), and the specialised
verified band yields the quadratic ratio and summable \(S_\infty-S_N\), hence
the conditional \(\Theta(N^2)\) growth. For a period block, subtracting its
fixed point \(m^\dagger=C/(2^H-3^D)\) gives
\[
v_2(m_{q+kp}-m^\dagger)
=v_2(m_q-m^\dagger)-kH.
\]
An integer orbit for all \(k\) therefore has \(m_q=m^\dagger\); its sign is
negative in the expanding case, and a positive integral fixed point is
periodic and bounded in the contracting case. Finally cylinder seeds differ
by \(2^{H_N+1}\), so their endpoints differ by
\(2\cdot3^{D_N}\). Consequently at most one endpoint is below \(3^{D_N}\),
and reducing the affine equation modulo \(3^{D_N}\) makes that endpoint
exactly \(b_N\). The labels L10(a′)/L115(i), L268(a), and L440(c) are
consistent with these finite-prefix and periodic-realiser surfaces; the page
also re-derives the needed facts.

### (d) Strongest attack

The blind attack list fixed before any prior-audit/verification-record prose
targeted the anchor summability chain, cofinal-tameness clock, both sides of the
\(c=1\) band threshold, every mantissa/cylinder boundary, and every consequence
sentence. The third target succeeded.

The general **Band lemma** at frozen `_index.md:313-328` is false because it
does not fence the initial error when the first eligible crossing is already
\(J_0\). Let
\(\alpha=\log_2(9/8)\), \(J_0=10\), and

\[
\tau_j=\begin{cases}
0,&j\le10,\\
\frac{j-10}{2}\alpha,&j\ge10.
\end{cases}
\]

Then \(\tau\) is nondecreasing; for every \(j\ge J_0\),
\(\Delta_j=\alpha/2\in(0,\alpha)\); and
\(\sum_{j\ge J_0}(\alpha-\Delta_j)=\infty\). Under the lemma's all-depth-two
prefix, \(\rho_j=j\alpha\), so the first \(J\ge J_0\) with
\(\rho_J\ge\tau_J\) is \(J=10\). But

\[
9^{10}=3486784401
   >2147483648=2\cdot8^{10},
\]

hence \(10\alpha>1\), so
\(|\rho_J-\tau_J|=10\alpha>1\), contradicting the displayed conclusion “for
every \(j\ge J\).” The proof's line
\(e_J=e_{J-1}+\alpha-\Delta_{J-1}\in[0,\alpha)\) silently assumes
\(J>J_0\) and a below-target predecessor; it is unavailable when \(J=J_0\).

**Repair shape.** Require \(\rho_{J_0}<\tau_{J_0}\), or directly require the
first-crossing base \(0\le \rho_J-\tau_J<\alpha\), and certify that condition
for each target family. The page's separately certified \(c=2\) instance is
not refuted by this witness; the universally quantified lemma is.

### (e) Dependency check

The live ledger was read from `main.collatz:math/lemmas.md` at filing time.
The load-bearing claim rows are:

- L683 (FLOOR): proved, tier 1;
- L325(c),(e): proved, tier 1;
- L379's hop identity and factor bracket: proved, tier 1;
- L10(a′) and L115(i), for finite-prefix realisation: proved, tier 1;
- L577/L579, on the strict reading that their anchor/H2 vocabulary or
  telescope is premise rather than re-derived terminology: both proved,
  tier 1;
- L268(a) and L440(c), on the strict reading that the periodic comparisons
  are premises rather than corroborating labels: both proved, tier 1.

None carried a stale mark. L528 is the open target, not a premise. L393
(proved tier 0), L205 (proved tier 0), the tier-0 near-critical fence, lot 2,
and `band_to_digit_transfer` are explicitly conditional, historical,
identification, or “not consumed” references. Under either reading they are
not load-bearing. The old `garcia_tal_floor_import` carrier pointer resolves
to the minted L683 row, so the retained pointer and ledger standing agree.
Dependency order is acyclic for this lot. The dependency check therefore
passes; the mathematical refutation is internal to the page's new Band
lemma, not inherited from a low-tier premise.

### (f) Evidence re-runs and disjoint reproduction leg

All commands below were run from
`.fractal/main.collatz.verify_repair_regrade/tmp/frozen`, with frozen bytes
and Python 3.13.12. Printed output, not exit status alone, was read.

```text
$ python3 math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/main.py /tmp/floor_forced_word_law
certificates: PASS
Part-B exact replay: 9927 band checks, min score drop 1, min depth-one pd margin 1, Q=[1, 4]
reverse-greedy mutation: CONVICTED at j=81
anchor factorization: 432 hops; red controls 432/432
odd-clock identities: 448 prefixes; red controls 448
repair controls: floor stall r_75==r_76 True; contracting fixed point 3/5
OVERALL PASS
EXIT=0
```

```text
$ python3 math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/converge_claims.py
tame ledger: 788 exact ledger identities (0 failures), ... 1776 W-tame<->R_p dictionary checks (0 failures), red control fired 788/788
error upgrade: 240 hops; L379 bracket failures=0, P_N <= 1/(1-sum u) failures=0, superadditivity failures=0
reverse-greedy red control: left the band at j=81
OVERALL PASS
EXIT=0
```

The fresh JSON printed by a field extractor additionally gave the omitted
error-upgrade tooth as `232/232`. Decimal head-sum diagnostics printed by the
author driver were not used in any verdict-bearing comparison.

```text
$ python3 math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/mantissa_layer.py --output-dir /tmp/mantissa_layer
A  orbit hops re-derived: 16000
B  words exhausted by ORBIT walk: 1088  odd seeds: 6487200
B  modulus minimal both sides: 1088
H  periodic words tested 1884: expanding killed 378, contracting integral cycles 3; nonintegral control 3/5
K  sign mutations fired per word: 1088
L  coset-floor identity holds at 5 bite indices
ALL CHECKS PASSED
EXIT=0
```

```text
$ python3 math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/seed_floor.py --output-dir /tmp/seed_floor --max-n 6000
N= 6000 H= 16299 r_N bits= 16298 of modulus bits 16301
UNCONDITIONAL: any positive-integer realization has m_0 >= r_6000, a 16298-bit integer, so m_0 >= 2^16297
RACE deltas: 0, 0, 0, 0, -1
CONTROL genuine orbits: 5 floors stabilised at their true mantissas
ALL CHECKS PASSED
EXIT=0
```

Fresh mutation fields were:
`MAIN_MUTATIONS 81 432 432 448 1`,
`CONVERGE_MUTATIONS 788 788 232 232 81`,
`MANTISSA_TEETH 75 1088 1088 3/5 REFUTED`, and
`SEED_CONTROLS 5 1 1 1 1 1`. Thus every advertised mutation/control family
fired; the seed-floor strict-rise mutation is the exact \(r_{75}=r_{76}\)
stall gated by `main.py`.

**Structurally disjoint verifier leg.** Author mass evidence enumerates every
word;
`.fractal/main.collatz.verify_repair_regrade/harness/lot1/verify.py` instead
convolves the distribution of total
depth exponents. Author cylinder evidence composes \(C_N\) and takes a modular
inverse; the verifier instead intersects local exact-valuation constraints
by finite bit lifting, never constructing \(C_N\) or calling a modular
inverse. Those routes cannot share a word-enumeration, carry-accumulation, or
inverse-modulus bug. Verifier-chosen mantissas were
\(3,5,11,17,41,73\), disjoint from the author's seed-floor controls.

Exact rerun command:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot1/verify.py
```

Printed output:

```text
LOT1 INDEPENDENT EXACT HARNESS
BAND_COUNTEREXAMPLE J0=10 first_crossing=10 9^10=3486784401 2*8^10=2147483648 so rho_J>tau_J+1
BAND_HYPOTHESES Delta/alpha=1/2 constant_checks=64 sum(alpha-Delta)=infinity
BAND_FAILING_INPUT the leg would fail if rho_J0<tau_J0 were imposed; this witness has rho_J0>=tau_J0
MASS_DP identities=64 last_seed_mass=10301051460877537453973547267843/25108406941546723055343157692830665664409421777856138051584
MASS_FAILING_INPUT coefficient_1/2_rejected=1
LOCAL_LIFT prefixes=100 r75_eq_r76=1 stall=50549900000907449615000653288161807513069645792263573402069269217279 r100_bits=294
LIFT_FAILING_INPUT flipped_carry_rejections=100 own_seeds=6 own_seed_flipped_rejections=6
VERDICT PAGE BAND LEMMA REFUTED; OTHER REPRODUCTION LEGS PASS
EXIT=0
```

### Verdict

`refuted-as-stated` — the universally stated Band lemma admits the exact
initial-overshoot counterexample in (d).

## Lot 2: dual_completion_demand_law

Rooted frozen paths:
`math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/_index.md`
and
`math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/evidence/`.
The page's already-survived fourth-lane section is excluded from re-audit; only
retained fragments elsewhere that cite it are checked for pinned consistency.

### (a) Restatement

This is an **open lead, tier 0 (author-recorded)**. It consumes held
L260(T1/T2) and L268(a) only at their live standings, keeps L568/L573 inside
explicit conditionals, and proves none of L526–L529 or Collatz. For an
integer \(a\), \([a]_M\) is the least nonnegative residue. An affine-lattice
query consists of a word class
\(\mathcal W\), arms \(P=3^D\), \(Q=2^H\), completion
\(\varepsilon\in\{2,\Delta\}\) with \(M_2=2Q\) and
\(M_\Delta=|Q-P|\), a signed numerator \(B(w)\), an offset inventory, and a
one-sided initial forbidden interval. Its displayed demand is
\[
[2^tB(w)]_{M_\varepsilon}\notin I(w)
\quad\text{for every }w\in\mathcal W,\ t\in W_{\rm off}(w).
\]
This is a **schema/coordinate system, not a theorem or instrument**: the
lattice pair alone omits no interval.

Three in-scope reductions are asserted exact.

1. For a G0 corner word with
   \(F_w(x)=(3^Kx+S(w))/2^A\) and
   \(\Delta=2^A-3^K>0\), its fixed point is \(S/\Delta\), and
   integrality is exactly
   \(\Delta\mid S\), equivalently
   \([S2^{-A}]_\Delta=0\), the \(\varepsilon=\Delta\),
   \(W_{\rm off}=\{0\}\), \(I=\{0\}\) schema instance. The reported
   \(2^{28}\)-member fixed-conductor saturation and the claim that only a
   structural omission filter remains are explicitly conditional on the
   tier-0 L573 lead.
2. For the specific gap-one \(c=2\) CARRY witness from lot 1,
   \(Q_Nm_N=P_Nm_0+C_N\), with \(P_N=3^{D_N}\),
   \(Q_N=2^{H_N}\). Odd endpoint parity selects exactly
   \[
   r_N=[(Q_N-C_N)P_N^{-1}]_{2Q_N};
   \]
   positive infinite realisation is exactly boundedness of these nested least
   representatives. This is the \(\varepsilon=2\), eventually quantified
   \(I=[1,L]\) instance, and the page also re-proves the unique exact lift per
   hop. It uses only the separately certified band
   \((N+2)^2/2<P_N/Q_N<4(N+2)^2\) for every \(N\ge74\), not lot 1's false
   universal Band lemma.
3. L568's displayed minimum
   \(\min_{t\in W}[2^t\sigma3^bD_{\rm prev}^{-1}]_{|2^A-3^K|}\)
   is the same \(\varepsilon=\Delta\), \(I=[1,L]\) schema at the conductor
   completion, but every chain-head, per-prime, deduplication, and
   exhaustive-window assertion stays conditional on tier-0 L568; its
   unwindowed form is false.

The anchored-floor conclusion of the tier-0
`height_complexity_collision` lead would imply unbounded representatives and
nonrealisation, but it is not a premise. Its corrected cap comparison only
confines a possible firing to finitely many initial \(K\); it does not give a
memberwise subword-complexity floor from finite family cardinality. The prior
categorical CAP reading is therefore expressly withdrawn. The trivial-cycle
word is the self-contained counterexample to any class-uniform seed floor;
the L568/L573 and saturation reports remain conditionals, not premises.

The fourth-lane section at frozen `_index.md:109-185` is **not re-audited by
commission**. For retained-reference consistency only, its pinned result says
that bounded/eventually constant binary cylinder representatives, terminating
lift bits, a nonnegative rational-integer \(2\)-adic seed, and a nonnegative
integer realiser are equivalent; under DIV* the realiser is positive and
divergent. It labels the TIF* demand an equivalent formulation, not a
reduction. Later references preserve those labels.

The in-scope affine-square bridge is elementary. Whenever
\[
Qy=Px+\sigma C,\quad P=3^D,\quad Q=2^H,\quad
\delta=Q-P\ne0,\quad \sigma\in\{\pm1\},
\]
an admissible representative \(r\) and endpoint
\(s=(Pr+\sigma C)/Q\) satisfy
\[
\sigma C=Q(s-r)+\delta r,\qquad
s-r\equiv\sigma C Q^{-1}\pmod{|\delta|},
\]
\(\delta\mid C\) iff \(|\delta|\mid(s-r)\), and the conductor residue is
unchanged by \(r\mapsto r+qQ,\ s\mapsto s+qP\). The twin negates the one-sided
residue.

On the \(c=2\) CARRY word put
\[
\Delta_N=P_N-Q_N>0,\quad S_N=C_N/P_N,\quad
\kappa_N=\Delta_N/Q_N,
\]
\[
\bar r_N=[-C_N\Delta_N^{-1}]_{Q_N},\quad
a_N=(\Delta_N\bar r_N+C_N)/Q_N,\quad
z_N=[C_NQ_N^{-1}]_{\Delta_N}.
\]
For \(N\ge74\), \(z_N=[a_N]_{\Delta_N}\),
\(0<a_N<2\Delta_N\), and
\[
a_N\ge\Delta_N
\iff C_N\ge\Delta_N(Q_N-\bar r_N).
\]
Because the filed bound \(C_N<2\Delta_N\) makes the latter branch possible
only at \(\bar r_N=Q_N-1\), nesting plus the exact
\(\bar r_{75}\ne Q_{75}-1\) certificate proves that the thin branch is
exactly \(N=1,\ldots,74\) and never fires for \(N\ge75\). On that branch
\(z_N<C_N/Q_N=(\kappa_N+1)S_N\), so
\(z_N/(N+2)^2<4S_N\).

The truncations \(\bar r_N=[m_*]_{Q_N}\) obey a nested power-of-two tower.
For every admissible infinite word,
\[
(\bar r_N)\text{ bounded}
\iff(r_N)\text{ bounded}
\iff m_*\in\mathbb Z_{>0}.
\]
Under the filed growth band, for every \(N\ge75\),
\[
\left(\frac12-\frac1{(N+2)^2}\right)\bar r_N
\le\frac{z_N}{(N+2)^2}
\le4(\bar r_N+S_N).
\]
Since \(S_N\) is bounded, the page's **(C-\(\Delta\))** demand is exactly
equivalent, not merely sufficient:
\[
\limsup_N\frac{z_N}{(N+2)^2}=\infty
\iff(\bar r_N)\text{ unbounded}
\iff(r_N)\text{ unbounded}
\iff m_*\notin\mathbb Z_{>0}.
\]
Thus the conductor and dyadic completions carry the same CARRY obstruction.

The endpoint parity selector is
\(r_N=\bar r_N\) iff \(a_N+\bar r_N\) is odd; otherwise
\(r_N=\bar r_N+Q_N\). With
\(r_{N+1}=r_N+2Q_Nt_N\),
\(0\le t_N<2^{1+d_{N+1}}\), a stall is exactly
\[
t_N=0\iff v_2(3^{d_N}e_N+1)=1+d_{N+1},
\]
where \(e_N\) is the least seed's endpoint, and realisation is eventual
stalling. The endpoint-coset comparison binds exactly on the low lift,
equivalently when \(m_N(r_N)<P_N\) or \(r_N<Q_N-S_N\), and then
\(b_N=m_N(r_N)\), \(z_N=m_N(r_N)-r_N\). Hence the endpoint, conductor, and
seed-floor versions are all statements about the one sequence \((r_N)\);
\(\limsup b_N/N^2=\infty\) is at least as strong, (C-\(\Delta\)) is exactly
as strong, and another coordinate change is not progress.

The measurements are fenced to the \(5927\) indices
\(74\le N\le6000\), with exact integer arithmetic: no plus-lane conductor
residue lies in \([0,(N+2)^{10}]\); at \(N=6000\) the
\((\Delta_N,z_N,r_N)\) bit lengths are \((16326,16324,16298)\); the high lift
occurs \(2995\) times; and the four \(\bar r_N/Q_N\) bins contain
\(2925,1494,775,733\) indices. The exact minimum is at \(N=5488\) and lies
strictly between \(2^{-14}\) and \(2^{-13}\). The reported digit comparisons
use \(4226\) alphabet-8 and \(1701\) alphabet-4 hops; their uniform
\(2\)-adic interpretation, including eventual nonzero digits with
probability one, is explicitly heuristic. At \(N=6000\),
\(z_N=m_N(r_N)-r_N\) is the admissible seed displacement and the
\((N+2)^{10}\) threshold is only \(126\) bits, so the finite datum carries no
contradiction.

The stated fences are exact.

- No sign-blind zero-residue law is possible: the positive \(3n-1\)
  \(17\)-cycle has \(P=3^7\), \(Q=2^{11}\), \(Q-P=-139\),
  \(C=17\cdot139\), and conductor residue zero; the short twin cores give
  the same verdict. At the first nonperiodic CARRY seam \(N=74\), the twin
  and circular residues are both \(1\).
- No alphabet-uniform floor is possible: the all-depth-one trivial-cycle
  word has \(r_N=1\) and zero lift digits for every \(N\), although it lies
  outside the corner because \(\rho_j\to-\infty\).
- The generic-schedule restriction makes the schema empty, so it gives no
  generic-frontier or distance-to-integer theorem. Nor is there a
  height/\(p\)-adic Liouville gain: for a hypothetical realisation,
  \(I_N=m_0P_N+C_N=Q_Nm_N\) is divisible by exactly \(2^{H_N}\), and the
  desired pinch fails by the exact factor \(I_N/2^{H_N}=m_N\ge1\).
- No finite truncation can fire: every finite cylinder is one nonempty
  residue class, checked per hop through \(6000\).

The three demands share only the normal form and affine-square bridge, not an
instrument: G0 is a fixed-conductor omission problem, CARRY is one forced word
at growing moduli, and the port is a recursive pinned-window problem.
The self-contained trivial-cycle control refutes class-uniformity; the
stronger three-front no-one-instrument reading stays conditional on L568 and
L573.

The exact CARRY target is merely unboundedness of \((\bar r_N)\); an
infinitely-often lower bound \(\bar r_N\ge\varepsilon Q_N\) would suffice but
is strictly stronger. The band is Archimedean while this target is \(2\)-adic.
The external tier-0 `band_to_digit_transfer` supplies coordinates and a
diagonal subclass, not the adaptive nonavoidance theorem. Its bounded-carry
interface reads anchored floor iff \(\bar r_N\to\infty\), so it closes back
onto the kill rather than providing an engine. The retained fourth-lane
transport is H1-blind and leaves bounded-carry TIF* as the exact obstruction;
it cannot separate L527's H1 horn from L529 without an H1-consuming
instrument.

Every CARRY statement is conditional on a hypothetical positive realisation,
its quantitative half is conditional on the filed band, and every
\(N\le6000\) statement has exactly that computational scope. No assertion is
made about \(\Delta_N\)'s own integrality, and no L393 clause is consumed.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all”: not found.** Digit-frequency evidence is
   finite and heuristic; no individual exclusion is inferred from it.
2. **Induction presupposing termination: not found.** The all-ones death uses
   nesting and the single exact \(N=75\) certificate, not an assumed orbit
   termination.
3. **Probabilistic/averaging heuristic as proof: not found.** The uniform
   \(2\)-adic digit model is labelled measured heuristic and carries no
   asymptotic conclusion.
4. **Circular Collatz-equivalent input: not found.** The page explicitly says
   (C-\(\Delta\)) and the transported floor are equivalent formulations of
   the original integrality kill, not imported engines.
5. **Exceptional sets dropped from density: not found.** The thin branch is
   classified exactly; the remaining distributions are measurements only.
6. **2-adic conjugacy misuse: not found.** Nested finite residues,
   terminating nonnegative \(2\)-adic expansions, and positive-integer
   realisation are distinguished. The fourth-lane re-audit is
   `not-applicable (out of scope per seed)`.
7. **Finite verification overreach: not found.** The \(N=75\) certificate
   becomes all-\(N\) only through the proved downward nesting implication;
   all other \(N\le6000\) findings retain their finite scope.
8. **Relaxed/averaged system substituted for an orbit: not found.** The
   coordinate schema, word inventories, hypothetical CARRY realiser, and
   actual orbit consequences stay fenced.
9. **Model-class transport instead of entailment: not-applicable.** No
   axiom-system classification is made.
10. **Uniformity over an infinite family from finite members: passed.** The
    former categorical CAP statement is withdrawn, the family-to-member move
    is expressly rejected, and the trivial-cycle word fires as its exact
    counterexample. External saturation statements remain conditional.
11. **Consequence sentences as claim surfaces: passed under attack.** The
    affine-square zero equivalence, thin-branch death, lane closure,
    (C-\(\Delta\)) equivalence, parity selector, stall dictionary, and
    single-datum collapse were each checked separately. No strengthening
    beyond the displays survived silently.
12. **Sequence quantifiers carry inventory bounds: passed.** G0, CARRY, port,
    and fourth-lane word classes and their forbidden intervals are named;
    \(N\ge74\), \(N\ge75\), and \(N\le6000\) fences are explicit.
13. **Reproducibility notes: passed.** Both pinned rerun commands reproduced
    `19` check families/instances, `8` convicted mutations, and the requested
    depths.
14. **Verdict words spelled in full: passed.** This lot uses
    `refutation-failed`.
15. **Certified-bracket functions fail loudly: not-applicable.** No
    cap-limited routine returns a claimed enclosure; all reported quantities
    are exact finite residues or counts.
16. **Harness leg with no failing input: passed.** Reversed affine sign,
    omitted endpoint parity, flipped carry, sign-blind zero exclusion, and
    class-uniform seed-floor mutations all have printed exact witnesses.

Under the neighbouring evidence-tests-its-own-clauses discipline, all eight
author families have a firing mutation, and the independent harness supplies
different primitives for the affine and CARRY identities. Orbit-ensemble
deduplication is not applicable because no significance claim over an orbit
sample is made.

### (c) Weakest steps re-derived

**1. Exact reductions and affine square.** For G0,
\(x=S/(2^A-3^K)\), and \(2^A\) is a unit modulo the odd denominator, so the
three displayed integrality predicates are equivalent. For CARRY, reducing
\(Q_Nm_N=P_Nm_0+C_N\) modulo \(2Q_N\) and imposing odd \(m_N\) gives one
class because \(P_N\) is odd; nested least representatives are nondecreasing,
so boundedness is eventual constancy and hence a positive integer realiser.
For the bridge, subtracting \(Qr\) from \(Qs=Pr+\sigma C\) gives
\(\sigma C=Q(s-r)+(Q-P)r\); \(\gcd(Q,Q-P)=1\) gives the conductor projection
and zero equivalence. Replacing \(r\) by \(r+qQ\) changes \(s\) by \(qP\),
whose displacement changes by \(q(P-Q)\), zero modulo \(|Q-P|\).

**2. Thin-branch death and lane closure.** From
\(Qa=\Delta\bar r+C\),
\[
a\ge\Delta\iff C\ge\Delta(Q-\bar r).
\]
If \(C<2\Delta\), the right side forces the positive integer
\(Q-\bar r\) to be \(1\). An all-ones truncation at a later modulus forces
every earlier truncation all ones, so the exact failure at \(N=75\) excludes
that branch forever. Separately, \(\bar r_N\) is the least nonnegative
truncation of one \(2\)-adic point modulo nested \(Q_N\to\infty\). If bounded
by \(B\), every bit at position
\(\ge\lceil\log_2(B+1)\rceil\) must vanish, so the expansion terminates at a
nonnegative odd integer. Conversely an odd positive integer's truncations,
including the extra endpoint-parity bit defining \(r_N\), eventually equal
the integer. This proves the three-way lane closure without the growth band.

**3. (C-\(\Delta\)) sandwich, parity, and single datum.** On the generic
branch \(z=a=(\Delta/Q)\bar r+C/Q\). Dividing by \((N+2)^2\), the strict band
gives the displayed lower and upper bounds, with
\(C/Q=(P/Q)S_N\). Bounded \(S_N\) makes \(\limsup z/(N+2)^2=\infty\)
equivalent to unbounded \(\bar r_N\), hence by lane closure to
non-realisation. At seed \(\bar r\), the endpoint is \(\bar r+a\), so its
parity selects the low lift; adding \(Q\) adds odd \(P\) to the endpoint and
flips parity. Finally
\[
m_N(r_N)<P_N
\iff r_N<Q_N-S_N.
\]
On the generic low branch the preceding inequality follows from
\(a<\Delta\); reducing the endpoint modulo \(P_N\) then gives
\(b_N=m_N(r_N)\) and \(z_N=m_N(r_N)-r_N\). The L260 T1/T2 and L268(a)
labels match the pinned periodic-realiser/sign surfaces.

### (d) Strongest attack

**Blind attack list fixed before reading any prior-audit or
verification-record prose.**

1. Attack each claimed exact reduction by checking modulus sign/zero cases,
   invertibility, least-residue normalization, interval endpoints, and both
   directions of every “if and only if,” especially realization versus
   boundedness of the CARRY cylinders.
2. Derive the affine-square identity independently and search all short
   nonzero words and both signs for a conductor projection or lift-invariance
   failure; separately challenge uniqueness of the valuation-preserving lift.
3. Hunt for a conditional-to-unconditional promotion in every retained
   consequence sentence: the tier-0 anchored-floor, L568, L573, saturation,
   fixed-conductor, and family-to-member statements must stay fenced.
4. Try to refute the claimed CARRY-corner collapse by constructing an
   unrealized but demand-satisfying cylinder, or a realized sequence with
   unbounded least representatives; test the strict/weak boundary in every
   forbidden interval.
5. Re-run and mutate all eight advertised evidence teeth. Independently
   enumerate the same finite identities using a structurally different
   primitive, with exact integers and explicit failure witnesses.
6. Do not re-audit the fourth-lane proof; check only that references to its
   stated pinned result elsewhere neither strengthen nor contradict it.

The blind attack list targeted all modulus signs and endpoints, every “iff,”
the conditional-to-unconditional seams, CARRY boundedness versus realisation,
the strict/weak interval boundaries, all eight mutations, and retained
fourth-lane references without re-auditing that excluded proof.

The strongest counterexample hunt was the verifier's closed-sum/exhaustive
residue and local-valuation harness. It tested all \(4072\) nonzero binary
word/sign pairs through length \(10\), \(16288\) independent lift
invariances, every \(6\)-hop gap-one depth-\(\{1,2\}\) word, the first \(160\)
greedy CARRY cylinders, and verifier-chosen raw seeds
\(13,29,61,125,253\). No in-scope statement failed.

The search did reproduce the page's necessary fences rather than hiding them:
the two dyadic lifts had endpoint parities \(0,1\); the sign-blind conductor
metric was \(1\) at the \(N=74\) seam; the all-depth-one word had floor \(1\);
and the \(3n-1\) seed \(17\), conductor \(139\), had conductor residue \(0\).
The exact output is in (f). Generalising lot 1's catch, the harness also
tested the base of the specialised \(c=2\) band: its explicit \(73/74\)
crossing prevents the missing-base defect that refuted lot 1's universal
lemma.

### (e) Dependency check

The live parent ledger at filing time gave L260 proved tier 2, L268 proved
tier 1, and L683 proved tier 1, with no stale mark. These are the only
outside claim rows that can be read as load-bearing in the in-scope argument.

L568 and L573 are proved tier 0 but occur only inside explicit conditionals
or as definitional coordinates; L526–L529 are targets, not premises; L393 is
explicitly not consumed. L601 is tier 0 inside the excluded fourth-lane
section, where the pinned page says its needed equivalence is re-proved in
the page's own chain; its re-audit is `not-applicable (out of scope per
seed)`. The retained fourth-lane paragraph cites L683 at its live tier-1
standing and does not strengthen the excluded section's “equivalent
formulation” label.

Lot 1 is `refuted-as-stated`, but lot 2 expressly consumes only the
specialised \(c=2\) growth-band fragment for \(N\ge74\), not the false
universal Band lemma. That fragment was re-derived independently here and in
lot 2's own evidence, including its exact base crossing. Under the alternate
whole-page reading the citation would fail batch ordering; under the actual
fragment reading stated on the pinned page, no failed premise is consumed.
The tier-0 `band_to_digit_transfer`, fixed-conductor, height-collision, port,
and saturation pages are context or conditional fence reports, never proof
edges. Thus the dependency check passes on the page's stated reading, with no
citation cycle.

### (f) Evidence re-runs and disjoint reproduction leg

Both pinned commands were run verbatim from the frozen evidence directory.

```text
$ python main.py rerun-default --max-n 600
PASS: 19 check families/instances; 8 mutations convicted; CARRY depth 600; report=rerun-default/report.json
EXIT=0
```

```text
$ python main.py rerun-filed --max-n 6000
PASS: 19 check families/instances; 8 mutations convicted; CARRY depth 6000; report=rerun-filed/report.json
EXIT=0
```

The fresh filed JSON was read, not trusted as a committed snapshot. Exact
fields were:

```text
SUMMARY 6000 19 8 74 6000 951 0 0
SEAM 74 1 1
MEASUREMENTS 5927 2995 2925 1494 775 733 5488 1
TERMINAL 16326 16324 16298
LANE 1 74 224 0
```

Thus there were `5927` measured indices, `2995` high lifts, zero small
conductor-residue violations, zero thin-branch indices at/after the scan, the
minimum ratio at \(N=5488\) strictly between \(2^{-14}\) and \(2^{-13}\),
terminal \((\Delta,z,r)\) bit lengths \((16326,16324,16298)\), and the exact
all-ones segment \(1,\ldots,74\).

All eight mutation teeth were re-invoked and their actual witnesses printed:

```text
1: P=9,Q=4,C=5,r=3,s=8 (reversed delta*r)
2: reversed greedy prefix [2,2,2,2,2,2,2,2,2,2]
3: endpoint parities [0,1]
4: N=74, twin residue=1, circular residue=1
5: twin seed=17, conductor=139, zero residue
6: all-depth-one N=100, seed floor=1
7: even jump at low-lift index 74
8: H75=224 and rbar_75 is not all ones
TOTAL 8
EXIT=0
```

**Structurally disjoint verifier leg.** The author computes affine data by a
forward recurrence and solves seed classes with modular inverses; the verifier
uses the closed positional sum and exhaustively scans every residue. The
author's CARRY lift evolves endpoints and cross-checks a forward carry; the
verifier filters local valuation constraints and computes \(C_N\) as a
suffix sum. These routes cannot share a forward-recurrence, modular-inverse,
or endpoint-lift bug.

Exact rerun command:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot2/verify.py
```

Printed output:

```text
LOT2 INDEPENDENT EXACT HARNESS
AFFINE_EXHAUSTIVE cases=4072 lift_checks=16288 reversed_delta_rejected=1
AFFINE_FAILING_INPUT P=9 Q=4 C=5 r=3 s=8 rejects the reversed delta*r sign
CARRY_LOCAL_LIFT prefixes=160 generic=86 sandwich_checks=172 parity_checks=160 allones=1..74 r160_bits=459
CARRY_FAILING_INPUT endpoint_parities=0,1 seam_twin=1 flipped_carries_rejected=160
WORD_INVENTORY words=128 hops=6 own_seeds=5 raw_checks=5
FENCE_CONTROLS trivial_floor=1 twin_seed=17 twin_conductor=139 twin_zero_residue=1
FENCE_FAILING_INPUT a class-uniform floor fails on the all-depth-one word; a sign-blind zero-residue exclusion fails on the 17-cycle
VERDICT NO IN-SCOPE COUNTEREXAMPLE FOUND
EXIT=0
```

### Verdict

`refutation-failed` — every in-scope exact identity, fence, conditionality
boundary, consequence sentence, evidence mutation, and disjoint reproduction
leg survived; the fourth-lane re-audit is excluded by commission.

## Lot 3: band_to_digit_transfer

### (a) Restatement

PENDING — scheduled for a later iteration.

### (b) Checklist verdicts

PENDING — scheduled for a later iteration.

### (c) Weakest steps re-derived

PENDING — scheduled for a later iteration.

### (d) Strongest attack

PENDING — scheduled for a later iteration.

### (e) Dependency check

PENDING — scheduled for a later iteration.

### (f) Evidence re-runs and disjoint reproduction leg

PENDING — scheduled for a later iteration.

### Verdict

PENDING — scheduled for a later iteration.

## Lot 4: repetition_length_rigidity

### (a) Restatement

PENDING — scheduled for a later iteration.

### (b) Checklist verdicts

PENDING — scheduled for a later iteration.

### (c) Weakest steps re-derived

PENDING — scheduled for a later iteration.

### (d) Strongest attack

PENDING — scheduled for a later iteration.

### (e) Dependency check

PENDING — scheduled for a later iteration.

### (f) Evidence re-runs and disjoint reproduction leg

PENDING — scheduled for a later iteration.

### Verdict

PENDING — scheduled for a later iteration.

## Lot 5: escape_time_complexity_floor

### (a) Restatement

PENDING — scheduled for a later iteration.

### (b) Checklist verdicts

PENDING — scheduled for a later iteration.

### (c) Weakest steps re-derived

PENDING — scheduled for a later iteration.

### (d) Strongest attack

PENDING — scheduled for a later iteration.

### (e) Dependency check

PENDING — scheduled for a later iteration.

### (f) Evidence re-runs and disjoint reproduction leg

PENDING — scheduled for a later iteration.

### Verdict

PENDING — scheduled for a later iteration.

## Lot 6: mechanism_reach_ceiling

### (a) Restatement

PENDING — scheduled for a later iteration.

### (b) Checklist verdicts

PENDING — scheduled for a later iteration.

### (c) Weakest steps re-derived

PENDING — scheduled for a later iteration.

### (d) Strongest attack

PENDING — scheduled for a later iteration.

### (e) Dependency check

PENDING — scheduled for a later iteration.

### (f) Evidence re-runs and disjoint reproduction leg

PENDING — scheduled for a later iteration.

### Verdict

PENDING — scheduled for a later iteration.

## Lot 7: L583/L584 remint pair

### (a) Restatement

PENDING — scheduled for a later iteration.

### (b) Checklist verdicts

PENDING — scheduled for a later iteration.

### (c) Weakest steps re-derived

PENDING — scheduled for a later iteration.

### (d) Strongest attack

PENDING — scheduled for a later iteration.

### (e) Dependency check

PENDING — scheduled for a later iteration.

### (f) Evidence re-runs and disjoint reproduction leg

PENDING — scheduled for a later iteration.

### Verdict

PENDING — scheduled for a later iteration.

## Cross-lot citation consistency

PENDING — the commissioned seven-lot cross-check closes only after lots 3–7
are independently audited.

## Verdict summary

| Lot | Subject | Verdict |
|---:|---|---|
| 1 | `floor_forced_word_law` | `refuted-as-stated` |
| 2 | `dual_completion_demand_law` | `refutation-failed` |
| 3 | `band_to_digit_transfer` | PENDING |
| 4 | `repetition_length_rigidity` | PENDING |
| 5 | `escape_time_complexity_floor` | PENDING |
| 6 | `mechanism_reach_ceiling` | PENDING |
| 7 | `L583/L584 remint pair` | PENDING |
