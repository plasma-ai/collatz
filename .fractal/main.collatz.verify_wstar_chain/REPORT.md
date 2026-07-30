# W★ kill-chain docket #4 — independent verification report

Current dependency-ordered state: **lot 1 `refutation-failed`; lot 2
`refuted-as-stated`**. The mathematical core of lot 2 survived, but the pinned
page makes a false exact-arithmetic reproducibility claim and cites a nonexistent
analytic evidence file. Lot 3 and the final cross-lot composition remain
pending.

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

The frozen rooted surfaces read were:

- `math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/_index.md`
- `math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/evidence/`
- `math/spine_potential/L527_g1_tower_kill/leads/tif_demand_law_reduction/_index.md`
- `math/spine_potential/L527_g1_tower_kill/leads/tif_demand_law_reduction/evidence/`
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
   working-tree file was modified.

2. **Invariant merge-base.**
   `git merge-base HEAD main.collatz` printed
   `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`, exactly the first-PREPARE
   reference hash.

3. **Resolving pin.** `git rev-parse 77fe4b83` printed
   `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`, and
   `git cat-file -t 77fe4b83` printed `commit`.

4. **Committed-byte extraction.** The `git archive` command in the header
   printed `math/lemmas.md` and every file in the two named lead/evidence
   trees as it extracted them. All adjudicated corpus bytes came from that
   archive, never a working tree.

`fractal radio subs` printed only its CSV header: the subscription table is
empty. The two auto-wired rows found at first PREPARE had been removed before
any feed read, as recorded in `memory/isolation.md`. The radio-first inbox
listing printed `0 unread (0 total)` and `[]`; no inbound UUID arrived, and
the inbox remained sealed. No `.fractal` directory other than this node's was
read. The independent attack lists were fixed in
`tmp/execute/RECORD.md` before opening the audit-named
`evidence/util/independent_audit.py`.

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
\(\varepsilon=2\) TIF* demand in these coordinates. Whether lot 3 discharges
the inventory and all imported hypotheses is pending; no cross-lot verdict is
made here.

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
and a scope fence, not yet proof that lot 3's subclass satisfies the firing
hypotheses. Full composition remains pending.

### Verdict

**`refuted-as-stated`.** The mathematical identification and all-\(K\)
obstruction survived re-derivation and a structurally disjoint reproduction,
but the pinned page's exact-integer evidence claim and nonexistent-file
reproducibility note are false claim surfaces. Independently, the tier-0
dependencies fail (e), so no promotion can ride this report.

## Lot 3 — pd_ladder_and_h1_reach

Pending — not yet audited. No lot-3 pinned page or evidence was adjudicated in
this pass.

## Cross-lot composition

Pending — not yet audited. This pass records only the two pinned interfaces
above and does not claim that lot 3 discharges them.

## Verdicts

| Lot | Verdict | Scope |
| --- | --- | --- |
| 1 — fourth-lane cylinder equivalence | `refutation-failed` | Mathematical core survived; L601 has the filed dual dependency reading |
| 2 — TIF demand-law reduction | `refuted-as-stated` | False exactness/reproducibility surfaces; mathematical all-\(K\) core survived |
| 3 — pd ladder / W★ kill | pending | Not yet audited |
| Cross-lot composition | pending | Not yet audited |
