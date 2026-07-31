# W★ kill-chain docket #4 — independent verification report

Final dependency-ordered state: **lot 1 `refutation-failed`; lots 2 and 3
`refuted-as-stated`**. The mathematical cores of lots 2 and 3 survived after
explicit repairs, but their pinned claim surfaces did not: lot 2 has false
reproducibility claims, while lot 3 has a false Lemma-E parenthetical,
inconsistent candidate/proved language, and evidence checks that do not test
their advertised asymptotic or complexity clauses. The three-lot composition
therefore cannot be accepted wholesale as a passed chain.

## Header block

- **Verify vehicle:** `main.collatz.verify_wstar_chain`
- **Vehicle branch:** `main.collatz.verify_wstar_chain`
- **Frozen source branch:** `main.collatz`
- **Pinned commit:** `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`
- **Map convention:** \(T(x)=x/2\) for even \(x\), and
  \(T(x)=(3x+1)/2\) for odd \(x\); a parity word records parity before each
  step.

Pinned bytes were extracted by:

```sh
git archive 77fe4b8304f45bb94eb23b21da2a21d18b096cc3 -- \
  math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law \
  math/spine_potential/L527_g1_tower_kill/leads/tif_demand_law_reduction \
  math/lemmas.md |
tar -xvf - -C .fractal/main.collatz.verify_wstar_chain/tmp/pin
```

Lot 3 was independently re-extracted in the closing pass by:

```sh
git archive --format=tar \
  --output=.fractal/main.collatz.verify_wstar_chain/tmp/pin68_2/lot3.tar \
  77fe4b8304f45bb94eb23b21da2a21d18b096cc3 \
  math/spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach
tar -xf .fractal/main.collatz.verify_wstar_chain/tmp/pin68_2/lot3.tar \
  -C .fractal/main.collatz.verify_wstar_chain/tmp/pin68_2
```

The frozen rooted surfaces read were:

- `math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/_index.md`
- `math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/evidence/`
- `math/spine_potential/L527_g1_tower_kill/leads/tif_demand_law_reduction/_index.md`
- `math/spine_potential/L527_g1_tower_kill/leads/tif_demand_law_reduction/evidence/`
- `math/spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/_index.md`
- `math/spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/evidence/`
- `math/lemmas.md`, restricted to L260, L261, L268, L527, L568, L573,
  L601, and L614.

The only sanctioned live reads were the parent branch's committed
`math/lemmas.md` rows L260, L261, L527, L601, and L614, and the firing/exclusion
and cap-law blocks of
`math/spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/_index.md`.
Those reads resolved at parent commit
`586007eddbc27fc7e191919745221cc910b2d9b9`; they were dependency checks, not
substitutes for the frozen artifact.

## Independence

1. **Committed-clean/no-merge state.** Before mission writes,
   `git status --porcelain=v1` printed only
   `?? .fractal/main.collatz.verify_wstar_chain/`, the node's own first-run
   scaffold. `git rev-parse -q --verify MERGE_HEAD` yielded no hash and the
   explicit check printed `MERGE_HEAD absent`.
   `git log --merges main.collatz..HEAD --oneline` printed nothing. No corpus
   working-tree file was modified. At the closing PREPARE,
   `git status` printed `nothing to commit, working tree clean`,
   `MERGE_HEAD` was absent, and
   `git log --merges main.collatz..HEAD` again printed nothing. The later
   plan and report writes are this verifier's own in-scope residue.

2. **Invariant merge-base.**
   `git merge-base HEAD main.collatz` printed
   `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`, exactly the first-PREPARE
   reference hash.

3. **Resolving pin.** `git rev-parse 77fe4b83` printed
   `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`, and
   `git cat-file -t 77fe4b83` printed `commit`.

4. **Committed-byte extraction.** The `git archive` command in the header
   printed `math/lemmas.md` and every file in the two named lead/evidence
   trees as it extracted them. The closing extraction printed the complete
   lot-3 lead/evidence manifest, beginning with `_index.md` and ending with
   `evidence/util/reach_law_and_witness.py`. All adjudicated corpus bytes came
   from these archives, never a working tree.

`fractal radio subs` printed only its CSV header: the subscription table is
empty. The two auto-wired rows found at first PREPARE had been removed before
any feed read, as recorded in `memory/isolation.md`. The radio-first inbox
listing printed `0 unread (0 total)` and `[]`; no inbound UUID arrived, and
the inbox remained sealed. No `.fractal` directory other than this node's was
read. The independent attack lists were fixed in
`tmp/execute/RECORD.md` and
`tmp/execute/lot3/attack_list.md` before opening any audit-named artifact.
The pinned lot-3 manifest contains no `audit.md`.

The deployed PREPARE template contains an ancestral pin
`363fde285d4b853069cfe1c820ea5d7b50278498`, while NODE.md twice pins
`77fe4b83…`. PREPARE established that lots 2–3 and the imported carrier exist
only at the latter, the branch and merge-base equal the latter, and no upstream
bytes entered. Per the mission and the commissioning parent's recorded ruling,
the freeze used here is `77fe4b83…`.

## Lot 1 — dual_completion_demand_law (fourth lane)

### (a) Restatement

For every infinite binary word \(w=(\omega_0,\omega_1,\ldots)\) and every
\(N\ge0\), define

\[
O_N=\sum_{k<N}\omega_k,\qquad
C_0=0,\qquad
C_{N+1}=3^{\omega_N}C_N+\omega_N2^N,
\]
\[
P_N=\frac{3^{O_N}}{2^N},\qquad
S_N=\frac{C_N}{3^{O_N}},\qquad
R_N=[-C_N3^{-O_N}]_{2^N},\quad R_0=0.
\]

Here \([a]_M\) is the least nonnegative residue and inverses are taken modulo
\(2^N\). The frozen cylinder-equivalence clause asserts, for every such
\(w\), equivalence of all five conditions:

1. \((R_N)\) is bounded by one bound independent of \(N\);
2. \((R_N)\) is eventually constant;
3. in the compatible lift expansion
   \(R_N=\sum_{k<N}\eta_k2^k\), with
   \(\eta_k=(R_{k+1}-R_k)/2^k\in\{0,1\}\), only finitely many
   \(\eta_k\) equal 1;
4. the 2-adic limit \(\nu(w)=\lim_NR_N\) is an ordinary nonnegative integer;
5. one ordinary nonnegative integer realizes every letter of \(w\) under the
   shortcut map.

If additionally

\[
\operatorname{DIV}^*(w):\quad P_N(1+S_N)\longrightarrow\infty,
\]

then the realizing integer in those equivalent conditions is positive and its
actual \(T\)-orbit tends to infinity. The qualifier is load-bearing: the
all-even word has \(R_N=0\) and realizer 0, but fails `DIV*`.

On the fenced inventory
\[
\mathcal W=\{w:\operatorname{DIV}^*(w)\wedge H1(w)\},
\]
the page takes the \(\varepsilon=2\) demand-law instance with, for prefixes
\(N\ge1\),
\[
M_2=2^N,\quad B_N=-C_N3^{-O_N},\quad W_{\rm off}=\{0\},
\quad I_L=[0,L].
\]
It asserts the exactly quantified tail equivalence
\[
(R_N)\text{ unbounded}
\iff
\forall L\ge0\ \exists N_0\ \forall N\ge N_0:
[B_N]_{2^N}\notin[0,L].
\]
Together with L601's TIF* identification, this is stated as L527's demand on
its own `DIV* ∧ H1` supply class. It is labeled an **equivalent formulation,
never a reduction**.

For every prefix \(N\ge1\) the sign bridge is also asserted with
\(P=3^{O_N}\), \(Q=2^N\), \(\delta=Q-P\), and
\[
r^\sigma=[-\sigma C_NP^{-1}]_Q,\qquad
s^\sigma=(Pr^\sigma+\sigma C_N)/Q,\qquad \sigma\in\{\pm1\}.
\]
Then
\[
\sigma C_N=Q(s^\sigma-r^\sigma)+\delta r^\sigma,\qquad
s^\sigma-r^\sigma\equiv\sigma C_NQ^{-1}\pmod{|\delta|},
\]
and the conductor residue is invariant under \(r\mapsto r+qQ\). The identity
transports to \(3x-1\), but positive integrality does not: a stabilized positive
plus residue \(r\) becomes \(2^N-r\), the truncation tower of the negative
2-adic integer \(-r\).

**Rung labels.** The cylinder equivalence is `Proved (own chain)`, tier 0:
its proof is present and was re-derived below. The numerical legs are
`Computational evidence` at their stated finite depths only. The fourth-lane
identification is an `EQUIVALENT FORMULATION`, tier 0, not a reduction and not
a proof of L527. No fourth-lane clause is promoted by this report. The named
classical contact is faithful: Bernstein–Lagarias, *The 3x + 1 Conjugacy Map*,
Canad. J. Math. 48 (1996), DOI `10.4153/CJM-1996-060-x`, states the
\(\mathbb Z_2\) shift conjugacy and its finite-residue permutations; the proof
here is nevertheless self-contained.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all” — not applicable / no defect.** The
   statement is genuinely universal over binary words, and the proof uses
   compatible cylinders, not a density-one subset.

2. **Induction presupposing termination — no defect.** The only induction is
   the finite-\(N\) affine iterate identity; it neither assumes nor concludes
   orbit termination.

3. **Probabilistic/averaging heuristic as proof — no defect.** The page's
   digit-frequency discussion is explicitly labeled measured heuristic and is
   outside this fenced fourth-lane proof.

4. **Circular use of a Collatz-equivalent statement — no defect in the
   cylinder theorem; dependency qualification required for the L527
   sentence.** The page correctly calls the TIF* coordinate change an
   equivalence, not progress. L601's tier-0 corollary is handled under (e), not
   smuggled in as a proved kill.

5. **Exceptional sets dropped from density arguments — not applicable.** No
   density argument proves the cylinder equivalence.

6. **2-adic conjugacy misuse — no defect.** Ordinary nonnegative integers are
   singled out by terminating binary expansions. Negative 2-adic integers are
   excluded, and the \(3x-1\) transport is explicitly not transported back to
   positive integers.

7. **Finite verification overreach — no defect.** The universal claim is
   proved analytically; finite checks remain labeled computational evidence.

8. **Relaxed/averaged dynamics substituted for \(T\) — not applicable.** The
   proof and reproduction both use the actual shortcut map.

9. **Model-class transport instead of entailment — not applicable.** No
   axiom-system or certificate-class extension is classified.

10. **Finite instances asserted uniform — no defect.** Uniformity comes from
    the exact compatibility identity. The depth-16 reproduction is reported
    only at depth 16.

11. **Consequence sentences — no defect found.** The positivity/divergence
    consequence follows from the displayed sandwich; the schema consequence
    follows from monotonicity. The “L527's own class” consequence is separately
    dependency-fenced under (e).

12. **Sequence quantifiers/inventory — no defect.** The inventory is precisely
    `DIV* ∧ H1`; the tail order is
    \(\forall L\,\exists N_0\,\forall N\ge N_0\). The affine query starts at
    \(N\ge1\), avoiding the formal \(Q=2^{N-1}\) boundary at \(N=0\).

13. **Reproducibility notes — no lot-1 defect.** The pinned lot-1 leg reran
    with 19 checks and eight convicted mutations; the three delegated
    fourth-lane legs in lot 2 also reran. Lot 2's separate exactness defect does
    not falsify the existence or outputs of those legs.

14. **Verdict words in full — satisfied here.** This section uses
    `refutation-failed` in full.

15. **Certified-bracket cap exhaustion — not applicable.** No certified
    bracket routine is used.

16. **Harness leg without a failing input — no defect.** Both the author
    mutations and the preserved disjoint leg exhibit named red inputs below.

The neighbouring dedupe-before-testing discipline is not applicable. The
evidence-tests-its-own-clauses discipline is met for the fourth lane by the
delegated lot-2 legs plus the disjoint cylinder-permutation reproduction below;
lot 1's own broad lead driver is not treated as the sole warrant.

### (c) Weakest steps re-derived

**Cylinder compatibility.** Induction on \(N\) gives
\[
2^NT^N(r)=3^{O_N}r+C_N.
\]
If \(\omega_N=0\), both \(O\) and \(C\) remain unchanged after multiplying the
next even step by \(2^{N+1}\). If \(\omega_N=1\), the odd branch gives
\[
2^{N+1}T^{N+1}(r)=3(3^{O_N}r+C_N)+2^N
=3^{O_N+1}r+(3C_N+2^N).
\]
Also
\[
-C_{N+1}3^{-O_{N+1}}\equiv-C_N3^{-O_N}\pmod{2^N};
\]
on an odd letter their difference is
\(-2^N3^{-O_N-1}\). Hence
\(R_{N+1}\equiv R_N\pmod{2^N}\), and least-representative ranges force
\[
R_{N+1}\in\{R_N,R_N+2^N\}.
\]

**Bounded representatives imply a realizer.** If \(R_N\le B\) for all \(N\),
choose \(N_0\) with \(2^{N_0}>B\). No jump is possible at or after \(N_0\), so
\(R_N=r\) is constant there. Compatibility propagates
\(r\equiv R_N\pmod{2^N}\) also to earlier \(N\). At prefix \(N\), the two
lifts of a realizing seed differ at time \(N\) by the odd number \(3^{O_N}\),
so exactly one has the requested next parity. Thus the residue class \(R_N\)
is exactly the length-\(N\) cylinder, and \(r\) lies in every cylinder; it
realizes every letter.

**A nonnegative realizer implies bounded representatives.** If \(r\ge0\)
realizes every prefix, uniqueness gives \(r\equiv R_N\pmod{2^N}\). Once
\(2^N>r\), the least representative of that class is \(r\), so \(R_N=r\)
thereafter. This also proves equivalence with eventual constancy, terminating
lift digits, and \(\nu(w)\in\mathbb Z_{\ge0}\).

**`DIV*` and the \(\varepsilon=2\) tail.** A zero realizer must be divisible by
every \(2^N\), hence realizes only the all-even word; that word has
\(P_N(1+S_N)=2^{-N}\), so `DIV*` excludes it. For \(r\ge1\),
\[
P_N(1+S_N)\le T^N(r)=P_N(r+S_N)
\le rP_N(1+S_N),
\]
so `DIV*` forces divergence. Finally, nondecreasing integer \(R_N\) is
unbounded iff for every \(L\) it eventually stays above \(L\), which is the
displayed demand law because \([B_N]_{2^N}=R_N\).

### (d) Strongest attack

The pre-registered counterexample hunt targeted a compatible bounded but
nonconstant residue tower, a nonnegative realizer with nonstabilizing residues,
the \(0\) boundary, and negative rational 2-adic integers.

The frozen author leg was rerun with:

```sh
repo="$PWD"
py="$repo/.fractal/main.collatz.verify_wstar_chain/tmp/venv/bin/python"
lot1="$repo/.fractal/main.collatz.verify_wstar_chain/tmp/pin/math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law"
(cd "$lot1/evidence" && "$py" main.py --max-n 600)
```

Its printed verdict was:

```text
PASS: 19 check families/instances; 8 mutations convicted; CARRY depth 600
```

The fresh JSON read immediately afterward recorded scan range \(74\)–\(600\),
the sign-blind seam residues \(1,1\), all-ones segment \(1\)–\(74\), and
`rbar75.is_allones=false`, with all eight mutation names. A deliberately
incorrect first invocation printed `no such file or directory`; it was not
counted and is recorded in `tmp/execute/RECORD.md`.

The structurally disjoint leg is
`harness/lot1/cylinder_equivalence_reproduction.py`. The author route advances
affine carry/lift recurrences; this route enumerates ordinary seeds, executes
the actual \(T\) map, and brute-force inverts the finite-itinerary permutation.
It uses no \(C_N\), modular inverse, or author lift code. Exact rerun:

```sh
.fractal/main.collatz.verify_wstar_chain/tmp/venv/bin/python \
  .fractal/main.collatz.verify_wstar_chain/harness/lot1/cylinder_equivalence_reproduction.py \
  --depth 16 --bound 63
```

Printed output:

```text
PASS cylinder permutation: all 65536 words at depth 16 have one least representative
PASS bounded attack: 64 towers with every R_N <= 63; all constant from N=6
PASS nonnegative realizers: [(0, 0), (1, 1), (2, 2), (3, 2), (5, 3), (17, 5), (31, 5), (64, 7), (255, 8), (1024, 11)]
PASS excluded negative 2-adic integers grow: [(-1, 32767, 65535), (-3, 32765, 65533), (-5, 32763, 65531), (-17, 32751, 65519)]; value -1 gives the all-ones word
FAIL-INPUTS: a duplicate/omitted finite itinerary; a bounded tower nonconstant after 2^N > bound; a seed with R_N != seed mod 2^N; or an admitted negative 2-adic integer
```

Mutation rerun, adding `--mutate cylinder`, printed:

```text
FAIL nonnegative-realizer input=seed:5,N:8,expected:5,got:6
```

No counterexample was found; the universal conclusion rests on the analytic
derivation in (c), not this finite search.

### (e) Dependency check

At live parent commit `586007ed…`, L260 is proved tier 2, L527 is an open shell
without a tier, and L601 is proved tier 0; no cited row carries
`standing: stale`.

The cylinder equivalence and its `DIV*` divergence clause were re-proved
without consuming L260 or L601. L527 is the identification target, not a
premise. For the sentence “this is L527's demand on its own `DIV* ∧ H1`
class,” the report files the charter's dual reading:

- **Identification/definition reading:** L601 supplies quoted definitions and
  identifies the target; it is not an (e) premise. The self-contained cylinder
  theorem passes.
- **Substantive-corollary reading:** the L527 \(\Longleftrightarrow\) TIF*
  corollary is load-bearing. L601 is tier 0, so the tier-\(\ge1\) dependency
  condition fails and this lot is not promotable on that reading.

Lot 1 does not consume the imported height-complexity firing or cap law.

### (6) Cross-lot interface

The pinned interface exported to lot 3 is only this: on a word already proved
to lie in `DIV* ∧ H1`, proving its least cylinder representatives unbounded is
equivalent to proving that no nonnegative integer realizes it, hence is the
\(\varepsilon=2\) TIF* demand in these coordinates. Lot 3 does discharge the
word-level inventory after the repairs recorded below; its external firing
carrier and L601 inheritance remain tier 0.

### Verdict

**`refutation-failed`.** The cylinder equivalence, both directions, its
`DIV*` positivity/divergence clause, and the eventual demand-law quantifiers
survived. This does not itself recommend promotion: the L601 dependency has the
dual reading stated in (e).

## Lot 2 — tif_demand_law_reduction

### (a) Restatement

The first clause repeats lot 1's exact identification: L601's TIF* demand on
the inventory `DIV* ∧ H1` is the demand-law query with
\(\varepsilon=2\), \(B_N=-C_N3^{-O_N}\), offset \(\{0\}\), interval
\([0,L]\), and quantifier order
\(\forall L\,\exists N_0\,\forall N\ge N_0\). It is labeled an **equivalent
formulation**, tier 0, own chain, never a reduction or a proof of L527.

The second clause fixes one word, independent of \(K\):
\[
w=1^4\,0\,1^5\,0\,1^6\,0\cdots .
\]
Taking L614's tier-0 statement that this fixed word satisfies `DIV* ∧ H1`,
the page asserts an exact candidate obstruction to the imported
height-complexity collision. If \(\Phi\) is any nondecreasing valid envelope
for a hypothetical nonnegative realizing orbit, then for **every**
\(K\ge1\) the collision's strict firing inequality
\[
2^K+2>\Phi(p_w(K))
\]
fails.

For every \(K\ge261\), the increasing zero gaps \(6,7,8,\ldots\) are asserted
to supply at least \(K^2/72>K^2/100\) distinct length-\(K\) factors with two
zeros. Put \(n=p_w(K)\), and let \(q\) be the number of zeros among the first
\(n\) letters of this same fixed word. Then \(q^2<2n\) and
\[
\log_2P_n>\frac n2-2\sqrt{2n}>
\frac{K^2}{200}-\frac{3K}{10}>K,
\]
the final margin being \(K(K-260)/200\). Hence
\(x_{p_w(K)}\ge P_{p_w(K)}>2^K\), so every valid envelope is at least
\(2^K+2\) there.

For every \(1\le K\le260\), the unique depth-512 cylinder representative
satisfies \(R_{512}>2^{511}\). Any nonnegative realizer is at least this least
representative; \(P_N\ge1\) for every prefix of the fixed word, so
\[
x_{p_w(K)}\ge R_{512}>2^{511}>2^K+1,
\]
again preventing strict firing.

The consequence is deliberately limited: `DIV* + H1` alone cannot furnish
class-uniform firing data for this collision test. The page does not exclude a
controlled H1 subclass, tail renormalization, or a stronger statistic. It
explicitly says this is the high-row witness, **not** the imported positive-
entropy cap law.

**Rung labels.** The identification is an equivalent formulation, tier 0, own
chain. The all-\(K\) obstruction is labeled `Candidate proof`, exact
obstruction, tier 0; the analytic arithmetic survives below. The three finite
drivers are `Computational evidence`, not proof of the all-\(K\) quantifier.
The page additionally asserts that all three are “exact-integer legs” and its
evidence docstring asserts an analytic file `P2_OBSTRUCTION.md`; those two
reproducibility clauses are part of the pinned statement and are false.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all” — no defect in the mathematical
   obstruction.** The fixed word is treated at every \(K\), split into the
   exact ranges \(1\le K\le260\) and \(K\ge261\).

2. **Induction presupposing termination — no defect.** The block-growth
   induction is over \(d\), not over orbit termination.

3. **Probabilistic/averaging heuristic as proof — no defect.** The
   “about 25× larger” measured counts are illustrative; the proof uses the
   deterministic \(K^2/72\) subfamily.

4. **Circular Collatz-equivalent use — no hidden solve.** The first clause is
   honestly called an equivalence and the second assumes only a hypothetical
   realizer to show why this instrument would not exclude it.

5. **Exceptional sets dropped from density arguments — not applicable.** No
   density-exception argument is used.

6. **2-adic conjugacy misuse — no defect.** The finite cylinder yields a lower
   bound only conditionally on an ordinary nonnegative realizer; the page does
   not infer integrality of the 2-adic seed.

7. **Finite verification overreach — no mathematical defect, but a missing
   artifact note.** The all-\(K\) proof has an analytic derivation and was
   independently reconstructed. The primary program correctly says its finite
   loop is not that proof, but falsely points to a nonexistent
   `P2_OBSTRUCTION.md`.

8. **Relaxed/averaged dynamics substituted for \(T\) — not applicable.** The
   height and cylinder identities use actual \(T\).

9. **Model-class transport instead of entailment — not applicable.** No
   axiom-system extension is classified.

10. **Finite instances asserted uniform — no mathematical defect.** The
    uniform \(K\)-claim follows from the explicit factor family and exact
    inequalities, not the samples \(261,300,512,5000\). The evidence by itself
    would not suffice; the proof does.

11. **Consequence sentences — mathematical consequence survives; evidence
    consequence refuted.** One fixed `DIV* ∧ H1` witness is enough to refute
    class-uniform availability of firing data. In contrast, “three independent
    exact-integer legs” is false as written.

12. **Sequence quantifiers/inventory — no drift in the mathematical core.**
    The word is fixed before \(\forall K\); \(p_w(K)\) is its infinite-word
    factor inventory; \(q\) counts zeros in its first \(p_w(K)\) letters; and
    the two \(K\)-ranges cover every \(K\ge1\).

13. **Reproducibility notes — refuted.**
    `evidence/util/direct_t_replay_check.py:15` says everything is exact
    integer arithmetic, but line 230 computes a float display and line 242
    uses verdict-determining float divisions `K / 12` and `K / 6`.
    `evidence/util/trajectory_checks.py:19-20` cites
    `P2_OBSTRUCTION.md`, absent from the complete frozen lot tree.

14. **Verdict words in full — satisfied here.** This section uses
    `refuted-as-stated` in full.

15. **Certified-bracket cap exhaustion — not applicable.** No bracket routine
    is used.

16. **Harness leg without a failing input — no defect.** All three author legs
    were independently mutated to named failures, and the disjoint inverse
    leg has an exhibited red input.

The neighbouring dedupe discipline is not applicable. The clause-testing
discipline catches precisely the false exact-arithmetic sentence; repair it at
source rather than weakening the audit.

### (c) Weakest steps re-derived

**Quantifier order and two-zero family.** Let \(z_i\) be the position of zero
\(i\), starting at \(i=0\). Direct summation gives
\[
z_i=5(i+1)+\frac{i(i+1)}2-1,\qquad z_{i+1}-z_i=i+6.
\]
Fix one \(K\ge261\). For each separation
\[
\left\lceil\frac{2K}{5}\right\rceil\le s\le
\left\lfloor\frac K2\right\rfloor
\]
and each offset \(K-2s\le a\le s-2\), take the length-\(K\) factor in
which an adjacent zero pair of gap \(s\) appears at positions \(a,a+s\).
The upper bound on \(a\) excludes the preceding zero; the lower bound excludes
the following zero. Thus this factor has exactly those two zero positions, so
distinct pairs \((a,s)\) give distinct factors.

There are at least \(K/12\) choices of \(s\) and at least \(K/6\) choices of
\(a\) for each: using floor/ceiling errors,
\[
\#s\ge K/10-1\ge K/12,\qquad
\#a=3s-K-1\ge K/5-1\ge K/6.
\]
Hence \(p_w(K)\ge K^2/72\). The disjoint harness strengthens this audit by
computing the exact quasi-polynomial and proving
\(72F(K)-K^2>0\) in every residue class modulo 10 for all \(K\ge261\).

**Height at the complexity index.** Let \(n=p_w(K)\), and let \(q\) zeros
occur in the first \(n\) letters. Completing \(q\) blocks uses
\[
\sum_{i<q}(5+i)=\frac{q(q+9)}2\le n,
\]
so \(q^2<2n\). The number of odd letters is \(n-q\). From \(3^2>2^3\),
\[
\log_2P_n=(n-q)\log_2 3-n>
\frac n2-\frac{3q}{2}>
\frac n2-2\sqrt{2n}.
\]
The last real function is increasing for \(n\ge8\). Since
\(n>K^2/100\) and \(\sqrt2<3/2\),
\[
\log_2P_n>
\frac{K^2}{200}-\frac{3K}{10}
=K+\frac{K(K-260)}{200}>K.
\]
This is one fixed word followed through every \(K\), not a family
\(w_K\).

**Finite range.** Backward inverse-branch composition independently gives the
quoted \(R_{512}\), with 512 bits, and
\(R_{512}>2^{511}\). A nonnegative realizer of the infinite word lies in that
depth-512 residue class, so it is \(R_{512}+j2^{512}\ge R_{512}\).
Each block multiplier \(3^d/2^{d+1}>1\) for \(d\ge4\), and \(P_N\) rises
inside odd runs, so \(P_N\ge1\) at every prefix. This discharges every
\(1\le K\le260\).

### (d) Strongest attack

The frozen aggregator was rerun from the extracted bytes:

```sh
repo="$PWD"
py="$repo/.fractal/main.collatz.verify_wstar_chain/tmp/venv/bin/python"
lot2="$repo/.fractal/main.collatz.verify_wstar_chain/tmp/pin/math/spine_potential/L527_g1_tower_kill/leads/tif_demand_law_reduction"
(cd "$lot2/evidence" && "$py" main.py)
```

It printed:

```text
== trajectory_checks ==
PASS g1_demand_law_trajectory_checks families=3 length=4096 checks=34 mutations=7
  L614 obstruction: R_512 bits=512, large-K threshold=261
== independent_audit ==
PASS independent direct-series audit checks=26 failures=0
== direct_t_replay_check ==
PASS P2 finite leg: R_512 > 2^511 -- bits=512
PASS P2 §3: p_w(261) >= K^2/100 -- p_w=17152 vs 681
PASS P2 §3: p_w(300) >= K^2/100 -- p_w=22641 vs 900
PASS P2 §3: p_w(512) >= K^2/100 -- p_w=65783 vs 2621
checks=45 failures=0
ALL LEGS GREEN
```

Fresh JSON reads gave primary tally \(34/7/0\) (checks/mutations/failures),
direct-series \(26/0\), and direct-replay 45 named lines with zero failures.

Mutation teeth were exhibited on separate copies:

- changing the primary finite threshold to \(2^{512}\) printed an
  `AssertionError` naming `L614 finite cylinder witness R_512 > 2^511`;
- reversing the direct-series sign printed
  `FAIL ... checks=26 failures=15` and named failures in all three family
  comparisons and boundary words;
- changing the direct-replay threshold printed exactly one
  `FAIL P2 finite leg: R_512 > 2^511`, followed by
  `checks=45 failures=1`.

The mandatory disjoint leg is
`harness/lot2/backward_inverse_and_factor_proof.py`. It composes inverse
branches from the terminal end modulo \(2^{512}\), unlike the author's forward
lift, direct series, and forward replay. Its all-\(K\) component proves an
exact modulo-10 quasi-polynomial rather than extrapolating finite factors.
Rerun:

```sh
.fractal/main.collatz.verify_wstar_chain/tmp/venv/bin/python \
  .fractal/main.collatz.verify_wstar_chain/harness/lot2/backward_inverse_and_factor_proof.py
```

Printed output:

```text
PASS backward inverse cylinder: four terminal residues collapse to quoted R_512; bits=512 ones=250
PASS finite K=1..260 exclusion: R_512 > 2^511 > 2^260 + 1
PASS all-K factor proof: for each K mod 10, 72*F(K)-K^2 is positive and increasing from K>=261
large-K signature attacks={261: 2353, 1000: 35249, 10000: 3502499}
PASS exact height margin: K^2/200-3K/10-K=K(K-260)/200; at K=261 margin=261/200
FAIL-INPUTS: terminal-dependent inverse composition; a backward residue unequal to the quoted R_512; any residue class with nonpositive factor polynomial/value/difference; a duplicate zero-pair signature; or nonpositive K=261 height margin
```

The same command with `--mutate inverse` printed
`FAIL backward-cylinder input=N:512` with distinct exact expected and obtained
integers.

The strongest attack nevertheless **succeeded** on the page as stated:

- `_index.md:23` calls all three programs exact-integer legs;
- `evidence/util/direct_t_replay_check.py:15` says “Everything is exact
  integer arithmetic”;
- line 242 makes verdict-determining binary-float comparisons;
- `evidence/util/trajectory_checks.py:19-20` names an analytic file that does
  not exist in the frozen tree.

Repair shape: use `12*n_s >= K` and `6*min_a >= K`, label or eliminate the
approximate float display at line 230, and add the analytic file or point to the
lead-page proof. The all-\(K\) mathematics itself need not change.

### (e) Dependency check

At the live parent commit, L260 and L261 are proved tier 2; L527 is open without
a tier; L601 and L614 are proved tier 0; no named row is stale.

- The identification has the same L601 dual reading as lot 1.
- The all-\(K\) obstruction substantively consumes L614 for the fixed word's
  `DIV* ∧ H1` membership. L614 is outside this batch and tier 0, so (e) fails.
- The imported firing/exclusion condition is carried by a tier-0 lead, not a
  tier-\(\ge1\) ledger row. Its arithmetic was re-derived and is valid, but it
  does not satisfy the promotion dependency gate.
- L260's parity-prefix bijection, used in the live carrier's firing proof, is
  tier 2.

The sanctioned live cap-law block has an additional independent defect. It
claims that arbitrary \(\gamma,h>0\) imply
\[
2^{\gamma2^{hK}}>2^K+2
\quad\text{for every }K\ge1.
\]
For \(\gamma=h=1\), \(K=1\) gives \(4>4\), false; smaller constants give a
strict reverse. Only an effective eventually-in-\(K\) statement follows.
Repair requires a threshold \(K_0(\gamma,h)\) and a separate finite-prefix
check before saying the mechanism “never fires.” Lot 2 explicitly disclaims
consumption of this cap law, so this carrier defect does not break the
surviving all-\(K\) core above.

### (6) Cross-lot interface

Lot 2 exports the lot-1 coordinate identification and a fence: `DIV* ∧ H1`
alone cannot make the imported collision fire class-uniformly, because the
fixed L614 word defeats it at every \(K\). The pinned page says lot 3 instead
constructs a separately controlled H1 subclass. This obstruction is motivation
and a scope fence, not a premise of lot 3's one-word kill. Lot 3's repaired
word-level proof satisfies the firing hypotheses, as recorded below.

### Verdict

**`refuted-as-stated`.** The mathematical identification and all-\(K\)
obstruction survived re-derivation and a structurally disjoint reproduction,
but the pinned page's exact-integer evidence claim and nonexistent-file
reproducibility note are false claim surfaces. Independently, the tier-0
dependencies fail (e), so no promotion can ride this report.

## Lot 3 — pd_ladder_and_h1_reach

### (a) Restatement

For an infinite parity word \(w\), let \(v_k\) be the length of the 1-run
beginning at \(k\), and put \(A_k=3v_k-2k\). For an integer orbit
\(x_k=T^k(M)\), \(v_k=v_2(x_k+1)\). The pinned page asserts

\[
k\text{ is pd}\quad\Longleftrightarrow\quad
A_k\ge A_l\quad\text{for every }l>k.
\]

For an integer orbit, \(T(x)+1\le(3/2)(x+1)\) and
\(2^{v_k}\le x_k+1\), so \(A_k\to-\infty\); for a positional word with
bounded runs, the same conclusion is immediate. Hence suffix maxima are
attained and pd times recur.

If \(k_1<k_2<\cdots\) are consecutive pd times,
\(v_i=v_{k_i}\), and \(g_i=k_{i+1}-k_i\), the **pd ladder** asserts

\[
3v_{i+1}\le3v_i+2g_i
\]

for every \(i\), and, whenever \(v_i\ge2\) and \(g_i\ge2\),

\[
3v_{i+1}>3v_i+2g_i-5.
\]

Under H1, \(v_i\ge2\) eventually. A \(g_i=1\) transition has
\(v_{i+1}=v_i-1\), and telescoping all transition types gives, for every
nondecreasing envelope \(x_j+1\le\Phi(j)\),

\[
\#\operatorname{pd}(N)\ge
\frac25N-\frac35\log_2\Phi(N)+O(1).
\]

Thus a hypothetical realizing orbit of polynomial height has lower pd density
at least \(2/5\). This is an envelope corollary under a realizer; it is not an
unconditional positional-density statement. The earlier near-critical greedy
word has all runs of length at most 2, so H1 fails there.

The page then fixes one infinite word, with a single choice made once and for
all:

\[
B_i=1^{D_i}0(100)^{m_i},\qquad
D_i=\lceil\log_2(i+2)\rceil+20,
\]

where, if \(N,O\) are the length and one-count before block \(i\),
\(m_i\) is the largest integer \(m\ge0\) satisfying

\[
3^{O+D_i+m}\ge2^{N+D_i+1+3m}.
\]

The following are asserted for every block or position, not merely for the
printed prefix:

- \(P_N=3^{O_N}/2^N\ge1\) at every \(N\);
- at block boundaries \(0\le\log_2P_N<\gamma=3-\log_2 3\);
- at every position
  \(P_k\le2^{14}(k+2)^{3/5}\);
- with
  \(S_N=\frac13\sum_{k<N,\omega_k=1}P_k^{-1}\),
  \(S_N\to\infty\), and hence
  \(P_N(1+S_N)\to\infty\), i.e. `DIV*(W★)`;
- a run point \(j\) in block \(i\) is pd exactly when

  \[
  5j\le5D_i-3D_{i+1}+6m_i+2,
  \]

  no 1 inside the gap is pd, and the least pd depth in block \(i\) is

  \[
  \left\lceil\frac{3D_{i+1}-6m_i-2}{5}\right\rceil\to\infty.
  \]

Thus \(W^\star\in\mathrm{DIV}^\star\cap H1\) with polynomial height.

For complexity, put
\(\lambda=\log_2(3/2)\), \(c_d=\lambda d-1\),
\(q_d=\lfloor c_d/\gamma\rfloor\), and
\(\xi_d=(q_d+1)\gamma-c_d\).

- **Lemma A (all \(d\)-stretches).** On
  \(I_d=\{i:2^{d-21}-1\le i\le2^{d-20}-2\}\),

  \[
  m_i=q_d+[\beta_i\ge\xi_d],\qquad
  \beta_{i+1}=(\beta_i+c_d)\bmod\gamma,
  \]

  so the \(m_i\) form a two-arc rotation coding.
- **Lemma B (every \(\ell\ge1\)).** Within one fixed-\(d\) stretch, at most
  \(2\ell\) distinct length-\(\ell\) \(m\)-words occur.
- **Lemma C (every factor length \(K\)).** A window meeting at least three
  alternating run/gap segments contains a full segment, and its starting
  stretch satisfies \(d\le K+5\). For \(K\le22\), every window is local.
- **Lemma D (every \(K\)).** All windows meeting at most two segments
  contribute at most \(2K+3\) factors.
- **Lemma E (every \(K\ge23\)).** Transition-spanning windows contribute at
  most \(K(K-15)\). For one-stretch windows, with
  \(L_{\min}=d+1+3q_d\),
  \(L_{\max}=d+4+3q_d\), and
  \(\bar s=\lceil K/L_{\min}\rceil+1\), the contribution at stretch \(d\)
  is at most \(3\bar sL_{\max}\), and the sum over
  \(21\le d\le K+5\) is at most \(10.30K^2+45K\).

The theorem surface is

\[
p_{W^\star}(K)\le
\begin{cases}
2K+3,&K\le22,\\
11.3K^2+32K+3,&K\ge23,
\end{cases}
\qquad\text{hence}\qquad
p_{W^\star}(K)\le13K^2\quad(K\ge1).
\]

Finally, the candidate kill quantifies over **every**
\(M\in\mathbb Z_{\ge0}\). \(M=0\) realizes only the all-even word. For
\(M\ge1\), a hypothetical realization of \(W^\star\) is divergent and has
pairwise distinct values. It obeys the nondecreasing envelope

\[
\Phi_M(n)=2^{14}(n+2)^{3/5}(M+n/3)+1.
\]

The imported firing condition would require
\(2^K+2\le\Phi_M(p_{W^\star}(K))\) for every \(K\ge1\). But with

\[
t=\lceil\log_2(M+1)\rceil,\quad K=130+2t,\quad
n=13K^2+130K+10,
\]

the page asserts for all \(M\ge1\)

\[
2^{70}(n+2)^3(3M+n)^5<243\cdot2^{5K},
\]

which gives
\(\Phi_M(p_{W^\star}(K))<2^K+2\), a contradiction. Hence no
nonnegative integer realizes \(W^\star\). By lot 1, its least cylinder
representatives are unbounded and its 2-adic seed has infinitely many nonzero
binary digits.

**Fences and rung labels.** This is one word, not a class-level kill. The page
labels the pd ladder, density floor, and complexity lemma `Proved (own chain)`;
W★ membership/height and the exclusion are `Candidate proof`; all tables are
`Computational evidence` at their stated finite ranges, all tier 0. The frozen
tables cover 30,000 letters with a 900-letter pd margin, a 250,000-letter
factor prefix through \(K=512\), cylinders through 384 hops, and four
exclusion seeds \(1,2^{20},2^{100},2^{1000}\). Two claim surfaces violate
that label discipline: the description and kill theorem call W★ a “proved
TIF* instance” while the same theorem is explicitly a candidate proof.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all” — no defect in the mathematical
   quantifiers.** The word is fixed before the all-\(K\) and all-\(M\)
   quantifiers. No density-one statement is upgraded.

2. **Induction presupposing termination — no defect.** The inductions are over
   finite block indices and exact affine recurrences, never orbit termination.

3. **Probabilistic/averaging heuristics as proof — evidence defect.** The
   mathematical H1 proof uses an asymptotic \(q_d\) inequality. The frozen
   reach leg instead labels positivity plus one finite average increase as
   “grows with \(D\) (so ... tends to infinity)”; that check accepts the
   bounded driver \([1]^{50}[2]^{50}\).

4. **Circular use of a Collatz-equivalent statement — no circularity in the
   non-realizability argument.** L601 is used only to identify the final
   sentence as an instance on L527's supply class. The contradiction itself
   comes from the explicit word, its envelope/complexity, and the firing law.

5. **Exceptional sets dropped from density arguments — not applicable.** No
   almost-everywhere exceptional set is used.

6. **2-adic conjugacy misuse — no defect.** Non-realizability is proved on
   ordinary nonnegative integers first; the 2-adic digit conclusion is then
   imported through lot 1's cylinder equivalence. No shift-space property is
   silently transported to ordinary integers.

7. **Finite verification overreach — refuted on the evidence surfaces.** Four
   increasing finite values cannot certify an unbounded series; finite average
   growth cannot certify H1; and the factor driver tests
   \(p(K)\le13K^2+130K+10\), not the theorem \(p(K)\le13K^2\). The prose proofs
   can be repaired analytically, but the advertised checks do not establish
   those clauses.

8. **Relaxed or averaged dynamics standing in for \(T\) — no defect.** The
   affine orbit formula and cylinder consequences use the actual shortcut map.

9. **Model-class transport instead of entailment — not applicable.** No
   axiom-system extension is classified.

10. **Uniformity over an infinite family from finite instances — mathematical
    claim survives, evidence does not carry it.** Lemmas A–E give an analytic
    all-\(K\) bound. The general-\(M\) inequality was printed at four seeds
    only, but the exact bit-length/tail proof below discharges all \(M\). The
    finite programs alone would not.

11. **Consequence sentences — refuted in three places.**
    The parenthetical at pinned `_index.md:224` says a window containing a
    stretch transition swallows the entire preceding stretch; a window
    starting one symbol before the transition does not. The same page calls a
    candidate theorem a “proved instance.” The evidence calls finite
    increasing data “unbounded.” Each is independently false as written.

12. **Sequence quantifiers carry inventory bounds — no drift in the repaired
    mathematics.** H1 is the eventually-always tending predicate, the factor
    inventory is the fixed infinite word, \(d\le K+5\) fences the stretch sum,
    and the all-\(M\) argument fixes \(M\) before choosing \(K(M)\).

13. **Reproducibility notes — refuted.** The lead and evidence index advertise
    “two independent exact-integer drivers.” The reach leg makes
    verdict-determining float comparisons at
    `evidence/util/reach_law_and_witness.py:217-222` and constructs its DIV
    verdict from binary floats at lines 291–302. Worse, its asserted harmonic
    termwise lower bound fails at 4,054 one-positions in the first 30,000
    letters. The frozen aggregate does run and print green, but those prose
    exactness/coverage claims are false.

14. **Verdict words spelled in full — satisfied here.** This report uses
    `refuted-as-stated`.

15. **Certified-bracket cap exhaustion — not applicable.** No capped bracket
    routine supplies the result.

16. **Harness leg with no failing input — refuted for three frozen checks;
    satisfied by the disjoint leg.** The finite “unbounded” and H1-trend checks
    accept bounded counterinputs, and a synthetic
    \(p(512)=13\cdot512^2+1\) passes the frozen factor guard while violating the
    theorem. In contrast, all structural checks and the verifier leg have
    explicit red inputs and exercised mutations.

The neighbouring merged-orbit deduplication discipline is not applicable.
The evidence-tests-its-own-clauses discipline fails exactly at the three
semantic checks above.

### (c) Weakest steps re-derived

**Pd ladder and envelope corollary.** Since

\[
D3(x_k)=2k+\max_{l\ge k}A_l,
\]

pd is exactly the suffix-maximum predicate. At consecutive pd times,
\(A_{k_{i+1}}\le A_{k_i}\), giving the upper bound. If
\(v_i\ge2,g_i\ge2\), then
\(A_{k_i+1}=A_{k_i}-5\). This index is not pd, so its suffix maximum is
strictly larger and is attained at \(k_{i+1}\), giving the strict lower
bound. The \(g=1\) and \(g\ge2\) increments both obey
\(\Delta v\ge(2/3)g-5/3\); summing and using
\(2^{v_{\rm last}}\le\Phi(N)\) yields the displayed \(2/5\) density floor.

**Lemma A.** If \(\beta_i=\log_2P_{N_i}\), block composition gives exactly

\[
\beta_{i+1}=\beta_i+c_d-\gamma m_i.
\]

Maximality makes
\(m_i=\lfloor(\beta_i+c_d)/\gamma\rfloor\). Because
\(\beta_i\in[0,\gamma)\), this is \(q_d\) or \(q_d+1\), with the latter
exactly when \(\beta_i\ge\xi_d\); the remainder is the rotation. If
\(c_d/\gamma\) were rational, \(\log_2 3\) would be rational, contradicting
unique factorization, so the threshold is interior.

**Lemma B.** A length-\(\ell\) code changes only at the rotated endpoints
\(R_d^{-j}(0)\) and \(R_d^{-j}(\xi_d)\), \(0\le j<\ell\). Their common
left-closed refinement has at most \(2\ell\) cells, and the code is constant
on each cell.

**Lemma C.** Three alternating segments force the middle one to be complete.
A complete long run gives \(d\le K\). A complete gap gives
\(q_d\le m\le K/3\); solving
\(q_d+1>c_d/\gamma\) yields \(d<0.81K+5\). The minimum segment lengths
21 and 22 make \(K=23\) the first possible spanning length.

**Lemma D.** Local factors consist of \(1^K\), at most four gap phases, at
most \(K-1\) run-to-gap cuts, and at most \(K-1\) gap-to-run cuts. A finite
gap suffix is either a periodic suffix or its length fixes the whole gap.
Thus the total is at most \(2K+3\).

**Lemma E.** For a spanning window, Lemma C—not the frozen false
parenthetical—gives starting \(d\le K+5\). At most \(K-15\) relevant stretch
transitions exist and at most \(K\) starts meet each. In one stretch, the
start offset has at most \(L_{\max}\) choices and the needed \(m\)-word has
length \(\bar s\). Lemma B gives \(2\bar s\) interior words and the end layer
has at most \(\bar sL_{\max}\) starts, hence \(3\bar sL_{\max}\). Exact
\(q_d\) power bounds give

\[
3\bar sL_{\max}\le3.57K+13.45d+24.
\]

Summing \(21\le d\le K+5\), then adding transition and local counts, gives
\(11.3K^2+32K+3\le13K^2\). The displayed theorem survives; repair
`_index.md:224` by replacing the swallowing parenthetical with the Lemma-C
argument.

**W★ H1 and polynomial envelope.** If \(a_i=3D_i-2N_i\) is an anchor score,

\[
a_i-a_{i+1}=5D_i-3D_{i+1}+6m_i+2>0.
\]

A gap 1 lies below the next anchor by
\(3D_{i+1}-6(m_i-r)-3>0\). A run score falls by 5 per step, so the exact pd
criterion and minimum depth follow. Since \(m_i\le q_{D_i}+1\),

\[
3D_{i+1}-6m_i-2\ge0.5196D_i-8\to\infty.
\]

The boundary band and peak position give
\(P_k\le2^{14}(k+2)^{3/5}\). W★ has no zero run longer than 2, so the
one-positions have positive lower density and
\(\sum_{\omega_k=1}(k+2)^{-3/5}\) diverges. This repairs the frozen driver's
invalid harmonic certification and proves `DIV*`.

**Kill composition.** Exact affine composition gives
\[
x_n=P_n(M+S_n).
\]
`DIV*` makes this tend to infinity for \(M\ge1\), so a repeated value—which
would imply eventual periodicity—cannot occur. Since \(P_k\ge1\),
\(S_n\le n/3\), and the polynomial height bound gives
\(x_n+1\le\Phi_M(n)\). The imported firing proof is valid: among
\(p_w(K)+1\) positions two have the same \(K\)-factor; L260 gives congruence
modulo \(2^K\); positivity and distinctness force a difference at least
\(2^K\), while the envelope caps it by \(\Phi(p_w(K))-2\).

**General-\(M\) step.** Put \(t=\lceil\log_2(M+1)\rceil\). For fixed \(t\)
the left side of the fifth-power inequality increases with \(M\), so it
suffices to take \(M=2^t-1\). Exact arithmetic covers \(1\le t<40\). For
\(t\ge40\), \(K\le132t\) and

\[
n+2<244002t^2<2^{t-1},\qquad
3M+n<2^{t+2}.
\]

The polynomial inequality holds at \(t=40\) and propagates because
\(((t+1)/t)^2<2\). Thus the left side is below \(2^{77+8t}\), while the
right side is \(243\cdot2^{650+10t}\). This proves the comparison for every
\(M\ge1\), rather than extrapolating the four frozen seeds.

### (d) Strongest attack

The frozen aggregate was rerun from freshly archived bytes:

```sh
repo="$PWD"
py="$repo/.fractal/main.collatz.verify_wstar_chain/tmp/venv/bin/python"
ev="$repo/.fractal/main.collatz.verify_wstar_chain/tmp/pin68_2/math/spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/evidence"
(cd "$ev" && "$py" main.py)
```

Its printed output included:

```text
PASS pd ladder UPPER bound on L614_saturation -- 11660 pd times
PASS pd ladder LOWER bound on L614_saturation -- 236 steps with v>=2 and g>=2
PASS pd ladder UPPER bound on AP_ramp_a1b2g1 -- 11594 pd times
PASS pd ladder LOWER bound on AP_ramp_a1b2g1 -- 169 steps with v>=2 and g>=2
PASS W-star: the exact pd criterion ... -- 473 blocks
PASS W-star: unique lift at all 384 hops, R_N found by running T
checks=19 failures=0
NOTE built 3681 blocks, 250602 letters
PASS peak envelope ... -- 3681 peaks
NOTE factor counts on 250000-letter prefix: {8: 17, 16: 33, 32: 125, 64: 694, 128: 2038, 256: 4259, 512: 8005}
PASS exclusion ... rows (bitlen(M),K,ok): [(1, 132, True), (21, 172, True), (101, 332, True), (1001, 2132, True)]
checks=14 failures=0
CROSS-PIN GREEN: both implementations agree on the 30k factor table
ALL LEGS GREEN
```

Three structural mutations fired:

- changing the reach criterion constant \(+2\) to \(-20\) printed
  `FAIL W-star: the exact pd criterion ...` and one failure;
- changing the expected first block from \((21,7)\) to \((21,8)\) printed
  the head check `FAIL`;
- changing the aggregate's expected \(p(8)\) from 17 to 18 printed
  `CROSS-PIN FAILED`.

The exact transcripts and mutant copies are under
`tmp/execute/lot3/`; each process printed status 1 after the named red line.

The mandatory disjoint leg is
`harness/lot3/wstar_rotation_affine_reproduction.py`. Unlike the frozen
incremental-gap/byte-slice/forward-lift/four-seed route, it uses exact
\(q_d\) two-arc choices, rolling binary factor integers, symbolic affine
numerators with modular inverses, and worst endpoints in every bit-length
class. Rerun:

```sh
.fractal/main.collatz.verify_wstar_chain/tmp/venv/bin/python \
  .fractal/main.collatz.verify_wstar_chain/harness/lot3/wstar_rotation_affine_reproduction.py \
  --letters 600000 --cylinder-depth 4096 --max-constant-k 5000
```

The printed attack output was:

```text
PASS rotation-route W★ build: blocks=8484 letters_used=600000 head=[(21, 7), (22, 9), (22, 8), (23, 9), (23, 9), (23, 9)] tail=[(34, 14), (34, 13)]
PASS exhaustive pd ladder: all 2^15 finite words followed by 0^infinity; pairs=321508
PASS H1 formulas: anchors decrease, gap ones lose, exact q_d driver checked through d=10000; built_min_driver=10, worst_linear_margin=10
PASS large-K factor-count attack (finite-prefix lower bounds): p_600000(1)=2, p_600000(2)=4, p_600000(3)=7, p_600000(4)=9, p_600000(5)=11, p_600000(6)=13, p_600000(7)=15, p_600000(8)=17, p_600000(9)=19, p_600000(10)=21, p_600000(11)=23, p_600000(12)=25, p_600000(13)=27, p_600000(14)=29, p_600000(15)=31, p_600000(16)=33, p_600000(17)=35, p_600000(18)=37, p_600000(19)=39, p_600000(20)=41, p_600000(21)=43, p_600000(22)=45, p_600000(32)=125, p_600000(64)=782, p_600000(128)=2410, p_600000(256)=5143, p_600000(512)=9913, p_600000(1024)=17713, p_600000(2048)=32401
PASS Lemma-E constant hunt: K<= 5000; max 100*(lhs-rhs)=-4076 at (K,d,q,Lmin,Lmax,sbar)=(58, 26, 10, 57, 60, 3)
PASS nonnegative-realizer hunt by symbolic affine cylinders: N=4096, jumps=2035, last_jump=4095, R_N_bits=4096, R_N_ones=2035; no terminal stabilization certificate
PASS general-M exclusion attack: exact worst-class endpoints t=1..4096; minimum rhs-lhs=1162527973134506066580398093301365648338771799977649832597382791796646336928634482113576239785701539993312382132036243005371690775786796005012800099824026735353281578177354091435382278230727844238983168; tail starts t=40 with (41/40)^2=1681/1600<2
REFUTED frozen evidence coverage: finite increasing marks pass the advertised DIV-unbounded check; a positive bounded H1 driver with one average increase passes; synthetic p(512)=13*512^2+1 passes the frozen +130K+10 guard while violating the theorem
FAIL-INPUTS: a q_d candidate outside {q,q+1}; nonmaximal first gap (the mutation); any enumerated pd-ladder violation; a nondecreasing anchor or winning gap one; p_prefix(K)>13K^2 (or >2K+3 for K<=22); a positive Lemma-E local signed margin; a stabilized affine cylinder verified by direct replay; or a general-M endpoint with lhs>=rhs
```

The same command with `--mutate-first-m` printed

```text
FAIL greedy-maximality input=block:0,d:21,q:7,m:8
```

and status 1. This is a concrete red input, not a self-reported mutation count.

The realizer hunt found no certificate: the exact depth-4096 residue still
jumped at its final hop. The factor hunt went four times past the frozen
\(K=512\) cap and found \(p_{\rm prefix}(2048)=32401\), far below
\(13\cdot2048^2\). The general-\(M\) hunt found no reversed exclusion
inequality through \(t=4096\), then supplied the analytic tail proof.

The strongest attacks nevertheless refuted pinned claim surfaces:

- `tmp/execute/lot3/div_bound_attack.py` found 4,054 one-positions with
  \(P_k>k+2\) (first \(k=5\), last \(k=29999\)), invalidating the reach
  driver's claimed harmonic termwise lower bound;
- its finite-increase test cannot certify unboundedness;
- its H1 trend check accepts a bounded driver;
- its factor guard accepts a direct theorem violation;
- `_index.md:224` has the explicit one-symbol transition counterexample;
- `_index.md:14,241-245` calls a candidate proof a proved TIF* instance.

Repair shape: replace the false transition parenthetical with Lemma C; keep the
kill/TIF sentence at `Candidate proof`; replace the DIV evidence by the
positive-density \(k^{-3/5}\) argument; replace the H1 trend check by the exact
\(q_d\) inequality; make the factor guard test \(13K^2\) itself; and remove the
“exact-integer drivers” claim or eliminate verdict-determining floats.

### (e) Dependency check

The sanctioned live parent read resolved at
`586007eddbc27fc7e191919745221cc910b2d9b9`. L260 and L261 are proved tier 2;
L527 is open with no tier; L601 and L614 are proved tier 0; none of these rows
is marked stale.

- L527 supplies the binding pd definition and target shell, not a proved
  premise.
- L601's `DIV*`/H1 vocabulary is definitional. The sentence “on L527's own
  supply class” consumes L601's tier-0 TIF* equivalence and inherits that
  provisional standing; this report does not adjudicate L601.
- L614 is not a premise of the W★ kill. It is cited only to say that a
  different word blocks class-uniform firing.
- L260/L261 supply the map/parity-prefix convention; the load-bearing
  congruence used by the firing proof is tier 2.
- The firing/exclusion law is carried by the external
  `height_complexity_collision` lead, explicitly tier 0. Its proof survived
  direct re-derivation here, but under the strict verify.md dependency rule it
  is not a tier-\(\ge1\) external premise. Thus (e) fails for promotion even
  under the repaired mathematics.

The carrier's cap law is not consumed. It independently has the small-\(K\)
defect already identified in lot 2: for a full-complexity word,
\(\gamma=h=1/100\), and \(K=1\),
\(\Phi(p(1))=2^{1/50}<4\). Only eventual domination, with a threshold depending
on \(\gamma,h\), is valid.

### (6) Cross-lot interface

Lot 3 consumes lot 1 for exactly three equivalent consequences of
non-realizability: unbounded least cylinder representatives, a nonterminating
lift-bit expansion, and infinitely many nonzero digits in \(\nu(W^\star)\).
Its `DIV*` clause excludes the zero-realizer edge case required by lot 1.

Lot 3 does **not** consume lot 2's L614 all-\(K\) obstruction in its proof.
That obstruction is a scope fence explaining why `DIV* ∧ H1` does not supply
class-uniform firing data. Lot 2's identification merely names the same lot-1
coordinate system as the \(\varepsilon=2\) demand-law lane. Thus lot 2 is
contextual/identificatory, not a load-bearing premise in the one-word
non-realizability contradiction.

### Verdict

**`refuted-as-stated`.** The pd ladder, W★ membership, complexity theorem, and
non-realizability argument survived after explicit local repairs, the realizer
and factor-count hunts found no counterexample, and the all-\(M\) arithmetic
was independently completed. But the pinned page contains a false consequence
sentence, contradictory candidate/proved labels, and false exactness/coverage
claims in its evidence contract. Its load-bearing external firing carrier is
also tier 0, so no promotion can ride this report.

## Cross-lot composition

The repaired mathematical one-word kill has this exact dependency chain:

1. The W★ block algebra proves `DIV*`, H1, the polynomial realizer envelope,
   and \(p_{W^\star}(K)\le13K^2\).
2. A hypothetical \(M\ge1\) realizer is divergent, hence injective, and obeys
   that envelope.
3. The imported firing condition, derived from L260's parity-prefix
   congruence, requires
   \(2^K+2\le\Phi_M(p_{W^\star}(K))\) for every \(K\).
4. The choice \(K=130+2\lceil\log_2(M+1)\rceil\) violates it for every
   \(M\ge1\); \(M=0\) is excluded separately.
5. Lot 1 converts no nonnegative realizer into unbounded cylinders and
   infinitely many nonzero 2-adic digits. L601 supplies the tier-0 statement
   that this is a TIF* instance on L527's own `DIV* ∧ H1` class.

Every mathematical hypothesis in steps 1–4 is discharged after the repairs
recorded above. Lot 2's identification agrees with step 5, and its surviving
L614 obstruction correctly says why this cannot be class-uniform, but neither
is needed to prove step 4.

The **three pinned lots as a single passed artifact do not compose**:
lot 2 is `refuted-as-stated`; lot 3 is independently `refuted-as-stated`; the
external firing carrier and the TIF* inheritance remain tier 0; and lot 3 does
not actually consume lot 2's all-\(K\) clause. This does not refute the repaired
one-word mathematical theorem. It refutes acceptance of the frozen three-lot
chain, with its evidence and standing language, as filed.

## Verdicts

| Lot | Verdict | Scope |
| --- | --- | --- |
| 1 — fourth-lane cylinder equivalence | `refutation-failed` | Mathematical core survived; L601 has the filed dual dependency reading |
| 2 — TIF demand-law reduction | `refuted-as-stated` | False exactness/reproducibility surfaces; mathematical all-\(K\) core survived |
| 3 — pd ladder / W★ kill | `refuted-as-stated` | False Lemma-E consequence, rung overclaim, and evidence coverage; repaired mathematical core survived |
| Cross-lot composition | not accepted as filed | Lots 2–3 are refuted as stated; repaired one-word theorem still composes through lot 1 |
