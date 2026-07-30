# Transfer-ladder verification report

## Header — vehicle and freeze

- **Verify vehicle:** `main.collatz.verify_transfer_ladder`, a non-author
  verify steward.
- **Frozen branch:** `main.collatz`.
- **Pinned commit:** `363fde285d4b853069cfe1c820ea5d7b50278498`.
- **Verification order in this report:** Lot 1 before Lot 2. Lot 2 consumes
  Lot 1's growth-band section; the batch-internal dependency consequence is
  recorded explicitly in Lot 2(e).
- **Frozen claim and code trees read:**

  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/`
  - `math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/`

- **Frozen dependency pages face-read:**

  - `math/spine_potential/L528_g2_prime_top_density_kill/leads/garcia_tal_floor_import/_index.md`
  - `math/spine_potential/L683_garcia_tal_floor/_index.md`
  - `math/g2_divergence/L568_coset_minimum_reduction/_index.md`
  - `math/g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/fixed_conductor_class_demands/_index.md`

- **Governing and live-tier surfaces read:** `wiki/anatomy.md`,
  `wiki/nodes/verify.md`, `wiki/approach_vetting.md`, and the parent
  branch's committed `math/lemmas.md`. The latter was read by `git show`,
  never by merging the parent.
- **Artifact acquisition:** the two frozen trees were extracted with
  `git archive 363fde285d4b853069cfe1c820ea5d7b50278498`; no verdict rests on
  working-tree bytes.
- **Arithmetic:** every verifier verdict-bearing check uses Python integers
  and `fractions.Fraction`. Certified logarithm comparisons use rational
  atanh intervals and raise unless the interval decides the sign.

The verdict applies to the whole frozen statement, including consequence and
reproducibility sentences. A named surviving core is not a partial promotion:
under the corpus law a whole-page refutation remains a refutation.

## Independence

The following results were printed during PREPARE/EXECUTE and are preserved in
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/independence.txt`.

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

The subscription table and inbox were empty. Neither frozen lot contains an
`audit.md`; the independent attack list was fixed in
`.fractal/main.collatz.verify_transfer_ladder/tmp/execute/attack_lists.md`
before either evidence tree was opened. No other node's `.fractal` surface was
read.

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
