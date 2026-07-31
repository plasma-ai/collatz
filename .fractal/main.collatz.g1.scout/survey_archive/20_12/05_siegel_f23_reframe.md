# Survey 05 — the Siegel F_{2,3} reframe (licensed refine of siegel_numen_weld)

Deep survey agent, 20.12 fan-out. Angle: re-pose the siegel_numen_weld bridge
inside Siegel's own F_{2,3} frame (his convergence, his orientation), per the
20.11 grade's licensed refinement. Tier-0 language throughout: everything
below is a lead, never a claim of record. Tiers cited are read live from
`math/lemmas.md` at survey time: L601 tier 0, L577 tier 1, L578 tier 1,
L579 tier 1, L379 tier 1, L34 tier 1, L568 tier 0, L614 tier 0; L527 open.

Fetch trail (all obtained; nothing paraphrased from memory):

- arXiv:2412.02902 abs page — fetched (WebFetch).
- arXiv:2412.02902 full PDF (3.8 MB, 467 pp) — downloaded from
  arxiv.org/pdf/2412.02902, text-extracted with pdftotext; all dissertation
  quotes below are from that extraction, with page numbers as printed.
- arXiv:2007.15936 (the peer-reviewed Part I's arXiv copy) — downloaded and
  text-extracted the same way.
- arXiv:2601.17030 abs page — fetched.
- Semantic Scholar record for 2412.02902 — fetched (citationCount = 0).
- NOT fetched (not needed for this angle, recorded for honesty): the
  published Part II full text (Springer, DOI 10.1134/S2070046625020062;
  abs-level identification only); dissertation Theorem 5.2's proof
  (located at p. 336, multi-dimensional analogue — statement located,
  proof NOT transcribed; flagged below as unverified).

Seven exact-arithmetic probes were run (script reproduced in full in §6;
`Fraction`/int arithmetic only, no floats; all pass). The probes are this
survey's evidence; the experiment step should re-run them cold.

---

## 1. The source, retrieved (task 1)

### 1.1 Identity, provenance, validity status

- **Title/author.** "(p,q)-adic Analysis and the Collatz Conjecture", by
  **Maxwell Charles Siegel**. NOTE A LEDGER DISCREPANCY: the 20.11 graded
  ledger recorded the author as "Kieran Siegel" — the actual author of
  arXiv:2412.02902 is Maxwell Charles Siegel (abs page and title page). No
  person named Kieran Siegel appears anywhere in the source. The graded
  facts otherwise match this paper (numen chi_3: Z_2 -> Z_3, Theorem 2.7,
  the F_{2,3} frame), so this is a name-transcription error in the prior
  ledger, worth correcting at the front.
- **Form.** PhD dissertation (University of Southern California; the coda
  names Prof. Sheldon Kamienny as eventual co-advisor), 467 pages, 1 table.
  arXiv v1: 2024-12-03. Category math.GM (General Mathematics — the arXiv
  catch-all category; a fringe signal to note honestly, though the document
  is a committee-accepted PhD dissertation). MSC 11S80, 37P99, 46S10.
- **Publication trail (direct citation neighborhood).** The dissertation's
  content is published peer-reviewed by the same author as:
  - Part I: "The Collatz Conjecture & Non-Archimedean Spectral Theory —
    Part I — Arithmetic Dynamical Systems and Non-Archimedean Value
    Distribution Theory", p-Adic Numbers, Ultrametric Analysis and
    Applications 16(2):143–199 (2024); arXiv:2007.15936. Carries the numen
    construction, the Correspondence Principle, and (as its Theorem 3) the
    T_q specialization of dissertation Theorem 2.7.
  - Part II: same journal (2025), DOI 10.1134/S2070046625020062 — the
    (p,q)-adic Fourier analysis / Wiener Tauberian material.
  - arXiv:2601.17030 (Jan–Feb 2026), "The Hydra Map and Numen Formalisms
    for Collatz-Type Problems" — a technical manual generalizing to global
    fields.
- **Inbound citations.** Semantic Scholar shows **0 citations** for
  2412.02902 (fetched this survey). The visible citation neighborhood is
  the author's own series.
- **What it cites for F_{2,3}.** Nothing external: the frame formalism is
  the dissertation's own invention (Subsection 3.3.3; the author repeatedly
  calls it "my notion of frames", and a footnote records his own design
  revision of it). The analytic substrate it builds on is standard and
  cited: Schikhof (Ultrametric Calculus; 1967 dissertation "Non-Archimedean
  Harmonic Analysis"), the van der Put basis, and Monna–Springer
  integration theory.
- **Known errata.** None found in the source or its neighborhood. However:
  **this survey's probe P2/P5/P7 refutes Theorem 2.7 as stated** (and its
  published Part I twin, Theorem 3), by explicit exact-arithmetic
  counterexample — see §2. Filed as a refutation-candidate lead, tier-0
  language; the experiment step decides. Fringe-source discipline is
  therefore doubly binding: transcription facts below, never adopted
  conclusions — and the one conclusion the 20.11 grade hoped to consume is
  exactly the refuted one.

### 1.2 The map and the orientation conventions (transcription)

Shortened Collatz map (Definition 2.5, p. 38): `T_3(n) = n/2` (n even),
`(3n+1)/2` (n odd) — **exactly the corpus's shortcut map T**. Shortened
qx+1 maps `T_q` likewise (Definition 2.6). Branches (Definition 2.2):
`H_0(x) = x/2`, `H_1(x) = (3x+1)/2` for T_3. For the general p-Hydra map
(Definition 2.1) the branches are `H_j(x) = (a_j x + b_j)/d_j` with
co-primality (`gcd(a_j, d_j) = 1`) and one-sidedness (`H(N_0) ⊆ N_0`,
`H(−N_1) ⊆ −N_1`) required, and "integral" meaning
`(a_j n + b_j)/d_j ∈ Z ⟺ n ≡ j (mod p)` (Definition 2.1 III).

**Orientation (the load-bearing convention).** Definition 2.9 (p. 50):
for a string `j = (j_1, ..., j_n)` over {0,...,p−1}, the composition
sequence is

    H_j(x) := (H_{j_1} ∘ H_{j_2} ∘ ... ∘ H_{j_|j|})(x)

— **j_1 is the OUTERMOST (last-applied) branch**. Remark 2.4 (p. 50),
verbatim: "given any m, n ∈ N_1, there exists a unique j ∈ String(p) of
length m so that H^{∘m}(n) = H_j(n). Said j is the p-ity vector for the
first m iterates of n under H, **albeit written in reverse order**."
Strings are identified with (p-adic) integers by
`DigSum_p(j) = Σ j_k p^{k−1}` (Definition 2.10) — so the LOW digit of the
address is the LAST-applied branch. `Z'_p := Z_p \ N_0` (p. 12 of the
front matter), i.e. the p-adic integers with infinitely many nonzero
digits; for p = 2, infinitely many ones.

### 1.3 The numen chi_H and its domain (transcription)

- Definition 2.14 (p. 54): `χ_H(j) := H_j(0)` for finite strings; well-
  defined on strings-mod-trailing-zeros, hence a function `N_0 → Q`
  (Lemma 2.1) with `χ_H(0) = 0`.
- Lemma 2.3 (p. 57): χ_H is the unique rational-valued function on N_0
  with `χ_H(pn + j) = H_j(χ_H(n))` for all n ∈ N_0, j ∈ Z/pZ. For T_3:
  `χ_3(2n) = χ_3(n)/2`, `χ_3(2n+1) = (3χ_3(n)+1)/2`.
- **Lemma 2.4 ((p,q)-adic Characterization, p. 62), the convergence of
  record**: for H semi-basic fixing 0, the limit
  `χ_H(z) = (Z_{q_H}-lim)_{n→∞} χ_H([z]_{p^n})` exists for ALL z ∈ Z_p and
  defines `χ_H : Z_p → Z_{q_H}`; it satisfies
  `χ_H(pz + j) = (a_j χ_H(z) + b_j)/d_j` on all of Z_p; and it is the
  unique such function satisfying the "rising-continuity" condition
  `f(z) = lim f([z]_{p^n})` (q_H-adically). The proof's engine is the
  series form (2.103):
  `lim χ_H([z]_{p^n}) = Σ_{m≥1} (b_{j_m}/d_{j_m}) · M_H(j_{m−1})` with
  `M_H(j) = Π a_{j_ℓ}/d_{j_ℓ}` (so for T_3, `M(j) = 3^{#1(j)}/2^{|j|}` —
  order-independent), and Proposition 2.12:
  `|M_H(j)|_{q_H} ≤ q_H^{−#(nonzero entries of j)}`, so the series
  converges in Z_{q_H} exactly because the truncations of a FIXED z ∈ Z'_p
  accumulate nonzero digits. At z ∈ N_0 the truncations stabilize
  (finitely many digits) and χ_H(z) ∈ Q. For T_3: `χ_3 : Z_2 → Z_3`,
  q_H = 3. This ordinary reading needs NO frame.
- The F-series / explicit formula, where the frame IS load-bearing
  (equation (4.185), p. 278):

      χ_3(z)  =^{F_{2,3}}  −1/2 + (1/4) Σ_{k≥0} 3^{#1([z]_{2^k})} / 2^k ,  ∀z ∈ Z_2

  with the `F_{2,3}` over the equality meaning frame-convergence (§1.4).
  At z ∈ N_0 this series converges in C (archimedean geometric tail,
  closed form (4.186)) and is 3-adically DIVERGENT (terms eventually have
  constant 3-adic size 3^{−#1(z)}); at z ∈ Z'_2 it converges in C_3 and
  archimedean-diverges when the ones-density exceeds 1/log2(3). **This
  reconciles the 20.11 probe exactly**: "chi_3 truncations at integer z
  are NOT 3-adically Cauchy" is a true statement about the F-series
  (Fourier) presentation, and the frame is precisely the bookkeeping that
  makes (4.185) meaningful at every point. Probe P1 verified (4.185)'s
  closed form against the recursion at z = 1..40 exactly.

### 1.4 The frame F_{2,3} (transcription)

Definition 3.42 (Frames, p. 186): a p-adic quasi-integrability frame F is
(I) a non-empty domain `U_F ⊆ Z_p`, and (II) for every z ∈ U_F a
topological field `K_z ⊇ Q`, discrete or metrically-complete-valued.
Definition 3.43: the image `I(F) = ∪ K_z`; compatible functions
`C(F) = {χ : U_F → I(F), χ(z) ∈ K_z}`. Definition 3.44: singularities
`Z_p \ U_F`; τ-convergence domains `U_τ(F)`; "proper" frames use no
p-adic K_z. Definition 3.46 (F-convergence): `χ_n → χ` over F iff for
each z ∈ U_F, `χ_n(z) → χ(z)` **in the topology of K_z** (pointwise;
world-hopping per point).

**Definition 3.45 (p. 187), the standard frame — the only frame used in
the dissertation, verbatim**: "The standard ((p,q)-adic) frame, denoted
F_{p,q}, is the frame for which the topology of C is associated to N_0
and the topology of C_q is associated to Z'_p." So F_{2,3}: archimedean
convergence demanded exactly on the terminating-tape addresses N_0,
3-adic convergence exactly on the infinite-tape addresses Z'_2.

Frame's role for χ_H: Chapter 4 proves χ_H is quasi-integrable with
respect to F_{p,q_H} and its F-series/Fourier representations (4.137),
(4.185) converge in the standard frame ("the topology of C when z ∈ N_0,
and the topology of C_{q_H} when z ∈ Z'_p", p. 259 of the extraction).
The Tauberian Spectral Theorem (pp. 277–278) then characterizes: for
x ∈ Z\{0}, translates of `χ̂_H − x·1_0` fail to be dense in
`c_0(Ẑ_p, C_q)` iff some z_0 ∈ Z'_p has χ_H(z_0) = x — with the periodic
case handled by Correspondence Principle Version 4 and **the divergent
case handled by Theorem 2.7**. So Theorem 2.7 is a load-bearing wall of
the dissertation's headline spectral criterion.

### 1.5 The Correspondence Principle and Theorem 2.7 (transcription)

Machinery: `B_p(n) := n/(1 − p^{λ_p(n)})` (Definition 2.17, p. 64) — the
p-adic integer whose digits repeat n's digits forever; Lemma 2.5:
`χ_H(B_p(n)) = χ_H(n)/(1 − M_H(n))` (q_H-adic geometric series).
"Proper" (Definition 2.18, p. 66): `|H_j(z)|_p > 1` whenever `[z]_p ≠ j`
(wrong-branch applications escape Z_p); Lemma 2.6: for semi-basic H with
p prime, proper ⟺ integral. Qualitative terms (Definition 2.16, p. 60):
semi-simple (`gcd(a_j, d_k) = 1` for all j,k), non-degenerate (`a_j ≠ 1`
for all j ≠ 0), monogenic (`gcd({a_j : a_j ≠ 1}) ≥ 2`, q_H := its
smallest prime divisor), **semi-basic := semi-simple + non-degenerate +
monogenic**; contracting := `a_0/d_0 < 1`.

- Theorem 2.6 / Corollaries 2.1–2.3 (pp. 69–75), the periodic-point CP.
  Corollary 2.3 (Ver. 4), verbatim statement: "Let H be an integral
  semi-basic p-Hydra map. Then, the set of all non-zero periodic points
  of H in Z is equal to `Z ∩ χ_H(Q ∩ Z'_p)`." Its proof (transcribed and
  checked this survey) is careful and, to this reader, sound: propriety
  is used to upgrade `H_j`-fixedness to genuine `H^{∘|j|}`-periodicity.
  Note the logical shape: it guarantees every nonzero periodic point HAS
  a rational address; it does NOT assert every address of a periodic
  point is rational.
- Proposition 2.17 (p. 75): for semi-basic H with `|H_j(0)|_{q_H} = 1`
  for all j ∈ {1,...,p−1}: `χ_H(z) ≠ 0` for z ∈ Z_p\Q. (Checked: sound.)
- **Theorem 2.7 (p. 76), verbatim, every hypothesis**:

  > **Theorem 2.7.** Let H be a proper, integral, contracting, semi-basic
  > p-Hydra map fixing 0 so that |H_j(0)|_{q_H} = 1 for all
  > j ∈ {1, . . . , p − 1}.
  > Let z ∈ Z_p\Q be such that χ_H(z) ∈ Z. Then χ_H(z) belongs to a
  > divergent trajectory of H.

  T_3 satisfies every hypothesis (p = 2 prime; a = (1,3), b = (0,1),
  d = (2,2); integral; hence proper by Lemma 2.6; contracting a_0/d_0 =
  1/2; semi-basic with q_H = 3; fixes 0; H_1(0) = 1/2 with |1/2|_3 = 1).
- The proof's key step, verbatim (p. 76): after reducing to
  `H^{∘n}(χ_H(z)) = χ_H(y)` a periodic point, with `y = m + p^{λ_p(m)}z`:
  "Since H is proper, we can apply Version 4 of Correspondence Principle
  (Corollary 2.3). **This tells us y is an element of Q ∩ Z'_p.**"
- Conjecture 2.7 (p. 77): the converse ("x divergent iff some z ∈ Z_p\Q
  has χ_H(z) = x ∈ Z") — open; the author: "I have yet to find
  constructive method of producing a z ∈ Z_p\Q for which χ_H(z) is in Z."
  Conjecture 2.8 (p. 77): for odd primes q, such z exists iff q = 3.
- The coda (p. 437) names Theorem 2.7 (and its multi-dimensional twin
  Theorem 5.2, p. 336 — located, proof not transcribed) as one of the two
  biggest surprises of the dissertation, discovered February–March 2022
  during final editing.
- The published Part I (2024) carries the same result as **Theorem 3**
  with the same proof, whose key sentence is even more explicit: "If it
  were [a periodic point], then, as a non-zero periodic point of H in Z,
  **Corollary 2 would guarantee that z ∈ Q ∩ Z'_2**, which is impossible:
  z is irrational!" — and additionally Remark 20 with equation (2.64)
  `Z ∩ χ_q(Z_2) = Per_Z(H) ∪ D, D ⊆ Div_Z(H)`, Proposition 17 (the
  backward-orbit "conveyor belt", §3 below), and Conjecture 7 ("x ∈ Z is
  a divergent point of T_q iff x is a branch point of χ_q, i.e.
  |χ_q^{−1}({x})| ≥ 2"). Part I also states plainly (p. 47): "While the
  restriction of χ_q to N_0 is easily shown to be injective, χ_q need not
  always be injective."

---

## 2. Finding A (validity): Theorem 2.7 is refuted as stated — lead, with exact probe

**Idea.** The proof step quoted above uses Corollary 2.3 as if it said
"every address of a periodic point is rational". Corollary 2.3 only says
"some rational address exists". χ_H is far from injective on Z'_2, and the
gap is fatal: the theorem itself is false, not merely under-proved.

**The counterexample construction (probe P2, exact, all-pass).** Run the
backward tree of the PERIODIC point 1 of T_3 (cycle {1,2}): from y, the
even pre-image 2y always exists (branch digit 0); the odd pre-image
(2y−1)/3 exists iff y ≡ 2 (mod 3) (digit 1). Choose odd pre-images with
strictly growing gaps between accepted ones (and results coprime to 3).
This produces an infinite honest backward T_3-chain 1 ← x_1 ← x_2 ← ...
whose itinerary digit stream j_1 j_2 j_3 ... (LSB-first, exactly Siegel's
address convention — the low digit is the last-applied branch) has
infinitely many ones with strictly increasing gaps, hence is NOT
eventually periodic: the address z := Σ j_k 2^{k−1} ∈ Z_2\Q. The exact
affine identity `H_{j_1...j_m}(t) = M_m t + χ_3([z]_{2^m})` gives

    1 − χ_3([z]_{2^m}) = M_m · x_m ,   M_m = 3^{#1(prefix)}/2^m ,

so `v_3(1 − χ_3([z]_{2^m})) = #1(prefix_m) + v_3(x_m) = #1(prefix_m) → ∞`
monotonically: **χ_3(z) = 1 in Z_3, by Siegel's own rising limit (Lemma
2.4), at an irrational address z.** Theorem 2.7's conclusion would force
1 to belong to a divergent trajectory of T_3; 1 is periodic. Probe P2
verifies the valuation identity exactly at depths m = 50…2000 (values
6, 13, 22, 31, 43, all equal to the ones-count as predicted).

**Instances and collateral (probes P5, P7, all exact).**

- x = 5 (strictly pre-periodic: 5 → 8 → 4 → 2 → 1): same construction,
  `v_3(χ_3([z]_{2^m}) − 5) = #1(prefix) = 44` at m = 2000. This also
  refutes Part I's Remark 20 / (2.64) ("χ_q(Z_2) contains no strictly
  pre-periodic points").
- Also refuted as stated: Part I Theorem 3 (same statement), Part I
  Proposition 17(II) (inherits), Part I Conjecture 7's "branch point ⟹
  divergent" direction (1 is a branch point: address −2/3 and the P2
  address both map to 1), and dissertation Conjecture 2.8's "iff q = 3"
  (probe P7: for T_5, the same construction at the periodic point 1 of
  the {1,3,8,4,2} cycle gives `v_5(χ_5([z]_{2^{1200}}) − 1) = 25` and
  growing, so irrational-address integer values exist for q = 5 too).
- The general shape (derivable from the same identity, not probed
  exhaustively): every integer x ≢ 0 (mod 3) admits uncountably many
  infinite backward T_3-chains with infinitely many odd steps (from any
  y ≢ 0 mod 3 an odd-branch opportunity recurs within two doublings, and
  candidate results walk through residues mod 3, so a coprime-to-3 odd
  pre-image recurs within three opportunities); each such chain's
  itinerary address z has χ_3(z) = x, and all but countably many are
  irrational. So `Z ∩ χ_3(Z_2\Q) ⊇ {x ∈ Z : 3 ∤ x}`: **integrality of
  χ_3 at irrational addresses is dynamics-blind** — it detects membership
  in the backward tree, i.e. essentially only 3-coprimality, and carries
  no divergence information whatsoever. (Conversely multiples of 3 have
  only the doubling backward tail, whose address is a non-negative
  integer; consistent with Part I's Proposition 15 that 0 is the only
  z with χ_q(z) = 0.)

**Why this matters for the assigned angle.** The 20.11 standing fact —
"Theorem 2.7: the only print located that reads integrality of a
word-indexed non-archimedean carry object against divergence" — is
withdrawn at the source: the print does not read integrality against
divergence; as stated it is false, and the corrected content of its
neighborhood (Corollary 2.3 + the backward-tree analysis) reads
integrality-at-irrational-addresses against BACKWARD-TREE membership
only. There is no instrument to import on the ordinary reading, and
none on the F_{2,3} reading either, because the failure is not a
convergence/topology issue — the F-series and the rising limit agree
here — but a quantifier issue (some-address vs every-address) in the
dynamics.

**Lens answer for this lead.** Sign-site: the counterexample runs through
`|H_1(0)|_3 = |1/2|_3 = 1` — the +1 of 3x+1 is exactly what makes the odd
backward branch (2y−1)/3 available on one residue class mod 3 and makes
M_m the only 3-adically small factor; the pinch that fails is between
`#1(prefix) → ∞` (3-adic smallness) and the boundedness of the backward
chain values (archimedean side never consulted — which is WHY the theorem
could not distinguish periodic from divergent). Ghost/twin scoping: not
applicable (this lead is about the source's validity, not about T-orbits).

**What would test it.** Independent cold re-run of probes P2/P5/P7 (§6);
optional: a referee-grade write-up of the flaw (one paragraph: Corollary
2.3 gives existence, the proof needs uniqueness/injectivity, Part I p. 47
itself concedes non-injectivity). Reopening condition for the ordinary
weld: a REPAIRED CPDP whose hypotheses exclude backward-tree addresses —
the repair would have to constrain z by forward data (e.g. "z is the
(3.18)-ansatz address of a non-degenerate backward orbit that is itself
divergent"), which is circular on its face; no non-circular repair shape
is visible from the source's own machinery.

---

## 3. Finding B (task 2): the embed question, answered in his coordinates

**The question.** Does the G1 anchor stream — pd-anchor states of a
divergent H1 orbit with carry/clearance data (m_r, d_r, the Mersenne carry
2^g − 1) — embed into χ_3's domain under Siegel's own convergence and
orientation?

**Answer: three-layered no/yes, all parts exact.**

### 3.1 As a stream of domain points: NO — the orientation obstruction, now exact

Siegel's addresses are backward itineraries. His own Part I Proposition 17
(p. 45–46) says it outright: for z_0 ∈ Z_2\Q with x_0 = χ_q(z_0) ∈ Z, the
digits of z_0 are the parities of a specific BACKWARD orbit of x_0, and
forward application of T_q is the left-shift-and-prepend
`z ↦ 2z + [parity]` ("a sort of conveyor belt"). A forward orbit therefore
moves its address by prepending at the LOW end: the address of x_n
relative to a chosen seed-past z is `y_n = (ω_{n−1}, ..., ω_0)-prefix +
2^n z`; the truncations of the y_n at any fixed depth keep changing
(y_{n+1} = 2y_n + ω_n), so the sequence {y_n} has no 2-adic limit and is
the truncation sequence of NO fixed z. Siegel's rising convergence (Lemma
2.4) applies only to the truncations of a fixed z. Hence: **the anchor
stream, as forward data, is carried by no point and no convergent
sequence of points of his domain.** A divergent forward orbit supplies an
infinite future and no infinite past; his domain parametrizes infinite
pasts. This is the 20.11 probe's "orientation/domain bridge" made
structural — and it quantifies the 0/19: reading the pd anchor stream
through fixed-address truncations in the first orientation must track
0 of N anchors, because the anchor states live on the VALUE side (Z_3
codomain), not the address side, and the running address never converges.

### 3.2 At finite level: YES, trivially — and it is exactly the corpus carry (dictionary, verified)

Exact identity (probe P3, 200 prefixes × 4 seeds, 0 mismatches): for any
integer seed n with parity word w = (ω_0, ω_1, ...) and corpus cylinder
data (L601 card vocabulary, tier 0 row): C_N the cylinder carry,
P_N = 3^{O_N}/2^N, x_N = T^N(n),

    χ_3( DigSum(reversed N-prefix of w) )  =  C_N / 2^N  =  x_N − P_N · n .

Derivation: Siegel's M_H is order-independent (3^{#ones}/2^length), and
his series (2.103) at the reversed prefix re-indexes term-by-term to the
corpus's `C_N = Σ_{k<N} 3^{O_N − O_{k+1}} ω_k 2^k`. So **Siegel's numen at
reversed forward-prefixes IS the corpus carry object** — the "word-indexed
non-archimedean carry object" of the 20.11 grade is, at every finite
level, a re-labeling of data the corpus already owns as L601's C_N (tier
0) — no new leverage, and the corpus's working fence on the correlation
route ("the deposit series converges only in Q_2 — 3-adic tail readings
are illegal") is exactly Siegel's own convergence discipline: the reversed
prefixes wander 2-adically (rev_{N+1} = ω_N + 2·rev_N), so his 3-adic
limit never applies to the carry stream. The two formalisms agree about
where the wall is.

### 3.3 At infinite level: YES, at ONE canonical point — the mirror seed (new object, verified)

The corpus tape address read in the CORPUS's own orientation,
`z_w := Σ_k ω_k 2^k`, IS a legitimate point of Siegel's domain, and for
every word with infinitely many odd steps (every DIV* ∧ H1 word; H1 words
have infinitely many ones) it lies in Z'_2 — the frame's 3-adic
convergence domain. Siegel's rising limit then attaches to the word a
canonical 3-adic integer, the **mirror seed**

    μ(w) := χ_3(z_w)  =  Σ_{k≥0} ω_k 3^{O_k} / 2^{k+1}   (3-adically convergent),

positional in L601's sense (a function of the word alone). Its shift law,
from Siegel's functional equation: `μ(σ^r w) =: μ_r` satisfies
`μ_r = H_{ω_r}(μ_{r+1})` — the mirror stream runs the SAME word through
the Collatz branches BACKWARD while the orbit runs forward. Two exact
consequences, both machine-verified:

- **The mirror depth law (probe P4).** In the shifted coordinate
  `v = μ + 1`: odd steps give `μ_r + 1 = (3/2)(μ_{r+1} + 1)` exactly, so
  at an anchor r opening a run of length d_r,
  `v_3(μ_r + 1) = d_r + v_3(μ'_r + 2)` where μ'_r is the mirror seed just
  past the run's closing even step; in particular **v_3(μ_r + 1) ≥ d_r at
  every anchor** (12/12 anchors of seed 27's word, equality at 10, surplus
  1 at 2; exact cycle values: μ = 2 for seed 1's word — the cycle partner
  — and μ = −10 for the {−5,−7,−10} cycle word).
- **The run bi-invariance (probe P6).** Along odd runs,
  `u := x + 1` multiplies by 3/2 exactly (the corpus's odd-clock) while
  `v := μ + 1` multiplies by 2/3 exactly: both `v_2(uv)` and `v_3(uv)` are
  invariant across a run; even steps break the invariance with exact,
  computable defects (u-side: the corpus's even step; v-side:
  `v ↦ 2v − 1`). The even step is where the Mersenne carry lands — the
  same sign-site as LAW C's 3-adic reset on the route card.

**Completion-pair reading (the lens's native shape).** The correlation
route card states the H1 demand as: eventually-always accumulation of the
orbit at the T-fixed point −1 in Z_2 along pd times with radii 2^{−D_r}
(the (ν_∞, ν) pinch). The mirror seed adds the missing non-archimedean
partner FOR FREE: under H1, along the same pd anchors,

    x_r → −1 in Z_2 (radius 2^{−d_r})    AND    μ_r → −1 in Z_3 (radius 3^{−d_r}),

the second being a one-line theorem from the functional equations (never
a conjecture, never Theorem 2.7). The −1 is the fixed point of H_1 in
both completions — the +1 of 3x+1 is the inhomogeneity that creates it;
`|H_1(0)|_3 = 1` (the dead theorem's live hypothesis) is exactly what
makes H_1 a 3-adic isometry-with-contraction-at-−1
(`|H_1(x) + 1|_3 = (1/3)|x + 1|_3`). **Sign-site named**: the +1 enters
this pinch as the additive constant of H_1, i.e. the b_1 = 1 intercept
in Siegel's series = the ω_k 2^k carry injection in ν's series (L601) —
one sign, two completions.

**The frame dictionary (reformulation lead).** F_{2,3}'s two-topology
split (C on N_0, C_3 on Z'_2) is EXACTLY L601's integrality split:
ν(w) ∈ Z_{≥0} iff the tape terminates iff the seed's address lies in the
frame's archimedean domain. TIF* in frame language: *on DIV* ∧ H1 words,
the 2-adic seed never lies in the archimedean convergence domain of the
standard (2,3)-adic frame.* Implication direction: EQUIVALENT (a pure
renaming; bridge obligation zero). Value: vocabulary only — but it
certifies that the "F_{2,3} frame" the 20.11 grade found load-bearing is
not foreign technology: the corpus's completion-pair lens and Siegel's
frame are the same discipline, independently invented.

**Answer to "identify the exact object that would carry the anchor
stream".** In his paper: (i) the codomain Z_3 carries the anchor VALUES
(LAW B's forced residue `2^g x ≡ −1 mod 3^d` — cited as ground from the
route card — is a codomain-side statement); (ii) the reversed-prefix
numen values carry the corpus carry stream C_N/2^N (§3.2, finite level,
no limit exists in his frame — and none should); (iii) the single domain
point z_w carries the whole word, with his 3-adic limit attaching μ(w)
(§3.3). There is no fourth object: a Siegel-convergent domain-sequence
tracking the anchors does not exist (§3.1). The embed question is thereby
DECIDED, not merely probed: no for the stream-as-domain-points, yes for
the stream-as-values and for the word-as-one-point.

---

## 4. Finding C (task 3): the bridge, priced — the two-limit pinch design

**The prize shape (from the brief).** A 3-adic integrality/depth
statement on the anchor stream composing with the 2-adic tape address
(L601) into a two-completion pinch.

**What already exists, no bridge needed (tier-0 lead, one-line proofs).**
The mirror depth law: H1 (TENDING horn, via L577(E) tier 1 exactly as the
route card consumes it) forces `v_3(μ_r + 1) ≥ d_r → ∞` along pd anchors.
Joint form: under H1 the pair `(x_r, μ_r)` accumulates at `(−1, −1)` in
`Z_2 × Z_3` along pd times. FENCE 1 answer: stated on the TENDING horn;
the merely-unbounded variant would overlap H2 and is not used.

**Ghost scoping (mandatory).** The L34 ghost (tier 1) has constant
itinerary 1^∞; the all-ones word's mirror seed is the H_1-fixed point:
μ = −1 exactly, `v_3(μ + 1) = ∞`. **The ghost saturates the mirror depth
law.** So any instrument built from μ's size/depth alone is
ghost-admitting and pre-killed; μ can only ever be the Z_3 LEG of a pinch
whose other leg consumes integrality of ν(w) — which is precisely the
one live on-tree instrument family (the owning front's 3.14 finding).
μ inherits ghost-immunity only through the ν-leg. Twin scoping: the
mirror construction transfers verbatim to 3n−1 (replace b_1 = 1 by −1;
the twin's mirror fixed point is +1, L568's (tier 0) twin dictionary
shape); divergence-only conclusions built on μ die on the ghost, not on
the twin's cycles.

**What must be proved (the bridge obligation, priced).** An exact
coupling law between the two rising limits of the SAME address:
ν(w) ∈ Z_2 (the corpus/Bernstein Φ, past-facing, = the seed) and
μ(w) ∈ Z_3 (Siegel, future-facing), valid on integer-seeded words —
sharp enough that the H1-forced 3-adic accumulation of μ at −1
contradicts the integer seed's 2-adic LOCK data. Known structural
facts to build on, all exact: the shift skew-pair
`ν_{k+1} = H_{ω_k}(ν_k)` (forward) vs `μ_{k+1} = H_{ω_k}^{−1}(μ_k)`
(backward); the run bi-invariance of `(x+1)(μ+1)` with even-step defects
at the Mersenne site (probe P6); on periodic words μ is an integer of the
same cycle (verified: the {1,2} word gives 2; the {−5,−7,−10} word gives
−10), so the coupling exists and is exact on the periodic stratum. The
obstruction: the transpose asymmetry — μ reads the future reversed, ν
reads the past forward — is the SAME asymmetry that broke Theorem 2.7
and the §3.1 embedding; the risk, stated plainly, is that no coupling
below the full problem exists. Price: exactly one exact correlation
theorem consuming the Mersenne carries and the infinite tail jointly —
the same one-theorem-deep price the correlation route card already
records for its lane; this lead adds a NEW currency (the μ-valuation)
in which to look for it, not a discount.

**Fence answers (binding).**

- FENCE 3 (free-zone-window): the mirror depth law is a word-side
  identity, not an upward-closed depth-demand region on (O, d), so
  window(P, M) does not apply to it directly; any EXCLUSION distilled
  from the (v_2, v_3) ledger must be run through the executable test
  before pricing, and no effective irrationality measure for log2(3) is
  priced against d_r/O_r anywhere in this design (the anchor_free_zone
  lead proves that face empty late; not touched).
- FENCE 4: nothing here is a leaf pose on
  leads/clearance_carry_digit_correlation; the residue law (LAW B) is
  cited as ground; the lane's obstruction record stands untouched. The
  μ-object is offered to the FRONT as survey material.
- FENCE 6: no type-(19) cut criteria, no score-ledger accounting, no
  L305-as-second-bound, no per-hop L328 pricing appear above.
- FENCE 7 (chart design law): the mirror depth law by itself is a
  universal inequality from H1 alone — therefore NOT a route and never
  to be priced as one; construction data must enter through the coupling
  law (the seed's digits, LAW D's composed congruences). This lead is an
  instrument COMPONENT for the residual lane, not a storage route.
- FENCE 5: arXiv:2101.12747 untouched (fringe caution only, per orders).
- FROZEN pages: cited nowhere as edit targets; nothing filed into math/.

**Implication directions (for the three reformulation-shaped pieces).**

1. Frame dictionary (F_{2,3} split = L601 split): EQUIVALENT; bridge
   zero; value = vocabulary + outside-print contact.
2. Reversed-prefix identity (numen = corpus carry): EQUIVALENT at every
   finite level; bridge zero; value = it retires the hope that Siegel's
   convergence adds anything at the carry stream (it cannot; his own
   discipline forbids the 3-adic tail reading there, agreeing with the
   route card's working fence).
3. Mirror-seed pinch (μ leg + ν leg): WEAKER-BUT-INFORMATIVE as it
   stands (the μ leg alone kills nothing — ghost-admitting; positional);
   becomes kill-shaped only with the coupling law, priced above.

---

## 5. Grade of the licensed refine (the survey's verdict, for the front)

- **The ordinary weld (import Theorem 2.7 / Part I Theorem 3 against
  L527): DEAD.** The instrument is refuted as stated at its source
  (§2, probes P2/P5/P7); nothing to consume. Reopening condition: (a) the
  experiment step finds the probe unsound (the probe is 300 lines of
  exact integer arithmetic; the mathematical content is one affine
  identity), or (b) a repaired CPDP appears whose hypotheses exclude
  backward-tree addresses non-circularly — no such repair shape is
  visible in the source's machinery, and the author's own Conjecture 7
  (branch-point characterization) is refuted by the same construction.
- **The re-posed bridge inside F_{2,3} (the licensed refine proper):
  ALIVE, but as a different object than the 20.11 grade imagined.** What
  survives Siegel's frame is not his divergence theorem but his
  COORDINATES: the frame split = L601's integrality split (dictionary),
  the numen-at-reversed-prefixes = the corpus carry (dictionary, exact),
  and the one genuinely new import — the mirror seed μ(w) with its
  anchor depth law, the canonical Z_3 companion of the corpus's Z_2 tape
  address, supplying the completion-pair pinch's non-archimedean second
  leg positionally and for free. Worth a node on the residual lane's
  perimeter IF the front wants the μ-currency probed; worth a note
  otherwise.
- **Ledger corrections owed at the front** (from §1.1, §2): author name
  ("Maxwell Charles Siegel", not "Kieran"); the standing fact "the only
  print that reads integrality against divergence" should be re-worded to
  "the only print CLAIMING to read ... — refuted as stated by survey
  probe" pending the experiment step's cold re-run.

## Map-lead sketch (for the front to adopt, rank, or grade dead)

Offered in map grammar; gap g-A is uninhabited and named honestly. This
sketch OVERLAPS the clearance_carry_digit_correlation lane's territory;
per the lane's rule (no leaf spawns), it is presented as survey material
for the route's steward, not as a pose.

1. [[g1_tower/L601_tape_infinitude_form/_index|L601]] (held, tier 0) — the
   statement of record: kill = TIF*, the single non-positional input is
   integrality of ν(w); the fight is at the 2-adic address.
2. [[g1_tower/L577_anchor_clearance_reduction/_index|L577]] (held, tier 1)
   — H1 ⟺ clearance → ∞ along pd anchors; supplies the TENDING-horn
   quantifier that the mirror law consumes (d_r → ∞ along pd times).
3. **Mirror-seed law** (this survey, tier 0, probe-verified): μ(w) =
   χ_3(z_w) ∈ Z_3 exists positionally on every H1 word; at every pd
   anchor `v_3(μ_r + 1) = d_r + v_3(μ'_r + 2) ≥ d_r`; under H1 the pair
   (x_r, μ_r) accumulates at (−1, −1) in Z_2 × Z_3. Ghost-admitting
   alone (L34 ghost saturates it, tier 1); ν-leg mandatory.
4. **Gap g-A (uninhabited; owner: the clearance_carry_digit_correlation
   route's steward if adopted):** the coupling law — an exact correlation
   on INTEGER-SEEDED words between the seed's 2-adic data (LOCK, LAW B/D
   congruences, cited as ground) and the mirror stream μ_r, sharp enough
   that v_3(μ_r + 1) ≥ d_r → ∞ is unpayable. Known exact germs: the run
   bi-invariance of (x+1)(μ+1) (probe P6); μ integer-of-the-same-cycle on
   the periodic stratum. Price: one theorem, the lane's standing price,
   in a new currency.
5. [[spine_potential/L527_g1_tower_kill/_index|L527]] (open) — closed via
   L601's iff if g-A lands: integer seed + H1 ⟹ ledger overdraft ⟹ no
   divergent H1 orbit on the tending horn.

## 6. Cheap-probe handoff (task 4): exact spec for the experiment step

**Conventions fixed by the source (use these, not the ordinary reading):**
truncation order = [z]_{2^n} of a FIXED address z (low digit = last-applied
branch, Remark 2.4's reverse order); convergence normalization = 3-adic on
Z'_2, archimedean on N_0 (Definition 3.45); value normalization: the numen
recursion χ(2n) = χ(n)/2, χ(2n+1) = (3χ(n)+1)/2, χ(0) = 0. All quantities
exact (Fraction/int); no floats anywhere.

**Probe A (decides Finding A).** Re-run the script below cold; then
re-implement independently (30 lines suffice: the backward chain, the
affine identity, the valuation). PASS = Theorem 2.7 refuted-as-stated
stands as a graded fact; FAIL = this survey's Finding A is withdrawn and
the ordinary weld re-opens for grading.

**Probe B (decides the μ-currency's worth on G1 data).** Inputs: (a) the
L614 saturation-ray schedule word (g_j = 1, d_{j+1} = ceil(3 d_j / 2)),
(b) the g = 1 escape template and record-margin word from L601's evidence,
(c) real integer seeds (e.g. 27, 703, 871, 63728127) — words to depth
N ≈ 3000. Quantities, per pd anchor r: `v_3(μ_r + 1)` vs d_r (expect
= d_r + s_r, s_r ≥ 0); the surplus stream s_r = v_3(μ'_r + 2); the ledger
`(v_2, v_3) of (x_r + 1)(μ_r + 1)` across even steps vs `v_3(2^{g_r} − 1)`
(LAW C's reset site); and the coupling scan: `μ_r mod 3^{d_r}` against
LAW B's forced `x_{r'} ≡ −2^{−g} mod 3^{d}` orbit residues — test for any
exact functional relation on integer seeds ABSENT from the abstract
templates. Outcomes: exact relation found only on integer seeds ⟹
mint-shaped coupling germ, hand to the correlation route's steward (gap
g-A inhabited); relation found on ALL words including templates ⟹
positional identity, no kill content, record as dictionary; no relation ⟹
μ is decoration, close the refine entirely (grade: the F_{2,3} reframe
worth its two dictionaries and nothing more).

**Probe C (optional, source hygiene).** Transcribe Theorem 5.2 (p. 336)
and check whether the multi-dimensional proof commits the same
Corollary-2.3-as-injectivity step (expected: yes; unverified here).

**The probe script (runs as-is, exits silently on pass, prints PASS
lines; every assertion is load-bearing):**

```python
#!/usr/bin/env python3
"""Exact-arithmetic probe of Siegel arXiv:2412.02902 objects vs corpus objects.

All arithmetic exact (Fraction / int). Probes:
  P1  chi_3 sanity: functional equations, F-series (4.185) at integers,
      Correspondence values chi_3(B_2(n)) = chi_3(n)/(1-M_3(n)).
  P2  THEOREM 2.7 COUNTEREXAMPLE CANDIDATE: an infinite backward itinerary z
      of the PERIODIC point 1 with infinitely many odd branches and a
      provably aperiodic digit stream; verify v_3(chi_3([z]_{2^m}) - 1) -> inf
      exactly (so chi_3(z) = 1 in Z_3 with z in Z_2\\Q, contradicting Thm 2.7's
      conclusion that chi_3(z) is divergent).
  P3  REVERSED-PREFIX IDENTITY: chi_3(DigSum(reversed N-prefix of word(n)))
      == C_N / 2^N == x_N - P_N * n  exactly (corpus cylinder carry).
  P4  MIRROR SEED mu_r = chi_3(z_{sigma^r w}) at forward-word addresses:
      3-adic depth law v_3(mu_r + 1) >= d_r at anchors (run starts), with
      surplus s_r = v_3(mu'_r + 2); exact cycle checks mu({1,2}-word) = 2,
      mu({-5,-7,-10}-word) = -10.
  P5  second refutation instance (x = 5, strictly pre-periodic).
  P6  odd-run bi-invariance of (x+1)(mu+1).
  P7  q = 5 instance refuting Conjecture 2.8's 'iff q = 3'.
"""
from fractions import Fraction

def H(j, x):
    return x / 2 if j == 0 else (3 * x + 1) / 2

def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def v3(fr):
    """3-adic valuation of a nonzero Fraction/int."""
    if isinstance(fr, int):
        num, den = fr, 1
    else:
        num, den = fr.numerator, fr.denominator
    assert num != 0
    v = 0
    while num % 3 == 0:
        num //= 3; v += 1
    while den % 3 == 0:
        den //= 3; v -= 1
    return v

def chi3_of_digits(digits_lsb_first):
    """chi_3 of the integer address with given binary digits (j_1 = LSB).
    Def 2.9/2.14: H_j = H_{j_1} o ... o H_{j_m} applied to 0, j_1 OUTERMOST.
    So fold from the last digit (innermost) back to the first."""
    v = Fraction(0)
    for j in reversed(digits_lsb_first):
        v = H(j, v)
    return v

def chi3_int(n):
    digs = []
    while n:
        digs.append(n & 1); n >>= 1
    return chi3_of_digits(digs)

# ---------- P1: sanity ----------
print("== P1 chi_3 sanity ==")
assert chi3_int(1) == Fraction(1, 2)
assert chi3_int(3) == Fraction(5, 4)
assert chi3_int(2) == Fraction(1, 4)          # Example 2.8
# functional equations chi(2n)=chi(n)/2, chi(2n+1)=(3chi(n)+1)/2 on 1..200
for n in range(1, 201):
    assert chi3_int(2 * n) == chi3_int(n) / 2
    assert chi3_int(2 * n + 1) == (3 * chi3_int(n) + 1) / 2
# F-series (4.185) summed in R at integer z (closed form 4.186 check) z=1..40
def ones(n): return bin(n).count("1")
def lam(n): return n.bit_length()
for z in range(1, 41):
    s = Fraction(-1, 2) + Fraction(1, 4) * sum(
        Fraction(3 ** ones(z % (1 << k)), 1 << k) for k in range(lam(z))) \
        + Fraction(1, 4) * Fraction(3 ** ones(z), 1 << (lam(z) - 1))  # tail sum_{k>=lam} 3^{#1(z)}/2^k
    assert s == chi3_int(z), (z, s, chi3_int(z))
# Correspondence values: chi_3(B_2(2)) = chi(2)/(1-M(2)) = (1/4)/(1-3/4) = 1
def M3_int(n): return Fraction(3 ** ones(n), 1 << lam(n))
assert chi3_int(2) / (1 - M3_int(2)) == 1
print("P1 PASS: functional eqs, F-series closed form, chi_3(B_2(2))=1")

# ---------- P2: Theorem 2.7 counterexample candidate ----------
print("== P2 Theorem 2.7 counterexample candidate ==")
# Backward chain from x0 = 1 (PERIODIC point of T_3).  Backward step from y:
#   even branch available always: y <- 2y            (digit 0)
#   odd  branch available iff y = 2 mod 3, target (2y-1)/3   (digit 1)
# Choice rule (aperiodic by design): accept an odd branch only when the gap
# (in digit index) since the previously accepted one is strictly larger than
# the previous accepted gap, and the result is not divisible by 3.  Gaps
# between ones then grow strictly -> the digit stream cannot be eventually
# periodic (an eventually periodic stream with infinitely many ones has
# bounded gaps between ones), and ones occur infinitely often.
digits = []      # itinerary j_1, j_2, ... (LSB-first address digits)
chain = [1]      # x_0=1, x_1, x_2, ... backward orbit
last_one = -1; need_gap = 1
y = 1
while len(digits) < 2000:
    i = len(digits)
    if y % 3 == 2:
        cand = (2 * y - 1) // 3
        assert (3 * cand + 1) // 2 == y  # honest odd pre-image
        if i - last_one > need_gap and cand % 3 != 0 and cand > 0:
            digits.append(1); y = cand; chain.append(y)
            need_gap = i - last_one; last_one = i
            continue
    digits.append(0); y = 2 * y; chain.append(y)
# verify the chain is honest: H_{j_k}(x_k) = x_{k-1} for all k
for k in range(1, len(chain)):
    assert H(digits[k - 1], Fraction(chain[k])) == chain[k - 1]
# ones count grows (infinitely many odd branches along the rule):
n_ones = sum(digits)
assert n_ones >= 30
# gaps between ones grow strictly -> aperiodic digit stream
one_pos = [i for i, d in enumerate(digits) if d == 1]
gaps = [b - a for a, b in zip(one_pos, one_pos[1:])]
assert all(g2 > g1 for g1, g2 in zip(gaps[len(gaps)//2:], gaps[len(gaps)//2+1:])), gaps
# THE POINT: v_3(chi_3(prefix) - 1) = #ones(prefix) + v_3(x_m)  -> infinity
print("  m   #ones(prefix)  v_3(chi_3([z]_2^m) - 1)")
prev = -1
for m in [50, 200, 500, 1000, 2000]:
    c = chi3_of_digits(digits[:m])
    val = v3(c - 1)
    exp = sum(digits[:m]) + (v3(chain[m]) if chain[m] % 3 == 0 else 0)
    print(f"  {m:5d}  {sum(digits[:m]):6d}        {val:6d}   (predicted {exp})")
    assert val == exp and val > prev
    prev = val
print("P2 PASS: chi_3 truncations at an aperiodic-by-construction backward")
print("         itinerary of the PERIODIC point 1 converge 3-adically to 1;")
print("         Theorem 2.7 as stated would force 1 to be divergent.")

# ---------- P3: reversed-prefix identity ----------
print("== P3 reversed-prefix identity chi_3(rev prefix) = C_N/2^N ==")
for seed in [27, 7, 703, 871]:
    x = seed; word = []
    for _ in range(220):
        word.append(x % 2); x = T(x)
    # corpus carry recursion C_{N+1} = 3^{w_N} C_N + w_N 2^N
    C = 0
    xs = seed
    for N in range(1, 201):
        C = (3 ** word[N - 1]) * C + word[N - 1] * (1 << (N - 1))
        xs = T(xs)
        O = sum(word[:N])
        lhs = chi3_of_digits(list(reversed(word[:N])))
        assert lhs == Fraction(C, 1 << N)
        assert Fraction(C, 1 << N) == xs - Fraction(3 ** O, 1 << N) * seed
print("P3 PASS: chi_3(reversed N-prefix address) == C_N/2^N == x_N - P_N*n")
print("         exactly, 200 prefixes x 4 seeds (27, 7, 703, 871)")

# ---------- P4: mirror seed depth law ----------
print("== P4 mirror seed mu_r and the 3-adic depth law ==")
def mu_trunc(word_tail):
    """chi_3 truncation at the forward-word address z = sum omega_k 2^k,
    via the (2.103)-derived series sum_k omega_k 3^{O_k} / 2^{k+1}.
    Truncation agrees with mu mod 3^{O_total}."""
    s = Fraction(0); O = 0
    for k, w in enumerate(word_tail):
        if w:
            s += Fraction(3 ** O, 1 << (k + 1))
            O += 1
    return s, O
# cycle checks: word of 1 = (1,0)^inf -> mu = 2 ; word of -5 = (1,1,0)^inf -> mu = -10
mtr, O = mu_trunc([1, 0] * 60)
assert v3(mtr - 2) >= O - 2 and O >= 60           # mu = 2
mtr, O = mu_trunc([1, 1, 0] * 40)
assert v3(mtr + 10) >= O - 2 and O >= 80          # mu = -10
# depth law on a real orbit: seed 27
seed = 27
x = seed; word = []
for _ in range(400):
    word.append(x % 2); x = T(x)
x = seed; states = []
for _ in range(400):
    states.append(x); x = T(x)
print("  r   d_r   v3(mu_r+1)   surplus")
r = 0; checked = 0
while r < 260 and checked < 12:
    if word[r] == 1 and (r == 0 or word[r - 1] == 0):
        d = 0
        while word[r + d] == 1:
            d += 1
        xr = states[r]; assert (xr + 1) % (1 << d) == 0 and (xr + 1) % (1 << (d + 1)) != 0
        mtr, O = mu_trunc(word[r:])
        vv = v3(mtr + 1)
        assert vv < O - 1, "truncation depth insufficient for exact v3"
        assert vv >= d, (r, d, vv)
        print(f"  {r:3d}  {d:3d}   {vv:6d}      {vv - d}")
        checked += 1
    r += 1
print("P4 PASS: v_3(mu_r + 1) >= d_r at every checked anchor (12 anchors, seed 27);")
print("         cycle values mu = 2 (seed-1 word) and mu = -10 (seed -5 word) exact")
print("ALL PROBES PASS")

# ---------- P5: second refutation instance (x = 5, strictly pre-periodic) ----------
print("== P5 second instance: chi_3(irrational z) = 5, a strictly PRE-PERIODIC point ==")
digits5 = []; chain5 = [5]; last_one = -1; need_gap = 1; y = 5
while len(digits5) < 2000:
    i = len(digits5)
    if y % 3 == 2:
        cand = (2 * y - 1) // 3
        if i - last_one > need_gap and cand % 3 != 0 and cand > 0:
            digits5.append(1); y = cand; chain5.append(y)
            need_gap = i - last_one; last_one = i
            continue
    digits5.append(0); y = 2 * y; chain5.append(y)
for k in range(1, len(chain5)):
    assert H(digits5[k - 1], Fraction(chain5[k])) == chain5[k - 1]
one_pos5 = [i for i, d in enumerate(digits5) if d == 1]
gaps5 = [b - a for a, b in zip(one_pos5, one_pos5[1:])]
assert all(g2 > g1 for g1, g2 in zip(gaps5, gaps5[1:]))
prev = -1
for m in [200, 1000, 2000]:
    val = v3(chi3_of_digits(digits5[:m]) - 5)
    assert val == sum(digits5[:m]) and val > prev; prev = val
print(f"P5 PASS: v_3(chi_3([z]_2^m) - 5) = #ones -> {prev} at m=2000; 5 is strictly")
print("         pre-periodic (5->8->4->2->1->2->1...), refuting also (2.64)/Remark 20")

# ---------- P6: odd-run bi-invariance of (x_r+1)(mu_r+1) ----------
print("== P6 odd-run bi-invariance of (x+1)(mu+1) ==")
seed = 27
x = seed; word = []; states = []
for _ in range(400):
    states.append(x); word.append(x % 2); x = T(x)
def mu_r(r, L=300):
    s, O = mu_trunc(word[r:r + L]); return s, O
checked = 0; r = 0
while r < 200 and checked < 8:
    if word[r] == 1 and (r == 0 or word[r - 1] == 0):
        d = 0
        while word[r + d] == 1: d += 1
        if d >= 2:
            m0, O0 = mu_r(r); m1, O1 = mu_r(r + 1)
            u0, v0 = states[r] + 1, m0 + 1
            u1, v1 = states[r + 1] + 1, m1 + 1
            assert u1 == Fraction(3 * u0, 2)
            diff = v1 - Fraction(2, 3) * v0
            assert diff == 0 or v3(diff) >= min(O0, O1) - 3, (r, diff)
            checked += 1
    r += 1
print("P6 PASS: along odd runs u -> (3/2)u exactly and v -> (2/3)v to full 3-adic")
print("         truncation depth (8 runs, seed 27): v_2(uv), v_3(uv) run-invariant")

# ---------- P7: Conjecture 2.8 instance (q = 5): chi_5(irrational z) = 1 ----------
print("== P7 q=5: chi_5(irrational z) = 1 (1 is periodic under T_5) ==")
def H5(j, x): return x / 2 if j == 0 else (5 * x + 1) / 2
def v5(fr):
    num, den = (fr, 1) if isinstance(fr, int) else (fr.numerator, fr.denominator)
    assert num != 0
    v = 0
    while num % 5 == 0: num //= 5; v += 1
    while den % 5 == 0: den //= 5; v -= 1
    return v
def chi5_of_digits(dd):
    v = Fraction(0)
    for j in reversed(dd): v = H5(j, v)
    return v
dig = []; ch = [1]; last_one = -1; need_gap = 1; y = 1
while len(dig) < 1200:
    i = len(dig)
    if (2 * y - 1) % 5 == 0:
        cand = (2 * y - 1) // 5
        if i - last_one > need_gap and cand % 5 != 0 and cand > 0:
            dig.append(1); y = cand; ch.append(y)
            need_gap = i - last_one; last_one = i
            continue
    dig.append(0); y = 2 * y; ch.append(y)
for k in range(1, len(ch)):
    assert H5(dig[k - 1], Fraction(ch[k])) == ch[k - 1]
op = [i for i, d in enumerate(dig) if d == 1]
gp = [b - a for a, b in zip(op, op[1:])]
assert all(g2 > g1 for g1, g2 in zip(gp, gp[1:])) and sum(dig) >= 20
val = v5(chi5_of_digits(dig) - 1)
assert val == sum(dig)
print(f"P7 PASS: v_5(chi_5([z]_2^1200) - 1) = #ones = {val}, gaps strictly grow;")
print("         T_5 cycle {1,3,8,4,2} contains 1, so Conjecture 2.8's 'iff q=3' fails")
```

Observed output this survey (verbatim key lines): P2 table
(m, #ones, v_3) = (50,6,6), (200,13,13), (500,22,22), (1000,31,31),
(2000,43,43); P4 anchor table for seed 27: (r,d_r,v_3,surplus) =
(0,2,2,0), (3,5,5,0), (9,1,1,0), (11,2,2,0), (14,3,3,0), (18,4,4,0),
(23,1,2,1), (26,3,3,0), (30,2,2,0), (33,6,7,1), (41,4,4,0), (48,1,1,0);
P5 final valuation 44; P7 valuation 25. All asserts passed.

---

## Strongest lead

**The mirror-seed pinch.** Siegel's numen, evaluated at the corpus's own
tape address z_w = Σ ω_k 2^k under his own F_{2,3} convergence (3-adic on
Z'_2), attaches to every DIV* ∧ H1 word a canonical, positional 3-adic
companion seed μ(w) = Σ ω_k 3^{O_k}/2^{k+1} ∈ Z_3 obeying the exact
anchor law v_3(μ_r + 1) = d_r + v_3(μ'_r + 2) ≥ d_r — so under H1 the
pair (x_r, μ_r) is forced into joint (Z_2 × Z_3) accumulation at
(−1, −1) along pd times: the completion-pair pinch's second
non-archimedean leg, obtained for free, with the +1 sign-site explicit
(the b_1 = 1 intercept of H_1, one sign read in two completions), ghost-
admitting alone (the L34 ghost saturates it at μ = −1) and therefore
composable only with the ν(w)-integrality leg — exactly the front's live
instrument family. Test: run handoff Probe B — compute μ_r exactly
(mod 3^K) on the L614 ray word, the g=1 escape template, and integer
seeds, and scan for an exact integer-seed-only coupling between
μ_r mod 3^{d_r} and the LAW B forced residues; a coupling found only on
integer seeds inhabits the correlation route's one-theorem gap in a new
currency, and no coupling closes the refine for good. (Second product of
the same survey, decided rather than testable: Theorem 2.7 — the weld's
original import — is refuted as stated by probes P2/P5/P7; the ordinary
reading is DEAD and the ledger's standing fact needs rewording.)
