# 03 — af_2adic_transposition: the Adamczewski–Faverjon analytic-leg inventory vs the C₂ maximum principle

Survey agent 3/4, G1 scout fan-out. Charge: the 20.14 debt row (queue slot 1) —
perron_orbit_theta_stratum's import obligation (i): inventory the lemma chain of
arXiv:1809.04823 (Thm 2.1 / Cor 2.2, regular singular lifting), classify every lemma
(algebraic/place-free | archimedean-analytic with p-adic analogue in print | archimedean-analytic
with NO p-adic analogue), resolve the C₂-maximum-principle crux, and add the NEW-CONSUMER line
per lemma (digit-correlation-grade output for the saturation demand's ρ=1 corner, or qualitative only).

Route context read live: `math/spine_potential/L527_g1_tower_kill/routes/perron_orbit_theta_stratum/_index.md`
(import section, obligations (i)–(iii)); door record
`math/spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index.md` (escape-(ii) pricing wall,
fixed-look-ahead ceiling); census route `routes/tracking_dictionary_excess_census/_index.md`
(toll-corrected deficit criterion + saturation demand); prior survey record
`.fractal/main.collatz.g1.scout/tmp/survey_archive_2013/02_link4_theta_mahler.md` (the 20.13 transcription
of AF Definitions 1.1/1.2/3.1/3.3 and the statements; its fetch-debt D6 = Adams statement is discharged below).

**Retrieval-confidence vocabulary** (used on every citation):
- PRIMARY-READ — I opened the source this run and read the cited statement/proof.
- PRIMARY-READ-SKIM — I opened the source; statements read, proofs mapped but not line-audited.
- REVIEW-LEVEL — secondary description (survey, abstract) of the primary statement.
- MEMORY-RECALL — unverified recollection, marked with what would verify it.
- SEARCHED-ABSENCE — targeted searches run, no print found; absence claims are only ever this grade.

**Sources opened this run (primary artifacts on disk at /tmp):**
1. arXiv:1809.04823, Adamczewski–Faverjon, *Mahler's method in several variables I: The theory of regular
   singular systems*, Sept 2018, 65 pp. — **full LaTeX source** downloaded from arXiv e-print
   (`/tmp/af04823/MahlerRegularSingular1_Finale.tex`, 3811 lines). PRIMARY-READ, entire proof chain.
2. arXiv:2012.08283, Adamczewski–Faverjon, *Mahler's method in several variables and finite automata*,
   Dec 2020 — full LaTeX source (`/tmp/af2020.tex`). PRIMARY-READ-SKIM (statements, architecture
   self-description, estimate locations; not line-audited). Its arXiv comments state verbatim it is
   "a major rewriting of the two unpublished preprints arXiv:1809.04826 and arXiv:1809.04823" with results
   that "far surpass" them.
3. Corvaja–Zannier, *S-unit points on analytic hypersurfaces*, Ann. Sci. ENS 38 (2005) 76–92 — Numdam PDF,
   pp. 76–85 rendered and read (`/tmp/cz05.pdf`). PRIMARY-READ for the setup, Theorem 1, Theorem 3,
   Propositions 1–2′, Theorems 2/4/5; pp. 86–92 (incl. Proposition 3's display) not served by Numdam's file —
   flagged below.
4. Pellarin, *An introduction to Mahler's method for transcendence and algebraic independence*,
   arXiv:1005.1216v2 (`/tmp/pellarin_arxiv.pdf`). PRIMARY-READ of the survey itself (used as REVIEW-LEVEL
   for BDGP's p-adic case and as the printed ultrametric-Mahler-machine precedent).
5. arXiv abstract pages: 1809.04823, 2012.08283, 2512.14077 (Lam, Dec 2025). PRIMARY-READ (abstracts).
6. Web searches for Adams 1966, Masser 1982, BDGP 1996, char-0 p-adic Mahler-values prints (verbatim
   queries preserved in the transcript). Masser's Invent. Math. 67 PDF could not be pulled (Springer
   bot-wall); its statement is PRIMARY-READ via AF's own transcription (Theorem 3.4 of source 1), its proof
   internals REVIEW-LEVEL/MEMORY-RECALL as marked.

---

## FINDING 1 — Paper identification and the successor print (changes the import target)

**(a)** arXiv:1809.04823 is confirmed as *paper I* ("The theory of regular singular systems"), 65 pp.,
one arXiv version (v1, 13 Sep 2018), never journal-published. PRIMARY-READ (abs page + source).
The route page's citation is correct as far as it goes.

**(b) The 2018 preprint is superseded.** arXiv:2012.08283 (*Mahler's method in several variables and finite
automata*, Dec 2020) is, per its own arXiv comments, a major rewriting of 1809.04823 + 1809.04826 whose
results "far surpass" the preprints. PRIMARY-READ of its statements:

- Its Theorem (Lifting) [label `thm: permanence`, ~line 432 of the source] now holds for **ALL linear Mahler
  systems in several variables — the regular singular hypothesis is GONE**. Conclusion: any homogeneous
  algebraic relation among values at an admissible regular point lifts to a relation with coefficients in
  the algebraic closure of Q̄(z) inside the convergent-series ring at α; with Q̄[z,X]-coefficients under a
  regular-extension hypothesis.
- The mechanism that replaces the regular-singular gauge is new: **"relation matrices"**, built by
  **Hilbert's Nullstellensatz + piecewise-syndetic combinatorics** (their §6, "Hilbert's Nullstellensatz and
  relation matrices"). Their own words (source, ~line 754): the old strategy of expressing iterated matrices
  through exponential-polynomial twists "suffers from an intrinsic limitation" — one "cannot expect to find
  this kind of expression when A(z) is not regular singular"; the relation matrices are "the main novelty."
- **Vanishing inputs, stated by the authors themselves** (~line 770): "Masser's vanishing theorem (in fact a
  refinement using the notion of piecewise syndetic set) is already strong enough to prove Theorems
  [Lifting] and [Purity–independent points]. In fact, we only need the identity theorem for reproving
  Nishioka's theorem..." The Corvaja–Zannier-based vanishing theorem is required only for
  Purity–independent-transformations.
- The analytic legs are unchanged in kind: Cauchy–Hadamard coefficient bounds (their eq. `CauchyHadamard`,
  ~line 903), an upper bound at T_k α from condition (B), and Liouville lower bounds (~lines 2450, 2882,
  2918). Same shape as the 2018 machine audited below.

**Consequence for the route.** The transposition target should be re-pinned: transpose the 2020
architecture and the "regular singular" caveat disappears from the Perron-stratum instrument entirely
(no unipotent-gauge design constraint on S). The relation-matrix core is Nullstellensatz-based —
place-free algebra — so the 2020 chain is, if anything, MORE transposition-friendly than the 2018 one;
but I line-audited only the 2018 proof, so the lemma inventory below is for 1809.04823 as charged, with
the 2020 deltas noted where they matter. Retrieval class for the 2020 architecture claims:
PRIMARY-READ-SKIM.

---

## FINDING 2 — The complete lemma inventory of the Thm 2.1 / Cor 2.2 chain (PRIMARY-READ, full source)

Structure of the proof of Theorem 2.1 (`thm: permanence`, the Lifting theorem) in 1809.04823:

    Thm 2.1  ⟸  Thm 5.2 (`thm: families`, the axiomatic theorem, specialized to r = 1)
              +  Thm 7.1 (`thm:equivalenceadmissibilite`, r = 1: conditions (a),(b),(c) ⟺ (A),(B),(C))
    Cor 2.2  =  the linear case of Thm 2.1 (functions lin. indep. over Q̄(z) ⇒ values lin. indep. over Q̄),
                inhomogeneous relations via Remark 2.3 (adjoin f₀ ≡ 1).

Every lemma in the chain, with the three-way classification and the per-lemma NEW-CONSUMER line
("supply:" — would its transposed form output digit-correlation-grade information for the saturation
demand, i.e. a measure/integrality statement for values 2-adically close to the toll-residue data, or
only qualitative transcendence?). Numbering = arXiv v1; labels from the source for exactness.

### Block I — the machine (Section 6, proof of `thm: families`, analytic-gauge branch)

| # | Item (label) | Content | Classification | Supply line (new consumer) |
|---|---|---|---|---|
| I.1 | §6.1 iterated relations | F(t,z)=Σ tⱼ f(z)^{μⱼ}; F(τ_k, T_k α)=0 with τ_{l,k}=Σ τⱼ R_{j,l}(A_k(α)) | **place-free** (polynomial algebra) | none per se; carries the pinch identity |
| I.2 | Lemma 6.1 (`lem: connect`) | τ_{j,k}=ψⱼ(k,T_kα), ψⱼ ∈ R_{Γ,r}⊗C{z} via the gauge B(k,z)=Φ(α)B_kΦ(z)⁻¹; coefficients in a fixed finite-dim Q̄-space L₀; Jordan decomposition of B | **algebraic + convergence of the gauge Φ** (analytic near 0 at the working place). 2-adic: needs Φ ∈ GL(C₂{z}) — see Finding 3(c) | qualitative; the L₀-finiteness is what makes condition (C) consumable |
| I.3 | Lemma 6.2 (`lem:regularitePhi`) | Φ well-defined & nonsingular at every T_kα | place-parallel: uses (B) at the working place + regularity + **(C)** once | qualitative |
| I.4 | §6.3 ring 𝒜 = C[z,Y,U]/(R), prime decomposition of (z), valuations ν_i | AF's replacement for Loxton–van der Poorten's flawed "index" (their Lemma 5; defect documented at §6.3 of the source) | **place-free** (Noetherian commutative algebra). Notable: the historical GAP in LvdP82 was fixed ALGEBRAICALLY, so the fix transposes for free | none |
| I.5 | Lemma 6.3 (`lem: vanishpol`) | P(τ_k,T_kα)=0 f.a.e. k ⟺ ∀k ⟺ P(χ(k),z)≡0 | place-free algebra **consuming (C)** | qualitative; this is the step that converts value-vanishing into functional vanishing — the lifting's engine |
| I.6 | Lemma 6.4 (`dimensionespace`) | dim V̄(δ₁,δ₂) ~ C(δ₁)δ₂^N | **place-free** (counting; uniqueness of exponential-polynomial representations, Laurent 1989 [La89] — algebra over any char-0 field) | none |
| I.7 | Lemma 6.5 (`lem:majorationespacepolynome`) | v(2δ₁,δ₂) ≤ (s+1)v(δ₁,δ₂) | **place-free** | none |
| I.8 | Lemma 6.6 (`lem:fonctionauxiliaire`) | auxiliary E=Σ Pⱼ F_q^j with ν_i(E(χ(k),z)) ≥ C δ₁^{1/N}δ₂ − δ₁ν_i(F_q) | **place-free.** Remarkable: NOT a Siegel lemma — a pure dimension-count kernel argument; "smallness" is enforced by valuation (order of vanishing), never coefficient size. No heights here at all | effective by nature — the auxiliary construction costs nothing arithmetically; measure-grade compatible |
| I.9 | Lemma 6.7 (`lem:minorationFgenerale`) | choice of K′ ⊂ K₀ with P₀(τ_k,T_kα) ≠ 0 and bounded ν_i(F_q) | place-free dual-basis algebra **consuming (C)** (twice: for P₀·Q·Πε_i) | qualitative — (C) is invoked with no rate; the effectivity bottleneck sits exactly here and in I.3/I.5 |
| I.10 | §6.5.4 upper bound for \|E(τ_k,T_kα)\| | Cauchy-type coefficient bound \|ψ_{j,λ}(k)\| ≤ c_a c_b^{\|k\|} c_c^{\|λ\|} (uniform convergence radius in k, from Jordan powers of B_k), then tail sum Σ_{\|λ\|≥p}\|e_λ\|·‖T_kα‖^{\|λ\|} with condition (B): ≤ e^{−c δ₁^{1/N}δ₂ ρ^{\|k\|}} | **archimedean-analytic — WITH standard printed 2-adic analogue.** The two ingredients are (i) Cauchy's coefficient inequality on a polydisc and (ii) geometric-series tail summation. 2-adic replacements: (i) the Gauss-norm/sup-norm identity (ultrametric maximum principle on Tate algebras / closed polydiscs; textbook — see Finding 3(a)); (ii) the ultrametric inequality \|Σ\|₂ ≤ max — STRICTLY EASIER than the archimedean sum. Precedent class: every p-adic auxiliary-function proof since Adams 1966 and Mahler's own 1932 p-adic work uses exactly these swaps | **effective, measure-grade compatible**: this leg outputs explicit exponents; 2-adically it sharpens (no polynomial losses from tail summation) |
| I.11 | §6.5.5 lower bound | P₀(τ_k,T_kα) ≠ 0 in a fixed number field; Liouville \|β\| ≥ H(β)^{−c}; heights of τ_k via condition (a): log H(A_k(α)) ≤ cρ^{\|k\|}; then \|E\| ≥ \|P₀\| − \|Σ Pⱼ F_q^j\| | **place-free Diophantine** (Liouville's inequality holds verbatim at every place by the product formula; the height bookkeeping never mentions a place). The final subtraction is the ONE archimedean-triangle-inequality use; 2-adically it IMPROVES to an equality case (\|P₀\|₂ > \|Σ\|₂ ⇒ \|E\|₂ = \|P₀\|₂) | **effective**: this is where quantitativity lives. Transposed + effectivized, this leg is the source of any 2-adic measure output (see Finding 7) |
| I.12 | §6.5.6 contradiction | compare e^{−c_p δ₂ρ^{\|k\|}} ≥ \|E\| vs ≤ e^{−c_t δ₁^{1/N}δ₂ρ^{\|k\|}}, let δ₁ → ∞ | place-free arithmetic of the two bounds | effective |
| I.13 | Lemma 6.8 (`lem:annulationsoussériesF`) + §6.6 end of proof | F(χ_{κ,j}(z),z) = 0 in C{z} via the 2^{−ν}-norm topology on 𝒜; assemble Q with Q(α,X)=P | **place-free** (valuation topology; formal limits; linear algebra). The final descent from C(z)[X] to Q̄[z,X] coefficients is place-free | qualitative |
| I.14 | §6.7 ramified-gauge branch (`lem: Condition(C)-bis`, `lem: connect-bis`, and the CZ05-Prop-3 import) | when Φ is only in GL(K̂): clear denominators by Δ(z); the upper bound then needs a LOWER bound \|Δ(T_kα)\| ≥ C‖T_kα‖^{c₂} for infinitely many k — imported from **Corvaja–Zannier 2005, Proposition 3** (subspace theorem; ineffective) | archimedean-analytic + **global-Diophantine (subspace)**. CZ05's framework is place-general (Finding 4), but I could not sight Prop 3's display (pp. 86–92 not served); its at-ν form is setup-implied, NOT primary-verified. **Not consumed by the orbit-theta instrument** (analytic, even polynomial, gauge; Δ = 1) | ineffective by nature (subspace); qualitative only |

### Block II — the admissibility supply (Sections 3, 4, 7)

| # | Item (label) | Content | Classification | Supply line |
|---|---|---|---|---|
| II.1 | Lemma 3.x (`lem:U(T)`) | U(T) = {α : T^kα → 0}; contains the punctured open unit polydisc | archimedean in statement, **mechanism place-parallel**: Perron–Frobenius on the vector L(α) = (−log\|α_i\|). 2-adic: run it on the valuation vector (v₂(α_i)·log 2); at the corridor point T^{k₀}α has ALL coordinates of positive 2-adic valuation for k₀ past primitivity, so the cone argument runs verbatim | none; feeds (B) |
| II.2 | Lemma 3.y (`lem:ClasseM`) | admissible ⇒ T ∈ class M | place-parallel (normal-form matrix theory, Gantmacher — place-free; uses (a),(b) at the working place) | none |
| II.3 | Theorem 3.4 (`thm:masser`) | (T,α) admissible ⟺ T ∈ M, T^kα → 0, α T-independent. The hard leg (T-independence ⇒ condition (c)) is **Masser's vanishing theorem** [Mas82, Invent. Math. 67 (1982) 275–296] | Masser's print is **archimedean** (f ∈ C{z}, complex points). Its statement PRIMARY-READ via AF's transcription; its proof internals: MEMORY-RECALL that they are largely multiplicative-group/coset-structural (CZ05's abstract, PRIMARY-READ, describes their own Thm 3 as "an analogue of a theorem of Masser" reached "with completely different methods"). **No p-adic Masser print located (SEARCHED-ABSENCE)** — but see the decisive point below: the transposed chain does NOT need it | qualitative |
| II.4 | §4 Lemma (`lem:syndetique`) | piecewise-syndetic toolbox (Brown's lemma; Szemerédi for property (iv)) | **place-free combinatorics** | none |
| II.5 | §4 Lemma (`lem:admislocglob`) | (T_{k_l}α)^μ = 1 only on non-piecewise-syndetic sets of l, given T-independence + multiplicative independence of the ρ(T_i) | statement is **place-free** (exact multiplicative relations among fixed algebraic numbers); the printed proof uses complex logs of the coordinates + linear algebra over Q + eigenvalue growth. Legitimate to keep the archimedean proof even in the 2-adic application, since no place appears in hypothesis or conclusion. (Hygiene note, place-independent: the proof writes ⟨μ,T_k(x)⟩ = 0 where (T_kα)^μ = 1 only gives membership in 2πiZ; real-parts repair or the 2020 rewrite handles it. Flag, not a transposition obstacle) | none |
| II.6 | Theorem 4.2 (`thm:lemmedezero`) | the NEW vanishing theorem: g ∈ L{z} (L finite-dim Q̄-space), points T_{k_l}α with k_l ~ lΘ, all α_i T_i-independent ⇒ zero set not piecewise syndetic. Proof: t = 1 case via **CZ05 Theorem 3** (S-unit hypotheses checked from (a),(b)); t ≥ 2 induction via the quotient trick + **Nishioka [Ni_Liv, Thm 3.1]**: h ∈ C((z)), h(Tz) = ch(z)+d ⇒ h constant — a FORMAL Laurent-series statement, place-free | **global-Diophantine (subspace) + place-free formal algebra.** THE decisive finding: CZ05 Thm 3 is PRINTED AT AN ARBITRARY PLACE ν, including ν = 2 — see Finding 4. So this lemma's 2-adic form is print-covered except for re-checking its (a),(b)-derived hypotheses at ν = 2 (routine; done for the corridor point in Finding 6) | **ineffective** (subspace theorem): qualitative only. Any measure output from the assembled chain must either quantify this lemma (quantitative subspace gives subspace-counting, hence at best density-of-nonvanishing — a real but unexplored weakening) or bypass it per instance |
| II.7 | §7 Lemma (`lem:convergence`) + (`lem:conditionadmissibilitematrice`) | (a),(b) per pair + K near the Θ-line ⟺ (A),(B) with ρ = e^{1/\|Θ\|} | place-parallel (each place needs its own (b)); pure asymptotics of matrix powers otherwise | none |
| II.8 | §7 Lemma (`lem:independanceglobalerayonsspectraux`) | Nishioka-3.3.1-style induction on Δ(ψ) killing exponential-polynomial-twisted vanishing; base case = II.6; induction uses Nishioka Thm 3.1 (formal) + Laurent [La89] uniqueness + limits of iteration ratios (index-set arithmetic, no values) | **place-free given II.6** | qualitative (inherits II.6) |
| II.9 | §7 Lemma (`lem:constructionK`) + Prop (`th:lemmedezerosansindependance`) | build K on the Θ-line orthogonal to the rational relations of Θ; push (c)-per-pair to (C) | **place-free combinatorics/linear algebra** | none |
| II.10 | §8 (`lem:pur-fonc`, `lem:independancelineaire`, `prop:pur-lin`, `lem: kro`) | derive Thm 2.1 (r = 1: nothing to do) and Thm 2.4 (purity) from `thm: families`; Kronecker-product bookkeeping | **place-free** linear/multilinear algebra | none |

**Three-way tally.** Of the entire chain: (i) place-free/algebraic — everything except I.2-gauge-convergence,
I.10, I.14, II.1, II.3, II.6, II.7; (ii) archimedean-analytic WITH standard printed p-adic analogue — I.10
(Gauss norm / ultrametric maximum principle; precedents in Finding 5), II.1/II.7 (valuation-vector
Perron–Frobenius — elementary), II.6 (CZ05 printed at ν, Finding 4); (iii) archimedean-analytic with NO
p-adic analogue in print — **only two candidates, neither load-bearing for the consumable**: II.3
(Masser's vanishing theorem as such — subsumed by II.6-at-ν=2, which is stronger and printed) and I.14
(CZ05 Prop 3 at ν — setup-implied but unsighted; only the ramified-gauge branch consumes it).

**Bottom line of the inventory: the chain survives transposition. There is no genuinely failing lemma.**
The done-condition's disjunct that fires is the transposed-chain skeleton (the map-lead below), with the
named small gaps: (g1) the 2-adic regular-singular gauge-convergence lemma (Finding 3c — vacuous for the
consumable), (g2) CZ05 Prop 3's at-ν display unsighted (only the ramified branch cares), (g3) per-instance
2-adic admissibility checks (route obligation (iii)'s sibling; done in sketch for the corridor point,
Finding 6).

---

## FINDING 3 — The C₂ maximum-principle crux, resolved exactly (PRIMARY-READ)

The charge's crux question: which steps use compactness/maximum-modulus on complex domains, and what
replaces them 2-adically.

**(a) The complete list of archimedean-analysis uses in the machine is three items** (§6.5.4–6.5.5 of the
source; I read every estimate):
1. **Cauchy coefficient inequality** on a polydisc of k-uniform radius: |ψ_{j,λ}(k)| ≤ c_a c_b^{|k|} c_c^{|λ|}.
   C₂ replacement: for f = Σ f_λ z^λ convergent on the closed polydisc of radius r in C₂, the Gauss norm
   max_λ |f_λ|₂ r^{|λ|} equals the sup norm (ultrametric maximum principle on Tate algebras /
   Bosch–Güntzer–Remmert, *Non-Archimedean Analysis*, §5.1 — exact numbering MEMORY-RECALL, the fact itself
   is textbook-standard), and one may even dispense with sup norms: define the size of f AS the Gauss norm
   and check its multiplicativity. The k-uniformity comes from Jordan powers of B ∈ GL(Q̄) — 2-adic absolute
   values of eigenvalue powers, place-free bookkeeping.
2. **Geometric tail summation** |Σ_{|λ|≥p} e_λ (T_kα)^λ| ≤ Σ |e_λ|·‖T_kα‖^{|λ|}. C₂ replacement: the
   ultrametric inequality — the sum is ≤ the max term. Strictly easier; no convergence-factor losses.
3. **The subtraction** |E| ≥ |P₀| − |Σ Pⱼ F_q^j|. C₂ replacement: the ultrametric equality case
   (if |P₀|₂ > |rest|₂ then |E|₂ = |P₀|₂). Strictly easier.

There is **no Schwarz lemma, no zero-counting on discs or annuli, no analytic continuation, no compactness
argument anywhere in the machine** — unlike BDGP's modular proof (which needs bounds on |J| along
q-orbits), AF's Mahler machine touches analysis only through coefficients-vs-point-size. This is why the
route's phrase "the analytic leg has the standard C₂ maximum-principle analogue" is CONFIRMED, and in fact
understates: two of the three uses get strictly better ultrametrically.

**(b) Berkovich/rigid machinery is NOT needed.** The polydiscs involved are affinoid; everything is
Gauss-norm arithmetic on power series with algebraic coefficients. No sheafy/GAGA content is consumed.

**(c) The one genuinely new analytic lemma for FULL generality (named gap g1): the 2-adic regular-singular
gauge.** Definition 1.1 posits Φ ∈ GL_m(K̂) with entries built from ARCHIMEDEAN-convergent series; Lemma 6.1
evaluates Φ, Φ⁻¹ 2-adically near 0. For the transposed general theorem one must either (i) define "regular
singular over C₂" (gauge in GL_m of 2-adically convergent ramified series) and re-prove the
Loxton–van der Poorten criterion "A(0) well-defined nonsingular ⇒ regular singular" with a 2-adic majorant
argument (elementary: the formal gauge solving Φ(Tz)A(z)Φ(z)⁻¹ = B has algebraic coefficients determined by
linear recursions; ultrametric majorants are simpler than archimedean ones), or (ii) hypothesize the 2-adic
gauge. **For the orbit-theta consumable this is vacuous**: A(z) = [[1,0],[−z^{v₀},1]], and the explicit gauge
Φ = [[1,0],[F(z),1]] with F the orbit theta itself converges on the open 2-adic unit polydisc because its
terms z^{v_k} go to 0 ultrametrically. (Also note: in the 2020 successor the gauge is gone altogether —
relation matrices are Nullstellensatz objects — so transposing the 2020 architecture dissolves g1.)

---

## FINDING 4 — Corvaja–Zannier 2005 is printed AT AN ARBITRARY PLACE, including ν = 2 (PRIMARY-READ; the decisive positive finding)

From the Numdam PDF, p. 77, "Notation and statements", read directly:

> "We fix an absolute value ν of K and denote by **C_ν** a completion of an algebraic closure of K_ν.
> Our notion of convergence, unless otherwise specified, refers to C_ν."

Theorem 1 (p. 78) and **Theorem 3** (p. 79 — the exact result AF consume) are stated for
"a power series with algebraic coefficients in C_ν converging in a neighborhood of the origin in C_ν^n",
points "tending to zero in K_ν^n", with the height condition ĥ(x_h) = O(−log(max_i |x_hi|_ν)).
The place ν is arbitrary. The paper even runs a 2-adic instance explicitly (p. 78, on y² = 1 + 2^m + 6^n:
"one takes either the infinite absolute value or the 2-adic one as the case may be"). Their abstract states
the Masser connection in so many words: "we shall prove an analogue of a theorem of Masser, important in
Mahler's method for transcendence."

**Consequences.**
1. The vanishing supply of the transposed chain — the ONLY deep Diophantine input of the whole
   Thm 2.1/Cor 2.2 chain — is **already in print at v = 2**. The route page's import section priced the
   arithmetic legs as "place-free or algebraic" and the analytic leg as "standard C₂ analogue" but did not
   record that the vanishing theorem, the deepest leg, needs no transposition at all. This is strictly
   better than the route's stated expectation.
2. AF's derivation `CZ05 Thm 3 ⇒ thm:lemmedezero ⇒ (C)` re-checks CZ05's hypotheses from conditions
   (a),(b): at ν = 2 these read (i) S-unit points — the corridor points are {2,3}-units, trivially true;
   (ii) T_kα → 0 in C₂ — see Finding 6; (iii) log H = O(−log‖·‖₂) — heights grow like ρ^k (place-free) and
   −log‖T_kα‖₂ grows like ρ^k at the corridor point (primitivity of S), true. The rest of the derivation
   (II.5, II.8, II.9) is place-free.
3. Masser's 1982 theorem is thereby **subsumed, not transposed**: the 2-adic chain never needs a p-adic
   Masser print. The searched absence of one (II.3) is harmless.
4. Caveat kept honest: CZ05 **Proposition 3** (consumed only by the ramified-gauge branch I.14) sits on
   pp. 86–92, which the Numdam file did not serve; its at-ν form is implied by the paper's uniform ν-setup
   but is NOT primary-verified. Class: REVIEW-LEVEL (setup-implied). The consumable never touches it.
5. Ineffectivity flows in here and only here: the subspace theorem is qualitative. See Finding 7.

---

## FINDING 5 — Precedent ledger, corrected and completed

**(a) Adams 1966 — RECLASSIFIED (discharges the 20.13 fetch-debt D6, and corrects the route page).**
W. W. Adams, *Transcendental numbers in the p-adic domain*, Amer. J. Math. 88 (1966) 279–308.
Search-verified content (REVIEW-LEVEL; two independent search descriptions agree): a p-adic analogue of the
**Gelfond–Schneider** theory — transcendence of p-adic e^α and α^β via p-adic auxiliary-function machinery
(Columbia dissertation 1964, published AJM 1966). It is a foundational print that the AUXILIARY-FUNCTION
TRANSCENDENCE MACHINE (Siegel-lemma-style construction + ultrametric analytic bounds + Liouville) runs at a
p-adic place — the correct precedent class for Block I's estimates — but it is **NOT "the one-variable
p-adic Mahler method"** as the route page's import section currently says. The route line
"precedents: Adams (Amer. J. Math. 88 (1966), the one-variable p-adic Mahler method)" should be amended to
"Adams (p-adic Gelfond–Schneider — the p-adic auxiliary-function machine)". The 20.13 survey's own hedge
("[as recalled + name-confirmed; exact statement = fetch debt D6]") anticipated exactly this.

**(b) BDGP 1996 covers the p-adic case — CONFIRMED (REVIEW-LEVEL + corpus-standing).** Pellarin's survey
(PRIMARY-READ, arXiv:1005.1216v2, §2): "a similar conjecture was independently formulated by Manin, for
p-adic values of J at algebraic α's, as the series J also converges in all punctured p-adic unit disks,
for every prime p. **Manin's conjecture is proved in [8] as well**", [8] = Barré-Sirieix–Diaz–Gramain–
Philibert, Invent. Math. 124 (1996) 1–9. Consistent with the corpus's standing pin (20.13 survey, Gramain
annex pp. 85–88; the one_sidedness_wall_tate_curve lead's "BDGP transcendence PINNED... over Q₂"). The
Inventiones original itself remained behind Springer's wall this run: primary sighting of the K = C_p
clause in the paper's own theorem statement is still owed if the corpus wants tier-grade pinning.

**(c) The printed ultrametric Mahler machine exists — in characteristic p.** Pellarin's survey §3
(PRIMARY-READ) runs the full one-variable Mahler method over complete ultrametric fields in char p
(Fernandes's later theorems extend it), with the tell-tale ultrametric swap stated in print: "In
ultrametric analysis, **Newton polygons suffice to locate the absolute values of the zeroes** of Taylor
series" — i.e., the nonvanishing/identity-theorem leg is handled by Newton polygons, exactly the mechanism
a C₂ one-variable run would use. Precedent value: the entire analytic-leg swap set of Finding 3 is already
exercised in a printed Mahler-method context, just not over C₂.

**(d) Char-0 p-adic-place Mahler-values print: SEARCHED-ABSENCE.** Two targeted searches (transcript)
found none: Nishioka's LNM 1631 is archimedean; the new Lam paper (arXiv:2512.14077, Dec 2025 —
PRIMARY-READ abstract) is "p-adic" in its COEFFICIENTS (ν_p(n)-generated series), evaluated at algebraic
points of the complex unit disk; Pellarin/Fernandes are char p. So the 2-adic AF transposition, if
assembled, would be the FIRST char-0 p-adic-place Mahler-method print, one-variable cases included. This
raises its novelty value and slightly raises its write-up cost (no template to cite line-by-line; the
assembly must be self-contained).

**(e) Masser 1982 proof internals.** Not retrieved (Springer bot-wall); statement PRIMARY-READ via AF's
Theorem 3.4. Since Finding 4 subsumes its role, its internals are no longer load-bearing for the route.
Class for anything about its proof: MEMORY-RECALL.

---

## FINDING 6 — The consumable's minimal sub-chain (what the orbit-theta instrument actually needs)

For the route's rank-2 system (1, F), F(Tz) = F(z) − z^{v₀}, T = Sᵗ, S primitive with irreducible
non-cyclotomic characteristic polynomial, at the {2,3}-unit corridor point α (2 in the N-slot, 1/3 in the
W-slot, 1 elsewhere):

1. **r = 1** — the whole of §4's r ≥ 2 apparatus (Θ-line geometry, `lem:constructionK`'s orthogonality
   dance) degenerates: K = N, Θ trivial.
2. **Analytic gauge, explicitly** — Φ = [[1,0],[F,1]], B = I. The ramified branch I.14 and CZ05 Prop 3 are
   NOT consumed. Gap g1 vacuous.
3. **Γ = {1}** (B unipotent ⇒ eigenvalue 1 ⇒ torsion-free trivially): the exponential polynomials
   R_{Γ,1} ⊗ L{z} degenerate to **polynomials in k with coefficients in L{z}**. Condition (C) for the
   consumable is only: ψ(k,z) = Σ_j k^j g_j(z), g_j ∈ L{z}, not identically zero along N ⇒ ψ(k,T^kα) ≠ 0
   infinitely often. Supplied by CZ05-Thm-3-at-2 + AF's place-free t-induction + II.5.
4. **2-adic conditions (a),(b)**: (a) is place-free; (b) at ν = 2 reads |coordinate of T^kα|₂ =
   2^{−(N-part of the exponent column)} → 0 geometrically — true for ALL Perron schedules once S^k is
   positive (primitivity), with NO density constraint: the route's "2-adic bonus" is confirmed at the level
   of the actual lemma (II.1's cone argument on the valuation vector). The DIV*-shaped constraint is the
   ARCHIMEDEAN (b) only — consistent with the route's statement that archimedean AF-admissibility IS DIV*.
5. **T-independence**: place-free, designable (route's hypothesis-check section already argues it;
   obligation-level per instance).
6. **2-adic convergence of F at α**: terms 2^{N_k}3^{−W_k} have |·|₂ = 2^{−N_k} → 0; ultrametric
   convergence is free. (Archimedean convergence needed DIV* — the two places split exactly as the route
   card says.)
7. What remains owed is exactly the route's obligations (ii) (functional linear independence of 1, F₁, F₂
   over Q̄(z) — elementary exponent-set lacunarity, unwritten) and (iii) (per-family DIV*/H1-tending via
   L577(E)).

So the consumable's transposed chain = Block I minus I.14, with I.10/I.11 swapped per Finding 3, plus
II.4/II.5/II.6-at-ν=2/II.8/II.9 in degenerate form. Every link is printed or assembly.

---

## FINDING 7 — Demand–supply audit against the NEW CONSUMER (the saturation demand; honest verdict)

The escape-(ii) pricing wall (door record, saturation-demand obstruction) names the demand's true
instrument class: 2-adic digit-correlation input for 3^{−d}, or Lang-quality bounds (named only), never
L328's shape. The queue charge asks per lemma: would the transposed form output digit-correlation-grade
information (a measure/integrality statement for values 2-adically close to the toll residues' generating
data), or only qualitative transcendence?

**Per-lemma answer: NO lemma in the chain, taken alone, outputs digit-correlation information about
3^{−d} or about any per-block toll residue r_i.** (Individual verdicts in the tables above: the effective
legs I.8/I.10/I.11/I.12 are measure-compatible; the (C)-supply II.6 is subspace-ineffective; all others
carry no Diophantine output at all.) The chain's output currency is independence of MAHLER-FUNCTION VALUES.

**The assembled chain's currency, stated exactly.**
- Qualitative (what the printed-method transposition delivers as-is): 1, F₁(α), F₂(α) linearly independent
  over Q̄ in C₂ ⇒ ν(w) ∉ Q̄ ⊇ ν(w) ∉ Z_{≥0} for every admissible Perron schedule — TIF* on the S2 stratum
  through L601's telescope and the tape form. This is the ROUTE's rung, a ν-integrality-genre statement:
  the +1 enters as the inhomogeneous monomial −z^{v₀} (without it the system is diagonal, F ≡ constant on
  the relation level, and Cor 2.2's conclusion is empty — the lifting is nontrivial exactly on the
  off-diagonal column of the gauge Φ = [[1,0],[F,1]], which IS the +1's carrier). Sign-site discipline
  satisfied: telescope −1, Mersenne carry as the difference of the two orbit streams, inhomogeneity −z^{v₀},
  all per the route card.
- Measure-grade (what an EFFECTIVIZED transposition would deliver): the machine minus condition (C) is
  fully effective (Finding 2, Block I; no Siegel lemma is even used — I.8 is a valuation-kernel argument),
  and the printed precedent that this machine effectivizes is AF's own one-variable "aspects effectifs"
  paper (cited in 1809.04823's bibliography as AF2, "to appear"; REVIEW-LEVEL). An effective 2-adic version
  would output: v₂(a₀ + a₁F₁(α) + a₂F₂(α)) ≤ φ(h) for integer triples of height ≤ h — in particular
  v₂(ν(w) − m) ≤ φ(log m) — a genuine **2-adic digit-correlation statement about the telescope value**:
  through L604's seed-lift dictionary (H_i-residues are windows of the seed's digit stream), it bounds how
  long a word's implied digit constraints can stay consistent with any one integer. That is the same GENRE
  as the saturation demand but AGGREGATED over the whole word — it is upstream supply for the wall's named
  instrument class, not a per-block ρ_i bound.
- The **ρ = 1 corner specifically** (the (*) event with trivial approximant: v₂(3^d + 2^g − 1) ≥ g + d′):
  no object in the AF chain ever sees an individual block; the chain swallows the whole word into one value.
  A bridge from "2-adic measure for F(α)" to "corner exclusion at block i" is UNBUILT and I found no
  printed form of it. The parent's hypothesis that the transposition is "upstream supply for the ρ = 1
  corner" is therefore graded: supply for the corner's INSTRUMENT CLASS (2-adic digit-quality statements
  produced by printed-method mathematics — an existence proof that the class is reachable), not supply for
  the corner itself. Do-not-oversell honored: the route is a capped perimeter instrument (countable,
  measure-zero stratum — route card's own words), and this survey does not move the saturation demand.
- One unexplored quantitative crack, recorded without advocacy: the ineffectivity bottleneck is exactly
  II.6 (subspace). The QUANTITATIVE subspace theorem (Evertse–Schlickewei-type subspace COUNTING —
  MEMORY-RECALL class, verify before use) would give density-of-nonvanishing versions of CZ05 Thm 3,
  hence density-quantified (C), hence a measure with density-limited rate. Nobody has printed this
  composition (SEARCHED-ABSENCE at the level of my queries). It is the only visible route from this chain
  to per-rate digit-correlation output.

**Fence check.** This angle proposes no linear-forms instrument (fence 2 clean); its conclusions are
ν-integrality-genre and quantified against the TENDING horn through L577(E) per the route card (fence 1);
L605 is not treated as movement on realized orbits (fence 6); everything here is a lead, tier language only
where read from `math/lemmas.md` (fence 7).

---

## MAP-LEAD — the transposed-chain skeleton (for the front to adopt, rank, or grade dead)

Target: the route's import row — **2-adic AF lifting for regular singular systems** — landing TIF* on the
Perron stratum (S2) of the collapse complement. One link per entry; held links carry live tiers read from
`math/lemmas.md` this run; gaps named with owners. This extends the reach boundary; it is not the kill
(route card's own cap).

1. **[HELD — print, verified this run]** CZ05 Theorem 3 at ν = 2: vanishing at S-unit points tending to 0
   2-adically with height control, cosets conclusion. PRIMARY-READ (Numdam pp. 77–79; explicit 2-adic
   example p. 78). This is the chain's only deep Diophantine input and it needs no work.
2. **[GAP — assembly, theorem-sized; owner: a Mahler-literate prover agent]** The 2-adic machine: re-prove
   `thm: families` (r = 1, analytic gauge) over C₂ by the 2018 Section-6 proof with the three swaps of
   Finding 3(a) (Gauss-norm coefficient bound; ultrametric tail; ultrametric subtraction) and the place-free
   blocks I.1–I.9, I.11–I.13 verbatim. Every ingredient printed or elementary; no new mathematics expected;
   the write-up is the work. First checkpoint: the (A),(B)-at-2 and CZ05-hypothesis computations
   machine-verified on the route's x⁵ = x + 1 witness (its exact-integer evidence driver already exists on
   the route's evidence leg).
3. **[GAP — small lemma; owner: same agent; VACUOUS for the consumable]** g1: the 2-adic regular-singular
   gauge (LvdP criterion over C₂ by ultrametric majorants), needed only beyond unipotent/polynomial gauges.
   Alternative that dissolves it: transpose the 2020 relation-matrix architecture instead (Nullstellensatz
   core is place-free; Finding 1) — bigger read, no gauge anywhere, and the regular-singular hypothesis
   disappears from the final statement.
4. **[HELD — tier 0, proved]** L601 (the telescope) and the tape form (L687's iff), which convert
   "ν(w) ∉ Z_{≥0} for the designed schedule family" into TIF* currency — cited as consumed at live tiers on
   the route card (read this run: route `_index.md` status block).
5. **[GAP — route obligation (ii), elementary; owner: route]** Functional linear independence of 1, F₁, F₂
   over Q̄(z) (exponent-set lacunarity; two disjoint S-orbits). Unwritten; no obstacle sighted.
6. **[HELD — tier 1]** L577 (anchor-clearance reduction, TENDING-form H1 membership via (E)) — the horn
   discipline for the per-family claims; **[GAP — route obligation (iii); owner: route]** per-family
   DIV*/H1-tending re-proved off-class (the archimedean DIV* is where the density constraint lives;
   the 2-adic side is free per Finding 6.4).
7. **[CONSUMER]** Landing = TIF* on every admissible Perron schedule in the band — the first
   beyond-quasi-affine stratum by printed-method mathematics (route card's framing). Downstream of the
   L527 kill only through the route's own capped role; the saturation demand is NOT moved by this lead
   (Finding 7's grading).

Dead-branch record for the front: no failing lemma was found, so no kill-verdict on the import; the two
places a kill could still hide are (a) CZ05 Prop 3's at-ν form (unsighted; only the ramified branch cares)
and (b) a defect in the 2-adic gauge lemma for non-analytic gauges (g1) — both quarantined away from the
consumable.

---

## STRONGEST LEAD

**The 2-adic AF transposition has no failing lemma — its one deep Diophantine input is already printed at
the 2-adic place, and every archimedean-analytic step swaps for a strictly-easier ultrametric standard.**
Concretely: Corvaja–Zannier 2005 (Ann. ENS 38, 76–92) fix an ARBITRARY place ν of the number field, state
Theorem 3 — exactly the vanishing theorem AF's chain consumes — for C_ν-convergent series at S-unit points
tending to 0 in K_ν, and even run a 2-adic example (PRIMARY-READ, pp. 77–79); the rest of AF 1809.04823's
Thm 2.1/Cor 2.2 chain is place-free algebra/combinatorics (the LvdP index-gap fix is a Noetherian-ring
argument; the auxiliary function is a valuation-kernel construction with no Siegel lemma; Liouville and
heights are place-free) plus exactly three archimedean-analysis uses (Cauchy coefficient bound, geometric
tail, triangle subtraction) whose C₂ replacements are the Gauss-norm maximum principle and the ultrametric
inequality — two of the three get strictly sharper. The import that the route priced as "a 2-adic
transposition of the analytic lemma chain" is therefore assembly, not discovery — theorem-sized to WRITE,
method-complete to PROVE — and it would be the first char-0 p-adic-place Mahler-method print
(searched absence). What it buys is the route's capped rung (TIF* on the Perron stratum through L601 +
tape form + L577(E)), not the saturation demand: per-lemma, nothing in the chain sees an individual toll
block, and only an EFFECTIVIZED version (everything is effective except the subspace-fed vanishing; the
one visible crack there is a quantitative-subspace density version of CZ05, unprinted) would output
2-adic digit-correlation-grade measures — and those about the telescope value ν(w), not about 3^{−d}.

**To test it:** (1) commission the assembly at r = 1 / analytic gauge — the 2-adic `thm: families` — with
first checkpoint an exact-integer machine verification of the 2-adic admissibility inputs ((B)-at-2,
CZ05's S-unit/height hypotheses) on the route's existing x⁵ = x + 1 witness driver; (2) in parallel,
sight CZ05 Proposition 3 on pp. 86–92 (the Numdam file truncates at p. 85) to close the ramified-branch
caveat, and amend the route page's precedent line (Adams 1966 is p-adic Gelfond–Schneider, not p-adic
Mahler — fetch-debt D6 resolves AGAINST the recalled classification); (3) decide the target print: the
2018 regular-singular chain (audited here, smallest assembly) vs the 2020 relation-matrix successor
(PRIMARY-READ-SKIM: no gauge, no regular-singular hypothesis, Nullstellensatz core place-free —
strictly stronger landing for a bigger read).
