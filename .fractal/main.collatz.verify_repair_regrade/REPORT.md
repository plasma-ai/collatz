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
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/_index.md`;
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/evidence/`
    (the complete pinned code tree, including the folded
    `demand_law_flank/`);
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/_index.md`;
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/`
    (the complete pinned code tree);
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index.md`;
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/evidence/`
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

Iteration 87.2 repeated all four checks before lots 3–5 were read.  At
PREPARE, `git status --porcelain` printed nothing at branch commit
`6f8c77d68b92a1f9c69b585b0889547f5b9e0497`;
`MERGE_HEAD` did not resolve; and the merge log against `main.collatz`
was empty.  Its merge base was again
`e6870cdc2986eeecde8f1314de3e7c2674313b85`; the true pin resolved;
the subscription command printed only its header; and the pinned ledger
archive extracted as `math/` and `math/lemmas.md`.  The fresh EXECUTE
check, preserved at `tmp/execute/isolation_initial.stdout`, showed only
this node's already-started `memory/isolation.md` modification and its
own untracked 87.2 plan, still no `MERGE_HEAD` or merge commit, the same
merge base, `PIN_RESOLVES`, an empty subscription table, and a successful
pinned-ledger archive.  A new archive extraction then printed every
lot-3, lot-4, and lot-5 page/evidence path before use.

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
defect. It contained no mathematical verdict or expected outcome.  The 87.2
radio listing showed zero unread messages; under the execute prompt's
radio-first wording I nevertheless displayed that already-receipted UUID
again.  This was a repeated display, not a new arrival, and added no author
or sibling mathematics. No other `.fractal` node directory was read, no
merge was performed, and no subscription was added.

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
```

The command exited `0`.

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
```

The command exited `0`.

### Verdict

`refutation-failed` — every in-scope exact identity, fence, conditionality
boundary, consequence sentence, evidence mutation, and disjoint reproduction
leg survived; the fourth-lane re-audit is excluded by commission.

## Lot 3: band_to_digit_transfer

### (a) Restatement

This is an **open lead, tier 0 (author-recorded)** under L528, not a claim
row and not a proof of L528, L529, or Collatz.  Its positive shortcut-map
anchors are
\(x=2^d m-1\), with \(d,g\geq1\), and obey

\[
2^{g+d'}m'=3^dm+(2^g-1).
\]

For every infinite word \((d_j,g_j)\), the page defines \(D_N,H_N,C_N\),
\(P_N=3^{D_N}\), \(Q_N=2^{H_N}\), and \(S_N=C_N/P_N\) by the displayed
recurrences, so \(Q_Nm_N=P_Nm_0+C_N\) on every realization.  The live
corner is the aperiodic gap-one, depth-\(\{1,2\}\), NT\(\wedge\)H2
grammar.  The page labels (A)–(C) and (F) **candidate proofs**, (D),
(E), and (E′) **proved statements** at the page's still-author-recorded
rung, (E″) a **failed approach**, its finite runs and tables
**computational evidence at exactly their printed ranges**, and its
trichotomy and reach readings **prose judgment**.  No tier promotion is
claimed.

In (A), the positive carry sum telescopes both really and 2-adically:
the \(N\)-tail has exact valuation \(H_N\), the unique 2-adic seed is
\(m_*=-S_2\), and its residues modulo \(2^{H_N}\) and
\(2^{H_N+1}\) are the two displayed cylinder representatives.  The real
and 2-adic limits are explicitly not identified.  In (B), for every odd
\(P\geq3\) and every unit \(C\bmod P\), the unreduced integer recursion
\(s_{i+1}=(s_i+\epsilon_iP)/2\), \(\epsilon_i=s_i\bmod2\), gives the
digits of \(-C/P\); zero runs are exactly halving strings in the
\(+C2^{-i}\) coset.  Both the \(+C\) sign and the integer lift are
load-bearing.  The conductor object is defined exactly when the last
gap is odd; an even last gap may give \(3\mid C_N\), with the stated
smallest witness \(C_4=303\).

In (C), for the least mantissa cylinder
\(\bar r_N=[-C_NP_N^{-1}]_{Q_N}\) and lifted endpoint
\(a_N=(P_N\bar r_N+C_N)/Q_N\),
\[
\bar r_N=Q_Na_N/P_N-S_N.
\]
If \(a_N\geq P_N\), then \(\bar r_N\geq Q_N-B\); if \(a_N<P_N\), then
\(a_N=[C_NQ_N^{-1}]_{P_N}=b_N\), and an anchored floor
\(a_N\geq P_N2^{-L_N}\) yields
\(\bar r_N\geq2^{H_N-L_N}-B\).  Here \(B=\sup_NS_N<\infty\) is
word-dependent.  The high branch is exhaustiveness only on the tested
corner words.  Part (D) says the exact interface makes
\(H_N-L_N\to\infty\), \(\bar r_N\to\infty\), and non-realization
equivalent on the hypothesis class; thus an anchored-floor engine is
the kill itself, not an importable weaker lemma.  L582(ii) makes the
unanchored full-coset minimum identically \(1\).

In (E), whenever the last gap is odd, the canonical \(b_N\) satisfy the
displayed lifted branch identity with a unique \(j_N\geq0\).  `EXACT_N`
is equivalent both to an exact valuation and to
\(j_N=0\) with \(b_{N+1}\) odd.  A positive realizer forces exactness
after \(2^{H_N}>m_0+S_N\); infinitely many failures exclude a positive
realizer; eventual exactness realizes the tail, while full realization
also requires the stated positive pullback.  At gap one this is a
mod-\(8\) demand.  Part (E′) weakens it to the sufficient, not necessary,
criterion that \(b_N\) be even infinitely often.  Part (E″) records that
the greedy branch-violating rule never binds because both choices
violate at an even \(b_N\).  The sign is carried by the lift:
eventual high lift is the negative-seed/twin side, while a positive
realizer is eventually low and exact.

Part (F) uses the two length-\(25\) macroblocks
\(B_3B_4\) and \(B_4B_3\).  At every stage it appends an exclusion block
opposite the next \(25\) digits of the current least cylinder and a free
control block.  It claims strict cylinder escape, injectivity,
aperiodicity for aperiodic controls, and the exact weld
\(r_N=(R_x(W)+1)/2\), giving an explicit \(2^{50n-1}\) mantissa escape
increment.  Countable realizability already gives the non-effective
existence half; the marginal claims are effectivity, rate, and the weld.
The inherited H2 cap is explicitly re-scoped from the refuted
\(\leq47\) reading to finite measurement with observed maximum \(48\),
and the constructed subclass does not pass the orbit-level door bar.
The ghost fails before the transfer because it has no exact carry; the
twin reverses the Mersenne carry; divergence is consumed only upstream
through L683 and L325(e).  The page also records, at the stated theorem
or finite-evidence rungs, the wrong-sign weld, early reduction,
full-coset floor, fixed-\(k\), and bounded varying-\(k\) routes as dead
or obstructed.

The folded demand-law flank reconciles an earlier root-front filing with
this page, but explicitly says that its cap law and (D) have only a
common aim, not an equivalence.  For every positive integer orbit with
pairwise distinct values, every nondecreasing envelope
\(x_n+1\leq\Phi(n)\), and every \(K\geq1\), its firing condition is
\[
2^K+2\leq\Phi(p_w(K)).
\]
If the strict reverse holds for even one \(K\), no such orbit realizes
the word.  This specializes to lot 5's escape-time floor, lot 4's repeat
law, and the \(1.7095\ldots\)-slope complexity consequence.

For the fixed \(c=2\) greedy word (depth two before \(74\), thereafter
greedy against \(2\log_2(j+2)\)), the page claims a quadratic height
envelope, an explicit \(O(q^4)\) depth-factor bound and parity-factor
conversion, hence failure of the firing condition for a hypothetical
positive realizer and unbounded least representatives.  It gives
effective collision bounds and four finite certificates.  The argument
is asserted memberwise for every fixed \(c>1\), with no uniform carry
constant as \(c\downarrow1\).

The **corrected cap law** quantifies over a fixed member \(w\), fixed
constants \(\gamma,h>0\), an envelope satisfying
\(\Phi(n)\geq2^{\gamma n}\), and memberwise complexity satisfying
\(p_w(K)\geq2^{hK}\).  It asserts existence of
\(K_0(\gamma,h)\) such that, for every \(K\geq K_0\),
\[
\Phi(p_w(K))\geq2^{\gamma2^{hK}}>2^K+2.
\]
It therefore localizes possible firing to the finite set
\(1\leq K<K_0\); it does not make that set empty and does not wall the
post-FLOOR residual.  Family cardinality is expressly not transported
to memberwise complexity; the period-\(11\), seven-one word is the
countercontrol.

Finally, for **every real** \(0<\theta<1\), the page defines
\[
F_\theta(x)=\frac{x^\theta+\beta x}{\lambda},\qquad
x_0(\theta)=\left(\frac{\theta}{2\lambda-1}\right)^{1/(1-\theta)}
\]
and a ceiling-increment word beginning after
\(J_0=\max(2,\lceil x_0\rceil+1)\).  It claims that
\(F_\theta(x)\) is never integral at an integer \(x\geq1\), that the
ceiling error lies strictly in \((0,1)\), and therefore that the drift
lies in a strict open strip.  It then claims, for every such \(\theta\),
aperiodic corner membership, factor complexity
\(O(q^{3+\theta})\), and non-realization when
\(\theta<\theta_*=(\sqrt{13}-3)/2\); only the
\(\theta=1/4\), depth-\(3000\) certificates are computational evidence.
This universal strict-strip surface is false, as exhibited in (d).

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all”: not found.** Measured parity and
   branch densities are not used as pointwise laws.
2. **Induction presupposing termination: not found.** The \(K_0\)
   induction is valid and the realization contradictions are explicit.
3. **Probabilistic/averaging heuristic as proof: not found.** Adaptive
   densities and complexity exponents are labelled measurements.
4. **Circular use of Collatz-equivalent content: not found.** Part (D)
   identifies its anchored premise as equivalent to the kill rather than
   selling it as an engine.
5. **Exceptional sets dropped from density: not found.** The diagonal
   subclass and the \(\theta\)-family are named subclasses, not promoted
   to the adaptive whole.
6. **2-adic conjugacy misuse: not found.** Real and 2-adic limits, finite
   cylinders, signs, and positive integrality are separated.
7. **Finite verification overreach: not found in the finite tables.**
   All printed horizons are fenced.  The false \(\theta\)-universal
   sentence is an analytic quantifier error, not a claimed consequence
   of the depth-\(3000\) table.
8. **Relaxed/averaged convergence substituted for an orbit: not found.**
   Grammar words, conditional realizers, and actual orbits remain
   distinct.
9. **Model-class transport instead of entailment: not-applicable.** No
   axiom-system classification occurs.
10. **Infinite-family uniformity from finite members: refuted.** The page
    quantifies over every real \(0<\theta<1\), but its
    Gelfond–Schneider step silently assumes \(x^\theta\) algebraic when
    irrational.  The exact resonant member in (d) makes the claimed
    strict strip false.
11. **Consequence sentences as claim surfaces: refuted.** “\(F_\theta(x)\)
    is never an integer,” “every comparison is strict,” the open drift
    strip, and unrestricted oracle termination all fail at the exhibited
    \((\theta,x)\).
12. **Sequence quantifiers carry inventory bounds: passed.** The corner,
    diagonal subclass, fixed-\(c\) family, memberwise cap hypotheses, and
    \(\theta\)-family are each named.  In particular the repaired cap no
    longer transports family size to a member.
13. **Reproducibility notes: refuted.** The pinned page and evidence card
    both advertise `middle_row_checks.py` as `40` checks.  The exact pinned
    command printed `checks=41 fails=0`.
14. **Verdict words spelled in full: passed.** This lot uses
    `refuted-as-stated`.
15. **Certified-bracket functions fail loudly: passed.** The
    \(\theta=1/4\) oracle raises `RuntimeError` after its explicit
    escalation cap; it does not return a cap artifact.
16. **Harness leg with no failing input: passed.** The independent leg
    prints and rejects `--a 72`; the member and cap legs print their own
    red inputs.  Every author mutation listed on the evidence card also
    fired, while the deliberately dead CV3 driver exited \(1\) at its
    asserted mutation.

Under the neighbouring evidence-tests-its-own-clauses discipline, the
universal real-\(\theta\) strictness clause is unwatched: the author leg
tests only \(\theta=1/4\).  Orbit-ensemble deduplication is
not-applicable because no statistical significance claim over merged
orbits is made.

### (c) Weakest steps re-derived

**1. Corrected \(K_0\) cap law.** Since \(2^{hK}/K\to\infty\) and
\((K+2)/(K+1)\downarrow1<2^h\), choose \(K_0\geq1\) with
\[
\gamma2^{hK_0}>K_0+1,\qquad
2^h\geq\frac{K_0+2}{K_0+1}.
\]
If \(\gamma2^{hK}>K+1\), then
\[
\gamma2^{h(K+1)}
>2^h(K+1)\geq K+2.
\]
The ratio on the right only decreases, so induction gives the first
inequality for all \(K\geq K_0\).  Hence
\[
\Phi(p_w(K))\geq2^{\gamma p_w(K)}
\geq2^{\gamma2^{hK}}>2^{K+1}\geq2^K+2.
\]
The final inequality uses \(K\geq1\).  This proves eventual finite
localization and nothing at \(K<K_0\).

**2. Family-to-member transport really is invalid.** The periodic word
\((10)(110)^3\) has period \(11\) and seven ones, so its multiplicative
drift is positive because \(3^7=2187>2048=2^{11}\).  Nevertheless every
length-\(K\) factor is determined by one of the \(11\) starting phases,
so \(p_w(K)\leq11\) for every \(K\).  Thus even positive drift and
membership in a large finite-word inventory do not supply any
memberwise \(p_w(K)\geq2^{hK}\).  The page's repaired refusal to make
that transport is correct.

**3. The universal strict \(\theta\)-strip fails.** Put
\[
y=188\log_2(3)-288,\qquad
\theta=\log_{100}y.
\]
The exact integer comparisons
\[
3^{188}>2^{289},\qquad 3^{188}<2^{298}
\]
give \(1<y<10\), hence \(0<\theta<1/2\).  By construction
\[
100^\theta=y,\qquad
F_\theta(100)
=\frac{y+100(2-\log_2 3)}{\log_2 3-1}=88.
\]
Also \(3^{40}>2^{61}\), so
\(2\log_2 3-3>1/20\), whereas
\(\theta100^{\theta-1}=\theta y/100<1/20\).  Therefore
\(x_0(\theta)<100\) and \(J_0\leq101\).  At the in-range index
\(j=101\),
\[
\delta_j=\lceil F_\theta(100)\rceil-F_\theta(100)=0,
\]
contradicting the asserted \(\delta_j\in(0,1)\) and the strict lower
endpoint of the drift strip.  The invoked Gelfond–Schneider argument
does not apply: from “\(x^\theta\) irrational” one may not infer that
\(x^\theta\) is algebraic irrational.

### (d) Strongest attack

**Blind attack list fixed before reading any audit-shaped file.** I
targeted the carry-tail valuation and sign/lift; both directions of
every lift, branch, and realization equivalence; the diagonal weld;
all firing and factor-count endpoints; the corrected \(K_0\) proof and
family/member seam; and, independently, the universal
\(\theta\)-quantifier and its Gelfond–Schneider step.  Only after fixing
that list did I read `independent_audit.py`, `review_audit.py`, or the
evidence card.

The strongest attack is the symbolic resonant-\(\theta\) construction
in (c), not a numerical approximation.  It refutes an explicit
candidate-proof sentence and its strict-strip consequence for an
in-range \(j\).  A repair can retain arbitrary real \(\theta\) only by
allowing the half-open error interval \([0,1)\), propagating the
corresponding half-open drift strip, and deleting the unrestricted
Gelfond–Schneider/oracle-termination sentence; alternatively it must
state and prove a nonresonance hypothesis.  The page also needs
`L596 (tier 1)` corrected to its live tier \(0\), with the elementary
one-way representative fact proved locally or the consumption removed,
and both `40`-check notes corrected to `41`.

**Structurally disjoint verifier leg.** The author generates only the
\(\theta=1/4\) word by a Stern–Brocot interval oracle and checks forward
recurrences.  The verifier instead chooses the real parameter
symbolically to force an exact ceiling resonance and certifies all
needed inequalities by three independent integer-power comparisons.
It shares neither the author's parameter, interval oracle, nor forward
word generator.  It also enumerates periodic factors by phase rather
than using the author's factor-partition argument.

Exact rerun command:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot3/verify.py
```

Printed output:

```text
LOT3 INDEPENDENT EXACT HARNESS
THETA_INTEGER_WITNESS x=100 a=88 j=101 y_mu_coefficient=188 y_constant=-288 F_value=88 delta_at_j=0
THETA_LOWER_POWER left=499799580528929400138079903574958700644537122001114885706174272852663778107639762446602161 right=994646472819573284310764496293641680200912301594695434880927953786318994025066751066112 relation=1
THETA_UPPER_POWER left=499799580528929400138079903574958700644537122001114885706174272852663778107639762446602161 right=509258994083621521567111422102344540262867098416484062659035112338595324940834176545849344 relation=-1
THETA_DERIVATIVE_POWER left=12157665459056928801 right=2305843009213693952 relation=1
THETA_CONSEQUENCE zero_lt_theta_lt_one_half=1 x0_lt_100=1 J0_le_101=1 strict_strip_false_at_j=101
THETA_RED_INPUT command='python3 verify.py --a 72' rejected=1
MEMBER_TRANSPORT_WITNESS period=10110110110 length=11 ones=7 drift_left=2187 drift_right=2048 max_factor_count=11 horizons=64
MEMBER_RED_INPUT period=10000000000 positive_drift=0 rejected=1
CAP_BOUNDARY old_left_fourth=64 old_right_fourth=256 strict_left=4 strict_right=4
CAP_EVENTUAL_SAMPLE gamma_num=1 gamma_den=4 h=1 K0=5 checked_K=5..14 checks=10
CAP_RED_INPUT gamma_num=1 gamma_den=4 h=1 K=1 old_every_K_strict_claim_rejected=1
VERDICT LOT3 REFUTED-AS-STATED
EXIT=0
```

The mutation command
`python3 .fractal/main.collatz.verify_repair_regrade/harness/lot3/verify.py --a 72`
printed
`THETA_WITNESS_REJECTED x=100 a=72 lower=0 upper=1 derivative=1`
and exited \(1\).

### (e) Dependency check

At filing time the live parent ledger gave L260 tier 2 and L268, L325,
L440, L557, L582, and L683 tier 1, all proved and without a stale mark.
Those rows support, respectively, parity-cylinder rigidity, periodic
closure, the divergent FLOOR package, a second periodic closure, the
different-conductor wrap fence, the full-coset primitive-root death,
and FLOOR itself.  L528/L529 are open targets, not premises.  L34 is a
tier-1 ghost countermodel.  L545 and L568 are tier 0 but occur as
explicit wall/context or conditional-coordinate readings, not as an
unconditional proof engine.

The pinned page at line 251 labels **L596 “tier 1”** and immediately
says that its one-way least-representative direction is used.  Both the
pinned ledger and the live ledger put L596 at **tier 0**.  Under the
page's own consumption wording, (e) therefore fails outright; under a
context-only reading, the rung label is still false and the elementary
direction must be re-derived locally before the citation can be
non-load-bearing.  Lot 1 is `refuted-as-stated`, but this page uses only
its separately re-derived exact carry/lane fragments, not lot 1's false
universal Band base.  No citation cycle is needed for the present
refutation.

### (f) Evidence re-runs and disjoint reproduction leg

Every pinned entry leg was rerun from the fresh `git archive`
extraction with Python 3.13.12.  The aggregate command `python3 main.py`
printed eight named `ok` rows and `EVIDENCE PASS`.  The standalone
primary defaults were then run so that `independent_audit.py` read
freshly regenerated root-level artifacts rather than committed output.
The complete command inventory, from the frozen evidence directory, was:

```sh
python3 main.py
python3 digit_extraction.py
python3 zero_run_coset.py
python3 quantitative_criterion.py
python3 spec_controls.py
python3 diagonal_escape.py
python3 stretch_obstructions.py
python3 explore_twin_cycles.py
python3 independent_verify.py
python3 converge_attack.py
python3 cv4_parity_criterion.py
python3 r1_digit_extraction.py
python3 r2_dictionary.py
python3 r3_criterion_stress.py
python3 r4_diagonal.py
python3 review_audit.py
python3 independent_audit.py
python3 cv3_branch_escape.py  # expected exit 1 by design
cd demand_law_flank
python3 main.py
python3 middle_row_checks.py <scratch> --depth 3000 --factor-starts 2700
python3 mutation_controls.py
```

The printed mutation teeth fired: exact-tail `2187`; wrong-sign
`909774`; discarded-lift `3700`; dropped-correction `81400`; reduced
high-lift `9992`; diagonal wrong-sign `360`; general-\(g\) valuation
checks `4782969`; early-reduction witnesses `27659`; and the six
middle-row mutations all convicted.  The separate implementations
printed `ALL PASS`, `RESULT ALL PASS`, or `REVIEW-AUDIT PASS` at their
advertised scopes.  The independent primary-artifact audit printed:

```text
PASS independent digit audit: 8192 words, 40960 internal tails
PASS independent lifted/sign audit: 239472 state steps
PASS independent affine audit: 35154 cases
PASS independent fixed-perturbation and finite primitive-root controls
PASS independent diagonal escape: 40 strict stages
PASS all primary result artifacts and firing mutations
```

The deliberately failed CV3 construction printed three
`400/400 hops violate exactness` rows and exited \(1\) at
`AssertionError: (400, 400)`, exactly as its evidence card requires.
The folded flank printed:

```text
BAND_TO_DIGIT_TRANSFER PASS depth=2000 factor_starts=1800 certificates=4 family=3 gates=6
MIDDLE_ROW_CHECKS PASS depth=3000 starts=2700 checks=41 fails=0 certificates=4
MUTATION_CONTROLS PASS controls=6 escaped=0
```

The `41` is the actual fresh output and refutes the pinned page/card's
`40`-check reproducibility note.  The structurally disjoint keeper leg,
its exact output, and its red input are recorded in (d).

### Verdict

`refuted-as-stated` — the corrected cap law and the explicit
family-to-member rejection survive exact re-derivation, but the page's
universal real-\(\theta\) nonintegrality/strict-strip claim has an exact
counterexample; its L596 tier label and load-bearing dependency are also
wrong, and its `40`-check reproducibility claim reruns as `41`.

## Lot 4: repetition_length_rigidity

### (a) Restatement

This is an **open lead, tier 0 (author-recorded)** under L528.  The page
labels its repetition law, bounded-depth corollary, and early-square kill
as **candidate proofs awaiting adversarial audit**; the four construction
deaths, finite occurrence scans, survivor census, and density wall are
**computational evidence at their printed horizons**; the currency
judgment and pinch conjecture are **heuristic**.  It neither asserts a
tier nor claims a G2′ kill.

For every positive integer \(x\), every shortcut-\(T\) orbit
\((x_n)\), every time \(k\), every binary block \(w\) of length
\(L\) with \(O\) ones, and every \(j\geq1\) for which the parity word
from \(k\) begins with \(w^j\), the principal law is
\[
2^{L(j-1)}\mid x_{k+L}-x_k.
\]
Thus either \(x_{k+L}=x_k\), making a period-\(L\) cycle, or
\[
L(j-1)\leq\log_2|x_{k+L}-x_k|
\leq\log_2\max(x_k,x_{k+L}).
\]
On a divergent orbit the latter branch applies because shortcut
iterates form a subsequence of the charter-\(C\) orbit and L29(i)
makes that orbit pairwise distinct.  For \(w=110\), the shifted
coordinate obeys \(x+5\mapsto(9/8)(x+5)\), so the repeated cylinder is
equivalently \(8^j\mid x_k+5\); for \(w=10\),
\(x-1\mapsto(3/4)(x-1)\).  L11(3) and L35 are cited only as the
already-filed mechanism/template; the shortcut-\(T\) proof is given
locally to avoid a map-convention transfer.

The aggregate-clearance enemy has \(g_i=1\), with \(d_i=1\) at positive
powers of two and \(d_i=2\) otherwise.  Between indices \(2^k\) and
\(2^{k+1}\) it contains \(2^k-1\) copies of \(110\).  The sharp law
demands \(3(2^k-1)\) bits at the run start, while both enemy blocks obey
\(x'+7\leq(9/8)(x+7)\) and
\(9^{100}<8^{100}2^{17}\).  Consequently every fixed seed eventually
fails the grammar; the stated exact crossover block indices are
\(32,512,524288\) for seeds of respectively \(64,1024,10^6\) bits.
This does not conflict with finite parity-cylinder realizability.  The
finite prefixes at \(8,\ldots,512\) blocks are said to saturate the
valuation demand to within three bits.

Writing \(\lambda=\log_2 3-1<0.585\), the bounded-depth corollary says a
repeated segment of length \(M\), made of copies of a length-\(L\)
block and beginning at \(t\), satisfies
\[
M\leq\log_2(x_0+4)+\lambda t+O(L).
\]
The accompanying “\(0.585\)-fraction” reading is therefore asymptotic
with the displayed seed and \(O(L)\) terms retained.  The page reads
this as excluding sufficiently long low-complexity repeated-block
enemies and points, only heuristically, to the reciprocal
\(1/\lambda\) complexity currency.  It quarantines tier-0 L544's
margin and points to lot 5 for a separate in-tree complexity floor.

The measured H2 equality family consists of all \(d\)-words over
\(\{1,2\}\) with \(g\equiv1\) and limiting \(1\)-density below
\(2-1/\lambda=0.29047\ldots\).  Its parity odd-density is at most
\(2/3\).  The candidate early-square lemma says that if a square
\(w^2\), \(|w|=L\), begins at \(t\leq L\), its demand exceeds its
height supply by at least \(0.22L-c\); hence no positive orbit realizes
a member with unbounded early squares, including unbounded prefix
squares.  The page reports exact finite deaths for the power-of-two
enemy, the characteristic Sturmian member, a naive morphic member, and
a square-free source passed through a suffix-nested code.  The last is
explicitly a counterexample to transporting source square-freeness
through that code.

The density-wall search forbids large squares and high small-period
exponents while enforcing finite density windows.  It walls at 60,000
backtracks through \([0.295,0.310]\), while \([0.310,0.340]\) produces
a \(1200\)-block word of \(1\)-density \(398/1200\) and parity length
\(3202\), with maximum measured demand \(22\).  These are explicitly
test-relative observations.  The heuristic pinch conjecture is that
every infinite member below the NT density threshold has unbounded
repetition demand; the needed orbit kill is the stronger unbounded
demand-minus-supply statement.  No non-consecutive recurrence,
mantissa, clearance, realizability, or G2′ conclusion is claimed.

The finite challenge word uses
\[
B_m=10(110)^m,\quad P=B_3B_4,\quad Q=B_4B_3
\]
and
\[
c=PQQQPQPPPPPP\;P^3QP^4QP^5QP^6Q\cdots.
\]
Every \(P,Q\) macroletter has parity length \(25\), \(16\) ones, and
nine depth letters with two \(1\)'s, giving depth-one density exactly
\(2/9<0.29048\).  The formal anchor recurrence has
\[
B_i-B_{i+1}=5d_i+2-3d_{i+1}\geq1,\qquad
B_i-5(d_i-1)-B_{i+1}=7-3d_{i+1}\in\{1,4\},
\]
so it is a formal NT\(\wedge\)H2 equality-family member, not an
integer-orbit realizer.  Exact certificates include
\(3^{16}>2^{25}\), \(2^{84}<3^{53}\), and
\(2^{125}>5^{53}\).

The generated \(100275\)-letter prefix has no period-\(L>25\) square
starting at \(t\leq L\).  Its \(78401\) maximal periodic stretches are
reported affordable with \(S_0=906\): \(33\) near the boundary receive
the exact check
\[
2^{L(j-1)+t}\leq2^{906}3^{O_t},
\]
and the remaining \(78368\) are separated only by the stated
greater-than-50-bit floating-point guard.  No infinite conclusion is
drawn.  In particular, the proposed marker/inventory proof is expressly
invalid because increasing gaps do not have unique consecutive sums:
\(5+6+7=18\).  The unresolved obligation is a multi-defect uniqueness
theorem for the specific quadratic defect sequence with one-unit edge
slop.  The page separately warns that early-square sieve survival is
strictly weaker than law affordability, kills every \(P\)-padded
infinite tail by the divergent and bounded horns, and leaves the
candidate \(c\) only as a finite test.

Finally, the pinned “How to verify” prose says that `evidence/main.py`
runs **three** named legs, then identifies two standalone reach drivers.
The frozen driver actually declares and executes **four** aggregate
legs, the fourth being `repair_controls.py`.  The evidence card repeats
the three-leg description.  This reproducibility claim is false even
though all four aggregate legs and all standalone legs reran
successfully.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all”: not found.** The density wall,
   finite challenge, and four construction scans retain their sampled or
   finite scopes.
2. **Induction presupposing termination: not found.** The divisibility
   law is a finite affine argument; the infinite enemy contradiction
   compares explicit rates.
3. **Probabilistic/averaging heuristic as proof: not found.** The
   density-wall extrapolation, currency reading, and pinch conjecture are
   labelled computational or heuristic.
4. **Circular use of Collatz-equivalent content: not found.** The page
   proves only a conditional word obstruction and says it is not a G2′
   kill.
5. **Exceptional sets dropped from density: not found.** The
   \(\{1,2\}\), \(g=1\), density-threshold family and the \(P,Q\)
   subfamily remain explicit.
6. **2-adic conjugacy misuse: not found.** Finite parity cylinders,
   integer differences, formal grammar membership, and positive-orbit
   realization are kept separate.
7. **Finite verification overreach: not found.** The \(100275\)-letter
   census, \(78401\) stretches, \(33\) exact boundary checks, wall
   windows, and construction horizons are all fenced.  The infinite
   inventory is explicitly open.
8. **Relaxed/averaged convergence substituted for an orbit: not found.**
   The formal equality grammar and candidate word are never promoted to
   an integer orbit.
9. **Model-class transport instead of entailment: not-applicable.** No
   axiom-system extension is classified.
10. **Infinite-family uniformity from finite members: not found.** The
    finite candidate is counter-pressure only; the conjecture remains a
    conjecture.
11. **Consequence sentences as claim surfaces: refuted.** The
    mathematical consequences survive when their displayed additive
    fences are retained, but “`main.py` ... runs three legs” is itself a
    false coverage consequence.  The bold \(0.585\)-fraction sentence is
    valid only with the immediately preceding seed and \(O(L)\) terms;
    no fence-free pointwise reading was credited.
12. **Sequence quantifiers carry inventory bounds: passed.** The
    repeated block, early-square family, density-wall predicate, and
    candidate inventory are each named, and the failed multi-defect
    inventory is not silently assumed.
13. **Reproducibility notes: refuted.** The page says three aggregate
    legs at lines 323–336 and the evidence card says three at line 30;
    frozen `main.py` has four entries in `LEGS` and the fresh run printed
    four headers plus `EVIDENCE PASS: all four legs passed`.
14. **Verdict words spelled in full: passed.** This lot uses
    `refuted-as-stated`.
15. **Certified-bracket functions fail loudly: not-applicable.** The
    exact rate brackets are integer-power comparisons, not capped
    enclosure routines.  The survivor float ranking is explicitly
    described as a guard rather than a certified bracket.
16. **Harness leg with no failing input: passed.** The independent
    cylinder constructor rejects `--require-stronger`, exhibiting
    \(L=1,j=2,w=0,\Delta=-2\), where \(v_2(\Delta)=1<2\).
    Author-side sharpness, open-density, dead-construction, false
    gap-sum, and crossover controls all fired.

Under the neighbouring evidence-tests-its-own-clauses discipline, the
false three-leg coverage sentence fails immediately.  The main
mathematical clauses have relevant legs; the \(78368\) non-boundary
survivor stretches carry only the page's disclosed floating-point
guard, not an exact-certificate claim.  Orbit-ensemble deduplication is
not-applicable because the page makes no statistical significance claim
over merged orbits.

### (c) Weakest steps re-derived

**1. Repeated-affine divisibility and the shifted sharp case.**  One pass
through \(w\) is
\[
\phi(y)=\frac{3^Oy+c_w}{2^L}.
\]
For \(D_m=x_{k+mL}-x_{k+(m-1)L}\),
\[
D_m=\left(\frac{3^O}{2^L}\right)^{m-1}D_1.
\]
Every \(D_m\) is integral and \(3\) is odd, hence
\(2^{L(m-1)}\mid D_1\); put \(m=j\).  If \(D_1=0\), determinism gives
the cycle; otherwise its absolute value is at least the stated power of
two.  For \(110\), direct composition gives
\[
T^3(y)=\frac{9y+5}{8},\qquad T^3(y)+5=\frac98(y+5).
\]
After \(j\) integral passes, \(9^j(y+5)/8^j\) is integral, so
\(8^j\mid y+5\).  Conversely the residue \(y\equiv-5\pmod{8^j}\) is
the unique cylinder residue for \((110)^j\).  The verifier's independent
dyadic-cylinder enumeration found the minimal valuation
\(L(j-1)\) in all \(90\) cases with
\(1\leq L\leq4\), \(w\in\{0,1\}^L\), \(2\leq j\leq4\); thus the
general exponent cannot be raised.

**2. Enemy crossover, occupancy fence, and early squares.**  Put
\(n=2^k\).  At the enemy's run start the \(n-1\) copies of \(110\)
require \(8^{n-1}\leq x_t+5\), while the preceding enemy blocks give
\[
x_t+7\leq(x_0+7)(9/8)^n.
\]
Thus the run is impossible whenever
\[
8^{2n-1}>(x_0+7)9^n.
\]
Using \(x_0<2^S\), exact integer search gives the first
\((k,n)=(5,32),(9,512),(19,524288)\) at
\(S=64,1024,10^6\), respectively.

More generally, the law gives
\[
M-L\leq\log_2\max(x_t,x_{t+L}).
\]
Since \(x_s+4\leq(x_0+4)(3/2)^{O_s}\), this is
\[
M\leq\log_2(x_0+4)+\lambda t+(1+\lambda)L,
\qquad \lambda=\log_2 3-1<0.585.
\]
This justifies the \(0.585\) reading only with its additive terms, or
asymptotically when they are negligible.  In a
\(\{1,2\},g=1\) member, the parity-one count through \(s\) is at most
\((2/3)s+O(1)\).  If \(w^2\) begins at \(t\leq L\), then
\[
L\leq\log_2\max(x_t,x_{t+L})
\leq C+\lambda\frac23(t+L)
\leq C+\frac43\lambda L<C+0.78L.
\]
Hence \(0.22L<C\); unbounded early squares are impossible for one
positive realizer.

**3. Formal \(P,Q\) membership and the inventory obstruction.**  The
two macroblocks are
\[
\begin{aligned}
P&=1011011011010110110110110,\\
Q&=1011011011011010110110110,
\end{aligned}
\]
each of length \(25\) with \(16\) ones, differing only at zero-based
positions \(12,13\).  Their depth words are
\[
(1,2,2,2,1,2,2,2,2),\qquad
(1,2,2,2,2,1,2,2,2),
\]
so every macroletter has two depth-one letters out of nine.  For all
\(d,d'\in\{1,2\}\),
\[
5d+2-3d'\in\{1,4,6,9\},\qquad
7-3d'\in\{1,4\}.
\]
This proves the asserted formal record and clearance inequalities.
The exact integer comparisons in the disjoint harness confirm the
positive macro drift and both rate certificates.  They do not prove an
infinite repetition inventory: the increasing gap list
\((5,6,7,18)\) already has the collision
\(5+6+7=18\), so the page is correct to reject that proposed proof.

### (d) Strongest attack

**Blind attack list fixed before reading evidence-shaped material.**  I
targeted the affine endpoints and sharpness, the L29/L11/L35 map seam,
all crossover indices, the seed and \(O(L)\) terms behind \(0.585\),
the \(0.22\) early-square budget, the four finite deaths and wall
scope, the \(P,Q\) marker and gap inventory, the guarded \(S_0=906\)
census, and every coverage/mutation sentence.  Only after fixing that
list did I read the evidence card or drivers.

The strongest mathematical counterexample hunt did **not** break the
law: the disjoint residue-cylinder construction exhausts all \(90\)
block/copy combinations at \(L\leq4,j\leq4\), and every combination
has a completion attaining exactly \(v_2(D_1)=L(j-1)\).  It does break
the natural one-rung strengthening, with the positive orbit input
\(x=4\), \(w=0\), \(L=1\), \(j=2\):
\[
T(4)-4=2-4=-2,\qquad v_2(-2)=1,
\]
so \(2^{L(j-1)}=2\) divides but \(2^{Lj}=4\) does not.  This is a
sharpness control, not a refutation of the filed exponent.

The pinned page nevertheless falls under the mandatory
reproducibility audit.  It says the aggregate driver runs three legs;
the frozen tuple is
`(repetition_law.py, enemy_refutation.py, sharpened.py,
repair_controls.py)`, and the fresh output printed all four.  The exact
repair is to change both three-leg descriptions to four, add
`repair_controls.py` as item 4 in the page's aggregate list, and retain
the standalone-driver instructions separately.  No mathematical claim
needs to be weakened on account of this defect.

**Structurally disjoint verifier leg.**  The author scans terminating
orbits of odd seeds below \(4000\) and detects repeated substrings.
The verifier instead constructs the unique residue class of each
parity word modulo \(2^{Lj}\) directly from the affine numerator
congruence, then chooses between two adjacent dyadic completions to
force the minimal valuation.  The enumeration direction, object set,
and construction primitive are different, so the two legs do not share
the author's orbit-termination or substring-scanner bug class.

Exact default rerun:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot4/verify.py
```

Printed output:

```text
CYLINDER_LAW cases=90 exact_minimal_valuations=90 lengths=1..4 copies=2..4
STRONGER_RED_WITNESS L=1 j=2 w=0 delta=-2 v2=1 required_false=2
SHARP_110 cases=20 first_x=3 last_x=1152921504606846971 last_terminal_shift=12157665459056928801
MACRO_MEMBER P=1011011011010110110110110 Q=1011011011011010110110110 parity_length=25 ones=16 depth_length=9 depth_one_count=2 differing_positions=12,13 clearances=1,4 min_anchor_drop=1
CERTIFICATES 3^16=43046721 2^25=33554432 2^84=19342813113834066795298816 3^53=19383245667680019896796723 2^125=42535295865117307932921825928971026432 5^53=11102230246251565404236316680908203125
GAP_SUM_COUNTERCONTROL left=18 right=18 equal=1
EXACT_CROSSOVERS S64_k=5 S64_n=32 S1024_k=9 S1024_n=512 S1000000_k=19 S1000000_n=524288
LOT4_INDEPENDENT_CORE_PASS
```

The command exited `0`.

The failing input is:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot4/verify.py --require-stronger
```

It printed
`REJECTED_RED_INPUT requested=2^(L*j)_divides_delta
witness_L=1 witness_j=2 witness_w=0` and exited \(1\).

### (e) Dependency check

At verdict filing, the live parent ledger puts L11, L29, L35, L577,
L578, L579, and L580 at **proved, tier 1**, with no stale mark; L260 is
**proved, tier 2**.  L29(i) is the only external premise needed for the
divergent-orbit pairwise-distinct sentence.  L11 and L35 identify the
standing mechanism, but the shortcut-\(T\) divisibility law is proved
locally.  L577/L578 name the equality-family and financing vocabulary;
L579/L580 identify untouched non-consecutive recurrence territory.

L544 is **proved, tier 0**, but appears only inside a labelled heuristic
comparison, and the page explicitly refuses to spend its quarantined
margin.  L428 is open and is cited only for finite-cylinder vocabulary,
whose well-defined residue fact is independently checked here.  L528
is the open target.  Lot 5 is cited as a separate, stronger complexity
route rather than as a premise for this law.  Therefore no tier-0 or
stale statement is load-bearing, and the dependency check passes.

### (f) Evidence re-runs and disjoint reproduction leg

Every pinned driver was rerun from the fresh archive with Python
3.13.12, and its printed output was read.  From the frozen evidence
directory the command inventory was:

```sh
python3 -u main.py <fresh-output-directory>
python3 -u family_and_evasion.py
python3 -u pinning.py
python3 -u survivor_word.py
```

The aggregate driver printed, in order, headers for
`repetition_law.py`, `enemy_refutation.py`, `sharpened.py`, and
`repair_controls.py`, followed by:

```text
EVIDENCE PASS: all four legs passed
```

Its law leg printed \(97337\) repetitions, zero violations, and
\(97337/97337\) failures of the false \(2^{Lj}\) strengthening.  The
enemy and sharpened legs printed the exact crossover table
\(64\mapsto32\), \(1024\mapsto512\), \(10^6\mapsto524288\), with the
decimal and integer computations agreeing.  `repair_controls.py`
printed:

```text
REPAIR_CONTROLS PASS gap 5+6+7=18; horizon 100275; 2^125>5^53
```

`family_and_evasion.py` printed four exact family-member passes, the
four advertised construction deaths, a density-open found control, the
NT-window wall, a locator found control, and `OVERALL PASS`.
`pinning.py` printed four wall windows through \([0.295,0.310]\) and the
\([0.310,0.340]\) found control with \(398/1200\), parity length
\(3202\), and maximum demand \(22\).

`survivor_word.py` printed the selected start
`PQQQPQPPPPPP`, \(4011\) macroletters and parity length \(100275\);
no in-range early square; \(78401\) stretches with maximum period
\(2200\); \(S_0=906\) with \(33\) exact near-boundary checks; the
remaining \(78368\) behind the disclosed \(50\)-bit float guard; all
formal-member and rate controls; and
`RESOLVE_SURVIVOR_WORD_PASS`.  Its mutation tooth is the exact
\(5+6+7=18\) collision: deleting that collision or accepting the false
gap-uniqueness lemma makes the repair-control leg red.  The law tooth
would go red on any divisibility violation or if the stronger exponent
never failed; the wall legs require both their wall and open-density
found controls; the survivor leg raises on any census, family, or
certificate failure.

The complete combined printed record is preserved at
`tmp/execute/lot4_all_evidence.stdout`.  The keeper harness and its
red-input output are preserved at
`harness/lot4/verify.py`,
`tmp/execute/lot4_harness.stdout`, and
`tmp/execute/lot4_harness_red.stdout`; its exact output and disjointness
are recorded in (d).

### Verdict

`refuted-as-stated` — the repetition law, its sharp enemy crossover,
the early-square argument, and the finite candidate fences survived
the strongest exact attacks, but the page and evidence card falsely
state that the frozen aggregate driver runs three legs when it runs
four.  Under the binding reproducibility-as-claim rule, that mismatch
refutes the pinned page as stated.

## Lot 5: escape_time_complexity_floor

### (a) Restatement

This is an **open lead, tier 0 (author-recorded)** under L528.  Theorems
A and B and their corollaries are labelled **candidate proofs awaiting
adversarial audit**; the finite battery is **computational evidence**;
the “what this buys” discussion is **prose judgment**.  Nothing is
minted, adopted, ranked, or claimed to prove L528, L529, or Collatz.

The map is the positive shortcut map \(T\); the infinite parity word
\(w\) is read before each step; \(p_w(N)\) counts distinct length-\(N\)
factors; \(O_j\) counts odd letters before time \(j\); and
\[
\alpha=\log_2 3-1,\qquad \kappa=1/\alpha,\qquad
C=\log_2(x_0+1).
\]

**Theorem A** quantifies over every positive integer \(x_0\) whose
shortcut orbit has pairwise distinct values and every factor length
\(N\) for which
\[
\tau(N)=\min\{j\geq0:x_j+1>2^N\}.
\]
It says the factors beginning at \(0,\ldots,\tau(N)-1\) are pairwise
distinct, hence
\[
p_w(N)\geq\tau(N).
\]
On a divergent orbit, L29(i) supplies distinctness and finiteness of
every \(\tau(N)\).  The proof itself needs only a distinct-value prefix.
The cutoff is existentially sharp: the battery contains real-orbit
witnesses where the factor at \(\tau(N)\) collides with an earlier one,
so no one-position extension holds in general.

Since \(U=x+1\) changes by \(U\mapsto3U/2\) at an odd step and by
\(U\mapsto(U+1)/2<U\) at an even step, **Corollary A1** is
\[
p_w(N)\geq\tau(N)\geq
1+\left\lfloor\frac{N-C}{\alpha}\right\rfloor
>\kappa\bigl(N-\log_2(x_0+1)\bigr).
\]
This rederives the \(1.7095\)-slope reading mentioned at tier-0 L544
without consuming L544 or its undefined source-side constant.  The
finite measurement is exactly 198 escaping windows: 126 strict
dominances, overall median ratio \(3.000\), median \(4.181\) on the 51
windows whose comparison floor is at least \(8\), and the deepest
reported comparison \((\tau,\text{floor})=(45,13)\) at
\((x_0,N)=(27,12)\).

**Corollary A2** says that if \(x_0,\ldots,x_J\) are pairwise distinct
and \(X_J=\max_{j\leq J}x_j\), then the factors at \(0,\ldots,J\)
include at least
\[
\frac{J+1}{\lceil X_J/2^N\rceil}
\]
distinct words.  Each factor fixes a residue modulo \(2^N\), and each
such residue contains at most the denominator's number of positive
integers up to \(X_J\).

For a divergent orbit, **Theorem B** defines
\[
G=\limsup_{j\to\infty}\frac{\log_2(x_j+1)}j\in[0,\alpha]
\]
and asserts
\[
\liminf_{N\to\infty}\frac{p_w(N)}N\geq\frac1G,
\]
with \(1/0=+\infty\).  Thus the \(\kappa\) floor is only the weakest,
maximal-growth instance.  The page relates this growth budget to two
other tier-0 surfaces, but says expressly that lot 4 is not a proof
edge and that the common object is a budget rather than a new identity.

Writing the parity word as
\(1^{a_1}0^{b_1}1^{a_2}0^{b_2}\cdots\), **Corollary B2** assumes the
entry depths \(a_r=v_2(x+1)\) are eventually bounded by a fixed
\(A\).  It then has odd density at most \(A/(A+1)\), whence
\[
G\leq\frac{A}{A+1}\log_2 3-1,\qquad
\liminf_N\frac{p_w(N)}N\geq
\frac1{(A/(A+1))\log_2 3-1}
\]
when the denominator is positive.  Exact integer-power brackets give
the displayed rows:
\[
\begin{array}{c|ccccc}
A&1&2&3&5&10\\
10^4G<&-2075&567&1888&3209&4409.
\end{array}
\]
At \(A=1\) the negative growth ceiling excludes a divergent orbit.
The page carries the crucial fence that this assumes **all** late entry
depths bounded, not merely L528's bounded-depth pd subsequence.

For any nondecreasing envelope \(x_n+1\leq\Phi(n)\) on a
distinct-value positive orbit, the page also asserts, for every
\(K\geq1\),
\[
2^K+2\leq\Phi(p_w(K)).
\]
The strict reverse at even one \(K\) excludes a realizer.  The
**corrected cap law** assumes, for one fixed member and fixed
\(\gamma,h>0\),
\[
\Phi(n)\geq2^{\gamma n},\qquad p_w(K)\geq2^{hK},
\]
and concludes the firing inequality is automatically non-strict only
for all sufficiently large \(K\):
\[
\Phi(p_w(K))\geq2^{\gamma2^{hK}}>2^K+2.
\]
It localizes possible firing to a finite initial range and does not
empty that range.  The former every-\(K\) reading fails at
\((\gamma,h,K)=(1/4,1,1)\), whose chosen-envelope fourth powers give
\(64<256\); equality \(4=4\) is the strict-boundary mutation.  Family
cardinality is not transported to memberwise complexity: the
period-\(11\), seven-one word \((10)(110)^3\) has
\(3^7>2^{11}\) but factor complexity at most \(11\).

The finite form sets \(U_i=x_i+1\), lets \(E_j\) count even letters
before \(j\), and defines
\[
Q_j=\prod_{\substack{i<j\\x_i\ {\rm even}}}
\left(1+\frac1{U_i}\right).
\]
The exact pole identity is
\[
U_j2^j=U_0\,3^{O_j}Q_j.
\]
**Lemma Q**, on every distinct-value prefix, is
\[
1\leq Q_j,\qquad Q_j^2\leq2E_j+1.
\]
The lower value \(1\) is attained before the first even step, while the
square-root exponent is sharp because
\[
W_E=\prod_{m=1}^E\left(1+\frac1{2m+1}\right),\qquad
\frac{2E+3}{3}\leq W_E^2\leq2E+1.
\]
Consequently
\[
(U_0\,3^{O_j})^2\leq(U_j2^j)^2
\leq(U_0\,3^{O_j})^2(2E_j+1),
\]
and
\[
G=\limsup_j\frac{O_j\log_2 3-j}{j}
\]
exactly, with no Cesàro or divergence input in the error estimate.

The **finite floor criterion** assumes a distinct-value prefix and, for
fixed \(N,j\), the finite collection of inequalities
\[
(U_0\,3^{O_i})^2(2j+1)\leq4^{N+i}
\quad(0\leq i\leq j).
\]
It concludes \(x_i+1\leq2^N\) for every \(i\leq j\), hence
\(\tau(N)>j\) and \(p_w(N)\geq j+1\).  The **sharp bounded-depth
budget** says that if every odd state before \(j\) has entry depth at
most \(A\), then
\[
(A+1)O_j\leq A(j+1),
\]
with equality on the \(1^A\) prefix.  At \(A=1\) this yields the exact
finite extinction inequality
\[
4\cdot4^j\leq3U_0^2\,3^j(2j+1);
\]
therefore no infinite distinct-value positive orbit has every odd value
congruent to \(1\bmod4\).

The scope section states that these are necessary lower bounds only:
there is no complexity upper bound, no attack on L528's weaker face,
no literature-priority claim, and no route adoption.  The missing
ingredient is a face-specific upper bound below the growth-graded
linear floor.

The pinned evidence is exact on its advertised **default** domain and
the default command reproduces every quoted count.  However its helper
`kappa_floor(seed,n)` is documented without a domain fence as the exact
integer floor, then silently executes `break` when
`candidate > 4096`.  On \((seed,n)=(2,10000)\) it returns \(4097\);
exact binary search gives \(17093\), and candidate \(4097\) itself
still satisfies the defining inequality.  Thus the evidence artifact's
unfenced exact-function contract and fail-loud requirement are false.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all”: not found.** The depth ceiling is
   eventually universal by hypothesis; sampled window statistics are
   not used in the proofs.
2. **Induction presupposing termination: not found.** Lemma Q's
   induction is finite, and the \(G=0\) argument uses arbitrary positive
   \(G'\), not an assumed escape rate.
3. **Probabilistic/averaging heuristic as proof: not found.** The
   growth identity is pointwise and its error has an explicit logarithmic
   bound.
4. **Circular use of Collatz-equivalent content: not found.** The page
   supplies only necessary complexity floors and names the missing upper
   bound.
5. **Exceptional sets dropped from density: not found.** The
   eventually bounded-entry-depth inventory and L528's weaker pd
   inventory are explicitly separated.
6. **2-adic conjugacy misuse: not found.** The parity-residue bijection
   is used only on positive integer values, with distinctness and
   archimedean height supplied separately.
7. **Finite verification overreach: refuted in the evidence helper.**
   The default counts remain fenced, but `kappa_floor` silently returns
   its iteration-cap artifact on an unfenced input instead of reporting
   exhaustion.
8. **Relaxed/averaged convergence substituted for an orbit: not found.**
   All orbit conclusions use exact shortcut states; word-only criteria
   are stated as necessary conditions.
9. **Model-class transport instead of entailment: not-applicable.** No
   axiom-system extension is classified.
10. **Infinite-family uniformity from finite members: not found.** The
    corrected cap is fixed-member and eventual, and the periodic member
    blocks family-to-member transport.
11. **Consequence sentences as claim surfaces: refuted.** The theorem
    consequences survive, but the helper's docstring consequence
    “this is the dossier's floor, written as an exact integer power
    comparison” fails on the exhibited input.
12. **Sequence quantifiers carry inventory bounds: passed.** Distinct
    prefixes, all late entry depths, fixed members, fixed \(\gamma,h\),
    and the finite criterion's full \(i\leq j\) inventory are explicit.
13. **Reproducibility notes: refuted in scope, passed at defaults.** The
    root command exactly reprinted all advertised default counters and
    controls, but the evidence card's unrestricted exact-arithmetic
    description and the helper's unrestricted floor contract omit the
    \(4096\) cap.
14. **Verdict words spelled in full: passed.** This lot uses
    `refuted-as-stated`.
15. **Certified-bracket functions fail loudly: refuted.** At the live
    cap condition `kappa_floor` executes `break` and returns \(4097\);
    it neither raises nor marks the result uncertified.  The exact value
    on the same input is \(17093\).
16. **Harness leg with no failing input: passed.** The independent
    harness rejects both `--require-q-le-2` with
    \(W_4=128/63>2\) and `--expect-capped-kappa-exact` with
    \(4097\ne17093\).

Under the neighbouring evidence-tests-its-own-clauses discipline, all
default mathematical counters have red-capable assertions and mutation
controls; the silent-cap branch is the exception and is the filed
defect.  Orbit-ensemble deduplication is not-applicable because no
significance claim over merged orbits is made.

### (c) Weakest steps re-derived

**1. Escape-time injection and both counting floors.**  A length-\(N\)
shortcut parity word determines one residue modulo \(2^N\).  If
\(0\leq i<j<\tau(N)\) have equal factors, then
\[
2^N\mid x_j-x_i.
\]
Distinctness makes the difference nonzero, hence at least \(2^N\).
But \(x_i+1,x_j+1\leq2^N\), so
\[
|x_j-x_i|\leq\max(x_i,x_j)-1\leq2^N-2,
\]
a contradiction.  This proves Theorem A without divergence.  Moreover
\[
U_j\leq U_0(3/2)^j=2^{C+\alpha j}.
\]
Every integer \(j\leq\lfloor(N-C)/\alpha\rfloor\) is therefore before
escape, giving the exact \(1+\lfloor\cdot\rfloor\) floor; the strict
real-valued inequality follows from \(1+\lfloor y\rfloor>y\).
For A2, a fixed residue class has at most
\(\lceil X_J/2^N\rceil\) representatives in
\(\{1,\ldots,X_J\}\); dividing \(J+1\) positions by that occupancy
gives the result, including the residue-zero boundary.

**2. Pole correction, Lemma Q, and the finite criterion.**  The exact
updates are
\[
U_{i+1}=\frac32U_i\quad(x_i\ {\rm odd}),\qquad
U_{i+1}=\frac12U_i\left(1+\frac1{U_i}\right)
\quad(x_i\ {\rm even}),
\]
which multiply to the pole identity.  Sort the \(E=E_j\) distinct even
values increasingly.  The \(r\)-th is at least \(2r\), so its
\(U\)-value is at least \(2r+1\), giving \(Q_j\leq W_E\).
If \(W_{E-1}^2\leq2E-1\), then
\[
W_E^2\leq(2E-1)\left(\frac{2E+2}{2E+1}\right)^2
\leq2E+1;
\]
the last cleared-denominator inequality differs by \(6E+5>0\).
Also
\[
\left(\frac{2m+2}{2m+1}\right)^2
\geq\frac{2m+3}{2m+1},
\]
whose product telescopes to \((2E+3)/3\).  Substitution into the pole
identity proves the two-sided exchange.  If the finite criterion holds,
then for every \(i\leq j\)
\[
(U_i2^i)^2\leq(U_0\,3^{O_i})^2(2E_i+1)
\leq(U_0\,3^{O_i})^2(2j+1)\leq4^{N+i},
\]
so \(U_i\leq2^N\) and the stated factor floor follows.

**3. Growth grading, depth budget, firing, and the repaired cap.**  The
pole bound gives
\[
\frac{\log_2U_j}{j}
=\frac{O_j\log_2 3-j}{j}
+O\!\left(\frac{\log j}{j}\right).
\]
For any \(G'>G\), all sufficiently late values satisfy
\(U_j\leq2^{G'j}\); finitely many early values are below \(2^N\) for all
large \(N\).  Hence all
\(i\leq\lfloor N/G'\rfloor\) precede escape, so
\(\liminf p_w(N)/N\geq1/G'\).  Letting \(G'\downarrow G\) proves
Theorem B; if \(G=0\), allowing every \(G'>0\) makes the lower bound
infinite.

If every \(1\)-run has length at most \(A\), and a length-\(j\) prefix
contains \(R\) such runs, then
\[
O_j\leq AR,\qquad j-O_j\geq R-1,
\]
so \((A+1)O_j\leq A(j+1)\).  This yields B2 after ignoring a finite
initial segment.  Separately, among positions
\(0,\ldots,p_w(K)\), two factors coincide.  Their distinct positive
values differ by at least \(2^K\); the larger is at least \(2^K+1\),
so its shifted value, and hence the envelope, is at least \(2^K+2\).
Finally, for fixed \(\gamma,h>0\),
\(\gamma2^{hK}/(K+1)\to\infty\); thus eventually
\(\gamma2^{hK}>K+1\), and exponentiation yields
\[
\Phi(p_w(K))\geq2^{\gamma2^{hK}}>2^{K+1}\geq2^K+2.
\]
Nothing in this step controls the finite initial range.

### (d) Strongest attack

**Blind attack list fixed before reading evidence-shaped material.**  I
targeted the \(\tau\) endpoints and cutoff quantifier; every floor,
ceiling, and \(+2\); the \(G=0\) order of limits; eventual-depth
boundaries; the global-factor pigeonhole; memberwise CAP quantifiers;
the pole correction, sorted-even majorization, and finite criterion;
run-prefix edges; and every executable cap or mutation.  Only after
fixing this list did I inspect the evidence card or driver.

The strongest mathematical attacks failed: direct construction of all
\(8190\) parity cylinders through length \(12\) found a bijection in
every length; exhaustive residue occupancy found all \(1024\) A2 cases
sharp; all \(8178\) nonzero finite run words through length \(12\)
obeyed the bounded-depth budget; and exhaustive even-set optimization
recovered Lemma Q's extremal product.

The evidence artifact itself did fail.  Frozen `main.py:61-74` contains
an otherwise unbounded `kappa_floor(seed,n)` docstring, but after
incrementing `candidate` it silently breaks at \(4097\).  The actual
frozen function was imported and called:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot5/probe_frozen_cap.py \
  .fractal/main.collatz.verify_repair_regrade/tmp/frozen/math/spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/evidence/main.py
```

It printed:

```text
ACTUAL_FROZEN_KAPPA_CAP seed=2 N=10000 returned=4097 exact_floor=17093 returned_candidate_still_admissible=1
FROZEN_CAP_DEFECT_CONFIRMED
```

The probe exited `0`.

This is an exact falsification: the returned candidate has not even
crossed the defining boundary.  The repair shape is to delete the
linear cap in favor of an exact exponential/binary search, or to raise
loudly when the cap is reached; it must also add this input as a
mutation.  No theorem prose needs weakening, and the default-domain
counts remain valid.

**Structurally disjoint verifier leg.**  The author scans forward
pre-repeat orbits for seeds in fixed ranges.  The verifier constructs
each parity cylinder backwards through its dyadic affine congruence,
enumerates interval residue occupancies without an orbit, and maximizes
the correction product over subsets of distinct even integers.  These
routes do not share the forward-orbit generator, repeat cutoff, or
pair-scanner bug classes.

Exact default rerun:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot5/verify.py
```

Printed output:

```text
PARITY_BIJECTION lengths=1..12 words=8190 unique_residues=8190
COUNTING_OCCUPANCY X=1..128 N=1..8 checks=1024
LEMMA_Q_EXTREMAL subsets=256 bound_checks=256 first_Q_gt_2_E=4 first_Q_gt_2_num=128 first_Q_gt_2_den=63
RUN_BUDGET lengths=1..12 checks=8178 equality_witnesses=24
KAPPA_CAP_COUNTEREXAMPLE seed=2 N=10000 frozen_return=4097 exact_floor=17093 returned_candidate_still_admissible=1 first_inadmissible_m=17093
CAP_MEMBER_CONTROLS fourth_power_lhs=64 fourth_power_rhs=256 strict_boundary=4=4 drift_lhs=2187 drift_rhs=2048 period_complexity_cap=11
LOT5_INDEPENDENT_CORE_PASS_ARTIFACT_CAP_REFUTED
```

The command exited `0`.

The commands

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot5/verify.py --require-q-le-2
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot5/verify.py --expect-capped-kappa-exact
```

respectively rejected \(Q\leq2\) at
\((E,W_E)=(4,128/63)\) and rejected \(4097=17093\); each exited \(1\).

### (e) Dependency check

At verdict filing the live parent ledger gives L260 **proved, tier 2**
and L11, L29, L31, L45, and L521 **proved, tier 1**, all without stale
marks.  L260 supplies the parity-vector bijection and growth ledger;
L29(i) supplies divergent-orbit distinctness; L31, L521, L11, and L45
are comparison mechanisms or the cited run-depth identity.  The key
Theorem A, Lemma Q, growth limit, and run budget are also rederived
locally above.

L544 is **proved, tier 0**, but the page uses it only to identify an
older recorded slope and explicitly refuses its rider and margins.
L528 and L529 are open targets.  Lot 4 is a tier-0 related surface and,
in this batch, is `refuted-as-stated`; this page says explicitly that
its equal-factor collision is derived locally and lot 4 is **not** a
proof edge.  The other tier-0 route and collision pages are likewise
context only.  No load-bearing dependency is tier 0 or stale, so (e)
passes.

### (f) Evidence re-runs and disjoint reproduction leg

The sole pinned driver was rerun from the fresh archive with Python
3.13.12:

```sh
python3 evidence/main.py --output <fresh-output-file>
```

The first wrapper did execute and print the driver but then tripped over
zsh's read-only variable name `status`; no result was booked from that
wrapper.  The repaired wrapper reran from scratch, read the printed
output, separately read the generated file, byte-compared the two
bodies, and printed `PRINTED_ARTIFACT_MATCH=1`.

The fresh frozen run printed `OVERALL=PASS` and:

```text
factor_residue_identification_checks=622050
factor_residue_identification_failures=0
escape_windows=198
kappa_dominance_failures=0
strictly_above_kappa_floor=126
cutoff_sharpness_witnesses=10
counting_form_checks=198
pole_identity_checks=2762
lemma_q_checks=10012
q_equals_one_witnesses=300
q_gt_2_witnesses=283
two_sided_exchange_checks=10012
bounded_depth_budget_checks=9716
budget_equality_witnesses=190
worst_case_sharpness_checks=2000
finite_floor_criteria_certified=1967
finite_floor_heights_certified=1967
```

The bounded-depth rows reprinted
\(-2075,567,1888,3209,4409\) over \(10000\).  The repair controls
printed fourth powers \(64<256\), strict boundary \(4=4\), period
length \(11\), seven ones, factor-complexity cap \(11\),
`1/0=+infinity`, and `eventual finite localization only`.

The default mutation teeth fired: zero residue-identification,
dominance, counting, and height failures; nonvacuous cutoff collisions;
\(Q=1\) and \(Q>2\) witnesses; run-budget equalities; both sides of
the extremal product; and the corrected CAP/member controls.  The
missing tooth is the live `candidate > 4096` branch: it silently returns
instead of failing.  The exact probe and both verifier red inputs in
(d) supply the counterexample and the required negative controls.

Complete output is at `tmp/execute/lot5_evidence.stdout`; the generated
artifact is `tmp/execute/lot5_main.out`.  The disjoint keeper sources
are `harness/lot5/verify.py` and
`harness/lot5/probe_frozen_cap.py`, with outputs at
`tmp/execute/lot5_harness.stdout`,
`tmp/execute/lot5_harness_red_q.stdout`,
`tmp/execute/lot5_harness_red_cap.stdout`, and
`tmp/execute/lot5_frozen_cap_probe.stdout`.

### Verdict

`refuted-as-stated` — Theorem A, both counting forms, growth grading,
Lemma Q, the finite criterion, the run budget, and the corrected cap
survived independent exact attack.  The pinned evidence artifact does
not: its unfenced exact `kappa_floor` silently returns a live cap
artifact (\(4097\) instead of \(17093\)) rather than failing loudly.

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
| 3 | `band_to_digit_transfer` | `refuted-as-stated` |
| 4 | `repetition_length_rigidity` | `refuted-as-stated` |
| 5 | `escape_time_complexity_floor` | `refuted-as-stated` |
| 6 | `mechanism_reach_ceiling` | PENDING |
| 7 | `L583/L584 remint pair` | PENDING |
