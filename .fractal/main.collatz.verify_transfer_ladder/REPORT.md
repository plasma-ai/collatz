# Transfer-ladder verification report

## Header — vehicle and freeze

- **Verify vehicle:** `main.collatz.verify_transfer_ladder`, a non-author
  verify steward.
- **Frozen branch:** `main.collatz`.
- **Pinned commit:** `363fde285d4b853069cfe1c820ea5d7b50278498`.
- **Verification order in this report:** Lots 1, 2, 3, 4, and 5, in that
  order. Lots 2--3 consume Lot 1's growth-band section; Lot 5 imports Lot
  3's transfer consequences and frames Lot 4's repetition reading. Every
  batch-internal dependency is reconciled in the consuming lot's part (e).
- **Frozen claim and code trees read:**

  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/`
  - `math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/`

- **Frozen dependency pages face-read:**

  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/garcia_tal_floor_import/_index.md`
  - `math/spine_potential/L683_garcia_tal_floor/_index.md`
  - `math/g2_divergence/L568_coset_minimum_reduction/_index.md`
  - `math/g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/fixed_conductor_class_demands/_index.md`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index.md`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/_index.md`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index.md`
  - `math/wall/wallb/d1/L260_schedule_rigidity/_index.md`
  - `math/g2_divergence/zeta/L268_chi_completeness_rotation/_index.md`
  - `math/wall/foundations/L29_divergence_dichotomy/_index.md`
  - `math/wall/foundations/L31_divergent_boundary_conditions/_index.md`
  - `math/wall/foundations/L45_depth2_reentry_forcing/_index.md`
  - `math/g2_divergence/b1/L11_divergent_aperiodic_parity/_index.md`
  - `math/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index.md`
  - `math/g2_divergence/div/L325_divclose_equivalence_package/_index.md`
  - `math/g1_tower/L521_lock_pinch_package/_index.md`
  - `math/g1_tower/L577_anchor_clearance_reduction/_index.md`
  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/aggregate_clearance_is_ledger_visible/_index.md`

- **Governing and live-tier surfaces read:** `wiki/anatomy.md`,
  `wiki/nodes/verify.md`, `wiki/approach_vetting.md`, and the parent
  branch's committed `math/lemmas.md`. The latter was read by `git show`,
  never by merging the parent.
- **Artifact acquisition:** the five frozen lot trees and each cited
  dependency face were extracted with
  `git archive 363fde285d4b853069cfe1c820ea5d7b50278498`; no verdict rests on
  working-tree bytes.
- **Arithmetic:** every verifier verdict-bearing check uses Python integers
  and `fractions.Fraction`. Certified logarithm comparisons use rational
  atanh intervals and raise unless the interval decides the sign.

The verdict applies to the whole frozen statement, including consequence and
reproducibility sentences. A named surviving core is not a partial promotion:
under the corpus law a whole-page refutation remains a refutation.

## Independence

The first-pass results for Lots 1--2 were printed during PREPARE/EXECUTE and
are preserved in
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/prev/from_57.1/independence.txt`.
The later fresh isolation prints are recorded in
`.fractal/main.collatz.verify_transfer_ladder/memory/isolation.md` and quoted
again in the corresponding lot sections.

```text
## worktree and merge state
## main.collatz.verify_transfer_ladder
?? .fractal/main.collatz.verify_transfer_ladder/
MERGE_HEAD ABSENT
## merge commits main.collatz..HEAD
## merge base
363fde285d4b853069cfe1c820ea5d7b50278498
## pin resolves
363fde285d4b853069cfe1c820ea5d7b50278498
## subscriptions
[]
## inbox
[]
```

Thus:

1. the committed worktree was clean apart from this node's own untracked
   surface, `MERGE_HEAD` was absent, and there was no merge commit beyond the
   parent;
2. the merge-base against `main.collatz` was still the first-iteration pin
   `363fde285d4b853069cfe1c820ea5d7b50278498`;
3. that pin still resolved;
4. the audited artifact came from `git archive` at that pin, not a working
   tree.

The subscription table and inbox were empty at every PREPARE. None of the
five frozen lot trees contains an `audit.md`. Each independent attack list
was fixed on this node's own surface before that lot's committed output was
opened. No other node's `.fractal` surface was read.

## Lot 1 — `floor_forced_word_law`

### (a) Restatement

The frozen page is an open, author-recorded **tier-0 lead**. Its owning front
adopts the package only as an optional prover hypothesis outside the residual
statement, because its counting-fence witnesses also satisfy the package. It
does not assert a verification tier for any new composition.

For the shortcut map

\[
T(x)=
\begin{cases}
(3x+1)/2,&x\ \text{odd},\\
x/2,&x\ \text{even},
\end{cases}
\]

fix any divergent positive orbit. At consecutive anchors \(x_{r_j}\), the page
defines

\[
x_{r_j}+1=2^{d_j}m_j,\quad A_j=3^{d_j}m_j,\quad
g_j=v_2(A_j-1),\quad u_j=\frac{2^{g_j}-1}{A_j},
\]

\[
D_j=\sum_{i<j}d_i,\quad E_j=\sum_{i<j}g_i,\quad
\rho_j=(\log_2 3-1)D_j-E_j,\quad
P^{\rm ev}_N=\prod_{j<N}(1+u_j).
\]

Here \(\rho\) is not L325's odd-clock ratio
\(R_p=3^p/2^{e_p}\).

The **forced package**, quantified over every divergent positive orbit, is:

\[
\sum_p\frac1{z_p}<\infty,\qquad
\sum_j\frac1{x_{r_j}}<\infty,\qquad
\sum_j u_j<\infty,\qquad P^{\rm ev}_\infty<\infty,
\]

\[
\sum_j2^{-\rho_j}<\infty,\qquad
\sum_j\frac{2^{g_j}}{A_j}<\infty.
\]

The first series ranges over all odd orbit points and the second over anchors;
the page claims the two are comparable within factor \(3\). It also invokes
L325(c), at that row's standing, to obtain the distinct odd-clock product and
renormalized-value limits, convergence of
\(\sum_p2^{e_p}/3^p=\sum_p1/R_p\), and convergence of the dyadic occupancy
sum. It expressly does not identify \(P^{\rm ev}\) with L325's
\(P^{\rm odd}\).

The imported FLOOR hypothesis is also said to discharge L325(e): for every
divergent positive shortcut-\(T\) orbit and every fixed \(W\),
only finitely many elapsed times are \(W\)-tame. At odd-clock position \(p\),
this is asserted equivalent to \(R_p\le 2^W\), hence to
\(R_p\to\infty\), denoted `NT`. The page claims a second route to the same
conclusion from \(\sum2^{-\rho_j}<\infty\). No clause of tier-0 L393 is to
be consumed.

Consequently, every anchor word with
\(\sum_j2^{-\rho_j}=\infty\) is excluded from realization by a divergent
positive orbit. The converse is explicitly not claimed. The target-\(1/2\)
adaptive word is excluded; conditional on the named tier-0
`near_critical_sparse_selection_fence` candidate, every specified Family-N
band member with \(G_n\equiv0\) and \(\Delta_0\ge7\) is excluded for every
\(n\). No all-\(n\) assertion is made for the two-letter family.

The page then constructs a **grammar word, not an orbit**. Put

\[
\alpha=\log_2(9/8),\qquad\beta=\log_2(4/3),\qquad
\tau_j=2\log_2(j+2),
\]

take \(g_j=1\), \(d_j\in\{1,2\}\), choose \(d_j=2\) for \(j<74\), and
thereafter choose \(2\) exactly when \(\rho_j<\tau_j\). For every
\(j\ge74\) it claims

\[
|\rho_j-\tau_j|<1.
\]

It claims the exact base fences

\[
9^{73}<8^{73}75^2,\qquad 9^{74}>8^{74}76^2
\]

and the induction certificates

\[
8\cdot77^2<9\cdot76^2,\qquad
2\cdot77^2<3\cdot76^2.
\]

Thus `NT` and convergence of \(\sum2^{-\rho_j}\) hold at the grammar
level. With anchor positions \(p_j\) and \(S_j=3d_j-2p_j\), it claims

\[
S_j-S_{j+1}=5d_j+2-3d_{j+1}\ge1,\qquad
Q_j=3d_{j+1}-2\in\{1,4\},
\]

so every anchor is a strict suffix record and H2 holds at rung \(V=1\).

More generally, for every nondecreasing target \(\tau\) whose increments
\(\Delta_j\) lie in \((0,\alpha)\) from some \(J_0\) and satisfy

\[
\sum_{j\ge J_0}(\alpha-\Delta_j)=\infty,
\]

the all-two prefix reaches a first crossing \(J\), and the same greedy rule
gives \(|\rho_j-\tau_j|<1\) for all \(j\ge J\). The divergent-gains
hypothesis is explicitly load-bearing; the page gives
\(\tau_j=\alpha j+2^{-j}\) as the counterpattern when it is omitted. For
every \(c>0\), taking \(\tau_j=c\log_2(j+2)\) makes
\(2^{-\rho_j}\) lie within factor \(2\) of \((j+2)^{-c}\). Hence the exact
ledger threshold is \(c=1\): divergence and orbit exclusion for \(c\le1\);
convergence, `NT`, and H2 at \(V=1\) for \(c>1\). Slowly varying
convergent targets are included. Every such object remains only a depth/gap
grammar.

The page distinguishes the finite even-factor bank from L579's mantissa
inventory. Conditional on a divergent gap-one realization, it claims both a
finite \(P^{\rm ev}\) and unbounded \(m_j\). It also claims the finite bank
turns L579(vi)'s logarithmic telescope error into an orbit-dependent constant:

\[
\sum_{n<N}\log_2(1+u_n)=\log_2P^{\rm ev}_N
\le \frac{\sum_nu_n}{\ln2},
\]

uniformly in \(N\).

At the **mantissa rung**, every statement is conditional on a hypothetical
positive realization. The exact hop and matching conditions are

\[
2^{g_j+d_{j+1}}m_{j+1}
=3^{d_j}m_j+(2^{g_j}-1),
\]

\[
v_2(3^{d_j}m_j+2^{g_j}-1)=g_j+d_{j+1}.
\]

Every \(N\)-hop word has exactly one odd initial mantissa class modulo
\(2^{1+H_N}\), where \(H_N=\sum_{j<N}(g_j+d_{j+1})\); the nested classes
define one \(m_*\in\mathbb Z_2\), and positive realization is equivalent to
\(m_*\in\mathbb Z_{>0}\). With the stated carry recursion,

\[
2^{H_N}m_N=3^{D_N}m_0+C_N.
\]

For the greedy gap-one word, \(S_N=C_N/3^{D_N}\) is claimed to converge and

\[
\frac{(N+2)^2}{2}<\frac{3^{D_N}}{2^{H_N}}<4(N+2)^2,\qquad
0<S_\infty-S_N<\frac1{3(N+1)}
\]

for every \(N\ge74\). Thus every positive realization has genuinely
quadratic \(m_N\) and anchor growth; this is consistency, not exclusion.

The sign fence is explicit. On the plus lane the constant word has
\(8m'=9m+1\), 2-adic seed \(-1\), and no positive realization; on the
\(3x-1\) twin it has \(8m'=9m-1\), seed \(+1\), and the
\(5\to7\to10\to5\) cycle. No mantissa conclusion is sign-blind.

For every eventually periodic word, the page writes its period map as

\[
m\longmapsto\frac{3^Dm+C}{2^H},\qquad
m^\dagger=\frac{C}{2^H-3^D},
\]

and uses the 2-adic valuation identity to force any integer realization onto
that fixed point. Expanding periods have negative \(m^\dagger\); the page then
says every contracting period closes into a cycle. It also gives exact seed
cylinder masses for the gap-one depth-\(\{1,2\}\) class and a Terras-style
finite-seed count, but expressly says measure zero does not exclude a single
realizing seed.

Finally, for every \(N\), \(r_N\) is the least positive representative of
the length-\(N\) cylinder. Positive realization implies \(m_0\ge r_N\) for
all \(N\), and is claimed equivalent to boundedness of the nondecreasing
sequence \((r_N)\). At the finite rung \(N=6000\), the page reports
\(\operatorname{bits}(r_{6000})=16298\), whence
\(m_0\ge2^{16297}\) and \(x_{r_0}>2^{16298}\). It further says that each
additional prefix raises the floor at rate \(2^{H_N}\), while disclaiming any
proof that \((r_N)\) is unbounded. The endpoint-coset route is claimed to
collapse by an exact identity to the same boundedness obligation; no finite
truncation can exclude the word.

The twin conclusion is only conditional: no twin FLOOR is filed. Conditional
on such a twin import, the signed product would converge absolutely after a
finite prefix. No plus-lane bank equivalence is transported. The page closes
with the fences that no L393 clause, no L528 conclusion, no divergent orbit,
and no Collatz proof has been supplied; the remaining target is the
integrality of one 2-adic point for each aperiodic word, later expressed as a
band-to-digit transfer.

### (b) Checklist verdicts

The eight canonical modes and eight named patterns from
`wiki/nodes/verify.md` are each adjudicated:

1. **“Almost all” upgraded to “all” — pass.** The only all-orbit FLOOR use
   is attributed to L683's all-divergent-orbit theorem. The finite counting
   statements are not promoted to all words or all seeds.
2. **Induction presupposes termination — pass.** The band crossing is proved
   from the divergent sum of positive gains. The page explicitly records that
   positive gains alone would not suffice.
3. **Probabilistic/averaging heuristic presented as proof — pass.** The
   Terras count is stated as nonexclusive, and no random-word inference proves
   non-realization.
4. **Circular use of a Collatz-equivalent statement — pass.** Realization and
   bounded-cylinder equivalences are used to state the remaining obligation,
   not to discharge it.
5. **Exceptional sets dropped from density arguments — not applicable.** No
   density theorem is used to pass from almost every word to the singled-out
   greedy word.
6. **2-adic conjugacy misuse — pass on the surviving core.** The page
   distinguishes the unique 2-adic point from a positive rational integer and
   does not infer integer realizability from shift behavior.
7. **Finite verification used beyond base-case coverage — pass on the
   mathematical core.** The \(N=6000\) floor is explicitly finite evidence;
   the infinite band and periodic conclusions are assigned analytic
   arguments.
8. **Relaxed/averaged convergence substituted for an orbit — pass.** Every
   depth/gap construction is repeatedly fenced as a grammar rather than an
   orbit.
9. **Model-class transport instead of entailment — pass.** The page says
   ledger satisfiability is not THEOREM-U realizability and does not classify
   the orbit problem by its grammar models.
10. **Infinite-family uniformity from finitely many instances — pass on the
    band lemma.** Its constants and target hypotheses are quantified
    analytically; finite replays are not its proof.
11. **Consequence sentences are claim surfaces — fail.** The sentence
    “Each further prefix raises the floor at rate \(2^{H_N}\)” is false under
    its ordinary strict-rise reading: the exact extension \(N=75\to76\)
    leaves the least representative unchanged. The unqualified sentence
    “every period below that drift closes into a cycle” is also too strong:
    a contracting period can have a positive nonintegral rational fixed
    point. Repair the first to “the floor is nondecreasing; every nonzero jump
    is an integer multiple of the old modulus,” and the second to “every
    positive **integral realization**, if one exists, is periodic.”
12. **Sequence quantifiers carry inventory bounds — pass.** The band,
    anchors, gap-one class, hypothetical realizations, and finite ranges are
    named before their quantifiers.
13. **Reproducibility notes are claims — fail.** The documented default
    `mantissa_layer.py` run advertises \(8000\) hops, \(270\) words, and
    \(231672\) odd seeds but prints \(16000\), \(1088\), and \(6487200\).
    Its “exact int/Fraction, no floats” label conflicts with the emitted
    binary float `336.5685729980469`. The page's “every family carries a
    firing mutation” is also false as enforced: neutralizing the
    `c2_error_upgrade` red counter still leaves `OVERALL PASS`.
14. **Verdict words spelled in full — not applicable to the frozen claim.**
    It carries no verifier verdict. This report spells both verdict words in
    full.
15. **Certified-bracket functions fail loudly — pass.** The frozen proof
    comparisons relevant to the band are exact integer comparisons, not
    capped routines returning undecided brackets as certificates.
16. **Harness leg with no failing input — fail.** In
    `converge_claims.py:c2_error_upgrade`, `red_fires` is reported but omitted
    from the returned `pass` predicate. A mutant changing
    `red_fires += 1` to `red_fires += 0` still printed `OVERALL PASS`.

Under the two home-page disciplines, dedupe-before-testing is not applicable
because no orbit-ensemble significance claim is made. The
evidence-tests-its-own-clauses discipline fails where the strict floor-rise
and integral-cycle clauses lack red tests and where the `c2_error_upgrade`
red counter is not gated.

### (c) Weakest steps re-derived

**1. The growth band's own chain.** A depth-two, gap-one letter changes
\(\rho\) by

\[
2(\log_2 3-1)-1=\log_2(9/8)=\alpha,
\]

while a depth-one, gap-one letter changes it by

\[
(\log_2 3-1)-1=-\log_2(4/3)=-\beta.
\]

The two exact power comparisons at indices \(73,74\) prove the claimed first
crossing for \(\tau_j=2\log_2(j+2)\). If
\(e_j=\rho_j-\tau_j\), then after the crossing

\[
e_{j+1}=
\begin{cases}
e_j+\alpha-\Delta_j,&e_j<0,\\
e_j-\beta-\Delta_j,&e_j\ge0.
\end{cases}
\]

Because \(0<\Delta_j<\alpha<1\) and
\(\beta+\Delta_j<\alpha+\beta=\log_2(3/2)<1\), both cases preserve
\((-1,1)\). Before the first crossing, the all-two error increases by
\(\alpha-\Delta_j\); the divergent-gains hypothesis is exactly what forces a
crossing. For \(\tau_j=c\log_2(j+2)\),

\[
\frac12(j+2)^{-c}<2^{-\rho_j}<2(j+2)^{-c},
\]

so \(c=1\) is the exact \(p\)-series threshold. This derivation also confirms
the page's warning: omitting
\(\sum(\alpha-\Delta_j)=\infty\) makes the general lemma false.

For H2, if \(p_{j+1}=p_j+d_j+1\) and
\(S_j=3d_j-2p_j\), direct subtraction gives

\[
S_j-S_{j+1}=5d_j+2-3d_{j+1}\ge1
\]

for \(d_j,d_{j+1}\in\{1,2\}\), while the next clearance is
\(3d_{j+1}-2\in\{1,4\}\). Thus the stated H2 rung \(V=1\) survives.

**2. FLOOR to the forced package and cofinal-tameness law.** L683 supplies
\(\sum_p1/z_p<\infty\). Anchors form a subseries. Within an odd run, values
grow by more than \(3/2\), so the reciprocal run is less than the anchor
reciprocal times \(\sum_{k\ge0}(2/3)^k=3\); hence the factor-\(3\)
comparison is valid. L379's bracket gives

\[
0<u_j<1/x_{r_{j+1}},
\]

so \(\sum u_j<\infty\), and
\(\prod(1+u_j)\) converges because \(\log(1+u_j)\le u_j\). A single anchor
hop is

\[
x_{r_{j+1}}+1
=\frac{3^{d_j}m_j}{2^{g_j}}(1+u_j).
\]

Multiplication gives

\[
x_{r_j}+1=(x_{r_0}+1)\,2^{\rho_j}P^{\rm ev}_j.
\]

Since the product is bounded, the anchor reciprocal series majorizes
\(\sum2^{-\rho_j}\) up to one orbit constant. Finally,
\(u_j\le2^{g_j}/A_j\le2u_j\), proving carry-mass convergence. At odd time
\(p\), the elapsed time is \(e_p\), so \(W\)-tameness is exactly
\(3^p\le2^{e_p+W}\), i.e. \(R_p\le2^W\). L325(e)'s conditional therefore
has the required dictionary; no L393 clause is needed.

**3. Mantissa growth, periodicity, and the cylinder obligation.** Iterating
the hop law yields

\[
2^{H_N}m_N=3^{D_N}m_0+C_N,\qquad
m_N=\frac{3^{D_N}}{2^{H_N}}(m_0+S_N).
\]

The band changes the first factor by only a constant multiple of
\((N+2)^2\). For \(k\ge74\), the greedy decision gives the exact tail
majorant

\[
\frac{2^{H_k}}{3^{D_{k+1}}}<\frac1{3(k+2)^2},
\]

and hence \(S_\infty-S_N<1/[3(N+1)]\). The quadratic growth conclusion
survives.

For a period, subtracting its rational fixed point gives

\[
m_{q+kp}-m^\dagger
=\left(\frac{3^D}{2^H}\right)^k(m_q-m^\dagger).
\]

An integer orbit following every repetition must agree with
\(m^\dagger\) 2-adically; it exists only if that rational fixed point is
actually a positive integer. This is the missing qualifier in the frozen
consequence sentence.

At finite depth, the exact cylinder is one class modulo \(2^{H_N+1}\).
Nested least positive representatives therefore satisfy

\[
r_{N+1}=r_N+2^{H_N+1}t_N,\qquad t_N\in\mathbb Z_{\ge0}.
\]

They are nondecreasing, but \(t_N\) can be zero. Boundedness is equivalent to
eventual stabilization and hence to a positive integer 2-adic limit. This
derives the sound floor core and isolates the false strict-rise embellishment.

### (d) Strongest attack

The attack first tried to break the all-index band, the H2 score law, the
quadratic carry tail, cylinder uniqueness, and the claimed periodic
dichotomy. It then attacked every consequence and reproducibility sentence
independently. Two exact mathematical counterexamples and three evidence
defects landed.

#### Frozen evidence reruns

From a fresh `git archive` extraction, the exact rerun commands were:

```sh
PIN=363fde285d4b853069cfe1c820ea5d7b50278498
NODE=.fractal/main.collatz.verify_transfer_ladder
FROZEN="$NODE/tmp/frozen/$PIN"
LOT1="$FROZEN/math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law"

timeout 300s python3 "$LOT1/evidence/main.py" \
  "$NODE/tmp/execute/evidence_outputs/lot1/main"
(cd "$NODE/tmp/execute/evidence_outputs/lot1/converge" &&
  timeout 300s python3 "$LOT1/evidence/converge_claims.py")
timeout 600s python3 "$LOT1/evidence/mantissa_layer.py" \
  --output-dir "$NODE/tmp/execute/evidence_outputs/lot1/mantissa"
timeout 900s python3 "$LOT1/evidence/seed_floor.py" \
  --output-dir "$NODE/tmp/execute/evidence_outputs/lot1/seed_floor" \
  --max-n 6000
```

The outputs were read, not inferred from exit status. The four terminal
excerpts were:

```text
Part-B exact replay: 9927 band checks, min score drop 1, Q=[1, 4]
reverse-greedy mutation: CONVICTED at j=81
anchor factorization: 432 hops; red controls 432/432
odd-clock identities: 448 prefixes; red controls 448
OVERALL PASS

tame ledger: 788 exact ledger identities (0 failures), 2083 tame-value
bounds (0 failures), 1776 W-tame<->R_p dictionary checks (0 failures),
red control fired 788/788
error upgrade: 240 hops; L379 bracket failures=0,
P_N <= 1/(1-sum u) failures=0, superadditivity failures=0
reverse-greedy red control: left the band at j=81
OVERALL PASS

WITNESS-WORD MANTISSA LAYER: EXACT EVIDENCE
A  orbit hops re-derived: 16000
B  words exhausted by ORBIT walk: 1088  odd seeds: 6487200
H  periodic words tested 1884: expanding killed 378,
   contracting are cycles 1506
ALL CHECKS PASSED

N= 6000 H= 16299 r_N bits= 16298 of modulus bits 16301
UNCONDITIONAL: any positive-integer realization has m_0 >= r_6000,
a 16298-bit integer, so m_0 >= 2^16297
ALL CHECKS PASSED
```

Full raw output is preserved under
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/evidence_outputs/lot1/`.

#### Structurally disjoint reproduction

The keeper is
`.fractal/main.collatz.verify_transfer_ladder/harness/exact_transfer_audit.py`.
The author's routes use forward giant-power comparisons, forward hop-by-hop
cylinder lifting/orbit walks, and sequential affine composition. The verifier
instead:

- compares logarithms by certified rational atanh intervals;
- builds affine products in a balanced tree;
- solves the terminal cylinder once by Newton–Hensel inversion; and
- reads every shorter prefix downward by exact truncation.

This reverses the enumeration direction and changes all central algorithmic
primitives, so it cannot share a forward-lift or sequential-composition bug.
The exact rerun command is:

```sh
NODE=.fractal/main.collatz.verify_transfer_ladder
timeout 300s python3 "$NODE/harness/exact_transfer_audit.py" \
  --max-n 6000 \
  --output "$NODE/tmp/execute/harness/57.1/exact_transfer_audit.json"
```

The substantive printed output was:

```text
DISJOINT EXACT TRANSFER AUDIT
LOT 1 CORE PASS: certified-log band indices 5927; reverse mutation fails
at j=81; r_6000 bits=16298
LOT 1 DEFECT EXHIBITED: strict per-prefix rise fails at N=75 to N=76;
r_75=r_76=50549900000907449615000653288161807513069645792263573402069269217279
LOT 1 OUTPUT DEFECT EXHIBITED: contracting period (d,g)=(1,2) has fixed
point 3/5, not an integer cycle
LOT 2 CORE PASS: direct affine squares 2768; high lifts=2995/5927;
digit totals 8:4226 4:1701; zero digits=951
LOT 2 TERMINAL PASS: Delta/z/r bits=16326/16324/16298;
thin branches=[]; small conductors=[]
ALL INDEPENDENT CHECKS PASSED
```

Each leg has a named failing input:

- the band leg fails on the first index whose certified interval violates
  \(|\rho_j-\tau_j|<1\); the reversed comparator fails at exact \(j=81\);
- the H2 leg fails on any adjacent pair outside score drop at least \(1\)
  or clearance set \(\{1,4\}\);
- the cylinder leg fails on any prefix whose terminal truncation violates
  the affine congruence or the expected bit length; a one-bit-shifted claim
  fails at \(N=6000\);
- the floor-rise consequence fails on the exhibited input
  \(N=75\to76\);
- the periodic consequence fails on the exact period
  \((d,g)=(1,2)\), whose map is \(8m'=3m+3\) and whose unique fixed point
  is \(3/5\).

All four injected-failure commands in
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/harness/57.1/mutations/COMMANDS.txt`
exited nonzero. For example:

```sh
NODE=.fractal/main.collatz.verify_transfer_ladder
timeout 300s python3 "$NODE/harness/exact_transfer_audit.py" \
  --max-n 6000 --inject-failure band
```

printed:

```text
AssertionError: injected reverse-greedy claim failed on exact input j=81;
actual first failure=81
```

The reproduction route therefore **failed to refute** the band, forced
package algebra, H2 score law, quadratic growth, cylinder equivalence, and
coset-floor identity. It **did refute** the two unqualified consequence
sentences above.

#### Reproducibility and mutation attacks

The second keeper,
`.fractal/main.collatz.verify_transfer_ladder/harness/reproducibility_audit.py`,
compares the pinned prose against freshly printed and parsed artifacts. Its
rerun is:

```sh
PIN=363fde285d4b853069cfe1c820ea5d7b50278498
NODE=.fractal/main.collatz.verify_transfer_ladder
FROZEN="$NODE/tmp/frozen/$PIN"
LOT1="$FROZEN/math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law"
LOT2="$FROZEN/math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law"
timeout 60s python3 "$NODE/harness/reproducibility_audit.py" \
  --lot1-evidence-index "$LOT1/evidence/_index.md" \
  --lot1-mantissa-stdout \
    "$NODE/tmp/execute/evidence_outputs/lot1/mantissa/stdout.txt" \
  --lot1-mantissa-json \
    "$NODE/tmp/execute/evidence_outputs/lot1/mantissa/report.json" \
  --lot2-evidence-index "$LOT2/evidence/_index.md" \
  --lot2-lead "$LOT2/_index.md" \
  --lot2-report-json \
    "$NODE/tmp/execute/evidence_outputs/lot2/main_6000/report.json"
```

It printed:

```text
REPRODUCIBILITY CLAIM AUDIT
LOT 1 MISMATCH: advertised/actual hops=8000/16000, words=270/1088,
odd seeds=231672/6487200
LOT 1 ARITHMETIC-LABEL MISMATCH: label='exact int/Fraction, no floats',
JSON bound has Python type float and value 336.5685729980469
LOT 2 MISSING OUTPUT TOKENS: 2995, 16326, 16324, 1.49, 3.49, 49.4%,
25.2%, 13.1%, 12.4%, 2^{-13.58}; evidence/_index.md claims every lead
number is emitted
ALL THREE REPRODUCIBILITY DEFECTS EXHIBITED
```

This leg fails if the pinned advertised values are absent or if they disagree
with the fresh output; its positive boundary is exact equality of every
advertised token and type.

Finally, in a scratch copy of frozen `converge_claims.py`, the only change was
`red_fires += 1` to `red_fires += 0` inside `c2_error_upgrade`. The exact
patch and output are preserved under
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/mutation_audit/lot1_converge_red_gate/`.
The command

```sh
NODE=.fractal/main.collatz.verify_transfer_ladder
(cd "$NODE/tmp/execute/mutation_audit/lot1_converge_red_gate" &&
  timeout 300s python3 converge_claims_mutant.py)
```

still ended:

```text
error upgrade: 240 hops; L379 bracket failures=0,
P_N <= 1/(1-sum u) failures=0, superadditivity failures=0
OVERALL PASS
```

The failing input is a zero firing count. For the frozen eight-seed,
thirty-hop loop the exact expected count is
`red_fires == hops - len(seeds) == 232` (the first product in each seed
equals \(1+\sum u\)); at minimum a positive exact expected count must enter
that family's `pass` predicate.

### (e) Dependency check

The parent branch's committed ledger was parsed at verdict time. Relevant live
rows were:

```text
L10 tier 1; L115 tier 1; L205 tier 0; L268 tier 1; L325 tier 1;
L379 tier 1; L393 tier 0; L440 tier 1; L527/L528/L529 open;
L568 tier 0; L577 tier 0; L579 tier 0; L683 tier 1.
```

No row was marked stale.

- **Held links:** L683 warrants the imported all-divergent-orbit FLOOR;
  L325 and L379 are tier 1; the finite-cylinder mechanism's L10 and L115
  are tier 1; the periodic sign rows L268 and L440 are tier 1.
- **Not consumed:** L393 is repeatedly named only to say it is not used.
  L527/L528/L529 are open shells, not premises proving this lead.
- **Conditional tier-0 use correctly fenced:** the Family-N exclusion is
  explicitly conditional on the tier-0 sparse-selection candidate, so it
  does not silently become unconditional.
- **Dependency defect — L579:** the bank distinction and telescope
  consequences expressly consume L579(iv)–(vi), but live L579 is tier 0.
  Those whole consequence clauses fail contract (e), even though the
  elementary logarithmic identity can be salvaged by supplying it
  self-contained.
- **Dual reading — L205:** if L205 merely names the Terras instrument class,
  the displayed cylinder-mass identities are self-contained and it is not a
  premise. If the numerical \(2M^{0.41407}\) seed bound is taken from L205,
  it is load-bearing and fails (e), because L205 is tier 0. The repair is to
  derive the union bound and exponent on this page or cite a tier-\(\ge1\)
  row.

The live ledger therefore independently prevents this whole page from passing
verification, even apart from the exhibited false consequence sentences.
The surviving forced-package/growth-band/cylinder core does not consume either
L579 or L205.

### Independence

For this lot, all four global isolation results above apply: committed-clean
with no merge commit; merge-base equal to the pin; pin resolving; and lot
bytes read only from `git archive`. Subscriptions and inbox were empty, the
attack list preceded evidence access, and no author `audit.md` existed.

### Verdict — **refuted-as-stated**

The frozen whole statement is **refuted-as-stated**. Exact witnesses refute
the strict per-prefix floor-rise sentence and the unqualified
contracting-period-to-cycle sentence; the reproducibility and mutation
coverage claims also fail, and L579 is a live tier-0 consumed premise.

**Surviving core:** the L683/L325/L379 forced-package composition, cofinal
tameness dictionary, exact greedy growth band with threshold \(c=1\), H2
score law, quadratic hypothetical mantissa growth, nested-cylinder
boundedness equivalence, finite \(16298\)-bit floor at \(N=6000\), and
finite-depth coset-floor identity survived the strongest exact attacks.
That core remains tier 0 here; this verifier promotes nothing.

## Lot 2 — `dual_completion_demand_law`

### (a) Restatement

The frozen page is an open, author-recorded **tier-0 lead**. Its quantitative
CARRY claims are expressly conditional on Lot 1's own-chain growth band. It
claims no proof of L526, L527, L528, or Collatz.

For every integer \(a\), \([a]_M\) denotes its least nonnegative residue.
An affine lattice query is

\[
q=(\mathcal W,(D,H),\varepsilon,B,W_{\rm off},I)
\]

with \(P=3^D\), \(Q=2^H\), completion
\(\varepsilon\in\{2,\Delta\}\),
\(M_2=2Q\), \(M_\Delta=|Q-P|\), a sign-sensitive normalized numerator
\(B(w)\), offsets \(W_{\rm off}(w)\), and a one-sided initial forbidden
interval \(I(w)\). Its demand is

\[
\mathcal D(q):\quad
[2^tB(w)]_{M_\varepsilon}\notin I(w)
\quad\text{for every }w\in\mathcal W,\ t\in W_{\rm off}(w).
\]

This is a schema, not a theorem: the bare pair \((3^D,2^H)\) cannot omit an
interval because multiplication by a unit permutes a residue ring. The
word/coset filter is the content.

The page additionally makes an unconditional frozen-page consequence claim:
Lot 1's named near-critical plus-lane word has unbounded least cylinder
representatives and therefore no positive-integer 2-adic point. The sole
support named there is the tier-0 `band_to_digit_transfer` candidate (Lot 3
of this docket). The exclusion is claimed only for that one witness, not
uniformly over a class. The page retains three class-uniformity fences:
the fixed-conductor \(2^{28}\)-member saturation family, the trivial-cycle
word, and L568's unwindowed falsity.

It gives three purportedly exact reductions:

1. **G0.** For every corner word
   \(F_w(x)=(3^Kx+S(w))/2^A\) with odd
   \(\Delta=2^A-3^K>0\), its fixed point is integral exactly when

   \[
   \Delta\mid S(w)
   \iff [S(w)2^{-A}]_\Delta=0.
   \]

   This is the schema with completion \(\Delta\), one offset \(0\), and
   forbidden interval \(\{0\}\). On the fixed-conductor lead,
   \(b_A-S=\Delta\), so \(\Delta\mid b_A\) is the same predicate. The page
   says the \(2^{28}\)-member family surjects onto the displayed corner
   prime's residue ring, leaving only a structural omission filter.
2. **CARRY.** For Lot 1's gap-one greedy word, write
   \(P_N=3^{D_N}\), \(Q_N=2^{H_N}\) and
   \(Q_Nm_N=P_Nm_0+C_N\). Requiring an odd endpoint selects exactly

   \[
   r_N=[(Q_N-C_N)P_N^{-1}]_{2Q_N}.
   \]

   There is one class at each depth, and positive realization is equivalent
   to boundedness of \((r_N)\). This is the dyadic completion, eventually
   quantified against every fixed initial interval \([1,L]\).
3. **Port centre gate.** L568's windowed quantity is identified as

   \[
   \min_{t\in W}[2^tB]_{|2^A-3^K|},
   \qquad B=\sigma3^bD_{\rm prev}^{-1}.
   \]

   The window, chain-head, per-prime, and deduplication filters are declared
   load-bearing; the unwindowed form is false.

The common bridge is asserted for **every** affine square

\[
Qy=Px+\sigma C,\quad P=3^D,\quad Q=2^H,\quad
\delta=Q-P\ne0,\quad \sigma\in\{\pm1\}.
\]

For every admissible representative \(r\) with
\(s=(Pr+\sigma C)/Q\), the page claims

\[
\sigma C=Q(s-r)+\delta r,\qquad
s-r\equiv\sigma C Q^{-1}\pmod{|\delta|},
\]

\[
\delta\mid C\iff|\delta|\mid(s-r).
\]

Replacing \(r\) by \(r+qQ\) replaces \(s\) by \(s+qP\), so the conductor
residue is independent of integer lift. The twin negates the one-sided
residue; no sign-blind conclusion is claimed.

For the CARRY word, and only after the Lot 1 band makes
\(\Delta_N=P_N-Q_N>0\), define

\[
S_N=C_N/P_N,\quad \kappa_N=\Delta_N/Q_N,\quad
\bar r_N=[-C_N\Delta_N^{-1}]_{Q_N},
\]

\[
a_N=\frac{\Delta_N\bar r_N+C_N}{Q_N}\in\mathbb Z,\qquad
z_N=[C_NQ_N^{-1}]_{\Delta_N}.
\]

A positive realization gives
\(m_N-m_0\equiv z_N\pmod{\Delta_N}\), and quadratic growth is said to
force equality eventually. Thus

\[
\tag{C-\(\Delta\)}
\limsup_N\frac{z_N}{(N+2)^2}=\infty
\]

would exclude realization.

The **branch dictionary**, quantified for every \(N\ge74\), is

\[
z_N=[a_N]_{\Delta_N},\qquad
a_N=\kappa_N\bar r_N+C_N/Q_N,\qquad 0<a_N<2\Delta_N,
\]

\[
a_N\ge\Delta_N
\iff C_N\ge\Delta_N(Q_N-\bar r_N).
\]

Together with \(C_N<2\Delta_N\), a branch firing forces
\(\bar r_N=Q_N-1\). On that thin branch the normalized conductor residue is
bounded.

All-one truncations nest downwards. The exact certificate
\(\bar r_{75}\ne Q_{75}-1\) therefore proves, not merely checks through a
finite range, that the thin branch never fires for any \(N\ge75\).
Consequently \(z_N=a_N\) for every such \(N\).

The **lane-closure theorem** is asserted for every admissible infinite word,
without a band hypothesis:

\[
(\bar r_N)\text{ bounded}
\iff(r_N)\text{ bounded}
\iff m_*\in\mathbb Z_{>0}.
\]

It uses the fact that \(\bar r_N=[m_*]_{Q_N}\), so bounded nested binary
truncations eventually have only zero high bits. At a high-lift index,
\(\bar r_{N+1}-\bar r_N\) is \(Q_N\) times an odd integer.

On the greedy word, for every \(N\ge75\), the page combines thin-branch
death with Lot 1's growth band to claim

\[
\left(\frac12-\frac1{(N+2)^2}\right)\bar r_N
\le\frac{z_N}{(N+2)^2}
\le4(\bar r_N+S_N).
\]

It concludes the exact equivalence

\[
\limsup_N\frac{z_N}{(N+2)^2}=\infty
\iff(\bar r_N)\text{ unbounded}
\iff(r_N)\text{ unbounded}
\iff m_*\notin\mathbb Z_{>0}.
\]

Thus the two completions are claimed theorem-equal on this corner, conditional
only on the filed growth band.

Three more dictionaries are claimed:

- **Parity selector:**
  \(r_N=\bar r_N\) exactly when \(a_N+\bar r_N\) is odd; otherwise
  \(r_N=\bar r_N+Q_N\).
- **Stall law:** if
  \(r_{N+1}=r_N+2Q_Nt_N\), with
  \(0\le t_N<2^{1+d_{N+1}}\), and \(e_N\) is the least seed's endpoint,
  then

  \[
  t_N=0\iff
  v_2(3^{d_N}e_N+1)=1+d_{N+1},
  \]

  and realization is equivalent to \(t_N=0\) for all sufficiently large
  \(N\).
- **Single-datum collapse:**

  \[
  m_N(r_N)<P_N\iff r_N<Q_N-S_N.
  \]

  In the low-lift regime,
  \(b_N=[C_N2^{-H_N}]_{P_N}=m_N(r_N)\) and
  \(z_N=m_N(r_N)-r_N\). Hence the endpoint-coset, conductor, and seed-floor
  targets all read the one sequence \((r_N)\).

At the finite computational rung \(74\le N\le6000\) (exact integers, not an
infinite theorem), the page states:

- \(5927\) indices; no plus-lane conductor residue in
  \([0,(N+2)^{10}]\);
- terminal bit lengths \(16326,16324,16298\) for
  \(\Delta_{6000},z_{6000},r_{6000}\);
- \(2995\) high lifts;
- digit totals \(4226\) in alphabet \(8\), \(1701\) in alphabet \(4\),
  chi-square values \(1.49\) on \(7\) degrees of freedom and \(3.49\) on
  \(3\) degrees of freedom, and zero-digit frequency within \(0.26\%\) of
  the uniform model;
- \(\bar r_N/Q_N\) bins \(49.4\%,25.2\%,13.1\%,12.4\%\) and minimum
  about \(2^{-13.58}\).

The uniform model's eventual-zero event is explicitly only a probability-zero
heuristic. The \((N+2)^{10}\) scan is explicitly about \(16200\) bits short
of a realization contradiction.

The five content fences are:

1. no sign-blind or generic conductor law, witnessed by the \(3n-1\)
   \(17\)-cycle
   \((P,Q,Q-P,C,x)=(2187,2048,-139,17\cdot139,17)\), the short cores
   \(1,5,7,10\), and the circular representative collapsing to \(1\) at
   the first nonperiodic seam \(N=74\);
2. no alphabet-uniform seed floor, witnessed by the all-depth-one trivial
   cycle word with \(r_N=1\) for every \(N\);
3. no generic-frontier theorem or claimed improvement to the Mahler,
   Flatto–Lagarias–Pollington, Habsieger, or Zudilin results;
4. no height or \(p\)-adic Liouville instrument: the required inequality
   fails by the integral factor \(m_N\ge1\), with zero recoverable margin;
5. no finite-truncation instrument: every finite cylinder is nonempty and is
   exactly one class.

The three applications share the normal form and affine bridge, but not their
filters. G0 has one fixed conductor and a large class; CARRY has growing
moduli and one valuation-forced word; the port has a pinned window and
recursive coset family. Therefore the page refutes one class-uniform
instrument by three witnesses, not the coordinate system.

The stated exact CARRY target is merely unboundedness of \((\bar r_N)\);
an infinitely-often proportional floor would be stronger than necessary.
The page calls a band-to-digit transfer the missing bridge from the
Archimedean band to 2-adic digits. Its final scope fence says no L393 clause
is used, every realization statement is conditional on a hypothetical
positive realization, the quantitative half is conditional on Lot 1's growth
band at its tier, and every \(N\le6000\) assertion remains finite
computational evidence.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all” — pass on the algebraic core.** The
   lane closure is genuinely deterministic for every admissible nested word.
   The finite digit distribution is not promoted to all words.
2. **Induction presupposes termination — not applicable.** No terminating
   induction is used. Downward nesting from the one \(N=75\) certificate is a
   finite-prefix implication, not an assumed terminating process.
3. **Probabilistic/averaging heuristic presented as proof — pass.** The
   uniform 2-adic comparison is explicitly called a measured heuristic and
   does not prove unbounded residues.
4. **Circular use of a Collatz-equivalent statement — pass on the core.**
   The equivalence to positive realization identifies the target; it is not
   used as its own proof.
5. **Exceptional sets dropped from density arguments — not applicable.**
   The page makes no density-to-witness inference.
6. **2-adic conjugacy misuse — pass on lane closure.** The proof uses bounded
   nested representatives to obtain an ordinary positive integer; it does not
   transfer a generic shift property to integers.
7. **Finite verification used beyond base-case coverage — pass on the
   branch theorem.** The extension from
   \(\bar r_{75}\ne Q_{75}-1\) to all \(N\ge75\) follows from downward
   nesting. The page labels the \(N\le6000\) statistics finite.
8. **Relaxed/averaged convergence substituted for an orbit — pass.** The
   band is a named conditional input and the 2-adic model is not treated as an
   orbit.
9. **Model-class transport instead of entailment — pass.** The page explicitly
   calls the affine object a schema rather than an instrument and keeps each
   front's structural filter.
10. **Infinite-family uniformity from finitely many instances — pass.** The
    page refutes, rather than asserts, sign-blind and alphabet-uniform laws.
11. **Consequence sentences are claim surfaces — fail.** The categorical
    sentence that the near-critical witness “is now excluded” depends on a
    tier-0 candidate proof, not a held premise. It must remain explicitly
    conditional until Lot 3 passes. The evidence sentence “Every number the
    lead states is printed or written” is exactly false.
12. **Sequence quantifiers carry inventory bounds — pass.** “Every admissible
    infinite word,” “the greedy word,” \(N\ge74\), \(N\ge75\), and the finite
    scan range are all stated.
13. **Reproducibility notes are claims — fail.** The sole `report.json`
    omits ten lead measurements despite the universal coverage sentence.
14. **Verdict words spelled in full — not applicable to the frozen claim.**
    It carries no verifier verdict; this report uses full words.
15. **Certified-bracket functions fail loudly — not applicable to the frozen
    evidence.** Its verdict-bearing tests use exact integer comparisons rather
    than capped numerical enclosures. The verifier's independent certified
    log routine raises if undecided.
16. **Harness leg with no failing input — pass.** All eight frozen mutations
    were rerun and convicted. The verifier additionally fired reversed affine
    sign, false branch, reversed greedy, and shifted-cylinder mutations on
    named exact inputs.

Under the neighbouring home-page disciplines, dedupe-before-testing is not
used for a significance inference; the port's deduplication filter is instead
part of the definition. Evidence-tests-its-own-clauses fails because the
unconditional near-critical exclusion is delegated to a tier-0 future lot and
because the universal output-coverage sentence is false.

### (c) Weakest steps re-derived

**1. The three reductions and affine square.** For G0,
\(\gcd(2^A,\Delta)=1\), so multiplication by \(2^{-A}\) is a unit modulo
\(\Delta\). Thus

\[
\frac{S}{\Delta}\in\mathbb Z
\iff\Delta\mid S
\iff[S2^{-A}]_\Delta=0.
\]

The identity \(b_A-S=\Delta\), if accepted for the cited conductor family,
makes \(\Delta\mid b_A\) the identical predicate.

For CARRY, reducing
\(Qm_N=Pm_0+C\) modulo \(2Q\) and requiring \(m_N\) odd gives

\[
Pm_0+C\equiv Q\pmod{2Q}.
\]

Because \(P\) is odd, there is exactly one solution modulo \(2Q\), namely
\([(Q-C)P^{-1}]_{2Q}\). Nested least representatives are bounded exactly
when they stabilize at a positive odd integer.

The port expression is an exact instance of the schema only with the
specified finite window and filters. Removing them is not an algebraic
reduction.

For the bridge, subtract \(Qr\) from \(Qs=Pr+\sigma C\):

\[
\sigma C=Q(s-r)+(Q-P)r.
\]

Since \(\gcd(Q,Q-P)=1\), reduction modulo \(|Q-P|\) gives both the
displacement congruence and
\((Q-P)\mid C\iff |Q-P|\mid(s-r)\). The replacement
\((r,s)\mapsto(r+qQ,s+qP)\) preserves the equation and the displacement
residue. No sign or lift term is missing.

**2. Branch dictionary and lane closure.** Since
\(\Delta\bar r+C=aQ\),

\[
C\equiv aQ\pmod\Delta,\qquad z=[a]_\Delta.
\]

For \(N\ge74\), \(\bar r<Q\), \(C>0\), and the filed bounds imply
\(0<a<2\Delta\). Moreover

\[
a\ge\Delta
\iff\Delta\bar r+C\ge\Delta Q
\iff C\ge\Delta(Q-\bar r).
\]

The growth-band tail gives
\(S_N<1+1/(3\cdot75)=226/225\), while
\(P_N/Q_N>(N+2)^2/2\); hence
\(C_N=P_NS_N<2(P_N-Q_N)=2\Delta_N\) from \(N=74\) onward.
If the branch fires, \(Q-\bar r\) is a positive integer less than \(2\), so
\(\bar r=Q-1\). An all-one truncation at any later depth would truncate to
all ones at depth \(75\), contradicting the exact certificate. This proves
the infinite trichotomy from one finite datum.

For lane closure, if all \(\bar r_N\le B\), choose \(N\) with
\(Q_N>B\). Nested residues can thereafter differ only by multiples of
\(Q_N\), hence cannot differ at all while remaining bounded. Equivalently,
all sufficiently high binary digits vanish. The stabilized odd value is a
positive integer. Conversely, a positive integer's truncations stabilize
once the modulus exceeds it. Since \(r_N\) is either \(\bar r_N\) or
\(\bar r_N+Q_N\), the endpoint parity selects the unique bounded lane.

**3. Exact CARRY equivalence, parity, stall, and single datum.** Off the thin
branch,

\[
z=a=\frac{\Delta}{Q}\bar r+\frac CQ
=\left(\frac PQ-1\right)\bar r+\frac PQS.
\]

Dividing by \((N+2)^2\) and using
\((N+2)^2/2<P/Q<4(N+2)^2\) gives exactly the stated sandwich. Since
\((S_N)\) is bounded, its left side diverges in limsup exactly when
\((\bar r_N)\) is unbounded; lane closure completes the equivalence with
non-realization.

The two lifts modulo \(2Q\) are \(\bar r\) and \(\bar r+Q\).
Their endpoints differ by \(P\), which is odd, so endpoint parity uniquely
selects one; substitution gives the stated parity test
\(a+\bar r\) odd. Cylinder nesting gives
\(r_{N+1}=r_N+2Q_Nt_N\), and \(t_N=0\) precisely when the old least seed
has the next exact valuation. Eventual zero increments are therefore
equivalent to an integer realization.

Finally,

\[
m_N(r)<P
\iff\frac{Pr+C}{Q}<P
\iff r+C/P<Q
\iff r<Q-S.
\]

In that regime, reducing \(Qm=Pr+C\) modulo \(P\) and modulo
\(\Delta=P-Q\) yields \(b_N=m_N(r_N)\) and
\(z_N=m_N(r_N)-r_N\). The claimed collapse to one sequence survives.

### (d) Strongest attack

The attack tried to falsify each reduction with small exact affine systems,
to find a sign/lift mismatch in the affine square, to make the thin branch
reappear after \(N=75\), to keep \(\bar r_N\) bounded while \(r_N\) escaped,
to violate the middle-row sandwich, and to find a small one-sided conductor
residue through depth \(6000\). It also audited the categorical exclusion,
current literature, live tiers, and every output-coverage assertion.

#### Frozen evidence rerun

The frozen driver was rerun at its filed depth:

```sh
PIN=363fde285d4b853069cfe1c820ea5d7b50278498
NODE=.fractal/main.collatz.verify_transfer_ladder
FROZEN="$NODE/tmp/frozen/$PIN"
LOT2="$FROZEN/math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law"
timeout 900s python3 "$LOT2/evidence/main.py" \
  "$NODE/tmp/execute/evidence_outputs/lot2/main_6000" \
  --max-n 6000
```

The complete stdout was read:

```text
PASS: 19 check families/instances; 8 mutations convicted;
CARRY depth 6000; report=.../report.json
```

The JSON was then parsed. It contains:

```text
max_n=6000; checks=19; mutations_convicted=8
scan.first=74; scan.last=6000; scan.zero_digits=951
seam.N=74; seam.z_bits=235; seam.twin_residue=1;
seam.circular_residue=1
scan.cylinder_bits=16298
lane_closure.allones_segment=[1,74]
lane_closure.certificate.rbar75_bits=224
lane_closure.certificate.H75=224
lane_closure.certificate.is_allones=false
```

It does **not** contain the reported \(2995\) high-lift count, terminal
\(\Delta\) and \(z\) bit lengths, either chi-square table, the four
distribution bins, or the minimum ratio. Thus the frozen evidence index's
line “Every number the lead states is printed or written to `report.json`”
is refuted by its own stated command. The missing-field exhibit is preserved
by the reproduction audit quoted in Lot 1(d).

#### Disjoint exact counterexample hunt

The same keeper and command recorded in Lot 1(d) independently produced:

```text
LOT 2 CORE PASS: direct affine squares 2768; high lifts=2995/5927;
digit totals 8:4226 4:1701; zero digits=951
LOT 2 TERMINAL PASS: Delta/z/r bits=16326/16324/16298;
thin branches=[]; small conductors=[]
```

Its full exact report adds:

```text
G0 residue equivalences checked: 13634
affine-square admissible systems checked directly: 2768
affine-square zero equivalences: 2768
high lifts: 2995 / 5927
alphabet-8 digits:
  0:522, 1:539, 2:526, 3:511, 4:530, 5:527, 6:546, 7:525
alphabet-8 chi-square: 3150/2113 = 1.4908...
alphabet-4 digits: 0:429, 1:405, 2:455, 3:412
alphabet-4 chi-square: 5939/1701 = 3.4915...
rbar/Q bins: 2925, 1494, 775, 733
minimum at N=5488: 2^-14 < rbar/Q < 2^-13
thin-branch indices 75..6000: []
small-conductor indices 74..6000: []
```

This is structurally disjoint for Lot 2 because the author composes every hop
forward and exhausts short words, whereas the verifier uses a balanced affine
product, a single terminal Newton–Hensel inverse, and downward truncation.
Agreement on the exact terminal bits, all digit counts, all bins, and
\(2995/5927\) high lifts therefore does not share the author's principal bug
classes.

Every leg names its falsifier:

- G0 fails on any \((A,K,S)\) for which divisibility and the unit-rotated
  residue disagree;
- affine square fails on any admissible \((P,Q,C,r,s,\sigma)\) for which
  either identity or lift invariance fails; reversing the \(\delta r\) sign
  fails at
  \((P,Q,C,r,s,\sigma)=(9,4,5,3,8,+1)\), giving mutant right side \(35\)
  instead of \(5\);
- lane closure fails on a nested tower whose bounded low residues do not
  stabilize, or whose two endpoint lifts have the same parity;
- thin-branch death fails at the first \(N\ge75\) with
  \(a_N\ge\Delta_N\); the injected false claim that \(N=75\) is thin fails
  because the exact list is empty;
- the sandwich fails at the first exact cross-multiplication outside either
  bound;
- the conductor scan fails at any \(N\in[74,6000]\) with
  \(z_N\le(N+2)^{10}\).

The injected affine command is:

```sh
NODE=.fractal/main.collatz.verify_transfer_ladder
timeout 300s python3 "$NODE/harness/exact_transfer_audit.py" \
  --max-n 6000 --inject-failure affine
```

and printed:

```text
AssertionError: injected reversed-delta affine square failed on
(P,Q,C,r,s)=(9,4,5,3,8): mutant RHS=35
```

The injected branch command with `--inject-failure branch` printed:

```text
AssertionError: injected rbar_75=Q_75-1 claim failed on exact input N=75;
thin-branch index list is empty
```

The explicit generic-law fences were also reproduced independently:

\[
(P,Q,Q-P,C,x)=(2187,2048,-139,2363,17)
\]

is the \(3n-1\) fixed-point witness, and the all-depth-one recurrence
\(4m'=3m+1\) has seed floor \(1\). These are exact inputs that would
falsify any sign-blind conductor exclusion or alphabet-uniform floor.

The counterexample hunt therefore failed to refute the elementary normal
form, affine square, branch dictionary, thin-branch theorem, lane closure,
parity selector, stall law, or single-datum collapse. The whole page
nonetheless falls on its categorical tier-0 dependency and false output
coverage.

#### Literature and novelty audit

The cited historical fences are accurately modest:

- Mahler's paper poses the \(3/2\) fractional-part problem rather than
  supplying a selected-word residue transfer
  ([Mahler 1968 reprint](https://ems.press/books/dms/252/4994)).
- Flatto, Lagarias, and Pollington prove a range/corridor theorem for
  fractional parts, not the needed 2-adic digit law
  ([Acta Arithmetica 70 (1995)](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/70/2/108521/on-the-range-of-fractional-parts-p-q)).
- Zudilin proves the eventual lower bound
  \(\|(3/2)^k\|>0.5803^k\), again not a prescribed-Collatz-word transfer
  ([Journal de Théorie des Nombres de Bordeaux 19 (2007)](https://www.numdam.org/articles/10.5802/jtnb.588/)).

A current search found a very close 2026 preprint using exactly real drift,
2-adic start representatives, and 3-adic endpoint representatives. It
explicitly describes the construction as a diagnostic rather than a Collatz
verification theorem, and its stated theorem about codes generated by fixed
integers does not imply unbounded residues for this prescribed greedy word
([Kramer, arXiv:2607.10041](https://arxiv.org/abs/2607.10041)). Thus the
coordinate synthesis is not novel in the broad literature by the freeze
date, but this audit found no external theorem that fills the band-to-digit
gap. That is a bounded search result, not a proof that no such theorem exists.

### (e) Dependency check

At verdict time the relevant live ledger rows were:

```text
L260 tier 2; L268 tier 1; L568 tier 0; L573 tier 0;
L527/L528/L529 open; L393 tier 0.
```

No row was marked stale.

- **Held links:** L260 stands at tier 2 and L268 at tier 1. The elementary
  affine-square argument is also fully re-derived above and needs neither as
  a black box.
- **Batch-internal failure:** Lot 2 consumes Lot 1's growth band. That
  mathematical fragment survived this attack, but the frozen Lot 1
  whole-page claim is `refuted-as-stated`. Under
  `wiki/nodes/verify.md`, a batch-internal dependency satisfies (e) only if
  the cited claim itself passes; fragment survival does not turn a failed
  whole-page freeze into a passing dependency. Lot 2 therefore fails (e) as
  frozen, unless republished against a separately scoped, repaired,
  independently verified growth-band claim.
- **Forward tier-0 dependency:** the unconditional sentence that the
  near-critical witness “is now excluded” consumes
  `band_to_digit_transfer`, a tier-0 candidate and Lot 3 of this docket.
  Lot 3 has not been verified before Lot 2, and a cited batch claim must be
  verified before the citing one. This categorical sentence fails (e)
  outright. Repair shape: make it explicitly conditional, or move it to a
  successor page after a passing, earlier-ordered transfer verdict.
- **Dual reading — L568:** the formula for L568's windowed minimum is
  admissible quoted definitional material, and the verifier face-read that it
  is well-defined without assuming L568's theorem. On that reading, the port
  entry merely identifies a target and does not fail (e). If the claims that
  its filters complete an exact reduction or that the unwindowed version is
  false are used as premises, live L568 is tier 0 and those clauses fail (e).
- **Dual reading — L573/fixed-conductor lead:** the displayed G0
  divisibility equivalence is self-contained. The \(2^{28}\) saturation and
  surjectivity witness, however, come from an author-recorded fixed-conductor
  lead under live tier-0 L573. If they are part of the claimed three-witness
  refutation rather than merely the object being described, that consequence
  also fails (e).
- **Not consumed:** L393 is expressly excluded. L527/L528/L529 are open
  target shells, not proving premises.

No sentence on the frozen page may call any of these tier-0 cited results
held. The page's opening promise that cited rows are consumed only at their
live standing is compatible with tier honesty, but does not cure contract
(e): a load-bearing tier-0 premise still makes verification fail.

### Independence

For this lot, all four global isolation results above apply: committed-clean
with no merge commit; merge-base equal to the pin; pin resolving; and lot
bytes read only from `git archive`. Subscriptions and inbox were empty, the
attack list preceded evidence access, and no author `audit.md` existed.

### Verdict — **refuted-as-stated**

The frozen whole statement is **refuted-as-stated**. Its unconditional
near-critical exclusion rests on an unverified, later-ordered tier-0
candidate; its batch-internal Lot 1 dependency does not pass as a whole; and
its universal reproducibility sentence is contradicted by the fresh driver
output. The L568 and L573 consequences also fail under their load-bearing
readings.

**Surviving core:** the affine-lattice schema, elementary G0/CARRY reductions,
affine-square identity and lift invariance, branch dictionary, all-ones
thin-branch death, lane-closure equivalence, conductor sandwich, parity
selector, stall dictionary, and single-datum collapse survived exact
re-derivation and a structurally disjoint depth-\(6000\) reproduction.
Quantitative CARRY conclusions survive only conditionally on a separately
held Lot 1 growth band. That core remains tier 0 here; this verifier promotes
nothing.

## Lot 3 — `band_to_digit_transfer`

### (a) Restatement

#### Rungs, scope, and conventions

The frozen page is an open, author-recorded tier-0 lead. It labels the firing
condition, exclusion law, CAP LAW, \(O(q^4)\) factor bound, greedy kill, and
the middle-row construction/strip/membership/factor/kill clauses as
**candidate proofs awaiting adversarial audit**. Every certificate table is
only **computational evidence at its stated finite range**. The trichotomy and
the two closing middle-row readings are **prose judgment**. It asserts no
tier.

The map is

\[
T(x)=
\begin{cases}
(3x+1)/2,&x\ \text{odd},\\
x/2,&x\ \text{even}.
\end{cases}
\]

The shortcut parity word \(w\) is read before each step, and \(p_w(K)\) is
its number of distinct length-\(K\) subwords. On a gap-one anchor schedule,
\(d_j\in\{1,2\}\), \(g_j=1\),

\[
D_j=\sum_{i<j}d_i,\qquad
H_j=\sum_{i<j}(1+d_{i+1}),\qquad
P_j=3^{D_j},\qquad Q_j=2^{H_j},
\]

with \(x_{r_j}+1=2^{d_j}m_j\). It writes
\(\alpha=\log_2 3-1\), \(\kappa=1/\alpha\), and
\(\lambda=\log_2(3/2)\).

The page expressly proves neither L528, G2-prime, nor Collatz; mints no claim
id; consumes no L596, L594, L577, or L568 clause; and does not address the
periodic-word case, which it delegates to L268(a). Its asserted seed escapes
are absolute but strictly weaker than L568's windowed positive-proportion
claim. The cited L568 scope witness is \(39/3=13\) at offset \(202742\),
outside that claim's pinned window \([0,200000)\).

#### Firing and exclusion

For **every** positive integer \(x_0\) whose full \(T\)-orbit
\((x_n)_{n\ge0}\) has pairwise distinct values, for its parity word \(w\),
and for **every** nondecreasing function \(\Phi\) satisfying
\(x_n+1\le\Phi(n)\) for **every** \(n\ge0\), the page claims

\[
2^K+2\le \Phi(p_w(K))\qquad\text{for every integer }K\ge1. \tag{F}
\]

Equivalently, if a word \(w\) and nondecreasing envelope \(\Phi\) have even
one integer \(K\ge1\) with
\[
2^K+2>\Phi(p_w(K)),
\]
then no positive integer having a pairwise-distinct \(T\)-orbit that obeys
that envelope realizes \(w\).

The page identifies (F), without claiming novelty, as one common mechanism
behind three cited consequences: the escape-time floor
\(p_w(K)\ge\tau(K)\), its slope
\(p_w(K)>\kappa(K-\log_2(x_0+1))\), and repetition rigidity at
\(K=L(j-1)\). It additionally calls (F) the mechanism's **exact** firing
condition: nothing weaker fires and nothing stronger is available.

#### Greedy word and fixed-\(c\) family

The greedy depth word is specified at every index:
\[
d_j=2\quad(j<74),\qquad
d_j=2\iff \rho_j<\tau_j\quad(j\ge74),
\]
where \(\rho_j=\lambda D_j-j\) and
\(\tau_j=2\log_2(j+2)\). The cited Lot 1 band is
\[
|\rho_j-\tau_j|<1,\qquad
\frac{(j+2)^2}{2}<\frac{P_j}{Q_j}<4(j+2)^2
\quad(j\ge74).
\]

For this one infinite word, the page claims
\[
\sup_N r_N=\sup_N\bar r_N=\infty,
\]
equivalently, its unique \(2\)-adic point \(m_*\) is not a positive integer
and the word has no positive-integer realization.

Its height step claims, with
\[
S_N=\sum_{k<N}\frac{2^{H_k}}{3^{D_{k+1}}},
\qquad
m_N=\frac{P_N}{Q_N}(m_0+S_N),
\]
that \(0<S_\infty<2\). Therefore a hypothetical positive realizer \(M\)
would obey
\[
0<x_{r_j}<16(M+2)(j+2)^2\quad(j\ge74)
\]
and, in parity positions, the nondecreasing envelope
\[
\Phi(n)=40(M+2)(n+4)^2.
\]

For \(j\ge74\), with
\[
\beta=\log_2(4/3),\qquad
F(x)=\frac{\beta x+2\log_2(x+2)}{\lambda},
\]
the page claims the exact ceiling law
\[
\mathbf 1_{\{d_j=2\}}=\lceil F(j)\rceil-\lceil F(j-1)\rceil. \tag{G}
\]
It supports the seam with the exact comparisons
\(2^{219}75^2>3^{146}\),
\(2^{220}75^2<3^{147}\), and
\(8\cdot76^2<9\cdot75^2\).

For **every** integer \(q\ge1\), the number of distinct length-\(q\) depth
factors whose starts are at least \(74\) is claimed to be at most
\[
C_q=(q+2)\left(\binom{q+1}{2}(6q+2)+1\right)=O(q^4). \tag{GFC}
\]
Consequently every parity length \(N\ge1\) obeys
\[
p_w(N)\le3C_{\lceil N/2\rceil+1}=O(N^4).
\]
The word is claimed not eventually periodic; hence any realizer would have
pairwise-distinct orbit values. The polynomial envelope and factor bound then
make (F) fail for all sufficiently large \(K\), excluding a positive
realizer and forcing both cylinder-representative sequences to be unbounded.
The page emphasizes that the older slope floor alone does not kill the word:
the measured \(p_w(39)=129\) has slope about \(3.3>\kappa\). With the
quadratic envelope, \(K=39\) already forces \(M>7.8\cdot10^5\), and the
resulting lower bound grows as \(2^K/K^2\).

For each \(q\ge1\), the page also gives an effective construction: take the
first equal length-\(q\) depth factors at starts
\(74\le s<t\le74+C_q\), put
\[
p=t-s,\quad D=\sum_{i=s}^{t-1}d_i,\quad A=3^D,\quad
B_0=2^{D+p},
\]
and choose the least \(k\ge1\) satisfying the displayed branch inequality
\[
\begin{cases}
A^k(s+2)^2\ge4B_0^k(s+kp+2)^2,&A>B_0,\\
B_0^k\ge4A^k,&A<B_0.
\end{cases}
\]
At
\[
N_q=t+\max(q,kp)+1,\qquad
\ell=\sum_{i=s}^{s+q-1}(d_i+1)\ge2q,
\]
it claims distinct congruent anchor values and
\[
r_{N_q}>\frac{2^\ell}{16(t+2)^2}-2.
\]
For each real input bound \(R\), it defines
\[
q_R=\min\{q:2^{2q}>16(R+2)(C_q+76)^2\},\qquad N(R)=N_{q_R},
\]
and claims \(r_{N(R)}>R\).

The finite certificate rung is exactly:

- \(q=16,64,128,256\), with first equal start pairs
  \((74,91),(236,247),(649,730),(952,1137)\);
- corresponding anchor periods \(17,11,81,185\), values
  \(\ell=44,175,348,695\), prefix depths \(117,323,870,1450\), certified
  floors \(27,156,325,671\) bits, and least seeds
  \(338,903,2390,3962\) bits;
- the deliberately loose, non-enumerative evaluations
  \(q_{2^{64}}=60\), \(q_{2^{1024}}=553\), and
  \(q_{2^{16297}}=8205\).

For **each fixed** \(c>1\), replacing the target by
\(c\log_2(j+2)\) is claimed to give, after a \(c\)-dependent finite seam,
\[
\frac{(j+2)^c}{2}<\frac{P_j}{Q_j}<4(j+2)^c,
\]
convergent carry, the same factor argument with a \(c\)-dependent constant,
and the same seed escape. At \(q=64\), the finite computational table is:

- \(c=3/2\): seam 51, 0 strip failures among 849, pair
  \((156,167)\), \(\ell=175\), 157-bit certified floor;
- \(c=2\): seam 74, 0 among 11925, pair \((236,247)\),
  \(\ell=175\), 156-bit floor;
- \(c=3\): seam 123, 0 among 777, pair \((142,146)\),
  \(\ell=176\), 158-bit floor;
- \(c=11/10\): seam 34, 0 among 866, pair \((119,130)\),
  \(\ell=175\), 157-bit floor.

The page explicitly denies uniformity as \(c\downarrow1\): the seam shrinks,
but \(S_\infty(c)\to\infty\), with divergence at \(c=1\);
\(S_\infty(11/10)\) is measured near \(4.6\), whereas
\(S_\infty(2)<2\).

#### CAP LAW and trichotomy

For **every** word/envelope pair for which there are constants
\(\gamma,h>0\) satisfying
\[
\Phi(n)\ge2^{\gamma n}\quad\text{and}\quad
p_w(K)\ge2^{hK},
\]
the page claims
\[
\Phi(p_w(K))\ge2^{\gamma2^{hK}}>2^K+2
\qquad\text{for every }K\ge1. \tag{CAP}
\]
It therefore says the firing condition never fires. It further claims that
the post-FLOOR conjunction supplies both hypotheses for every member:
exponential family cardinality/positive entropy is transported to the
members, and every member's linear \(\rho\)-drift supplies exponential
height. The categorical consequences are that no sharpening of this
transfer can reach the residual and that its exact class boundary is the set
of \((w,\Phi)\) admitting some \(K\) with
\(2^K+2>\Phi(p_w(K))\).

At the finite computational rung, a claimed aperiodic, positive-entropy
boundary depth word has positive drift
\(3^{D_{700}}>2^{D_{700}+700}\), and its firing condition is said to fail
at **every** \(K\le25\).

The prose trichotomy sorts \(\rho_j\)-growth into:

1. \(O(\log j)\), polynomial envelope, complexity reach up to about
   \(2^{K/c}\): the low row, declared dead;
2. \(j^\theta\), \(0<\theta<1\), envelope
   \(2^{\Theta(j^\theta)}\), reach up to about
   \((K/\gamma)^{1/\theta}\): the middle row;
3. \(\Theta(j)\), exponential envelope, reach only below slope \(\kappa\):
   the high row, declared untouchable.

#### Middle-row family

Write
\[
\mu=\log_2 3,\qquad \beta=2-\mu,\qquad
\theta_0=\beta/\lambda.
\]
For **every real** \(\theta\in(0,1)\), define
\[
F_\theta(x)=\frac{x^\theta+\beta x}{\lambda},\qquad
x_0(\theta)=
\left(\frac{\theta}{2\lambda-1}\right)^{1/(1-\theta)},\qquad
J_0=\max(2,\lceil x_0(\theta)\rceil+1),
\]
and
\[
d_j=2\ (j<J_0),\qquad
d_j=1+\lceil F_\theta(j)\rceil-\lceil F_\theta(j-1)\rceil
\ (j\ge J_0). \tag{M}
\]

The page's clauses, with their full quantifiers, are:

1. **Well-defined and strict comparisons.** For every such \(\theta\),
   the increments in (M) lie in \(\{0,1\}\);
   \(F_\theta(x)\notin\mathbb Z\) for every integer \(x\ge1\); and every
   comparison \(A\mu-B\gtrless x^\theta\), for integers
   \(A\ge1,B,x\), is strict. Gelfond--Schneider is invoked to guarantee
   termination of an escalating exact interval oracle.
2. **Two-count.** For every \(j\ge J_0\),
   \[
   a_j=\lceil F_\theta(j-1)\rceil+\Delta_0,\qquad
   \Delta_0=J_0-\lceil F_\theta(J_0-1)\rceil.
   \]
3. **Strict drift strip.** With
   \(\delta_j=\lceil F_\theta(j-1)\rceil-F_\theta(j-1)\), claimed to
   belong to \((0,1)\),
   \[
   \rho_j-(j-1)^\theta\in(c^-,c^+)
   \quad\text{for every }j\ge J_0,
   \]
   where \(c^-=\lambda\Delta_0-\beta\) and \(c^+=c^-+\lambda\).
4. **Membership at every rate.** For every \(\theta\in(0,1)\),
   \(w^{(\theta)}\) is claimed aperiodic and in the Lot 1 corner
   conjunction
   \(NT\wedge H2\wedge\sum_j2^{-\rho_j}<\infty\), with convergent carry.
   Thus the middle row is claimed inhabited at every rate.
5. **Factor bound.** For every \(q\ge1\), at starts \(j\ge J_0\),
   \[
   C_q^{(\theta)}
   =(q+2)\left(\binom{q+1}{2}(\kappa q^\theta+2)+1\right)
   =O(q^{3+\theta}),
   \]
   with \(\kappa=1/\lambda<2\), and
   \[
   p_w(K)\le
   3C_{\lceil K/2\rceil+1}^{(\theta)}+3(J_0+1).
   \]
6. **Kill below**
   \(\theta_*=(\sqrt{13}-3)/2\). For every
   \(\theta\in(0,\theta_*)\), it claims
   \[
   \sup_Nr_N=\sup_N\bar r_N=\infty,
   \]
   the unique \(2\)-adic seed is not a positive integer, and no positive
   integer realizes \(w^{(\theta)}\). The proposed contradiction is
   exponential \(2^K\) versus an envelope exponent
   \(O(K^{\theta(3+\theta)})=o(K)\).

At the **fixed** value \(\theta=1/4\), the page states
\(x_0=1.673\ldots\), \(J_0=3\), \(\Delta_0=-1\), the strict strip
\[
\rho_j-(j-1)^{1/4}\in(-1,-\beta),
\]
and an effective collision construction with its two displayed
integer-safe break-index branches. For every input \(R=2^b\), \(b\ge6\),
it defines
\[
q_R=\min\{q:2q\ge
\lceil(C_q+q+3)^{1/4}\rceil+b+10\}
\]
and claims an explicit \(N(R)\) with \(r_{N(R)}>R\), with exact evaluations
\(q_{2^{64}}=51\), \(q_{2^{1024}}=614\), and
\(q_{2^{16297}}=8995\).

The \(\theta=1/4\) computational rung is exactly depth \(3000\), factor
starts \(2700\), 40 checks, and zero failures. It states:

- 2140 twos and 860 ones, no bad increments among 2997;
- strict strip at every \(j\in[3,3000)\);
- no period \(p\le400\) in the tested range;
- nested, monotone, odd \(r_N\), a hop check at \(N=320\), and a 5970-bit
  cylinder representative at \(N=2200\);
- exact \(S_{2200}=14.9007\ldots\) and certified \(S_\infty<64\);
- factor counts \(16,45,120,314,937,2194\) at
  \(q=8,16,32,64,128,256\);
- collision pairs \((13,17),(150,203),(182,284),(728,794)\), with
  \(\ell=44,174,348,695\), valuations \(51,182,357,704\), certified
  floors \(2^{38},2^{166},2^{340},2^{686}\), and actual seed bit lengths
  \(98,734,1128,2857\);
- six mutation controls, none escaping; an exact Stern--Brocot
  \(\mu\)-oracle capped at denominator \(2{,}000{,}000\), whose final
  denominator is stated as \(1{,}826{,}035\).

The closing prose says every \(\theta\)-rate is inhabited, every member below
\(\theta_*\) is dead, and the open interval \([\theta_*,1)\) would also die
if one proved \(p_{w^{(\theta)}}(q)=O(q^\gamma)\) with
\(\gamma<1/\theta\). It describes \(O(q^2)\) only as literature-suggested
and **not checked to cover**. It says no Stewart, Senge--Straus, Dubickas,
or Konieczny--Müllner theorem is consumed by this extension.

#### Novelty and evidence fences

The collision mechanism and \(1.7095\) lower-bound slope are explicitly
credited as published/filed, not new. The page says Konieczny--Müllner likely
give subexponential complexity in greater generality but that no
conventions-level coverage check was made; its claimed novelty is the
effective \(O(q^4)\) composition and effective seed floor. Stewart and
Senge--Straus are explicitly not used.

The frozen evidence index promises that `main.py` prints every greedy,
cylinder, factor, finite-certificate, \(c\)-family, firing, and boundary-word
number; `middle_row_checks.py` covers the stated \(\theta=1/4\) range; and
`mutation_controls.py` supplies six teeth. All verdicts are advertised as
integer or `Fraction` comparisons, with no floating-point verdict.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all” — fail.** The post-FLOOR page proves
   exponential cardinality of a **family** of finite words. Lot 3 turns that
   into a memberwise exponential-complexity hypothesis for CAP. The cited
   family itself contains a periodic member, so this transport from “many
   words” to “every word has many factors” is false.
2. **Induction presupposes termination — pass.** The induction proving the
   greedy ceiling law advances one index at a time and uses only the strict
   increment bound. It assumes neither orbit termination nor the desired seed
   escape.
3. **Probabilistic/averaging heuristic presented as proof — fail on CAP
   transport.** “Pseudo-random schedules” and positive family entropy cannot
   establish positive subword entropy of every infinite member. By contrast,
   the measured \(O(q^2)\) suggestion for the middle word is honestly labelled
   only plausible and not consumed.
4. **Circular use of a Collatz-equivalent statement — pass.** A hypothetical
   realizer is used to derive an envelope and then contradicted; realization
   is not assumed false. Cylinder boundedness is used as an equivalence, not
   as its own proof.
5. **Exceptional sets dropped from density arguments — fail.** The explicit
   periodic post-FLOOR member is an exceptional individual that the
   family-cardinality argument silently drops. It has bounded factor
   complexity despite belonging to the advertised fence.
6. **2-adic conjugacy misuse — pass.** The page does not infer an ordinary
   orbit from a generic \(2\)-adic shift. It uses bounded nested least
   representatives to obtain an ordinary positive integer, a separate
   integer statement.
7. **Finite verification used beyond base-case coverage — fail.** The evidence
   checks only \(K=2,\ldots,23\) for its boundary prefix, not every
   \(K\le25\), and generates only 500 depth letters while the page displays
   a \(D_{700}\) inequality. A finite prefix generated by a finite-state
   recurrence does not certify an aperiodic positive-entropy infinite word.
8. **Relaxed/averaged convergence substituted for an orbit — pass.** Carry
   convergence and factor bounds are used only after assuming a genuine
   positive realizer; they are not themselves called orbits.
9. **Model-class transport instead of entailment — fail.** Class entropy is
   not member subword entropy. This is exactly a model-class transport without
   an entailment theorem.
10. **Infinite-family uniformity from finitely many instances — fail.** The
    four \(c=2\), three fixed-\(c\), and one
    \(\theta=1/4\) certificate families are correctly finite, but the proof
    simultaneously asserts strict comparison for every real
    \(\theta\in(0,1)\). The latter assertion has an exact counterexample.
    CAP's every-\(K\) inequality is likewise inferred from an asymptotic
    domination that supplies only sufficiently large \(K\).
11. **Consequence sentences are claim surfaces — fail.** CAP's “never fires,”
    “no sharpening,” and “high row untouchable” consequences exceed the
    valid eventual comparison. The separately stated exact boundary
    \(\exists K\,[2^K+2>\Phi(p_w(K))]\) is a correct description of this
    firing test and survives. The “inhabited at every rate” proof contains a
    false strictness sentence, although a repaired half-open strip may
    preserve that existence core.
12. **Sequence quantifiers carry inventory bounds — fail in the boundary and
    post-FLOOR clauses.** The greedy word, fixed-\(c\) family, and
    \(\theta\)-family are explicitly inventoried. The boundary word, however,
    is evidenced only by a finite state/prefix recipe while receiving
    infinite aperiodicity and entropy predicates; the post-FLOOR
    “every member” class is not supplied with a memberwise complexity
    inventory.
13. **Reproducibility notes are claims — fail.** Frozen `main.py` uses
    `range(2,24)`, omitting \(K=1,24,25\), and tests
    emptiness of the cases with \(2^K\ge\Phi(p_w(K))\), not the stated
    non-firing predicate \(2^K+2>\Phi(p_w(K))\). These are different
    inequalities in opposite directions. It sets `ne = 500` and tests its
    terminal generated prefix, not the page's displayed \(D_{700}\)
    inequality.
14. **Verdict words spelled in full — not applicable to the frozen page.** It
    carries no verifier verdict. This section uses the required full word.
15. **Certified-bracket functions fail loudly — pass.** Replacing the frozen
    Stern--Brocot denominator cap by \(1\) produced
    `RuntimeError: mu precision exhausted at A=4 B=6 j=2` and a nonzero
    exit, rather than a guessed sign.
16. **Harness leg with no failing input — pass for the six frozen mutation
    controls.** The flipped letter, shifted seed, and shifted congruence each
    have named true-data controls and were convicted. The independent harness
    additionally names exact red inputs for firing, CAP, post-FLOOR transport,
    and middle-row strictness.

Under the neighbouring verification disciplines:

- **Dedupe before testing — not applicable.** First repeated factors are
  combinatorial certificates, not deduplicated samples used for a
  significance inference.
- **Evidence tests the page's own clauses — fail.** The boundary leg tests a
  weaker inequality over a smaller range and never tests its infinite
  aperiodicity/entropy clause.
- **Claim/rung labels — pass.** Candidate proofs, finite evidence, and prose
  judgment are explicitly separated at tier 0. The defects are mathematical
  and reproducibility defects, not hidden tier promotion.

### (c) Weakest steps re-derived

#### 1. Firing condition

Fix \(K\ge1\) and let \(P=p_w(K)\). Since a binary word has at most
\(2^K\) distinct length-\(K\) factors, \(P\le2^K\). Among the \(P+1\)
starting positions \(0,\ldots,P\), two positions \(i<j\) carry the same
length-\(K\) parity factor. L260(T1), live tier 2, gives the exact
words-to-residues bijection, hence
\[
x_i\equiv x_j\pmod{2^K}.
\]
Pairwise distinctness makes the difference nonzero, so
\[
2^K\le |x_j-x_i|.
\]
Positivity is used at the next step:
\[
|x_j-x_i|\le\max(x_i,x_j)-1
=\max(x_i+1,x_j+1)-2.
\]
The envelope and \(i<j\le P\), together with monotonicity of \(\Phi\), give
\[
2^K\le\Phi(j)-2\le\Phi(P)-2.
\]
This is exactly (F). Its contrapositive is the exclusion law. The disjoint
direct-\(T\) harness exhausted all \(4094\) residues through \(K=11\) and
all \(1827\) finite firing instances it generated. The red input
\((x_i,x_j,K)=(1,2,1)\), falsely declared to have an equal parity factor,
was rejected.

This proof uses L260, positivity, pairwise distinctness, and monotonicity at
separate visible steps. It does not prove the page's rhetorical maximality
claim that “nothing stronger is available”; that sentence is not needed for
the valid inequality.

#### 2. Greedy ceiling law, factor count, and seed escape

Write \(D_j=j+a_j\), where \(a_j\) is the number of earlier depth-two
letters. Rewriting \(\rho_j<2\log_2(j+2)\) gives
\[
a_j<F(j).
\]
The two exact seam comparisons place \(F(73)\) strictly between \(73\) and
\(74\), so \(a_{74}=74=\lceil F(73)\rceil\). The third comparison and
monotonicity give
\[
0<F(j)-F(j-1)<1\qquad(j\ge74).
\]
If \(a_j=\lceil F(j-1)\rceil\), the greedy choice adds one precisely when
this integer is below \(F(j)\). In either case
\[
a_{j+1}=\lceil F(j)\rceil,
\]
which proves (G) by induction.

For a start \(x=n-1\) and \(0\le i\le q\), put
\[
G_i(x)=F(x+i)-F(x),\qquad
\epsilon(x)=\lceil F(x)\rceil-F(x)\in[0,1).
\]
The length-\(q\) factor is determined by the integer parts of the
\(G_i(x)\) and the rank of \(\epsilon(x)\) among their fractional parts.
For each \(0\le i<j\le q\), the difference
\[
G_j(x)-G_i(x)
=\frac{\beta}{\lambda}(j-i)
 \frac{2}{\lambda}\log_2\frac{x+j+2}{x+i+2}
\]
is strictly decreasing on \(x\ge73\). Its total variation is less than
\(6q\), so it crosses at most \(6q+2\) integers. There are
\(\binom{q+1}{2}\) pairs, at most one more region than total crossings, and
at most \(q+2\) ranks within a region. This re-derives (GFC). A parity window
has at most three opening offsets and meets at most
\(\lceil N/2\rceil+1\) depth blocks, giving the stated \(O(N^4)\) parity
bound.

The Lot 1 band gives
\[
\frac{P_j}{Q_j}<4(j+2)^2,\qquad
0<S_\infty<2,
\]
so a positive realizer \(M\) has the stated quadratic envelope. If the depth
word were eventually periodic with period length \(p\) and period depth
sum \(D\), then each period would add
\[
\log_2\frac{3^D}{2^{D+p}}\ne0
\]
to \(\rho\). Unique factorization makes it nonzero, forcing linear drift,
contrary to \(\rho_j=2\log_2(j+2)+O(1)\). An orbit repetition would make
the parity word eventually periodic. Thus a hypothetical realizer meets the
distinctness hypothesis of (F), but its
\(\Phi(p_w(K))\) is polynomial in \(K\), contradicting \(2^K+2\) for all
sufficiently large \(K\). The cylinder equivalence then gives unbounded
\((r_N)\), and bounded \((\bar r_N)\) would yield the already excluded
positive odd seed.

The direct harness independently recovered the seam \(74\),
\(p_w(39)=129\), and all four displayed first equal-factor pairs. This
supports the mathematical greedy core, conditional on the separately
adjudicated band; it does not cure the strict batch-dependency failure in
part (e).

#### 3. CAP LAW

The hypotheses do imply the first comparison:
\[
\Phi(p_w(K))\ge2^{\gamma p_w(K)}
\ge2^{\gamma2^{hK}}. \tag{C1}
\]
The remaining claim requires
\[
\gamma2^{hK}> \log_2(2^K+2).
\]
For fixed \(\gamma,h>0\), exponential growth of \(2^{hK}\) proves this only
for **all sufficiently large** \(K\), not for every \(K\ge1\). No lower
bound on \(\gamma\) or \(h\), and no finite-\(K\) side condition, appears.
Thus the valid conclusion is eventual non-firing. CAP as frozen is false.

Moreover, an exponential number of length-\(N\) words in a class does not
give \(p_w(K)\ge2^{hK}\) for each infinite member \(w\). That is a second,
logically independent break in the asserted post-FLOOR consequence.

#### 4. Middle-row strictness and the trichotomy

The derivative calculation is valid:
\[
F_\theta'(x)=\frac{\theta x^{\theta-1}+\beta}{\lambda}>0.
\]
For \(x>x_0(\theta)\),
\(\theta x^{\theta-1}<2\lambda-1\), so
\[
0<F_\theta(j)-F_\theta(j-1)<1
\quad(j\ge J_0).
\]
Therefore (M) is a well-defined \(\{1,2\}\)-word even if an endpoint
\(F_\theta(j)\) happens to be an integer.

Telescoping also gives the two-count identity. But in general
\[
\delta_j=\lceil F_\theta(j-1)\rceil-F_\theta(j-1)\in[0,1),
\]
not \((0,1)\). Hence the universally valid identity yields only
\[
\rho_j-(j-1)^\theta\in[c^-,c^+), \tag{M-strip}
\]
unless non-integrality is separately proved.

The Gelfond--Schneider step does not prove that non-integrality for arbitrary
real \(\theta\): from “\(x^\theta\) is irrational” one cannot infer that it
is an algebraic irrational, the hypothesis needed by the invoked theorem.
The exact witness in part (d) makes equality occur.

The factor-count argument itself survives with (M-strip): each pair
difference is strictly decreasing, subadditivity bounds its total variation
by \(\kappa q^\theta\), and the same region/rank count yields
\(O(q^{3+\theta})\). The half-open strip is still \(O(1)\), so the NT,
series, carry, and aperiodicity arguments are not destroyed merely by an
endpoint equality. For a fixed \(\theta<\theta_*\), the firing comparison
still has exponent
\[
\theta(3+\theta)<1
\]
and is asymptotically contradictory. Thus the attack refutes the frozen
strict and oracle-termination clauses, not the entire repaired half-open
middle-family mechanism. The fixed algebraic exponent \(\theta=1/4\) does
fall within a valid Gelfond--Schneider regime and survived the independent
exact reproduction.

### (d) Strongest attack

#### Frozen evidence reruns

All three scripts were run from the archived frozen bytes with the node-local
stdlib-only Python 3.13.12 environment. Their stdout was read, not inferred
from exit status. In every command below,
`NODE_DIR=.fractal/main.collatz.verify_transfer_ladder`.

The greedy/main command was:

```sh
cd "$NODE_DIR/tmp/execute/frozen/57.2/math/spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/evidence" &&
"$NODE_DIR/tmp/venv-57.2/bin/python" main.py
```

Its complete 105-line output is preserved at
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/evidence_outputs/lot3/main/stdout.txt`.
It printed 91 `ok` assertions, no `FAIL`, and ended:

```text
BAND_TO_DIGIT_TRANSFER PASS depth=2000 factor_starts=1800 certificates=4 family=3 gates=6
```

The input that would make this driver fail is any generated datum violating
one of its 91 exact assertions. The fresh audit found instead that the
driver's **predicate, depth, and range do not match the page**: its boundary
loop is `range(2,24)`, it appends a failure when
\(2^K\ge\Phi(p_w(K))\) and therefore accepts
\(\Phi(p_w(K))>2^K\), and it generates `ne = 500` depth letters rather
than reaching the displayed \(D_{700}\). The page instead requires
\(\Phi(p_w(K))<2^K+2\). For integer \(\Phi\), the two accepted regions
overlap only at \(\Phi(p_w(K))=2^K+1\): the script would accept the false
page input \(\Phi=2^K+2\) and reject the true page input \(\Phi=2^K\).
It also cannot detect a defect confined to \(K=1,24,25\).

The middle-row command was:

```sh
cd "$NODE_DIR/tmp/execute/frozen/57.2/math/spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/evidence" &&
"$NODE_DIR/tmp/venv-57.2/bin/python" middle_row_checks.py \
  "$NODE_DIR/tmp/execute/evidence_outputs/lot3/middle/report" \
  --depth 3000 --factor-starts 2700
```

Its complete output is preserved at
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/evidence_outputs/lot3/middle/stdout.txt`,
and its JSON at the adjacent `report/report.json`. It printed all advertised
inventories and ended:

```text
MIDDLE_ROW_CHECKS PASS depth=3000 starts=2700 checks=40 fails=0 certificates=4 report=../../../../../../../../../execute/evidence_outputs/lot3/middle/report/report.json
```

This leg is fixed at \(\theta=1/4\). It would fail on an undecidable capped
logarithm comparison, a nonbinary increment, strip endpoint, wrong factor
inventory, bad carry bound, or bad collision. It cannot test the page's
quantifier over every real \(\theta\).

The mutation command was:

```sh
cd "$NODE_DIR/tmp/execute/frozen/57.2/math/spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/evidence" &&
"$NODE_DIR/tmp/venv-57.2/bin/python" mutation_controls.py
```

The complete seven-line output at
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/evidence_outputs/lot3/mutations/stdout.txt`
was:

```text
  convicted flipped letter at j=150 breaks the exact drift strip
  convicted true word passes the strip (control of the control)
  convicted true r_N realizes N-1 hops (control of the control)
  convicted r_N + 2 fails hop realization
  convicted true pair congruent mod 2^ell (control of the control)
  convicted perturbed X_t by 2^(ell-1) breaks the congruence
MUTATION_CONTROLS PASS controls=6 escaped=0
```

Those named flipped/shifted inputs are exactly the inputs that must fail.

As a loud-failure audit, the unique frozen
`QCAP = 2_000_000` was changed to \(1\) in a scratch-only copy. The command
was:

```sh
"$NODE_DIR/tmp/venv-57.2/bin/python" \
  "$NODE_DIR/tmp/execute/mutation_audit/lot3_oracle_cap/middle_row_checks_cap1.py" \
  "$NODE_DIR/tmp/execute/mutation_audit/lot3_oracle_cap/out" \
  --depth 10 --factor-starts 5
```

Its printed output at
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/mutation_audit/lot3_oracle_cap/stdout_stderr.txt`
ended, nonzero, with:

```text
RuntimeError: mu precision exhausted at A=4 B=6 j=2
```

Thus the certified bracket oracle does fail loudly on the named exhaustion
input.

#### Structurally disjoint exact reproduction

The keeper
`.fractal/main.collatz.verify_transfer_ladder/harness/band_digit_transfer_audit.py`
shares no code with the frozen scripts. It:

- walks \(T\) directly over residues rather than using the author's cylinder
  recurrences;
- generates the \(\theta=1/4\) word with an independently written dyadic
  enclosure for \(\log_2 3\), not the author's Stern--Brocot routine;
- searches symbolic \(\gamma,h,\theta,A,B,x\) inputs outside the frozen
  fixed-\(c=2\), fixed-\(\theta=1/4\) lanes;
- checks the cited post-FLOOR periodic member and the frozen boundary
  generator's finite-state structure.

The exact rerun command, also preserved in
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/harness/57.2/lot3/COMMAND.txt`,
is:

```sh
NODE_DIR=.fractal/main.collatz.verify_transfer_ladder
"$NODE_DIR/tmp/venv-57.2/bin/python" \
  "$NODE_DIR/harness/band_digit_transfer_audit.py"
```

The full printed output, preserved beside it as `stdout.txt`, was:

```text
LEG residue/firing: exhaustive direct T route
PASS direct residues<->length-1 parity words [words=2 residues=2]
PASS direct residues<->length-2 parity words [words=4 residues=4]
PASS direct residues<->length-3 parity words [words=8 residues=8]
PASS direct residues<->length-4 parity words [words=16 residues=16]
PASS direct residues<->length-5 parity words [words=32 residues=32]
PASS direct residues<->length-6 parity words [words=64 residues=64]
PASS direct residues<->length-7 parity words [words=128 residues=128]
PASS direct residues<->length-8 parity words [words=256 residues=256]
PASS direct residues<->length-9 parity words [words=512 residues=512]
PASS direct residues<->length-10 parity words [words=1024 residues=1024]
PASS direct residues<->length-11 parity words [words=2048 residues=2048]
PASS direct finite firing skeleton [cases=1827 exhaustive_residues=4094]
PASS red control: false equal-factor input (x_i,x_j,K)=(1,2,1) is rejected
LEG cap: adversarial exact-parameter route
PASS universal word has p_w(1)=2^1 [count=2]
PASS universal word has p_w(2)=2^2 [count=4]
PASS universal word has p_w(3)=2^3 [count=8]
PASS universal word has p_w(4)=2^4 [count=16]
PASS universal word has p_w(5)=2^5 [count=32]
PASS universal word has p_w(6)=2^6 [count=64]
PASS universal word has p_w(7)=2^7 [count=128]
PASS universal word has p_w(8)=2^8 [count=256]
PASS CAP LAW counterexample satisfies h=1 and gamma=1/4 hypotheses [K=1 p=2 Phi(n)=2^(1+n/4)]
PASS CAP LAW universal conclusion is false at K=1 [Phi(p)^4=2^6=64 < (2^K+2)^4=4^4=256]
PASS cap comparator red/green control gamma=1 lies on the claimed side [Phi(2)=8>4]
PASS post-FLOOR periodic member has positive linear drift [3^7=2187>2^11=2048]
PASS post-FLOOR periodic member has p_w(K)<=11, not positive entropy [max_K<=64 p_w(K)=11]
PASS frozen boundary generator's natural infinite extension is periodic [affine permutation of the finite ring Z/(2^64)]
LEG middle universal theta: symbolic equality route
PASS theta witness: R=7 log_2(3)-10 is >1 [3^7=2187>2^11=2048]
PASS theta witness: R<11/10 [3^70=2503155504993241601315571986085849<2^111=2596148429267413814265248164610048]
PASS theta witness: theta=log_3(R)<1/10 [11^10=25937424601<3*10^10=30000000000]
PASS theta witness: 2 lambda-1>1/6>theta, hence x0(theta)<1 and J0=2 [3^12=531441>2^19=524288]
PASS theta witness lies below theta*=(sqrt(13)-3)/2 [13*25=325>16^2=256]
PASS MIDDLE FAMILY counterexample has F_theta(3)=4 at an integer after J0 [theta=log_3(7 log_2(3)-10), J0=2, (a,x,A,B)=(4,3,7,10)]
PASS MIDDLE FAMILY strict strip is false at j=4 (delta_4=0) [rho_4-3^theta=c^- rather than an element of (c^-,c^+)]
PASS red control: mutated equality input (A,B)=(7,11) is rejected
LEG greedy: independent direct enumeration
PASS greedy direct threshold seam [seam=74]
PASS greedy measured parity complexity p_w(39)=129 [p=129]
PASS greedy direct first repeated factor q=16 [found=(74, 91, 44)]
PASS greedy direct first repeated factor q=64 [found=(236, 247, 175)]
PASS greedy direct first repeated factor q=128 [found=(649, 730, 348)]
PASS greedy direct first repeated factor q=256 [found=(952, 1137, 695)]
LEG theta=1/4: dyadic log_2(3) oracle
PASS theta=1/4 dyadic-oracle generation [mu_denominator=33554432]
PASS theta=1/4 letter inventory [ones=860 twos=2140]
PASS theta=1/4 factor census q=8 [count=16]
PASS theta=1/4 factor census q=16 [count=45]
PASS theta=1/4 factor census q=32 [count=120]
PASS theta=1/4 factor census q=64 [count=314]
PASS theta=1/4 factor census q=128 [count=937]
PASS theta=1/4 factor census q=256 [count=2194]
PASS theta=1/4 first repeated factor q=16 [found=(13, 17, 44)]
PASS theta=1/4 first repeated factor q=64 [found=(150, 203, 174)]
PASS theta=1/4 first repeated factor q=128 [found=(182, 284, 348)]
PASS theta=1/4 first repeated factor q=256 [found=(728, 794, 695)]
FAIL INPUTS: residue leg=(x_i,x_j,K)=(1,2,1) declared equal; cap page=(gamma,h,K)=(1/4,1,1); post-FLOOR transport=period (10)(110)^3; middle page=theta=log_3(7 log_2(3)-10), (a,x)=(4,3); middle equality-control=(A,B)=(7,11).
BAND_DIGIT_TRANSFER_AUDIT PASS reproduced=firing+greedy+theta_1_4 refuted=cap_every_K+middle_every_real_theta
```

The final `PASS` means the audit harness reproduced the intended surviving
legs **and detected the two requested refutations**; it is not a pass verdict
on the frozen page.

#### Exact counterexamples

**CAP's every-\(K\) assertion.** Let \(w\) be the one-sided infinite binary
word obtained by concatenating, for length \(1,2,3,\ldots\), every binary
word of that length. Then every length-\(K\) binary word occurs, so
\[
p_w(K)=2^K\qquad(K\ge1).
\]
Take \(h=1\), \(\gamma=1/4\), and
\[
\Phi(n)=2^{1+n/4}.
\]
This \(\Phi\) is nondecreasing and
\(\Phi(n)\ge2^{n/4}\) for every \(n\). At \(K=1\), however,
\(p_w(1)=2\) and exact fourth powers give
\[
\Phi(2)^4=2^6=64
<256=4^4=(2^1+2)^4.
\]
Thus all CAP hypotheses hold and its claimed conclusion fails. The failing
input is exactly
\[
(\gamma,h,K)=\left(\frac14,1,1\right).
\]
The green comparator \(\gamma=1\) gives \(\Phi(2)=8>4\). This counterexample
refutes “for every \(K\)” and “never fires,” while leaving the correctly
derived eventual comparison intact.

**Post-FLOOR class-to-member transport.** The cited fence itself exhibits
the periodic parity word with period
\[
(10)(110)^3.
\]
It has seven ones in eleven steps and hence positive linear drift because
\[
3^7=2187>2048=2^{11}.
\]
But a period-11 word has \(p_w(K)\le11\) for every \(K\). The harness checked
all \(K\le64\) and printed maximum \(11\). Therefore positive family entropy
does not make every member meet CAP's exponential-complexity premise. This
named periodic member is the input that falsifies the transport.

**All-real-\(\theta\) strictness.** Put
\[
\mu=\log_2 3,\qquad R=7\mu-10,\qquad
\theta=\log_3 R.
\]
Every range assertion is certified by integer comparisons:
\[
\begin{aligned}
R>1
&\iff 3^7>2^{11}
&&[2187>2048],\\
R<11/10
&\Leftarrow 3^{70}<2^{111}
&&[2503155504993241601315571986085849\\
&&&\quad<2596148429267413814265248164610048],\\
\theta<1/10
&\Leftarrow (11/10)^{10}<3
&&[25937424601<30000000000],\\
2\lambda-1>1/6
&\iff 3^{12}>2^{19}
&&[531441>524288],\\
1/10<\theta_*
&\iff 13\cdot25>16^2
&&[325>256].
\end{aligned}
\]
Hence \(0<\theta<1/10<2\lambda-1\), so
\(x_0(\theta)<1\), \(J_0=2\), and also \(\theta<\theta_*\).
But
\[
3^\theta=R=7\mu-10=4\lambda-3\beta,
\]
whence
\[
F_\theta(3)
=\frac{3^\theta+3\beta}{\lambda}=4\in\mathbb Z.
\]
This falsifies the frozen statement at the exact input
\[
(\theta,a,x,A,B)
=\bigl(\log_3(7\log_2 3-10),4,3,7,10\bigr).
\]
At \(j=4\), \(\delta_4=\lceil F_\theta(3)\rceil-F_\theta(3)=0\), so
\[
\rho_4-3^\theta=c^-\notin(c^-,c^+).
\]
Changing \(B\) from \(10\) to \(11\) destroys the equality and was used as
the red control. This is an exact symbolic refutation, not a floating-point
near miss.

**Boundary-word evidence.** Frozen `main.py` generates its 500-letter
boundary prefix by an affine recurrence modulo \(2^{64}\). Its multiplier
and increment are odd; the affine state map is therefore a permutation of a
finite ring. Its natural infinite continuation is periodic and has zero
entropy. The named failing input is that very frozen recurrence interpreted
as the promised infinite word. A finite prefix could of course be extended
in another way, but no such extension or certificate is specified, so the
page's aperiodicity/positive-entropy evidence sentence is unsupported as
frozen.

#### Defect locations and repair shapes

- **CAP quantifier:** pinned
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/_index.md:228-230`.
  Replace “for every \(K\ge1\)” and “never fires” by “for all sufficiently
  large \(K\),” or add an explicit finite-\(K\) side condition covering each
  remaining \(K\). The exact class-boundary sentence at line 240 need not be
  removed; it is a valid definition of when this test fires.
- **Class/member transport:** the same pinned page at lines 232-239.
  Keep the \(2^{\Omega(N)}\) family-cardinality conclusion separate from
  memberwise \(p_w(K)\). To invoke CAP for an individual word, prove the
  exponential lower bound for that individual; the periodic fence member
  shows it cannot hold for every member.
- **All-real-\(\theta\) strictness:** the pinned page at lines 287-296 and
  302-313. For all real \(\theta\), replace
  \(\delta_j\in(0,1)\) and \((c^-,c^+)\) by
  \(\delta_j\in[0,1)\) and \([c^-,c^+)\), and delete the claimed universal
  exact-oracle termination. Alternatively restrict the strict statement to
  a class, such as rational \(\theta\), for which the algebraicity split
  actually proves non-integrality.
- **Boundary certificate:** the pinned page at lines 241-243 versus frozen
  `evidence/main.py:341-367`. Either lower the evidence sentence to exactly
  the generated 500-letter prefix, its terminal drift comparison, and
  whatever the separately stated lower-side inequality actually establishes,
  or provide an explicit nonperiodic infinite extension, prove its entropy,
  reach the displayed \(D_{700}\), and test
  `2**K + 2 > Phi[p_w(K)]` for every stated \(K=1,\ldots,25\).
- **Batch dependencies:** wherever the page consumes Lot 1's band/cylinder
  package or announces a demand-law consequence, republish the needed
  fragment as a separately scoped held claim before making a categorical
  downstream statement. A surviving fragment of a whole-page batch failure
  is not a passing dependency.

#### Literature and novelty audit

The page's two checked novelty fences are appropriately conservative.
Konieczny--Müllner, *Bracket words along Hardy field sequences*,
arXiv:2302.09626, states subexponential subword complexity for its
deterministic bracket-word class; the frozen page expressly says it did not
perform the convention-level inclusion check and does not consume the
theorem. Adamczewski--Konieczny, *Bracket words: a generalisation of Sturmian
words arising from generalised polynomials*, arXiv:2203.10814, states a
polynomial complexity result for its class; the page invokes an
\(O(q^2)\)-shaped extension only as an unchecked plausible target. No
literature theorem is needed for either exact counterexample above.

The Dubickas attribution is likewise not load-bearing here: the firing
condition was independently re-derived from L260. No novelty verdict repairs
or weakens the two mathematical refutations.

### (e) Dependency check

The live parent ledger was read from the committed parent branch with

```sh
git show main.collatz:math/lemmas.md
```

and its exact relevant rows are preserved at
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/live_ledger_rows_lot3.txt`.
The dependency verdicts are:

- **L260 — held at live tier 2.** The words-to-residues bijection used in the
  firing proof is within L260(T1)'s live proved statement. The convention is
  parity before each shortcut step, exactly matching Lot 3. This is the one
  load-bearing external ledger theorem in the firing proof, and its
  hypotheses were checked.
- **L268 — held at live tier 1.** The final scope sentence may cite L268(a)'s
  exact periodic-cycle sign/divisibility criterion. Lot 3 does not
  adjudicate or promote L268. This citation is not used to prove CAP or the
  middle strictness clauses.
- **L527, L528, L529 — open, with no live tier.** They are target shells and
  scope labels only. Nothing in this verdict treats them as proved.
- **L568 — proved at live tier 0.** The frozen scope expressly says it is not
  consumed. That is accurate; no L568 conclusion enters any derivation here.
- **Lot 1 / `floor_forced_word_law` — batch-internal failure.** Lot 3 consumes
  its band, seed-floor equivalence, H2 language, and fixed-\(c\) family. The
  band and cylinder fragments survived the Lot 1 mathematical attack and
  were re-derived here where used. Nevertheless, Lot 1's frozen **whole
  page** is `refuted-as-stated`. Under the verify batch rule, a fragment of a
  failed lot cannot satisfy (e) as a held batch dependency. The greedy and
  middle seed-escape conclusions therefore remain conditional on separately
  scoped, repaired, independently verified versions of those Lot 1
  fragments.
- **Lot 2 / `dual_completion_demand_law` — batch-internal failure.** Lot 3's
  statement that the middle family “sharpens” the demand-law reading is a
  consequence sentence citing a whole page already
  `refuted-as-stated`. It is not used in constructing the word. Conversely,
  Lot 2's earlier unconditional “now excluded” sentence cited Lot 3 before
  adjudication. The greedy exclusion core survived, but Lot 3 as a whole now
  fails; strict batch ordering therefore does not cure Lot 2's dependency
  defect.
- **`escape_time_complexity_floor` and
  `repetition_length_rigidity` — later tier-0 docket leads, not held ledger
  rows.** The firing inequality algebraically specializes to their displayed
  mechanisms, but their whole statements are Lots 5 and 4 and have not yet
  passed this batch. Any sentence reading them as held theorems fails (e)
  until those lots are independently adjudicated. They are not needed to
  prove (F).
- **`post_floor_counting_fence` — author-recorded tier-0 lead, and its
  transported use fails.** It proves family cardinality and exhibits a
  periodic member; it does not prove memberwise exponential subword
  complexity. CAP's asserted post-FLOOR consequence is therefore neither a
  held dependency nor a valid deduction from the pinned text.
- **Literature — not consumed.** The two bracket-word papers are identified
  only as possible stronger context; the page's no-coverage disclaimers are
  honest. The verifier's proof and refutations stand on exact in-tree
  algebra, L260, and explicit integers.

No frozen sentence asserts that any tier-0 lead is tier 1 or tier 2. The
defects are instead that tier-0/batch-failed material is used in categorical
consequences and that the CAP transport is mathematically invalid.

### Independence

The current PREPARE block is preserved in
`.fractal/main.collatz.verify_transfer_ladder/memory/isolation.md`. The four
report-contract isolation facts extracted from its printed results were:

```text
1. git status: nothing to commit, working tree clean
   MERGE_HEAD: absent
   git log --merges main.collatz..HEAD: no output
2. git merge-base HEAD main.collatz:
   363fde285d4b853069cfe1c820ea5d7b50278498
3. git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498:
   pin resolved
4. git archive 363fde28... band_to_digit_transfer | tar -t:
   listed the frozen lot files
```

The subscription check separately printed a header with no rows, and the
inbox command printed `0 unread (0 total)` and `[]`. The independent
attack list was fixed at
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/attack_list_lot3.md`
before the evidence inventory was opened. A later path-scoped
`git ls-tree` showed no `audit.md` in this lot. Every artifact read was either
the named pinned lot/dependency path, the live parent ledger, or this node's
own surface. No other node's `.fractal` directory was read, and no merge was
performed.

### Verdict — **refuted-as-stated**

The frozen whole page is **refuted-as-stated**.

Two independent exact counterexamples suffice:

1. CAP is false at
   \((\gamma,h,K)=(1/4,1,1)\), despite both stated hypotheses;
2. for
   \(\theta=\log_3(7\log_2 3-10)\in(0,\theta_*)\),
   \(F_\theta(3)=4\), falsifying both the every-real-\(\theta\)
   non-integrality assertion and the strict open drift strip.

The post-FLOOR family-to-member transport, boundary-word evidence sentence,
and strict batch dependencies supply additional defects.

**Surviving core:** the firing/exclusion inequality; the greedy ceiling law,
factor bound, polynomial-envelope contradiction, and displayed finite
certificates (conditional on separately held Lot 1 band/cylinder fragments);
the fixed-\(c>1\) asymptotic argument with its stated non-uniform carry
constant; the middle word's derivative, two-count identity, repaired
half-open strip \([c^-,c^+)\), \(O(q^{3+\theta})\) factor count, and
asymptotic kill below \(\theta_*\); and the complete fixed
\(\theta=1/4\) finite evidence all survived this attack. CAP survives only
as an eventual-\(K\) statement after adding a genuine **memberwise**
complexity premise. For rational \(\theta\), the page's intended strictness
argument can be repaired because \(x^\theta\) is algebraic; for arbitrary
real \(\theta\), the half-open formulation is the safe one.

That surviving core remains tier 0 here. This verifier promotes nothing.

## Lot 4 — `repetition_length_rigidity`

### (a) Restatement

#### Rungs, map, and the finite law

The frozen page is an open, author-recorded tier-0 lead. It labels the
repetition law and its basic corollary as **proved statements**, the
early-square lemma and the post-adjudication rigidity architecture as
**candidate proofs**, the occurrence scans and density wall as
**computational evidence**, and the currency judgment and pinch conjecture as
**heuristic**. It asserts no verification tier and does not claim a \(G_2'\)
kill.

The map is the shortcut map

\[
T(x)=
\begin{cases}
(3x+1)/2,&x\text{ odd},\\
x/2,&x\text{ even},
\end{cases}
\]

and parity is recorded before each step. For every positive integer \(x\),
every time \(k\), every finite parity block \(w\) of length \(L\) having
\(O\) odd letters, and every number \(j\) of consecutive copies for which the
orbit from \(k\) begins \(w^j\), the page asserts

\[
2^{L(j-1)}\mid x_{k+L}-x_k. \tag{R}
\]

Consequently either \(x_{k+L}=x_k\), giving a period-\(L\) cycle, or

\[
L(j-1)\le \log_2|x_{k+L}-x_k|
\le \log_2\max(x_k,x_{k+L}).
\]

On a divergent positive orbit the page invokes L29(i), transported from the
charter clock to the shortcut subsequence, to say that all shortcut values
are distinct; hence only the nonzero alternative occurs.

For \(w=110\), with \((O,L,c_w)=(2,3,5)\), the affine map fixes \(-5\) and
sends \(x+5\) to \(9(x+5)/8\). Thus a length-\(j\) run has the sharper
residue form

\[
(110)^j\quad\Longleftrightarrow\quad 8^j\mid x_t+5
\]

when read as the corresponding parity-cylinder condition, and in particular
\(\log_2(x_t+5)\ge3j\). For \(w=10\), the fixed point is \(1\) and
\(x-1\) is multiplied by \(3/4\). The page cites the mechanism of L11(3)
and L35 but gives the shortcut proof in full, explicitly declining a literal
cross-map transport.

#### Enemy grammar, corollary, and early squares

For the grammar \(g_i=1\), \(d_i=2\) except at positive powers of two where
\(d_i=1\), the interval between exceptional indices \(2^k\) and \(2^{k+1}\)
contains \(j_k=2^k-1\) consecutive \(110\) blocks. The sharp residue form
demands \(3(2^k-1)\) bits at its start. Both grammar blocks obey

\[
x'+7\le\frac98(x+7),
\qquad
9^{100}<8^{100}2^{17},
\]

so the available height is less than
\(\log_2(x_0+7)+0.17\,2^k\). The page concludes that every fixed seed
abandons the infinite grammar. Its advertised crossover block indices are
\(32,512,524288\) for seed-bit budgets \(64,1024,10^6\).

Every finite prefix remains parity-cylinder realizable. On the minimal
cylinder seeds at \(8,16,\ldots,512\) blocks, the displayed valuations are
\[
9,21,45,96,190,383,768
\]
against demands
\[
9,21,45,93,189,381,765;
\]
the page therefore calls the constraint saturated to within three bits, not
an obstruction to finite-prefix completion.

For a bounded-depth divergent orbit and a repeated segment of total length
\(M\) starting at time \(t\), the stated corollary is

\[
M\le\log_2(x_0+4)+(\log_2 3-1)t+O(L),
\qquad \log_2 3-1<0.585.
\]

Its prose reading is that no one block can asymptotically occupy more than a
\(0.585\) fraction of elapsed time, with the displayed seed and \(O(L)\)
terms retained. The reciprocal \(1/(\log_2 3-1)\) is compared with L544(c)'s
quarantined \(1.7095\) floor; L544 is expressly tier 0 and not consumed.

The equality-corner inventory is every \(d\)-word over \(\{1,2\}\) with
\(g\equiv1\) and 1-density below
\[
2-\frac1{\log_2 3-1}.
\]
For such a member, parity odd density is at most \(2/3\). Hence a period-\(L\)
square beginning at \(t\le L\) demands \(L\) bits while the certified clock
supply through \(t+L\) is at most \(0.39(t+L)+O(1)\le0.78L+O(1)\).
The candidate early-square lemma therefore says that unbounded early
squares, in particular unbounded prefix squares, preclude positive
realization.

The finite reach inventory is stated exactly:

- the powers-of-two enemy has excess \(3750\) bits and growing;
- the characteristic Sturmian member has prefix-square periods
  \(47,94,843,1686,15127\), reaching \(3831\) bits of excess;
- the morphic word \(0\mapsto0100,1\mapsto0000\) creates 4-powers and
  reaches \(17552\) bits of excess;
- the square-free-coded construction nevertheless has a parity square of
  period \(11264\), with \(2881\) bits of excess;
- an exact bounded-demand search finds a density-\(0.3317\) word with
  maximum measured demand \(22\), while the listed density windows through
  \([0.295,0.310]\) each hit the \(60000\)-backtrack wall and
  \([0.310,0.340]\) finds a word.

These are only finite computational statements. The page expressly refuses
to infer a theorem from the wall.

#### The adjudicated pinch and the explicit member

The literal pinch heuristic says that every equality-corner member has
unbounded repetition demand. Its intended consequence—that unbounded demand
lets (R) kill every member—is expressly adjudicated false. The repaired open
question is whether demand **minus available clock supply** is unbounded.

Write

\[
B_m=10(110)^m,\qquad P=B_3B_4,\qquad Q=B_4B_3
\]

and define the one-sided infinite code

\[
c=PQQQPQPPPPPP\;P^3QP^4QP^5QP^6Q\cdots .
\]

The initial 12 macroletters are machine-selected; the tail has strictly
increasing \(P\)-run lengths separated by one \(Q\). Both \(P\) and \(Q\)
have length \(25\), 16 odd letters, nine \(d\)-letters, and exactly two
\(d=1\) letters. Thus the page claims that \(c\) has exact 1-density
\(2/9\), \(g\equiv1\), every anchor pd, H2 at \(V=1\), and NT margin gain at
least \(19/53\) bits per macroletter, certified by
\[
2^{84}<3^{53}.
\]

The post-adjudication rigidity clauses are:

1. **Claim A, candidate proof plus finite machine check.** The infinite
   parity word \(c\) has no square of period \(L>25\) starting at
   \(t\le L\). The page advertises a check through \(302400\) letters and
   concludes that every finite code prefix is an early-square survivor.
2. **Claim B, candidate proof plus finite machine check.** There is a finite
   \(S_0\), reported as \(906\), such that every maximal periodic stretch
   \((t,L,j)\) of the infinite word satisfies
   \[
   L(j-1)\le S_0+\log_2 A(t),\qquad A(t)=3^{O_t}/2^t,
   \]
   with the integer form
   \[
   2^{L(j-1)+t}\le2^{S_0}3^{O_t}. \tag{A}
   \]
   It reports the same \(S_0\) at \(100000\)- and \(300000\)-letter
   horizons, a largest observed deficit \(904.99\) near \(t=60500\), and
   negative deficits for new repetitions past about \(240000\).
3. **Claim C.** The word has the family membership just stated.
4. **Claim D.** For every \(\{P,Q\}\) member, \(\gamma=1\), while
   \(\rho\) gains at least \(19/53\) per macroletter, so
   \(\sum 2^{-\rho_j}\) converges geometrically.

The candidate proof architecture says:

- `010` marks exactly the \(B_3/B_4\)-segment boundaries, with one-unit edge
  slop;
- strictly increasing defect gaps make consecutive-gap sums nonrepeating,
  supposedly classifying every window with at least two defects;
- inside \(P^g\), the \(d=1\) residue set is \(\{0,4\}\pmod9\), whose only
  translational stabilizer is \(0\);
- sub-code repetitions, \(P\)-run powers, defect-pair squares, and edge
  variants have only \(O(g)\) demand at start time \(\Theta(g^2)\), so
  demand minus clock supply is bounded.

The page then separates the early-square sieve from the full law. It states
that sieve-clean \(P\)-padded tails can still be law-dead, while \(c\) is
intended to be both sieve-clean and law-affordable. It does **not** claim
that \(c\) is realized by a positive integer; indeed it says the orbit-level
density pinch excludes this whole fence family. It disclaims
nonconsecutive recurrence, clearance, mantissa information, plus/twin
separation, and any result on L527/L528/L529.

#### Evidence and reproducibility fences

The frozen `main.py` runs exactly three scripts:
`repetition_law.py`, `enemy_refutation.py`, and `sharpened.py`.
`family_and_evasion.py` and `pinning.py` are separate finite drivers.
`survivor_word.py` is separately advertised as the \(c\)-census driver. The
page also reports an independent second implementation on all seeds below
\(3000\), \(L\le7\), with \(132516\) repetitions, although that
implementation is not present in the frozen tree. The evidence index says
the drivers use exact `int`/`Fraction`, standard library only, and exit zero
when green.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all” — pass.** The density wall is kept
   computational and the explicit member \(c\) is used to retract its
   whole-density extrapolation. No almost-everywhere orbit statement is
   promoted to all orbits.
2. **Induction presupposes termination — pass.** The affine-block induction
   is finite. The construction of \(c\) is by an explicit increasing-run
   formula, not by assuming an orbit terminates.
3. **Probabilistic/averaging heuristic presented as proof — pass.** The
   Bernoulli sample, density wall, and pinch are labelled as computation or
   heuristic. The page does not use them to prove Claim A or Claim B.
4. **Circular use of a Collatz-equivalent statement — pass.** The law is a
   conditional restriction on any orbit word and the page explicitly
   disclaims a kill. Neither no-divergence nor eventual termination is
   assumed.
5. **Exceptional sets dropped from density arguments — pass.** The
   density-\(2/9\) member is precisely an exhibited exception to the wall's
   proposed reading, and the page narrows the extrapolation accordingly.
6. **2-adic conjugacy misuse — pass.** Finite cylinder realizability is not
   promoted to realization by one positive integer. The page states that
   \(c\)'s realizability remains open at the word level and is excluded by a
   separate orbit-level pinch.
7. **Finite verification used beyond base-case coverage — fail.** Claims A
   and B quantify over the infinite word. Their proposed inventory proof
   contains the false gap-sum sentence exhibited below; the finite scan
   cannot replace that missing argument. Moreover the pinned executable
   reaches \(100275\), not the page's advertised \(302400\), letters.
8. **Relaxed/averaged convergence substituted for an orbit — pass.** The
   rational/formal family and \(\rho\)-series are never called positive
   integer orbits. The page says explicitly that law-affordability is not
   realizability.
9. **Model-class transport instead of entailment — pass.** The page does not
   infer genuine-orbit existence from membership in its formal equality
   family. The remaining H2-membership dependency issue is filed under (e),
   not disguised as an entailment.
10. **Infinite-family uniformity from finitely many instances — fail.** The
    universal Claim A/Claim B inventory is supported by one finite executable
    horizon plus a candidate classification whose gap clause is false. The
    separately claimed \(300000\)-letter horizon and second implementation
    are not reproducible from the frozen bytes.
11. **Consequence sentences are claim surfaces — fail.** The sentence
    “strictly increasing defect gaps, so sums of consecutive gaps never
    repeat” is false on the stated arithmetic tail:
    \(5+6+7=18\), while \(18\) is itself a later gap. The frozen
    `sharpened.py` also prints that \(v_2(x_t+5)\) matches \(3j\) “on the
    nose,” while its own exact row at 64 blocks is \(96\) versus \(93\).
12. **Sequence quantifiers carry inventory bounds — pass.** The infinite
    object is explicitly inventoried by a 12-letter start and the
    \(P^gQ\) tail; the finite search windows, periods, density ranges, and
    backtrack cap are stated. The defect is the proof of the inventory
    classification, not a missing inventory.
13. **Reproducibility notes are claims — fail.** The archived
    `survivor_word.py` prints \(N=100275\), not \(302400\); it uses
    `math.log2(3)` floats to rank \(78368\) stretches despite the evidence
    index's “Exact int/Fraction” sentence; and the reported independent
    \(132516\)-case implementation is absent. The three-law-leg `main.py`
    does not run the survivor driver.
14. **Verdict words spelled in full — not applicable to the frozen page.**
    It carries no verifier verdict. This report uses the full required word.
15. **Certified-bracket functions fail loudly — not applicable as a capped
    bracket routine, but an arithmetic-model defect is present.** No
    certified-bracket function returns a cap artifact. The survivor census
    instead makes float decisions under an exact-arithmetic advertisement;
    that mismatch is filed under items 7, 10, and 13.
16. **Harness leg with no failing input — fail for the frozen T-D leg.**
    `survivor_word.py` purports to check a geometric-tail bound with the
    input-independent predicate `2**19 > 1`; a false tail constant would
    still pass. Its law and square legs have real red inputs. The independent
    keeper names red inputs for every leg and the injected law exponent
    fails at \(x=59,w=110,j=2,L=3\).

Under the neighbouring disciplines:

- **Dedupe before testing — not applicable.** The word scans are
  deterministic occurrence censuses, not orbit-ensemble statistics.
- **Evidence tests the page's own clauses — fail.** No frozen executable
  supplies the stated \(302400\)-letter run, and T-D's printed conclusion is
  not tested by its predicate.
- **Claim/rung labels — pass.** The page distinguishes proofs, candidate
  proofs, finite computation, heuristic, and failed consequence at tier 0.
  This honesty does not cure the false candidate-proof clause or
  reproducibility sentences.

### (c) Weakest steps re-derived

#### 1. Repetition divisibility and its divergent-orbit reading

On one pass through \(w\), write
\[
\phi(y)=\frac{3^Oy+c_w}{2^L}.
\]
For \(X_m=x_{k+mL}\) and \(D_m=X_m-X_{m-1}\),
\[
D_{m+1}=\phi(X_m)-\phi(X_{m-1})
=\frac{3^O}{2^L}D_m.
\]
Thus
\[
D_j=\frac{3^{O(j-1)}}{2^{L(j-1)}}D_1.
\]
The left side is an integer. Since \(3\) is odd,
\(2^{L(j-1)}\mid D_1=x_{k+L}-x_k\), proving (R). If \(D_1\ne0\), its
absolute value is at least \(2^{L(j-1)}\), giving the logarithmic bound.
L29(i), live tier 1, supplies \(D_1\ne0\) on a divergent shortcut
subsequence. The keeper enumerated all \(1270\) word/copy cylinders with
\(L\le7,j\le5\), rather than sampling terminating seeds, and found no
failure.

For \(110\),
\[
T^3(x)=\frac{9x+5}{8},\qquad
T^3(x)+5=\frac98(x+5).
\]
Induction through \(j\) copies gives the residue
\(x\equiv-5\pmod{8^j}\). The independent residue enumeration checked all
\(37448\) residues through \(j=5\). The analogous computation for \(10\)
gives \(x\equiv1\pmod{4^j}\), checked on \(1364\) residues. The cycle branch
is not discarded: \(x=1\) realizes \((10)^4\) with zero two-step
difference.

#### 2. Enemy kill and early-square budget

The exact \(110\) residue condition makes a run of \(j\) copies demand
\(3j\) bits. The two grammar maps satisfy the common \(x+7\) inequality:
\[
8(T^3(x)+7)=9(x+7)-2\le9(x+7)
\]
on a \(110\) block, and
\[
8(T^2(x)+7)=6x+58\le9x+63=9(x+7)
\]
on a \(10\) block for \(x\ge1\). Hence after at most \(2^k\) blocks the
supply is bounded by
\[
\log_2(x_0+7)+2^k\log_2(9/8)
<\log_2(x_0+7)+0.17\,2^k.
\]
Since the next \(110\)-run has \(2^k-1\) copies, its \(3(2^k-1)\) demand
eventually exceeds that bound for every fixed \(x_0\). This core survives.

For an early square \(w^2\) at \(t\le L\), (R) demands \(L\) bits.
Every \(\{1,2\},g=1\) parity interval has at most \(2/3\) odd steps up to an
endpoint constant. The height supply through \(t+L\) is therefore at most
\[
\log_2(x_0+4)+0.585\frac23(t+L)+O(1)
\le \log_2(x_0+4)+0.78L+O(1).
\]
Unbounded \(L\) is impossible. This proves the unbounded-early-square
criterion, with its seed constant and endpoint terms visible.

#### 3. Post-adjudication rigidity: what derives and where it breaks

Direct expansion gives
\[
|P|=|Q|=25,\qquad O(P)=O(Q)=16,
\]
and \(P,Q\) differ only at zero-based positions \(12,13\). Parsing either
macroletter into odd-run depths gives
\[
(1,2,2,2,1,2,2,2,2),
\]
so the 1-density is \(2/9\). Also
\[
16\left(\frac{84}{53}-1\right)-9=\frac{19}{53}>0,
\]
which proves the advertised macroletter drift lower bound and, after
absorbing the finitely many within-macro offsets, geometric convergence of
the \(\rho\)-series.

The marker clause is local and survives: exhaustive concatenation of all
\(2^6\) six-segment \(B_3/B_4\) type words found `010` exactly one position
before each segment boundary and nowhere else. Within a \(P\)-run,
\(\{0,4\}+\rho=\{0,4\}\pmod9\) indeed forces \(\rho=0\pmod9\).
The run powers and adjacent-defect squares have \(O(g)\) demand at
\(\Theta(g^2)\) macroletter time, so their deficits are bounded and
eventually negative.

The claimed complete inventory does **not** follow from the printed gap
sentence. In the arithmetic tail, consecutive \(Q\)-positions begin
\[
3,8,14,21,29,\ldots,146,164,\ldots,
\]
so the gaps begin \(5,6,7,\ldots,18,\ldots\), and
\[
(21-3)=5+6+7=18=(164-146).
\]
Thus distinct consecutive-gap intervals have the same sum. A narrower
repair may still work: a genuine square containing at least two defects in
each copy should force equality of **corresponding adjacent individual
gaps**, which strict increase would contradict. That implication, including
the page's one-unit edge slop and the one-defect boundary cases, is not
proved in the frozen text. Until it is, Claim A and the exhaustive
periodicity inventory needed for Claim B remain candidate statements rather
than derived infinite theorems.

The selected observed Claim B certificate is genuine. Rebuilding \(c\)
directly gives
\[
(t,L,j,O_t)=(60514,1775,2,38729),
\]
the two length-\(1775\) factors agree, and the minimum integer \(S\) for
\[
2^{1775+60514}\le2^S3^{38729}
\]
is \(S=905\). Thus the page's safe \(S_0=906\) covers this worst displayed
stretch, although “attained” should not be read as equality at that input.
This finite certificate does not supply the missing infinite inventory.

### (d) Strongest attack

#### Exact counterexample and consequence-sentence attacks

The verdict-carrying counterexample is entirely within the page's own
arithmetic tail:

```text
tail Q positions: 3,8,14,21,...,146,164,...
first consecutive gaps: 5,6,7,...
5+6+7 = 18
later consecutive one-gap sum: 164-146 = 18
```

This refutes the sentence at pinned `_index.md:270-272` that increasing
defect gaps imply nonrepetition of all consecutive-gap sums. It does not by
itself produce a square in \(c\); it refutes the stated proof clause used to
classify all possible squares. The repair must replace that sentence with
the precise adjacent-gap correspondence forced by a square and prove the
edge cases.

Three independent reproducibility attacks also land:

1. Pinned `_index.md:239-240` advertises a \(302400\)-letter Claim A check.
   Frozen `survivor_word.py` has a fixed \(100000\)-letter target and prints
   \(N=100275\); no \(302400\)-letter mode or output is present.
2. Pinned `evidence/_index.md:13-14` says exact `int`/`Fraction`, but
   `survivor_word.py:162,190,201-215` uses `math.log2(3)` floats to rank
   \(78401\) stretches and exact-checks only 33 near-binding ones. The
   50-bit guard is ample numerically here, but the evidence description is
   false.
3. Pinned `sharpened.py:116` prints “matches \(3j\) on the nose.” Its own
   fresh table prints, at \(n=64\), demand \(93\) and valuation \(96\).
   The page's more careful “margin at most three” sentence survives; the
   executable consequence sentence does not.

The T-D check at `survivor_word.py:275-276` is decorative:
`2**19 > 1` does not test the displayed geometric sum or its claimed
constant. The page's reported second \(132516\)-case implementation also has
no frozen code or log and carries no evidentiary weight.

#### Frozen evidence reruns

All commands ran against the fresh `git archive` extraction, under Python
3.13.12 in a stdlib-only venv. The exact commands and complete stdout are
under
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/evidence_outputs/lot4/`.

```sh
timeout 600s \
  .fractal/main.collatz.verify_transfer_ladder/tmp/venv-57.3/bin/python -u \
  .fractal/main.collatz.verify_transfer_ladder/tmp/execute/frozen/363fde285d4b853069cfe1c820ea5d7b50278498/lot4/math/spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/main.py
```

The printed terminal line was:

```text
EVIDENCE PASS: all three legs green
```

The printed law count was \(97337\), sharpness \(97337/97337\), and the
enemy/sharp tables reproduced the committed integers.

```sh
timeout 900s \
  .fractal/main.collatz.verify_transfer_ladder/tmp/venv-57.3/bin/python -u \
  .fractal/main.collatz.verify_transfer_ladder/tmp/execute/frozen/363fde285d4b853069cfe1c820ea5d7b50278498/lot4/math/spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/family_and_evasion.py
```

It printed the four family checks, the four dead-construction scans, the
density-open control, the NT-window wall, and:

```text
OVERALL PASS
```

Running frozen `pinning.py` from its evidence directory under
`timeout 900s` reproduced all five windows and ended:

```text
window [0.310, 0.340]: FOUND 1200 blocks, actual 1-density 398/1200 = 0.3317, parity len 3202, exact-scanner max N1 demand = 22 bits
done
```

Finally:

```sh
timeout 900s \
  .fractal/main.collatz.verify_transfer_ladder/tmp/venv-57.3/bin/python -u \
  .fractal/main.collatz.verify_transfer_ladder/tmp/execute/frozen/363fde285d4b853069cfe1c820ea5d7b50278498/lot4/math/spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/survivor_word.py
```

printed, in relevant part:

```text
INFO  built c-prefix: start=PQQQPQPPPPPP, 4011 codes, N = 100275 parity letters, final run length ~89
PASS T-A: no square of period L > 25 starts at t <= L anywhere in the 100275-letter prefix
PASS T-B census: 78401 maximal periodic stretches with a full square, max period 2200
PASS T-B: exact certificate ... for the 33 near-binding stretches, S0 = 906
INFO  remaining 78368 stretches sit > 50 bits inside the budget by the sorted float ranking ...
RESOLVE_SURVIVOR_WORD_PASS
```

These outputs support their stated finite runs, not Claims A and B at
infinite horizon.

#### Structurally disjoint keeper

The keeper is
`.fractal/main.collatz.verify_transfer_ladder/harness/repetition_rigidity_audit.py`.
It imports no lot code. Its law leg enumerates all finite words and inverts
their parity cylinders, rather than scanning terminating seeds. Its
verdict-carrying leg works on exact \(Q\)-defect positions and gap sums,
sharing no scanner primitive with the lot's XOR/erode implementation.

Exact rerun command:

```sh
timeout 300s \
  .fractal/main.collatz.verify_transfer_ladder/tmp/venv-57.3/bin/python -u \
  .fractal/main.collatz.verify_transfer_ladder/harness/repetition_rigidity_audit.py \
  --max-length 7 --max-copies 5
```

Printed output:

```text
PASS all-word cylinder law [cases=1270 L<= 7 j<= 5]
PASS cycle alternative is retained [x=1 w=10 j=4 x_{k+L}-x_k=0]
PASS 110 shifted-residue biconditional [residue_cases=37448 j<= 5]
PASS 10 shifted-residue biconditional [residue_cases=1364 j<= 5]
PASS P/Q macro geometry [|P|=25 |Q|=25 differing_zero_based=(12, 13)]
PASS 010 marker lemma finite local exhaust [segment_type_words=64]
PASS macro family density [d-profile=[1, 2, 2, 2, 1, 2, 2, 2, 2] 1-density=2/9]
PASS NT rate certificate [2^84=19342813113834066795298816 3^53=19383245667680019896796723 gain=19/53]
PASS page's gap-sum nonrepetition sentence is false [gaps[0:3]=(5,6,7), gap[13]=18; intervals=(3,21) and (146,164)]
PASS independent direct-string worst-stretch reproduction [(t,L,j,O_t)=(60514,1775,2,38729) minimum_integer_S=905]
FAIL INPUTS law=(advertised parity cylinder with divisibility failure); sharp=(x,j with shifted residue/parity disagreement); marker=(segment types with 010 off-boundary); density=(P or Q with d-profile not 2/9); gap_sum=(actual tail lacking 5+6+7=18); affordability=(60514,1775,2,38729) not square/certified
REPETITION_RIGIDITY_AUDIT PASS reproduced=law+sharp_shifts+marker+density+selected_S0 refuted=gap_sum_nonrepetition
```

The red-control command with `--inject law` exited 1 and printed:

```text
FAIL all-word cylinder law [x=59 w=110 j=2 L=3 exponent=4]
REPETITION_RIGIDITY_AUDIT FAIL count=1 failures=['all-word cylinder law']
```

Thus the law leg is not pass-regardless decoration. Every normal leg names
the exact input that would turn it red.

#### Repair shape and novelty

- Replace pinned `_index.md:270-272` by a correctly quantified lemma that a
  square with at least two defects per copy preserves corresponding adjacent
  gaps; prove the marker edge slop, single-defect, and word-edge cases. Until
  then, label Claims A/B as finite evidence only.
- Either make the \(302400\)-letter horizon runnable from frozen code and
  preserve its output, or lower `_index.md:239-250` to the actual
  \(100275\)-letter run.
- Replace the exact-arithmetic advertisement by the actual mixed
  float-plus-guard method, or use certified rational logarithm intervals for
  every ranked stretch. Replace T-D's tautology by a check of the claimed
  geometric sum.
- Change `sharpened.py:116` to “equals or exceeds \(3j\), with observed
  excess at most three bits.”
- For the equality-family membership consequence, inline the needed
  anchor/H2 argument or wait until L577 is held at tier at least 1.

No external literature theorem is load-bearing. The finite divisibility law
is an elementary sharpening of the locally cited L11/L35 mechanism; the
frozen claim of local novelty (“not found in the sweep”) is not needed for
the verdict and is not independently elevated here.

### (e) Dependency check

The live parent ledger was read by the sanctioned command

```sh
git show main.collatz:math/lemmas.md
```

and the exact queried rows are preserved at
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/live_ledger_rows_lot4.txt`.

- **L29 — proved, live tier 1.** Clause (i) supplies divergence to infinity
  and pairwise distinct charter values. Every shortcut iterate is a charter
  iterate, so its use to select the nonzero branch of (R) is valid.
- **L325 — proved, live tier 1.** Its exact renormalized-value ledger
  \(x_t=x_0A(t)\widetilde P\), with \(\widetilde P\ge1\), is within the
  pinned statement/proof and supports only the affordability reading. It
  does not prove \(c\) realizable.
- **L11 and L35 — each proved at live tier 1.** They are mechanism and
  standing citations. The shortcut finite law is nevertheless re-proved
  inline, so neither cross-convention statement is a hidden premise.
- **L544 — proved at live tier 0.** The page explicitly quarantines it and
  independently derives its own repetition budget. This is a comparison,
  not a load-bearing citation.
- **L577 and L578 — each proved at live tier 0.** The narrow word-level
  law, Claim A, and the finite Claim B census do not need them. The stronger
  Claim C sentence that \(c\) is a full H2 equality-family member, however,
  invokes L577(C)'s anchor-clearance interpretation through the cited
  `aggregate_clearance_is_ledger_visible` page. Under the strict reading
  this is a load-bearing tier-0 citation and fails (e). Under the narrow
  reading, the score/clearance algebra is re-derived in
  `family_and_evasion.py`, but no independent tier is created; the result
  remains tier 0 either way.
- **L579/L580 — live tier 0.** They appear only to delimit untouched
  nonconsecutive recurrence. No conclusion from either enters a proof.
- **L34 — live tier 1.** The ghost is mentioned only as a scope comparison,
  not as a premise.
- **L527/L528/L529 — open, no live tier.** They are target shells and scope
  labels. The page does not adjudicate them.
- **L428 — open, no live tier.** Its ladder is cited as prior location of
  finite-prefix completion mechanisms. The enemy finite-prefix examples are
  independently constructed in the frozen evidence; no open L428
  conclusion is needed for the repetition law or its refutation.
- **Batch Lots 1–3 — each `refuted-as-stated`.** Lot 4 does not consume
  their failed growth band, demand law, or CAP law. Its law and construction
  are independently stated. No batch-failed premise is used.
- **Lot 5 forward pointer.** The statement that the reciprocal complexity
  floor has a sharper in-tree proof points to the next docket lot. It is
  framing, not a premise of Lot 4's law or \(c\)-construction. It receives
  its own later verdict and cannot be treated as already held here.

No frozen sentence promotes a tier-0 row to tier 1 or 2. The page accurately
calls L544 tier 0. The strict H2-membership reading has the tier-0 L577 defect
just stated.

### Independence

The current PREPARE results are preserved in
`.fractal/main.collatz.verify_transfer_ladder/memory/isolation.md`. Their
printed content was:

```text
1. git status: nothing to commit, working tree clean
   MERGE_HEAD: absent
   git log --merges main.collatz..HEAD: no output
2. git merge-base HEAD main.collatz:
   363fde285d4b853069cfe1c820ea5d7b50278498
3. git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498:
   pin resolved
4. git archive 363fde28... repetition_length_rigidity
   escape_time_complexity_floor | tar -t:
   listed both frozen lot trees
```

The subscription command printed a header with no rows. The inbox command
printed `0 unread (0 total; --all shows everything)` and `[]`; there were no
UUIDs to log. The Lot 4 attack list was fixed at
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/attack_list_lot4.md`
before the three committed logs were read. The frozen tree contains no
`audit.md`. Every artifact read was from the named pinned lot or cited
dependency paths, the sanctioned live ledger, or this node's own surface. No
other node's `.fractal` directory was read, no subscription was added, and
no merge was performed.

### Verdict — **refuted-as-stated**

The frozen whole page is **refuted-as-stated**.

The exact arithmetic-tail input

\[
(5,6,7;\,18),\qquad 5+6+7=18,
\]

refutes the stated gap-rigidity implication that increasing defect gaps make
all consecutive-gap sums nonrepeating. That clause is a load-bearing part of
the candidate inventory used for the infinite Claim A/Claim B conclusions.
The unreproducible \(302400\)-letter horizon, false exact-arithmetic
advertisement, decorative T-D check, false “on the nose” output sentence, and
strict tier-0 L577 reading are independent defects.

**Surviving core:** the finite repetition divisibility law, its sharp
\(110\) and \(10\) shifted residue forms, the enemy-grammar infinite
refutation, the bounded-depth repetition budget with additive terms, the
unbounded-early-square kill lemma, the four finite construction scans and
density-wall data, the explicit \(P,Q,c\) formula, its macro geometry and
density \(2/9\), the \(19/53\) drift certificate, the marker lemma,
within-\(P\) translational rigidity, the finite \(100275\)-letter Claim A/B
census, and the selected \(S_0=906\) affordability certificates all survived
attack. The page is also correct that unbounded absolute demand alone is
toothless and that law-affordability does not imply orbit realizability.

Claims A and B at infinite horizon may be repairable by the narrower
adjacent-gap lemma, but that repair is not in the frozen artifact. The entire
surviving core remains tier 0 here; this verifier promotes nothing.

## Lot 5 — `escape_time_complexity_floor`

### (a) Restatement

#### Rung labels, conventions, and the escape law

The frozen page is an open, author-recorded tier-0 lead. It calls “Theorems
A, B, C and their corollaries” **candidate proofs awaiting adversarial
audit**, the finite battery **computational evidence**, and the “what this
buys” reading **prose judgment**. It asserts no verification tier. There is,
however, no statement labelled Theorem C anywhere on the page; the rung
inventory therefore has a dangling label.

The shortcut map is

\[
T(x)=
\begin{cases}
(3x+1)/2,&x\text{ odd},\\
x/2,&x\text{ even},
\end{cases}
\]

parity is read before each step, \(w\) is the resulting one-sided binary
word, \(p_w(N)\) is the number of its distinct length-\(N\) factors,
\(O_j\) is the number of odd letters before time \(j\), and

\[
\alpha=\log_2 3-1,\qquad
\kappa=\alpha^{-1},\qquad
C=\log_2(x_0+1).
\]

**Theorem A** quantifies over every positive integer \(x_0\) whose
shortcut-\(T\) orbit \((x_j)\) has pairwise distinct values, and every
nonnegative integer factor length \(N\) for which

\[
\tau(N):=\min\{j\ge0:x_j+1>2^N\}
\]

exists. It says that the factors of \(w\) beginning at
\(0,\ldots,\tau(N)-1\) are pairwise distinct and hence
\[
p_w(N)\ge\tau(N).
\]
For a divergent positive orbit, L29(i) supplies distinctness after taking the
shortcut orbit as a subsequence of the charter orbit, and divergence makes
\(\tau(N)\) finite for every \(N\). The page also makes two scope claims:
the cutoff is sharp because real-orbit witnesses can make the factor at
position \(\tau(N)\) collide with an earlier factor, and the same proof
holds on any finite distinct-value orbit prefix long enough to contain every
factor compared.

**Corollary A1** uses the universal height bound
\[
x_j+1\le(x_0+1)2^{\alpha j}
\]
to claim, for every \(N\),
\[
p_w(N)\ge\tau(N)\ge
1+\left\lfloor\frac{N-C}{\alpha}\right\rfloor
>\kappa\bigl(N-\log_2(x_0+1)\bigr). \tag{A1}
\]
It identifies the weakest, maximal-growth slope as the \(1.7095\) value
recorded in tier-0 L544(c), but says expressly that no part of L544(e), no
margin from L544(a)--(d), and no undefined \(y^\ast\) is used. The page
also reports a finite sample of 198 windows: 126 strict improvements over
the \(\kappa\)-floor, median ratios \(3.000\) overall and \(4.181\) on 51
windows whose floor is at least 8, and the deepest displayed window
\((x_0,N,\text{floor},\tau)=(27,12,13,45)\).

**Corollary A2** quantifies over every finite pairwise-distinct list
\(x_0,\ldots,x_J\), every nonnegative \(N\), and
\(X_J=\max_{j\le J}x_j\). It claims that the number of distinct
length-\(N\) factors at positions \(0,\ldots,J\) is at least
\[
\frac{J+1}{\left\lceil X_J/2^N\right\rceil}. \tag{A2}
\]
The page says this specializes to Theorem A when \(X_J<2^N\).

#### Growth grading and bounded depth

For every divergent positive orbit, **Theorem B** defines
\[
G:=\limsup_{j\to\infty}\frac{\log_2(x_j+1)}j\in[0,\alpha]
\]
and claims
\[
\liminf_{N\to\infty}\frac{p_w(N)}N\ge\frac1G. \tag{B}
\]
The \(G=0\) case is not assigned an explicit extended-real convention in the
frozen statement; its proof can only mean that the left side is infinite.
The page describes this as the escape floor graded by the orbit's own growth
rate, and says that the common object shared with the cited entry and
repetition readings is the already-held archimedean growth budget, not a new
identity. L31(i)--(ii), L521's IDENTITY, and L11's affine-block mechanism
are cited for that contextual reading.

**Corollary B2** writes an orbit word as
\[
1^{a_1}0^{b_1}1^{a_2}0^{b_2}\cdots ,
\quad
a_r=v_2(x+1),\quad b_r=v_2(3x+1)-1\ge1.
\]
If there are \(A\ge1\) and a finite point after which every \(a_r\le A\),
then it claims
\[
\delta\le\frac A{A+1},\qquad
G\le\frac A{A+1}\log_2 3-1,
\]
and, whenever the latter ceiling is positive,
\[
\liminf_N\frac{p_w(N)}N
\ge
\frac1{(A/(A+1))\log_2 3-1}. \tag{B2}
\]
The exact-power table gives growth ceilings respectively below
\(-2075,567,1888,3209,4409\), divided by \(10^4\), for
\(A=1,2,3,5,10\), and reciprocal slope floors
\(17.63\ldots,5.296\ldots,3.116\ldots,2.268\ldots\) for the four positive
rows. The negative \(A=1\) row is instead an extinction statement: no
divergent orbit can have every excursion depth equal to 1. The page calls
this an NT-free instance of tier-1 L45(iii).

#### Envelope law and imported transfer consequences

For every distinct-value positive orbit and every nondecreasing function
\(\Phi\) satisfying
\[
x_n+1\le\Phi(n)\qquad(n\ge0),
\]
the page asserts, for every integer \(K\ge1\),
\[
2^K+2\le\Phi(p_w(K)). \tag{E}
\]
Its contrapositive says that if some \(K\) has
\(2^K+2>\Phi(p_w(K))\), the word has no such realizer. The page identifies
Theorem A, Corollary A1, and the repetition law as instances of the same
pigeonhole mechanism.

It then imports two conclusions from the frozen Lot 3 page. First, the
near-critical greedy witness of Lot 1 is said to be excluded under its
quadratic band. Second, the **CAP LAW** claims that, for every word/envelope
pair and constants \(\gamma,h>0\) satisfying
\[
\Phi(n)\ge2^{\gamma n}\quad(n\ge0),\qquad
p_w(K)\ge2^{hK}\quad(K\ge1),
\]
one has
\[
\Phi(p_w(K))\ge2^{\gamma2^{hK}}>2^K+2
\quad\text{for every }K\ge1, \tag{CAP}
\]
so (E) “never fires.” It further says that both hypotheses hold on every
member of the cited `post_floor_counting_fence` witness family.

#### Exact finite correction package

For every finite distinct-value orbit prefix and each admissible
\(j\), put
\[
U_i=x_i+1,\quad E_j=j-O_j,\quad
Q_j=\prod_{\substack{0\le i<j\\x_i\ {\rm even}}}
\left(1+\frac1{U_i}\right).
\]
The page states the exact pole identity
\[
U_j2^j=U_0\,3^{O_j}Q_j. \tag{P}
\]

**Lemma Q** says
\[
1\le Q_j,\qquad Q_j^2\le2E_j+1. \tag{Q}
\]
The lower constant is attained before the first even step. The exponent
\(1/2\) is said to be exact because, for every \(E\ge0\),
\[
W_E:=\prod_{m=1}^E\left(1+\frac1{2m+1}\right)
\]
satisfies
\[
\frac{2E+3}{3}\le W_E^2\le2E+1. \tag{W}
\]
Consequently, for every such \(j\), the **two-sided exchange** is the exact
integer inequality
\[
(U_0\,3^{O_j})^2
\le(U_j2^j)^2
\le(U_0\,3^{O_j})^2(2E_j+1). \tag{X}
\]
The page concludes on a divergent orbit that
\[
G=\limsup_j\frac{O_j\log_2 3-j}{j},
\]
with the correction bounded by
\(\tfrac12\log_2(2j+1)\), and makes clear that no Cesàro averaging is used.

The **finite floor criterion** quantifies over a distinct-value prefix,
integers \(j,N\ge0\), and assumes the word supplies \(O_i\) through time
\(j\). If
\[
(U_0\,3^{O_i})^2(2j+1)\le4^{N+i}
\qquad\text{for every }0\le i\le j, \tag{F}
\]
then
\[
\max_{i\le j}(x_i+1)\le2^N,\qquad
\tau(N)>j,\qquad p_w(N)\ge j+1.
\]
The page calls Theorem B the \(j\to\infty\) limit of this criterion and
describes its correction as explicitly logarithmic.

Finally, for every \(A\ge1\) and every finite prefix whose odd states among
\(x_0,\ldots,x_{j-1}\) all have entry depth at most \(A\), the **sharp
bounded-depth budget** is
\[
(A+1)O_j\le A(j+1), \tag{D}
\]
with equality on the length-\(A\) prefix \(1^A\) begun at depth \(A\).
At \(A=1\), any all-depth-1 distinct-value prefix of length \(j\) must obey
\[
4\cdot4^j\le3U_0^2\,3^j(2j+1). \tag{D1}
\]
Thus the page claims that no infinite distinct-value positive orbit can have
all its odd values congruent to \(1\bmod4\), and that the maximum possible
prefix length is explicit in \(x_0\).

The page loudly disclaims a Collatz kill, a complexity upper bound, any
attack on L528's weaker bounded-depth pd-subsequence hypothesis, a literature
priority claim, or the minting/adoption/ranking of a route. It names the
missing ingredient as a linear upper bound below \(N/G\); the available
exponential word-class upper bounds do not conflict with the linear floor.
The frozen evidence page promises nine exact-integer/Fraction legs behind
one `OVERALL=PASS`, with default bounds reproducing the quoted counters and
every check implemented as an assertion.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all” — pass for the escape core.** Theorem A
   is pointwise and conditional on distinctness. The finite sample is not
   used to generalize its measured median to all orbits.
2. **Induction presupposes termination — pass.** The induction for
   \(W_E\) is a finite induction on \(E\); no Collatz stopping assertion is
   hidden in it.
3. **Probabilistic/averaging heuristic presented as proof — pass for the
   core, fail for the imported family reading.** The growth grading uses a
   limsup argument and an explicit logarithmic correction, not a random-word
   heuristic. But the CAP consequence transports exponential cardinality of
   a word family to exponential complexity of each member; the periodic
   member below refutes that transport.
4. **Circular use of a Collatz-equivalent statement — pass.** Divergence is
   a hypothesis used to derive necessary conditions. The page does not
   assume that no divergent orbit exists.
5. **Exceptional sets dropped from density arguments — fail.** The
   post-FLOOR family contains the periodic member
   \((10)(110)^3\) repeated. Its positive drift does not give positive
   entropy: its period is 11 and \(p_w(K)\le11\). It is an exhibited
   exception to the claimed memberwise CAP premise.
6. **2-adic conjugacy misuse — pass.** L260's finite
   word-to-residue equivalence is used only to compare actual orbit
   positions. No arbitrary 2-adic word is promoted to a positive-integer
   orbit.
7. **Finite verification used beyond its range — fail.** The finite driver
   correctly tests only bounded samples. Separately, the page infers CAP for
   every \(K\ge1\) from an asymptotic exponential comparison and omits the
   finitely many small \(K\); \(K=1\) is a counterexample.
8. **Relaxed/averaged convergence substituted for an orbit — pass.** The
   \(\limsup\) proof begins with an actual hypothetical divergent orbit, and
   Lemma Q gives a pointwise correction. There is no relaxed optimizer.
9. **Model-class transport instead of entailment — fail.** Exponential
   family size does not entail exponential subword complexity for each
   member. The period-11 member is the exact failed input.
10. **Infinite-family uniformity from finitely many instances — fail.**
    The claim that (E) never fires for every \(K\) is only eventually true
    for arbitrary positive \(\gamma,h\). The needed finite threshold depends
    on both constants.
11. **Consequence sentences are claim surfaces — fail.** The CAP sentence
    and the assertion that both CAP hypotheses hold throughout the
    post-FLOOR family are false as stated. The exact counterexamples are
    exhibited in part (d).
12. **Sequence-quantifier inventory — fail on CAP, pass on the finite
    package.** Theorem A, A2, Lemma Q, (F), and (D) identify their prefixes,
    indices, and fences. CAP does not distinguish “all sufficiently large
    \(K\)” from “every \(K\),” and the class-to-member quantifier is invalid.
    The \(G=0\) case of Theorem B should also state its extended-real
    convention explicitly.
13. **Reproducibility notes match the executable — pass.** A fresh run
    printed all advertised default counters, `OVERALL=PASS`, empty stderr,
    and an output file byte-identical to stdout. The code uses integers and
    `Fraction`. The separate rung sentence still has the dangling
    “Theorem C” label.
14. **Neighbour deduplication — not applicable.** The page neither creates
    a claim row nor invokes a same-statement neighbour as independent
    corroboration. The common-budget citations are labelled as context.
15. **Certified bracket/interval endpoints — not applicable.** No verdict
    rests on floating-point or interval arithmetic. The slope table is
    certified by integer power comparisons, and both verifier
    counterexamples use exact powers.
16. **Harness legs are loud and nondecorative — pass.** The frozen driver
    uses assertions. The disjoint keeper names a red input for every leg,
    and changing its finite-floor implication with `--inject floor` made it
    exit nonzero at the exact input \((x_0,N,j)=(2,3,1)\).

Additional contract checks:

- **Whole-statement and consequence coverage — fail.** The escape, growth,
  pole, exchange, and finite-budget clauses survived, but the CAP and
  post-FLOOR consequence sentences did not.
- **Rung fidelity — fail.** “Theorems A, B, C” at pinned `_index.md:37`
  names a nonexistent Theorem C. Repair by deleting “C” or labelling the
  intended finite theorem explicitly.
- **Evidence ownership — fail for the whole page.** The driver genuinely
  checks all nine listed finite legs, but contains no leg capable of testing
  CAP's universal quantifier or the family-to-member implication. Its
  `OVERALL=PASS` therefore supports the advertised finite battery, not the
  whole page.
- **Novelty fence — pass.** The page calls the parity-vector bijection
  folklore, acknowledges L544's source-registry slope, and claims only an
  in-tree proof and grading without priority.

### (c) Weakest steps re-derived

#### 1. The escape floor, both finite counts, and growth grading

Suppose \(0\le i<j<\tau(N)\) and the two length-\(N\) factors agree.
L260(T1), with parity read before each shortcut step, gives
\[
x_i\equiv x_j\pmod{2^N}.
\]
Distinctness makes their difference a nonzero multiple of \(2^N\), so
\[
2^N\le |x_j-x_i|
\le\max(x_i,x_j)-1
<\max(x_i+1,x_j+1)\le2^N,
\]
a contradiction. This proves Theorem A. It also identifies the red input
that would break it: two distinct values below the escape fence in the same
residue class.

For the height estimate, an odd step gives
\[
U_{j+1}=\frac32U_j,
\]
whereas an even step gives
\[
U_{j+1}=\frac{U_j+1}{2}<U_j.
\]
Thus \(U_j\le U_0(3/2)^j=U_0\,2^{\alpha j}\). Every integer
\(j\le(N-C)/\alpha\) remains at height at most \(2^N\), so
\(\tau(N)>\lfloor(N-C)/\alpha\rfloor\), proving (A1), including the
automatic negative-floor cases.

For A2, each factor determines one residue modulo \(2^N\). Among the
integers \(1,\ldots,X_J\), one residue class contains at most
\(\lceil X_J/2^N\rceil\) values. Since the orbit values are distinct, each
factor occurs at most that many times among \(J+1\) positions; division gives
(A2).

If \(G'>G\) and \(G'>0\), there is \(j_0\) such that
\(x_j+1\le2^{G'j}\) for \(j\ge j_0\). Let
\(B=\max_{j<j_0}(x_j+1)\). For all sufficiently large \(N\), every
\(i\le\lfloor N/G'\rfloor\) satisfies
\[
x_i+1\le\max(B,2^N)=2^N.
\]
Therefore
\[
\tau(N)>\lfloor N/G'\rfloor,\qquad
\liminf_N\frac{p_w(N)}N\ge\frac1{G'}.
\]
Letting \(G'\downarrow G>0\) proves (B). If \(G=0\), applying this argument
to every \(G'>0\) makes the liminf infinite; this is the missing explicit
extended-real convention, not a mathematical failure.

#### 2. Bounded depth and the envelope inequality

After discarding the finite prefix before the eventual depth ceiling, every
maximal 1-run has length at most \(A\), while between successive 1-runs
there is at least one 0. If \(R\) 1-runs meet a prefix of \(j\) letters,
then
\[
O_j\le AR,\qquad j-O_j\ge R-1.
\]
Eliminating \(R\) gives
\[
(A+1)O_j\le A(j+1).
\]
Finite initial letters disappear in the density limit, so
\(\limsup O_j/j\le A/(A+1)\). Combining this with the exact word-statistic
formula for \(G\) gives B2. At \(A=1\), the upper growth rate is negative;
an unbounded orbit is therefore impossible. This checks the endpoint and
the “eventually” fence rather than silently treating it as an all-prefix
hypothesis.

For (E), inspect the \(p_w(K)+1\) positions
\(0,\ldots,p_w(K)\). Two carry the same length-\(K\) factor. Their distinct
positive values are congruent modulo \(2^K\), hence the larger is at least
\(2^K+1\) and its \(U\)-value is at least \(2^K+2\). Monotonicity of
\(\Phi\) bounds that same \(U\)-value above by
\(\Phi(p_w(K))\), proving (E).

The CAP step does not follow. Its hypotheses prove only
\[
\Phi(p_w(K))\ge2^{\gamma2^{hK}}.
\]
To dominate \(2^K+2\) one still needs
\[
\gamma2^{hK}>\log_2(2^K+2).
\]
For fixed positive \(\gamma,h\), this holds for all sufficiently large
\(K\), not for every \(K\). CAP's finite-\(K\) quantifier is the earliest
unsupported implication.

#### 3. Pole correction, extremality, exchange, and the finite criterion

At an odd state,
\[
U_{i+1}=\frac32U_i;
\]
at an even state,
\[
U_{i+1}=\frac{U_i+1}{2}
=\frac{U_i}{2}\left(1+\frac1{U_i}\right).
\]
Multiplication over \(i<j\) proves (P).

All even \(x_i\) in a distinct-value prefix are different positive even
integers. If listed increasingly, the \(r\)-th is at least \(2r\), so its
\(U\)-value is at least \(2r+1\), and
\[
Q_j\le W_{E_j}.
\]
The upper induction for (W) multiplies by
\(((2E+2)/(2E+1))^2\); the required step is
\[
(2E-1)(2E+2)^2\le(2E+1)^3,
\]
whose right side minus left side is \(6E+5>0\). For the lower bound,
\[
(2m+2)^2\ge(2m+1)(2m+3)
\]
telescopes after multiplication. This proves (Q), including exponent
sharpness, using rational arithmetic only. Squaring (P) and substituting
(Q) gives (X).

If (F) holds, then \(E_i\le i\le j\), so for every \(i\le j\),
\[
(U_i2^i)^2
=(U_0\,3^{O_i})^2Q_i^2
\le(U_0\,3^{O_i})^2(2E_i+1)
\le(U_0\,3^{O_i})^2(2j+1)
\le4^{N+i}.
\]
Canceling \(4^i\) gives \(U_i\le2^N\). Therefore
\(\tau(N)>j\), and Theorem A gives \(p_w(N)\ge j+1\). This also checks that
the prefix must contain enough orbit values and parity letters for every
index through \(j\).

For \(A=1\), (D) gives \(2O_j\le j+1\). Substituting that count into the
upper half of (X), using \(E_j\le j\), yields
\[
(U_j2^j)^2
\le U_0^2\,3^{j+1}(2j+1),
\]
equivalently the page's necessary inequality
\[
4\cdot4^j\le3U_0^2\,3^j(2j+1)
\]
because positivity gives \(U_j=x_j+1\ge2\).
Its right-to-left exponential ratio tends to zero, so at fixed \(x_0\) the
permitted prefix length is finite. The fresh exhaustive word budget and
direct orbit checks found no exception.

### (d) Strongest attack

#### Frozen evidence rerun

The frozen driver was run from extracted pinned bytes in the fresh,
stdlib-only Python 3.13.12 environment. The exact command, recorded at
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/evidence_outputs/lot5/main/COMMAND.txt`,
was:

```sh
timeout 600s "$NODE/tmp/venv-57.3/bin/python" -u \
  "$BASE/main.py" --output "$OUT/report.txt"
```

Its printed output was read, not inferred from its exit code:

```text
OVERALL=PASS

[factor_and_escape]
factor_residue_identification_checks=622050
factor_residue_identification_failures=0
escape_windows=198
distinct_prefix_factors_certified=3322
kappa_dominance_checks=198
kappa_dominance_failures=0
strictly_above_kappa_floor=126
median_tau_over_kappa_floor_x1000=3000
deep_windows_kappa_floor_ge_8=51
median_deep_tau_over_kappa_floor_x1000=4181
max_kappa_floor_window_tau=45
max_kappa_floor_window_floor=13
cutoff_sharpness_witnesses=10
counting_form_checks=198
counting_form_failures=0

[pole_identity]
pole_identity_checks=2762
q_below_one=0

[bounded_depth]
A1_growth_ceiling_lt=-2075/10000 (nonpositive: no divergence)
A2_growth_ceiling_lt=567/10000
A2_complexity_slope_gt=10000/567
A3_growth_ceiling_lt=1888/10000
A3_complexity_slope_gt=10000/1888
A5_growth_ceiling_lt=3209/10000
A5_complexity_slope_gt=10000/3209
A10_growth_ceiling_lt=4409/10000
A10_complexity_slope_gt=10000/4409

[finite_form_prefix_legs]
lemma_q_checks=10012
q_equals_one_witnesses=300
q_gt_2_witnesses=283
max_q_x1000=2488
domination_checks=5079
two_sided_exchange_checks=10012
bounded_depth_budget_checks=9716
budget_equality_witnesses=190
extinction_checks=302
max_all_depth1_prefix=41

[worst_case_sharpness]
worst_case_sharpness_checks=2000

[finite_floor]
finite_floor_criteria_certified=1967
finite_floor_heights_certified=1967
escaped_windows=393
capped_windows=1574
median_tau_over_certified_floor_x1000_escaped=3000
```

The explicit output file was byte-identical to stdout and stderr was empty.
The run reproduces the advertised finite battery. It cannot verify CAP's
universal quantifier.

#### Structurally disjoint reproduction

The keeper
`.fractal/main.collatz.verify_transfer_ladder/harness/escape_complexity_audit.py`
does not import or execute the frozen driver. It independently:

- inverts every binary cylinder through \(N=12\) by modular affine
  composition rather than sampling orbit factor pairs;
- checks all distinct-value escape windows for seeds through 300;
- enumerates distinct even subsets for Lemma Q's extremizer;
- exhausts finite run words for the bounded-depth budget;
- recomputes the pole identity and finite criterion directly; and
- tests CAP symbolically by fourth powers.

Its exact rerun command is:

```sh
timeout 300s \
  .fractal/main.collatz.verify_transfer_ladder/tmp/venv-57.3/bin/python -u \
  .fractal/main.collatz.verify_transfer_ladder/harness/escape_complexity_audit.py \
  --max-word-n 12 --max-seed 300 --max-n 12 --max-worst-e 2000
```

The printed output, preserved beside that command under
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/harness/57.3/lot5/`,
was:

```text
PASS word-side parity-cylinder inversion [all_words=8190 N<= 12]
PASS finite escape-floor factors [windows=2498 seeds<= 300 N<= 12]
PASS CAP hypotheses at (gamma,h,K)=(1/4,1,1) [p_w(1)=2=2^1 Phi(2)^4=64]
PASS CAP every-K conclusion is false [Phi(2)^4=64<4^4=256]
PASS Lemma Q extremal recurrence [E=1..2000]
PASS distinct-even extremizer [subsets=218 universe=(2, 4, 6, 8, 10, 12, 14, 16)]
PASS bounded-depth word budget [cases=95591 equality_witnesses=20]
PASS direct pole identity [checks=9500]
PASS finite floor criterion [checks=13259]
PASS red control rejects false equal-factor input [(x_i,x_j,N)=(1,2,1)]
FAIL INPUTS bijection=(N,word,residue collision); escape=(x0,N,i,j below tau with equal factor); cap=(1/4,1,1) if 64>=256; lemma_Q=(E or distinct-even set outside bounds); depth=(A,j,O with (A+1)O>A(j+1)); pole=(x0,i with identity mismatch); floor=(x0,N,j satisfying criterion but exceeding height); red=(1,2,1 falsely equal)
ESCAPE_COMPLEXITY_AUDIT PASS reproduced=word_residues+escape_floor+lemma_Q+depth_budget+pole+finite_floor refuted=cap_every_K
```

Every leg names the exact input that would make it fail. As a loud-failure
control, the same keeper with `--inject floor` exited nonzero and printed

```text
FAIL finite floor criterion [x0=2 N=3 j=1]
ESCAPE_COMPLEXITY_AUDIT FAIL count=1 failures=['finite floor criterion']
```

Thus the finite-floor leg is not decorative.

#### Exact counterexamples and repair shapes

Let \(w\) be the one-sided binary word formed by concatenating, for lengths
\(1,2,3,\ldots\), every binary word of each length. Every length-\(K\)
binary word occurs, so
\[
p_w(K)=2^K\qquad(K\ge1).
\]
Set
\[
h=1,\qquad\gamma=\frac14,\qquad
\Phi(n)=2^{1+n/4}.
\]
Then \(\Phi\) is nondecreasing,
\(\Phi(n)\ge2^{n/4}\), and \(p_w(K)\ge2^K\) for every admissible argument.
At \(K=1\), however,
\[
\Phi(p_w(1))^4=\Phi(2)^4=2^6=64
<256=4^4=(2^1+2)^4.
\]
The firing condition holds. The exact failed input is
\[
(\gamma,h,K)=\left(\frac14,1,1\right).
\]
This refutes the frozen “for every \(K\)” and “never fires” conclusions,
while leaving the eventual comparison intact.

Independently, the cited post-FLOOR family contains the periodic word with
period
\[
(10)(110)^3.
\]
It has seven odd letters in eleven steps and positive linear drift because
\[
3^7=2187>2048=2^{11}.
\]
Yet its subword complexity is at most its period:
\[
p_w(K)\le11\qquad(K\ge1).
\]
It therefore falsifies the claim that every member of that family satisfies
CAP's exponential-complexity hypothesis.

The repair locations and shapes are:

- pinned `_index.md:165-171`: replace “never fires” by “does not fire for
  all sufficiently large \(K\),” or add and verify a finite-\(K\) condition
  depending on \(\gamma,h\); do not infer memberwise complexity from family
  cardinality;
- pinned `_index.md:37`: remove the nonexistent “Theorem C” label or add an
  actual labelled theorem and align the evidence inventory;
- pinned `_index.md:107-112`: state \(1/0=+\infty\) in the extended-real
  sense, or split Theorem B into \(G>0\) and \(G=0\) clauses; and
- every categorical use of Lots 1, 3, or 4: cite a separately scoped,
  independently held surviving fragment rather than the failed whole page.

No external literature theorem is needed for the proof core or either exact
counterexample. The frozen novelty disclaimer is appropriately
conservative.

### (e) Dependency check

The live parent ledger was read only through

```sh
git show main.collatz:math/lemmas.md
```

The exact relevant rows are preserved at
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/live_ledger_rows_lot5.txt`.
Their verdicts are:

- **L260 — proved at live tier 2.** L260(T1)'s shortcut
  words-to-residues bijection is exactly the congruence used in Theorem A
  and (E). Its parity-before-step convention matches this page.
- **L29 — proved at live tier 1.** L29(i) supplies distinctness of a
  divergent charter orbit. The shortcut orbit is a subsequence, so the
  use at `_index.md:63-67` is within the held statement.
- **L45 — proved at live tier 1.** L45(i)'s entry-depth/run-length identity
  is the operative premise for (D), and L45(iii) is only a correctly
  labelled comparison for the \(A=1\) consequence.
- **L31, L521, and L11 — each proved at live tier 1.** They are cited as
  common-object or mechanism context. The page proves the pole identity and
  growth bookkeeping it actually uses, so no stronger conclusion is
  imported from these rows.
- **L544 — proved at live tier 0.** The page accurately calls its role a
  source-registry comparison and explicitly refuses L544(e)'s rider. No
  tier-0 L544 assertion is needed for A, B, or the finite package.
- **L527, L528, and L529 — open with no live tier.** They are target shells
  and scope fences only. The page correctly disclaims closing any of them.
- **Lot 1 / `floor_forced_word_law` — batch-internal failure.** Its whole
  frozen page is `refuted-as-stated`. The near-critical witness and band
  fragments may have survived locally, but the greedy exclusion cannot
  cite the failed whole lot as a held dependency without republishing and
  verifying the exact fragment.
- **Lot 3 / `band_to_digit_transfer` — batch-internal failure.** Its CAP
  LAW is the exact false consequence re-exhibited here. Lot 5's categorical
  import therefore fails both mathematical entailment and batch dependency.
- **Lot 4 / `repetition_length_rigidity` — batch-internal failure.** The
  finite repetition law survived Lot 4, but the frozen page as a whole is
  `refuted-as-stated`. The sentence that its growth reading is “already
  un-relaxed” must cite a separately held law fragment if it is meant as a
  dependency rather than historical framing.
- **`post_floor_counting_fence` — author-recorded tier-0 lead.** Family
  cardinality does not prove memberwise exponential subword complexity, and
  its own period-11 member refutes that transport. It does not satisfy the
  CAP consequence's premise.

No frozen sentence falsely assigns tier 1 or 2 to L544 or to an open shell.
The dependency defects instead arise from categorical use of batch-failed
and tier-0 lead surfaces. Theorem A, A1, A2, B, B2, (E), Lemma Q, (X), (F),
and (D) were re-derived independently above; their surviving mathematics
does not repair those whole-page consequence failures.

### Independence

The current PREPARE results are preserved in
`.fractal/main.collatz.verify_transfer_ladder/memory/isolation.md`. Their
printed content was:

```text
1. git status: nothing to commit, working tree clean
   MERGE_HEAD: absent
   git log --merges main.collatz..HEAD: no output
2. git merge-base HEAD main.collatz:
   363fde285d4b853069cfe1c820ea5d7b50278498
3. git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498:
   pin resolved
4. git archive 363fde28... repetition_length_rigidity
   escape_time_complexity_floor | tar -t:
   listed both frozen lot trees
```

The subscription command printed a header with no rows. The inbox command
printed `0 unread (0 total; --all shows everything)` and `[]`; there were no
UUIDs to log. The Lot 5 attack list was fixed at
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/attack_list_lot5.md`
before the committed `run.log` was read. The frozen tree contains no
`audit.md`. Every artifact read was from the named pinned lot or cited
dependency paths, the sanctioned live ledger, or this node's own surface. No
other node's `.fractal` directory was read, no subscription was added, and
no merge was performed.

### Verdict — **refuted-as-stated**

The frozen whole page is **refuted-as-stated**.

The exact input
\[
(\gamma,h,K)=\left(\frac14,1,1\right),\qquad
\Phi(2)^4=64<256=(2^1+2)^4,
\]
refutes CAP's universal “never fires” consequence. The period-11 member
\((10)(110)^3\) independently refutes the claim that every member of the
post-FLOOR family supplies CAP's exponential-complexity hypothesis.
The dangling Theorem C label, unstated \(G=0\) convention, and failed
batch dependencies are additional statement defects.

**Surviving core:** Theorem A's exact escape-time floor and sharp finite
cutoff, A1's constant-free \(\kappa\)-floor, A2's residue-class count,
Theorem B with the explicit \(G=0\) interpretation, B2's eventual-depth
slope grading and \(A=1\) extinction, the envelope inequality (E) and its
contrapositive firing law, CAP's corrected eventual non-firing statement,
the exact pole identity, Lemma Q with exponent-sharp extremizer, the
two-sided exchange, the word-intrinsic finite-floor criterion, the sharp
bounded-depth budget, the explicit all-depth-1 finite extinction bound, and
all nine finite evidence legs survived adversarial attack.

Nothing here proves a complexity upper bound, attacks L528's weaker
bounded-pd-subsequence face, or closes L527/L528/L529. The entire surviving
core remains tier 0 here; this verifier promotes nothing.
