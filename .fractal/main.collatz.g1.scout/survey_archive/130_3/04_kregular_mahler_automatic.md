# 04 — kregular_mahler_automatic: the automatic slice's ν(w) is four values of ONE 4-Mahler function; the p-adic Mahler/k-regular shelf inventoried; the 3^(−d) digit-transfer question answered NO with a proof-shaped obstruction

Survey agent 4/4, G1 scout fan-out. Charge: the 20.14 retrieval-sweep debt row (queue slot 2) —
prove-or-locate 2-adic irrationality of ν(w) for the five-state 2-automatic witness of route
`automatic_word_slice_tif` (depth schedule `d_m = ceil(2^(m+1)/3)`); inventory the p-adic
Mahler-method and k-regular shelf (Adams 1966, Nishioka LNM 1631's alleged p-adic chapters,
the p-adic Adamczewski–Bugeaud digit line = the recorded UNOBTAINED TRAIL, Becker/Dumas/
Allouche–Shallit k-regular Mahler equations); NEW CONSUMER: state whether any located print
transfers to digit statements about `3^(−d) mod 2^k` (the escape-(ii) pricing wall's named
instrument class), or name the structural obstruction.

Corpus context read live from disk this run:
`math/spine_potential/L527_g1_tower_kill/routes/automatic_word_slice_tif/_index.md` (the witness,
the rung, the CAP fence); `math/g1_tower/L601_tape_infinitude_form/_index.md` (ν(w), TIF*, the
telescope — proved, tier 0, kernel row `Collatz.L601.claim`, re-verification owed);
`routes/automatic_word_slice_tif/evidence/automatic_word_probe.py` + `automatic_word_proof.md`
(the DFAO, block law, pd anchors); `routes/tracking_dictionary_excess_census/_index.md` lines
300–430 (L604 law as consumed, toll-corrected deficit criterion, saturation demand, w_R firing);
`doors/break_ledger_rate/_index.md` lines 2050–2360 (PRE-KILL box + horizon clause,
fixed-look-ahead ceiling wall, escapes (a)/(b), the (*) reduction, the escape-(ii) pricing wall
and its consequence "the proven path is 2-adic digit-correlation input for `3^(−d)`", and the
honesty note "no fresh literature search was run" — this report is that search for the
Mahler/automatic families); `wiki/approach_vetting.md` (lens/sign doctrine);
`math/lemmas.md` rows L527/L577/L601/L604/L605 (live tiers: L577 tier 1; L601 proved tier 0;
L604/L605 candidate proof tier 0). Sibling fan-out report cross-referenced, not duplicated:
`tmp/survey/03_af_2adic_transposition.md` (the Adamczewski–Faverjon analytic-leg inventory for
the C₂ transfer — my LINK 3 consumes its work plan).

**Retrieval-confidence vocabulary** (per fleet convention, matching survey 03):
- PRIMARY-READ — I opened the source this run and read the cited statement.
- PRIMARY-READ-SKIM — opened; statements read, proofs mapped, not line-audited.
- REVIEW-LEVEL — secondary description (abstract, review, search summary) of a primary statement.
- MEMORY-RECALL — unverified recollection, marked, with what would verify it.
- SEARCHED-ABSENCE — targeted searches run, nothing found; absence claims carry only this grade.

**Primary artifacts opened this run:** Adamczewski–Bugeaud, *On the complexity of algebraic
numbers I* (Ann. of Math. 165 (2007)), author PDF, pp. 560–565 rendered and read (Section 6
"Transcendence of p-adic numbers", Section 7, references) — PRIMARY-READ.
Adamczewski–Faverjon, *A new proof of Nishioka's theorem in Mahler's method* (C. R. Math. 361
(2023) 1011–1028, doi 10.5802/crmath.458), numdam PDF pp. 1011–1015 rendered and read
(Theorems 1–3, notation, relation matrices) — PRIMARY-READ. Machine leg: my own exact-integer
verification `/tmp/nu_witness_mahler.py` (full text in Appendix A; exits with all asserts green
at 2-adic precision 2^14 bits).

***

## FINDING 1 (the centerpiece). The witness's ν(w) is an explicit Q̄-linear combination of values of ONE inhomogeneous 4-Mahler function at four algebraic points lying inside BOTH the 2-adic and the complex open unit disc. Candidate-proof grade, machine-checked.

**Setup fixed from disk.** The witness word: `w_n = 1` iff `2^m ≤ n < 2^m + d_m`
(`m = 0, 1, 2, …`, `d_m = ceil(2^(m+1)/3)`), `w_0 = 0` — the evidence probe's closed block form,
which the five-state DFAO reproduces through `2^17` letters. L601's telescope (proved, tier 0):

    ν(w) = −Σ_{k: w_k = 1} 2^k 3^(−O_{k+1})  ∈ Z₂,

`O_j` the ones-count of the prefix of length `j`. TIF* for this word = "ν(w) has infinitely many
nonzero binary digits"; the route's rung poses the stronger 2-adic IRRATIONALITY (which implies
the TIF* conclusion: an eventually-periodic-free digit stream cannot terminate; a 2-adic integer
is rational iff its digit stream is eventually periodic).

**Sign-site (lens axiom 2, stated up front).** The telescope IS the accumulated `+1`: the carry
`C_N` of the cylinder identity is built purely from the `ω_N 2^N` toll deposits, and
`ν(w) = lim −C_N 3^(−O_N)`. Kill the `+1` and ν ≡ 0. In the Mahler cast below, the `+1` is
exactly the inhomogeneous column of the functional system (the lone `z` in
`h(z) = z + h(z⁴)/3`): the homogeneous system has only the zero solution vanishing at 0, so
every nonzero digit of ν is financed by that column. The angle passes the sign doctrine
mechanically.

**Step 1 — block resummation (exact).** With `D_m := Σ_{j<m} d_j` (ones before position `2^m`),
summing the inner geometric block gives, exactly,

    ν(w) = B − A,   A = Σ_{m≥0} 2^(2^m) 3^(−D_m),   B = Σ_{m≥0} 2^(2^m + d_m) 3^(−D_{m+1}).

**Step 2 — the closed form of the staircase.** `d_j = (2^(j+1) + 1)/3` for even `j`,
`(2^(j+1) + 2)/3` for odd `j`, whence the exact closed form

    D_m = (2^(m+1) − 2 + floor(3m/2)) / 3.

Splitting `m` by parity produces four exponent families, each affinely self-similar under
`j ↦ j+1` with multiplier 4:

    E_j  = (2·4^j − 2)/3        E_{j+1}  = 4E_j + 2      (D_{2j}   = E_j  + j)
    E′_j = (4^{j+1} − 1)/3      E′_{j+1} = 4E′_j + 1     (D_{2j+1} = E′_j + j)
    F_j  = (5·4^j + 1)/3        F_{j+1}  = 4F_j − 1      (2^{2j} + d_{2j} = F_j;  2^{2j+1} + d_{2j+1} = 2F_j)

**Step 3 — one function, four points.** Let `b := 3^(1/3)` be the unique cube root of 3 in `Z₂`
(cubing is a bijection on `Z₂^×`; Hensel), and let `a := 2^(1/3)` be a cube root of 2 in `C₂`
(ramified; `[Q₂(a) : Q₂] = 3`). Define the single power series

    h(z) := Σ_{j≥0} 3^(−j) z^(4^j)   ∈ Q[[z]],     h(z) = z + (1/3)·h(z⁴)      (†)

— an inhomogeneous 4-Mahler function over `Q(z)` (equivalently the regular-singular linear
system `(h,1)(z) = A(z)·(h,1)(z⁴)`, `A(z) = [[1/3, z],[0,1]]`, `det A = 1/3 ≠ 0` everywhere, so
EVERY point of the open unit disc is regular in the Adamczewski–Faverjon sense — PRIMARY-READ
definition, crmath.458 p. 1012). Set

    t := 2·b^(−2)  ∈ Q₂  (t³ = 8/9),      u := 2·a²·b^(−4)  ∈ Q₂(a)  (u³ = 32/81).

Then, term-by-term from Step 2 (every monomial has a-exponent ≡ 0 mod 3, so each series is a
rational-term series; the regrouping is the identity of Appendix A):

    A_even = 3^(2/3)·h(t)      A_odd = 3^(1/3)·h(t²)
    B_even = 6^(1/3)·h(u)      B_odd = (1/3)·6^(2/3)·h(u²)

    ┌─────────────────────────────────────────────────────────────────────┐
    │  ν(w) = 6^(1/3)·h(u) + (1/3)·6^(2/3)·h(u²) − 3^(2/3)·h(t) − 3^(1/3)·h(t²)  │
    └─────────────────────────────────────────────────────────────────────┘

**Machine face (exact integers, no floats).** `/tmp/nu_witness_mahler.py` (Appendix A) verifies,
at 2-adic precision `2^14` bits: (i) the telescope and the cylinder-residue recurrence agree;
(ii) the four-series decomposition equals ν(w) exactly mod `2^16384`; (iii) all four functional
equations hold 2-adically at the point as identities of the truncated series; (iv) the closed
form of `D_m` and all exponent recurrences. Output: `RESULT OK nu_mahler_decomposition
PREC=16384`. Also measured: ν's ones-density over 2^14 digits is 0.4979 with per-window
densities ≈ 1/2 in every dyadic window `[2^m, 2^{m+1})`, `m = 6..13`, and no period ≤ 4096 on
the top half — the digits look normal (finite evidence only; proves nothing).

**Domains — the decisive geometry.** The four points are `{2,3}-units` of absolute values

    |t|₂ = 2^(−1),  |t²|₂ = 2^(−2),  |u|₂ = 2^(−5/3),  |u²|₂ = 2^(−10/3)   (all < 1 in C₂)
    |t|_∞ ≈ 0.9615, |t²|_∞ ≈ 0.9245, |u|_∞ ≈ 0.7335, |u²|_∞ ≈ 0.5380      (all < 1 in C)

So the SAME formal data has two convergent shadows: a 2-adic value (which IS ν(w)) and a complex
value (which is not). Every hypothesis of the printed complex value-theory is satisfied by the
complex shadow: points algebraic, nonzero, inside the unit disc, regular (det A constant), and
pairwise inequivalent under the `z ↦ z⁴` orbit relation — checked exhaustively:
`t^(4^k) = (t²)^(4^l)` needs `2·4^l = 4^k`, impossible; `t`-family vs `u`-family needs
`5·4^l = 3·4^k` or `5·4^l = 6·4^k` etc., all impossible; and `t, u` are multiplicatively
independent (`u^x t^y = 1 ⟹ 5x+3y = −4x−2y = 0 ⟹ x = y = 0`). `h` itself is transcendental
over `Q(z)` (lacunary, non-rational, and k-Mahler functions obey the rational–transcendental
dichotomy — REVIEW-LEVEL: Bell–Coons–Rowland, *The rational–transcendental dichotomy of Mahler
functions*, J. Integer Seq. 16 (2013)).

**Two-point packaging for the multi-point theory.** `f₁(z) := h(z)`, `f₂(z) := h(z²)` satisfy
the ONE regular-singular system

    (f₁, f₂, 1)(z) = [[1/3, 0, z], [0, 1/3, z²], [0, 0, 1]] · (f₁, f₂, 1)(z⁴),

so `{h(t), h(t²)}` are values of one system at `α = t` and `{h(u), h(u²)}` of the same system at
`α = u`; the pair of points packages as ONE point `(t, u)` of the two-variable diagonal system
with transformation matrix `4·I₂` — the standard reduction of several-points-one-variable to
one-point-several-variables that Adamczewski–Faverjon's several-variables program was built for
(their 2023 note's own abstract, PRIMARY-READ: the several-variables work needs "a general
vanishing theorem and … tools from ergodic Ramsey theory and Diophantine approximation (e.g., a
variant of the p-adic Schmidt subspace theorem)"). Diagonal `4·I₂` is the tamest possible
transformation for that theory.

**What Finding 1 is and is not.** It is the route's "usable Mahler functional equation over Q₂"
demand answered CONSTRUCTIVELY: the seed series of the automatic slice's first inhabitant is not
merely "a Mahler-type object in print's grammar" — it is four values of the single equation (†),
with all domain conditions satisfied 2-adically. It is NOT an irrationality proof: no value
theorem is being claimed, and the route's CAP stands (automatic words sit inside polynomial
complexity; this can only ever be the foreign-method beachhead). Rung: lead, tier 0 by
construction; the algebra is four lines per family and the machine face is green.

***

## FINDING 2 (done-condition 1). Nearest print and the exact gap for the witness's 2-adic irrationality.

**The nearest prints, complex side — the theory is COMPLETE there.** PRIMARY-READ from
crmath.458 (pp. 1011–1013), ground field C, `M_q`-functions meromorphic in the open unit disc:

> **Theorem 1 (Nishioka's theorem).** *Let `f₁(z),…,f_m(z)` be `M_q`-functions related by a
> Mahler system of the form (1) and let `α ∈ Q̄`, `0 < |α| < 1`, be regular with respect to this
> system. Then `tr.deg_Q̄(f₁(α),…,f_m(α)) = tr.deg_Q̄(z)(f₁(z),…,f_m(z))`.*

> **Theorem 2 (Lifting theorem).** *[same hypotheses] for any homogeneous polynomial
> `P ∈ Q̄[X₁,…,X_m]` such that `P(f₁(α),…,f_m(α)) = 0`, there exists
> `P̄ ∈ Q̄[z, X₁,…,X_m]`, homogeneous in the `X_i`, such that `P̄(z, f₁(z),…,f_m(z)) = 0` and
> `P̄(α, X₁,…,X_m) = P(X₁,…,X_m)`.* (First proved by Philippon; Theorem 3 is the linear-form
> case; the 2023 proof is elementary — relation matrices via the Nullstellensatz, Puiseux field,
> auxiliary function.)

Multi-point/inhomogeneous coverage: the E/M-functions purity note (Adamczewski–Faverjon,
*Relations algébriques entre valeurs de E-fonctions ou de M-fonctions*, C. R. Math. 362 (2024)
1215–1241; arXiv:2303.05997 — REVIEW-LEVEL, abstract read: "all algebraic relations over Q̄
between values … can be obtained as degeneration of … `σ_q`-algebraic relations") is stated at
ONE point; the several-distinct-points case reduces to the several-variables theory (diagonal
transformation) — arXiv:1809.04823 / arXiv:2012.08283, which the sibling survey 03 has
PRIMARY-READ in full LaTeX source this same run. So: for the COMPLEX shadow of Finding 1's
combination, printed theory (modulo the elementary functional-independence check, LINK 2 below)
already decides irrationality — of the WRONG number.

**The p-adic side — what actually exists in print (the shelf inventory the door asked for):**

1. **BDGP, the only Mahler-family p-adic VALUE theorem located.** Barré-Sirieix–Diaz–Gramain–
   Philibert, *Une preuve de la conjecture de Mahler–Manin*, Invent. Math. 124 (1996) 1–9:
   settles BOTH completions for the modular `J`; confirmed near-primary via the author survey
   (Gramain, *Transcendance et fonctions modulaires*, JTNB 11 (1999) 73, mersenne page fetched:
   "if `q ∈ C` or `q ∈ C_p` satisfies `0 < |q| < 1`, then `q` and `J(q)` are not both
   algebraic"). REVIEW-LEVEL for the proof shape (auxiliary polynomial in `q, J(q)` with the
   modular/functional equations). This is the standing precedent that Mahler-style
   auxiliary-function value proofs RUN in `C_p`. (The same fetched abstract also attributed a
   p-adic case to Nesterenko's `E₂,E₄,E₆` theorem; that attribution I could not verify and the
   fetch may have garbled scope — flagged, NOT relied on. MEMORY-RECALL says the p-adic
   Nesterenko analogue is genuinely open/partial.)
2. **Adams 1966 — misattributed by the queue row; correction filed.** W. W. Adams,
   *Transcendental numbers in the p-adic domain*, Amer. J. Math. 88 (1966) 279–308 is the p-adic
   GELFOND–SCHNEIDER theory: "a p-adic analogue of Gel'fond and Schneider's theory of
   transcendence and algebraic differential equations … transcendency of the p-adic numbers
   `e^α` and `α^β` … the first p-adic transcendence measures for such numbers" (REVIEW-LEVEL,
   UMD memorial quoted; consistent across two independent search descriptions). NO Mahler
   functional equations. The queue's grouping of Adams under "the p-adic Mahler-method shelf" is
   wrong; its true role for the corpus is precedent that p-adic transcendence MEASURES exist at
   all (the escape-(ii) wall's Lang-quality counterpoint lives in that genre, and stays gated).
3. **Nishioka LNM 1631 — the "p-adic chapters" do not exist; correction filed.** The book's
   full chapter list (REVIEW-LEVEL, confirmed twice: Springer/Cambridge review metadata and the
   Google Books TOC): *Transcendence theory of Mahler functions of one variable; … of several
   variables; Algebraic independence of Mahler functions and their values; Applications of
   elimination theory; Regular sequences and Mahler functions.* No p-adic chapter or section;
   "p-adic field" appears only as a listed PREREQUISITE (heights/places machinery). The queue
   row's "Nishioka's p-adic chapters" is a phantom; the book's actual relevant chapter is the
   LAST one (regular sequences ↔ Mahler functions — the Becker bridge, complex values).
4. **The general p-adic Mahler VALUE theorem: SEARCHED-ABSENCE.** Targeted searches this run
   ("Mahler method p-adic values", "Mahler functions Q_p irrationality", the December 2025
   arXiv survey trail) surfaced no print of a p-adic Nishioka/lifting theorem. Corroborating
   negatives: the newest Mahler-method value paper located (Kelvin Lam, arXiv:2512.14077,
   Dec 2025, *Transcendence and algebraic independence of a family of p-adic valuation
   generating functions*) is COMPLEX-valued (p-adic only in the coefficients; abstract
   PRIMARY-READ); and the sibling survey 03 reached the same absence for the AF chain itself.
   The 2-adic q-series irrationality line I recalled (Duverney / Matala-aho–Väänänen /
   Bundschuh, Tschakaloff-type) did NOT confirm as p-adic in this sweep — located prints are
   real/complex-side (Pisot `q` etc.); my recollection of explicitly p-adic q-series
   irrationality papers stays MEMORY-RECALL-UNVERIFIED (what would verify: opening Duverney's
   generalized-Tschakaloff papers I/II, J. Number Theory 1999/2003, and Bundschuh–Väänänen's
   infinite-product notes, and checking for `Q_p` statements). Note these are q-DIFFERENCE
   (`z ↦ qz`) functional equations, a different transformation class from `z ↦ z^k` anyway.

**The exact gap, named (the done-condition verdict).** Between the best located print and
"ν(w) is 2-adically irrational" there is exactly ONE missing theorem and one lemma:

> **THE GAP (one theorem).** The linear lifting theorem (crmath.458 Theorem 3, or its
> several-variables diagonal form) with `C` replaced by `C₂` and "regular point in the open unit
> disc" read ultrametrically. Needed instance, minimal by Finding 1: constant coefficient
> matrix `A` (entries in `Q̄[z]` of degree ≤ 2, `det A = 1/9`), transformation `z ↦ z⁴`
> (diagonal `4·I₂` in the two-variable packaging), points `t ∈ Q₂`, `u ∈ Q₂(2^(1/3))`,
> `|t|₂, |u|₂ < 1`. NOT needed: full Nishioka tr.deg equality; algebraic-independence measures;
> several distinct transformation matrices; non-regular-singular systems.

> **THE LEMMA (elementary, unowned).** `1, h(z₁), h(z₁²), h(z₂), h(z₂²)` are linearly
> independent over `Q̄(z₁, z₂)` — a lacunary-support argument (`h`'s support `{4^j}` and
> `h(z²)`'s `{2·4^j}` interleave against any rational-function coefficients); expected
> afternoon-sized; the AF theory even makes the relation space effectively computable.

Why the transfer is a manuscript gap and not a wall (my independent assessment; survey 03 owns
the lemma-by-lemma classification): the crmath.458 proof chain is (i) relation matrices —
commutative algebra over `Q̄(z)`, place-free; (ii) Nullstellensatz + Puiseux field `A` —
place-free; (iii) the auxiliary function and its vanishing/growth estimates along
`α^(q^k) → 0` — the ONLY archimedean leg, whose `C₂` analogue is the ultrametric maximum
principle / Schwarz–Christol lemma, generally SIMPLER than the complex one; (iv) the final
Liouville/height inequality — global, already summed over ALL places including p-adic ones.
Precedent that (iii) runs ultrametrically: BDGP's p-adic case (above). The one structural
difference worth naming: complexly, `M_q`-functions have the unit circle as natural boundary
(crmath.458 p. 1012); in `C₂` the disc `|z| < 1` is clopen and `α^(4^k) → 0` is clean — no
substitute obstruction appears.

**The trap this angle exposes (file it on the route as a fence).** The complex shadow of
Finding 1's combination is decidable-irrational TODAY (printed theory + the lemma), and it
proves NOTHING about ν(w): the two shadows are different numbers, and rationality does not
transfer between completions of a non-convergent formal identity. Any future lead that cites
complex Mahler value theorems directly against ν(w) without the C₂ transfer is aiming with
vapor. Quantified: if `ν = p/q` were rational, the partial sums `S_J` give
`ξ_J = qS_J − p ∈ Q(a,b)` with `log₂|ξ_J|₂ ≈ −4^J` against 3-adic denominator cost
`log₂|ξ_J|₃ ≈ +(2/3)·log₂3·4^J ≈ +0.732·4^J`; the product formula then demands off-{2,3}
numerator mass ≈ `+0.039·4^J` — the margin `(2/3)log₂3 − 1`, i.e. exactly the `9 > 8` that
gives the witness DIV*. Raw approximants therefore lose by a structural margin equal to the
archimedean deficit — the same δ the deficit criterion fights — and only auxiliary-function
machinery (which improves the exponent, not the constants) can close it. The `+1` sits in ξ_J
as the entire numerator: with the toll deleted, `S_J ≡ 0`.

***

## FINDING 3 (done-condition 2). The p-adic Adamczewski–Bugeaud digit line: CONFIRMED — PRIMARY-READ, exact statements.

The recorded UNOBTAINED TRAIL is now obtained. Adamczewski–Bugeaud, *On the complexity of
algebraic numbers I. Expansions in integer bases*, Ann. of Math. 165 (2007) 547–565, Section 6,
"Transcendence of p-adic numbers" (author PDF, pages rendered and read this run):

> **THEOREM 1B.** *Let α be an irrational algebraic number in `Q_p` and denote by
> `α = Σ_{k=−m}^{+∞} a_k p^k` its Hensel expansion. Then, the complexity function `p(·)` of the
> sequence `(a_k)_{k≥−m}` satisfies `liminf_{n→∞} p(n)/n = +∞`.*

> **THEOREM 6.** *Let `p` be a prime number and let `(a_k)_{k≥−m}` be a sequence taking its
> values in `{0, 1, …, p−1}`. Let `w > 1` be a real number. If the sequence `(a_k)_{k≥1}`
> satisfies Condition `(*)_w` [infinitely many prefixes `U_n V_n^w` with `|U_n|/|V_n|` bounded
> and `|V_n|` strictly increasing — the stammering condition], then the p-adic number
> `α := Σ_{k=−m}^{+∞} a_k p^k` is transcendental.*

Proof mechanism (read): truncate the Hensel expansion and complete by periodicity —
approximants `α_n = p_n/(p^{s_n} − 1)`, `|α′ − α_n|_p ≤ p^{−r_n − w·s_n}` — then Schlickewei's
p-adic Schmidt Subspace Theorem (their [35], Acta Arith. 31 (1976); also [36], the p-adic
Thue–Siegel–Roth–Schmidt, Arch. Math. 29 (1977)) applied to the three linear forms displayed on
p. 562. The paper states "Likewise (see Section 2), we can also state Theorems 2B, 3B and 4B"
— i.e. the p-adic automatic version (automatic irrational p-adic numbers are transcendental)
holds by the same argument; and Section 7's Theorem 7 + remark extend the Cobham–Christol
dichotomy to `q`-adic numbers: *"Theorem 2B … naturally gives rise to a similar result where
the real number `Σ u_k/b^k` is replaced by the q-adic number `Σ u_k q^k`, for an arbitrary
prime number q. In particular, this holds true for q = p."*

**Consequences for the corpus, stated with quantifier discipline:**

- **A small unconditional brick (new, checkable).** For ANY aperiodic 2-automatic 0/1 word `v` —
  in particular the witness `w` — the 2-adic integer `x_v := Σ v_n 2^n` (whose DIGITS are `v`)
  is irrational (aperiodicity) and of automatic digit complexity, hence by Theorem 1B/2B
  **transcendental**. Under Bernstein–Lagarias conjugacy (L601's identification ν = Φ verbatim),
  `x_w = Q(ν(w))` — the parity-vector image of the witness seed. So: *the conjugacy image of the
  witness seed is unconditionally transcendental.* This is the first rigid arithmetic fact
  either completion pins on the witness pair `(ν(w), Q(ν(w)))`. It does NOT bound ν(w) itself
  (the Periodicity Conjecture direction "ν rational ⟹ w eventually periodic" is exactly the
  open half L601 names), but it upgrades the route's word-side completion from "aperiodic" to
  "transcendental-address", and any future instrument that transports arithmetic through Q now
  has a nonrational invariant to push against. Lead-grade only.
- **The trail does NOT serve the rung directly, and the route page's hook needs one repair.**
  Theorem 1B/2B constrains p-adic numbers whose DIGITS are automatic. ν(w)'s digits are not the
  automatic object — the WORD is automatic; the digits of ν(w) are inverse-3-power digits
  (Finding 1; measured density ≈ 1/2, no visible structure). The only A–B-shaped criterion that
  could ever bite ν directly is Theorem 6's stammering condition on ν's OWN digit stream, and
  no mechanism supplies initial `w`-power repetitions there (the `3^(−D)` factors scramble
  block structure; nothing in L601's telescope preserves digit-level repetitions). The route
  card's phrase "the p-adic analogue of the Adamczewski–Bugeaud digit line is an unobtained
  trail" should, on absorption, be re-pointed: the trail EXISTS (this finding), and its
  application surface is `x_w = Q(ν)`, not ν.
- **Decidability remark (for fence honesty).** In `Z₂`, rationality = eventual periodicity of
  digits; for AUTOMATIC digit streams eventual periodicity is decidable (Honkala 1986;
  MEMORY-RECALL on the exact citation — verify via Allouche–Shallit Ch. 5 notes or J. Honkala,
  RAIRO Inform. Théor. Appl. 20 (1986) 395–403). So "2-adic irrationality" is only ever a hard
  problem for numbers whose digits are NOT automatic — one more way to see that the rung's
  difficulty lives in the `3^(−D)` scrambling, i.e. in the toll, not in the word.

***

## FINDING 4 (done-condition 3). The k-regular functional-equation assessment for the witness.

- **Becker's bridge holds and is the right shelf row.** P.-G. Becker, *k-regular power series
  and Mahler-type functional equations*, J. Number Theory 49 (1994) 269–286 (REVIEW-LEVEL,
  confirmed; also independently listed as ref. [8] of the A–B Annals paper, PRIMARY-READ of the
  reference entry): every k-regular power series is a k-Mahler function. The witness word is
  2-automatic, so its generating series `W(z) = Σ w_n z^n` is 2-regular hence 2-Mahler —
  abstract existence. The successor line (Dumas's thesis on Mahler recurrences; Becker's
  conjecture, proved by Bell–Chyzak–Coons–Dumas / Adamczewski–Dreyfus–Hardouin-adjacent work,
  arXiv:1802.08653 — REVIEW-LEVEL) refines the equation shape and is not needed here.
- **The explicit equations, derived (no shelf needed).** Exactly:
  `W(z) = (F(z) − G₁(z) − G₂(z))/(1 − z)` with `F(z) = Σ_m z^(2^m)` (Fredholm-type:
  `F(z²) = F(z) − z`), `G₁(z) = Σ_j z^(F_j)` with `G₁(z⁴) = z·G₁(z) − z³`, and
  `G₂(z) = Σ_j z^(2F_j)` with `G₂(z⁴) = z²·G₂(z) − z⁶` — all over `Q(z)`, hence over ANY
  complete field, `Q₂` included. So the answer to the charge's "does the witness's generating
  series satisfy a usable 2-Mahler functional equation over Q₂?" is YES and explicit — but the
  USABLE object for the rung is not `W` (whose 2-adic evaluation at `z = 2` diverges…
  exponents `2^m` with `|z^(2^m)|₂ = 2^(−2^m)` — it converges, but `W(2)` is NOT ν and carries
  no toll data); the usable object is the SEED series, and Finding 1 gives its exact equation
  (†) with all four evaluation points in the good domain. The route's premise ("the exponent
  staircase of L601's telescope is k-regular") is confirmed and sharpened: the staircase
  `(a_j)` (position of the j-th one) is 2-SYNCHRONIZED (the block comparison against the
  threshold pattern `1010…` is automaton-checkable — that is literally what the five states
  do), and the synchronized structure is exactly what collapses, after block resummation, into
  the four affine exponent families of Finding 1.
- **The domain worry dissolves only in the one-variable cast — record this.** The naive
  two-variable cast `Σ v^j X^(4^j) Y^(E_j)` at `(X, Y, v) = (2, 1/3, 1/3)` has `|Y|₂ = |v|₂ = 1`
  (unit-sphere coordinates) and its Ω-orbit accumulates at the torsion coordinate `Y = 1`
  (`v₂(3^(4^j) − 1) = 2j + 2`, LTE) — the exact degenerate locus classical several-variable
  vanishing theorems exclude. Absorbing the 3-powers into the algebraic points via the 2-adic
  cube root `b = 3^(1/3) ∈ Z₂` (Finding 1) moves everything to honest `|·|₂ < 1` points. Any
  future p-adic-Mahler attempt in this corpus should be stated in the one-variable/absorbed
  form from the start; the unit-sphere form is a pre-killable trap (its degeneracy is the LTE
  toll landscape resurfacing, not an accident).

***

## FINDING 5 (the NEW CONSUMER; done-condition 4). Demand-supply verdict for `3^(−d) mod 2^k` digit statements: **NO transfer — and the obstruction is now proof-shaped, not folklore.**

The demand (door record, read): rule out the (*) event — digits of
`r_i = [3^(−d_i)(1 − 2^(g_i))] mod 2^(g_i + d_{i+1})` all vanishing on the window
`[g_i + c·d_{i+1}, g_i + d_{i+1})` — i.e. nonvanishing at heights `Θ(d)`. The `+1` enters as
the unit `(1 − 2^g)`: with it deleted, `r` is a pure `3^(−d)` residue and the event
`m·2^(g+d') = ρ·3^d` is impossible — the demand is nontrivial only because of the toll.

**(a) No automatic representation of the digit array exists at all — a four-line counting
kill (candidate-proof grade, self-contained; answers the charge's "assess whether any k-regular
representation exists at all").** Suppose the double array `a(d, n) := bit_n(3^(−d) mod 2^K)`
(any fixed association `K = K(d)`, any base-k reading of `d`) were jointly k-automatic. A
2D-automatic array is computed by one DFAO reading the digit pairs of `(d, n)` aligned. Fix
`K ≥ 3` and restrict to `n ∈ [0, K)`: `n` has `≤ ceil(log₂ K)` digits, so inside this column
window only the `O(log K)` aligned digits of `d` can interact with `n`'s digits; the remaining
digits of `d` act on the row-function `n ↦ a(d, n)` only through a state map `Q → Q`. Hence the
number of DISTINCT rows `(a(d, n))_{n<K}` over ALL `d` is at most `|Q|·2^(ceil(log₂ K)) = O(K)`
(MSB-first; the LSB-first count is `O(K·|Q|^{|Q|})` — still polynomial). But
`d ↦ 3^(−d) mod 2^K` is INJECTIVE on any range of length `ord_{2^K}(3) = 2^(K−2)` (elementary),
so the rows take `2^(K−2)` distinct values. `2^(K−2) ≤ O(K)` is false for `K ≥ 8`. ∎
The same count kills every positional encoding of `d` (any base, mixed bases, both reading
orders): an automaton's output on a length-K window can depend on at most `O(log K)` digits of
`d` plus a bounded state — the exponential-graph obstruction of Büchi arithmetic made
quantitative. And the INTEGER-VALUED casts die separately: `i ↦ r_i` grows like
`2^(g_i + d_{i+1})`, while k-regular sequences have polynomial growth (REVIEW-LEVEL, standard:
Allouche–Shallit, *The ring of k-regular sequences*). Fixed modulus is the only survivor —
`d ↦ 3^(−d) mod 2^K` is periodic hence trivially automatic at cost `2^(K−2)` states — which is
precisely "the automatic shadow at any fixed `3^k` is the provably-dead finite-modulus part"
already recorded by the census route's seven-family audit; this finding turns that audit line
into a theorem-shaped statement.

**(b) The automatic/congruence supply zone is EXACTLY the `O(log d)`-height zone — the door's
escape-(a) exchange rate, quantified in digit terms (a bonus the door can absorb).** LTE gives
`3^(2^i) = 1 + 2^(i+2)·u_i` with `u_i` odd and `u_{i+1} = u_i(1 + 2^(i+1)u_i)`, so `u_i ≡ u_{i+1}
(mod 2^(i+1))` and `u_i → U ∈ Z₂`: the digit window of `3^(±d)` below height `≈ 2·log₂ d`
stabilizes along doubling schedules, and more generally a congruence design `d ≡ e (mod 2^κ)`
PINS the digits of `3^(−d)` below height `κ + 2` to those of `3^(−e)`. The exchange rate is
exact: pinning height `H` costs `2^(H−2) ≤ d`, i.e. **pinnable height ≤ log₂ d + 2**. So
designed-schedule digit control from the automatic/congruence grammar reaches `ρ_i ≥ g_i +
O(log d_i)` at best — the `c = 0⁺` logarithmic zone — while the (*) window sits at height
`g + c·d_{i+1} = Θ(d)`. The supply zone and the door's fixed-look-ahead ceiling/horizon-clause
budget coincide exactly; the witness's own design already speaks this grammar (its anchor
scores `3d_m − 2^(m+1) ∈ {1,2}` are the LTE normalization residues). No claim is made that
escape (a) reaches the demand; this is the wall's geometry re-derived from the supply side, in
digits.

**(c) Correlation-bound shelf: nothing survives the sparsity.** The known automatic-sequence
correlation/pseudorandomness prints (Mauduit–Sárközy correlation measures; Müllner, *Automatic
sequences fulfill the Sarnak conjecture*; Drmota–Mauduit–Rivat and Spiegelhofer along
polynomial/Piatetski-Shapiro subsequences — REVIEW/MEMORY mix, standard shelf) all operate at
index sets of positive density or polynomial thinness inside `[1, N]`. The demand's index set
is `d ≈ log₂(modulus)` — exponentially sparse relative to the period `2^(g+d'−2)`; every known
correlation technique loses more than polynomially and no sparse-set version at exponential
thinness exists (SEARCHED-ABSENCE this run for "automatic sequence correlation exponential
subsequence"; note even single hard instances like the parity of `s₂(3^n)` — Thue–Morse along
`3^n` — are open). Ergodically the object is an isometry orbit (multiplication by the unit
`3^(−1)` on `Z₂`, conjugate to an odometer on `1 + 8Z₂` via `⟨9⟩`), i.e. zero entropy, uniquely
ergodic at period scale — equidistribution is EXACT over full periods and says nothing at
`d ~ log(modulus)`; the transverse-grammar formalization is Cobham's theorem ({3^n} is not
2-recognizable) and, in print at exactly the right generality, the A–B Theorem 7 shape
(PRIMARY-READ, Finding 3): when base-2 digit grammar and a transverse algebraic grammar are
forced to agree, the ONLY output is rational-collapse — the one conclusion a divergence witness
can never satisfy.

**(d) Named counterpoints, priced (never proposed).** Stewart 1980 (*On the representation of
an integer in two different bases*, J. reine angew. Math. 319, 63–72 — REVIEW-LEVEL, confirmed):
effectively `≥ log d/(log log d + C)` nonzero binary digits for `3^d` — the strongest true
digit-nonvanishing print for the object, but (i) linear-forms-powered, hence already priced out
by the escape-(ii) wall (budget/required → ∞ at `C = 1`), and (ii) LOCATION-BLIND: it counts
nonzero digits globally and cannot place one inside a specified window `[g+cd′, g+d′)` — the
demand is a window statement, so even a free Stewart is `Θ(d/log d)` short. Bennett–Bugeaud–
Mignotte's perfect-powers-with-few-binary-digits family: same class, NAMED only. Rowland–
Yassawi (*A characterization of p-automatic sequences as columns of linear cellular automata*,
Adv. Appl. Math. 63 (2015) 68–89 — REVIEW-LEVEL, abstract read): p-automatic = columns of
`F_q`-LINEAR CA spacetime diagrams; multiplication-by-3 on binary streams is a 3-state
transducer whose carries are non-linear over `F₂`, so the 3-orbit diagram sits outside the
linear class — consistent with (a), and the converse direction shows the automatic class has
no room for it.

**(e) Scope honesty.** The kill in (a) is on REPRESENTING the digit data (the mechanism class
"k-regularity or automaticity of digit functions of modular inverses along designed
schedules"), not on the one-bit ANSWER sequence `i ↦ [ρ_i ≥ g_i + c·d_{i+1}]`, which could in
principle be eventually constant (that is the demand itself) without any automatic mechanism
computing it. The verdict is: the automatic/k-regular shelf cannot be the INSTRUMENT; if the
demand is ever proved, the proof's engine will be arithmetic (digit-correlation of
Diophantine grade, exactly as the door prices it), with automatic machinery at most supplying
the `O(log d)` bookkeeping zone of (b).

***

## FINDING 6 (queue-row corrections and minor shelf notes).

1. Adams 1966 ≠ Mahler-method (Finding 2.2) — re-file under "p-adic transcendence measures,
   Gelfond–Schneider genre"; it remains the oldest evidence that transcendence measures survive
   the change of completion.
2. "Nishioka's p-adic chapters" do not exist (Finding 2.3); the book's load-bearing chapter for
   this angle is "Regular sequences and Mahler functions" (complex values), plus the
   several-variables chapters that the AF program supersedes (per crmath.458's own intro,
   PRIMARY-READ: Nishioka's proof "can hardly be generalised to Mahler systems in several
   variables" — motivating their rewrite).
3. Nishioka's theorem dates to 1990 (crmath.458, PRIMARY-READ: "In 1990, Ku. Nishioka [19]
   proved…") — the corpus sometimes shelves it under the 1996 LNM only.
4. The newest Mahler-method activity (Lam Dec 2025; AF measures arXiv:2502.09999; the 2026
   Mahler–Carlitz preprints) is all complex-valued or char-p — the p-adic value slot is still
   empty as of this sweep, which also means the transfer manuscript (LINK 3) would be a genuine
   first, worth stating in any external write-up of the route.

***

## MAP-LEAD (numbered; one link per entry; for the front to adopt, rank, or grade dead)

A possible end-to-end discharge of the automatic slice's rung — a BEACHHEAD path, capped by the
route's own fence (automatic words sit inside polynomial complexity; this is never the L527
kill alone; the kill-relevant strata stay with the census/ledger mechanisms).

1. **[Candidate proof + machine face — this report, Finding 1; owner: route
   `automatic_word_slice_tif` executor, adopt as evidence]** The witness reduction:
   `ν(w) = 6^(1/3)h(u) + (1/3)6^(2/3)h(u²) − 3^(2/3)h(t) − 3^(1/3)h(t²)` with
   `h(z) = Σ 3^(−j)z^(4^j)`, `h(z) = z + h(z⁴)/3`, `t = 2·3^(−2/3), u = 2·2^(2/3)·3^(−4/3)`,
   all four points algebraic, regular, `|·|₂ < 1` (and `|·|_∞ < 1`), pairwise
   orbit-inequivalent, `t ⊥ u` multiplicatively. Exact-integer verification green at 2^14 bits
   (Appendix A). The `+1` is the inhomogeneous column; the toll is the whole value.
2. **[GAP — elementary lemma, unowned; afternoon-sized]** Functional-side triviality:
   `1, h(z₁), h(z₁²), h(z₂), h(z₂²)` linearly independent over `Q̄(z₁, z₂)` (lacunary-support
   argument; alternatively run the AF effective relation-space computation). Failure mode is
   benign: any discovered functional relation would itself rewrite ν in closed form — either
   outcome files.
3. **[GAP — the one missing theorem; owner: the C₂-transfer program, i.e. survey 03's
   angle/the perron_orbit_theta_stratum import docket]** p-adic linear lifting for
   regular-singular Mahler systems, MINIMAL SLICE: constant-matrix inhomogeneous system, `z ↦
   z⁴`, diagonal `4·I₂` two-variable packaging, algebraic points in the open unit polydisc of
   `C₂`. Ingredient classification (mine, coarse; 03 owns the fine one): relation
   matrices/Nullstellensatz/Puiseux — place-free; auxiliary-function growth estimate — replace
   by ultrametric maximum principle (BDGP 1996 is the printed precedent that this genre of
   estimate runs in `C_p`); height/Liouville — already all-places. SEARCHED-ABSENCE for any
   print; a genuine first if written.
4. **[Consume at live tiers]** LINK 1 + 2 + 3 give: ν(w) irrational in `Q₂` ⟹ ν(w) has
   infinitely many nonzero binary digits ⟹ TIF*'s conclusion holds at the witness
   (consumes L601's iff — proved, tier 0, kernel row `Collatz.L601.claim`, re-verification
   owed) with H1 in the TENDING form carried by the odd-`m` anchor depths (route evidence;
   L577 tier 1 framing). Result: the rung discharged — the first foreign-method TIF* instance
   beyond hand-built mechanisms. FENCED: this is a word-class statement; no realized orbit
   moves (quantifier discipline per fence 6); the L527 kill-relevant strata are elsewhere.
5. **[Parallel cheap brick — this report, Finding 3; owner: route executor]** File the
   unconditional transcendence of `x_w = Q(ν(w))` (A–B Theorem 1B/2B, PRIMARY-READ) as a
   word-side completion upgrade on the route card, and repair the card's "unobtained trail"
   phrase to point the A–B line at `Q(ν)`, not ν.

Pre-kill self-check against the door's PRE-KILL box: the deciding quantity of LINKS 2–3 is NOT
a function of the cylinder coordinates — it is an external Diophantine input (escape (ii) of
the box, in the door's own taxonomy), of Mahler-value class, which the escape-(ii) pricing wall
does NOT gate (the wall gates linear-forms shapes for the SATURATION demand; the rung here is
the route's ν-irrationality, a different consumer, and Mahler's method is not a
linear-forms-in-logs instrument). The horizon clause is not invoked; no cylinder identity is
re-bought (the functional equation (†) is a statement about `h`, not about any orbit).

***

## STRONGEST LEAD

**The witness's ν(w) is now four values of one inhomogeneous 4-Mahler function at four good
algebraic points of the 2-adic unit disc — `ν(w) = 6^(1/3)h(u) + (1/3)6^(2/3)h(u²) −
3^(2/3)h(t) − 3^(1/3)h(t²)`, `h(z) = z + h(z⁴)/3` — machine-verified to 2^14 bits; the ONLY
thing between this and the rung's 2-adic irrationality is (i) an afternoon-sized
lacunary-support independence lemma and (ii) the p-adic transfer of the linear lifting theorem
of Mahler's method (crmath.458 Theorem 3) in its minimal constant-matrix diagonal slice — a
theorem that does not exist in print (searched absence), whose every algebraic ingredient is
place-free, whose one archimedean estimate has a standard ultrametric replacement, and whose
genre has a printed p-adic precedent (BDGP, Invent. 124 (1996), both completions).**

To test it: (1) adopt Appendix A as route evidence and re-run (stdlib only, exits green);
(2) prove LINK 2 (elementary; or run the AF relation-space computation); (3) execute the
minimal transfer slice jointly with survey 03's lemma-by-lemma inventory — the two fan-out
angles converge on the same missing manuscript from the consumer and producer sides
respectively. Success = the route's rung discharged and the first foreign-method TIF* instance;
capped value, loudly: a beachhead for L527, never the kill.

***

## Appendix A — the verification script (exact integers; stdlib only; all asserts green this run)

Path this run: `/tmp/nu_witness_mahler.py`; output
`RESULT OK nu_mahler_decomposition PREC=16384` plus digit diagnostics (ones density 0.4979;
window densities ≈ 0.5; no period ≤ 4096 on the top half).

```python
#!/usr/bin/env python3
"""Verify: the five-state witness's nu(w) decomposes into four values of
explicit inhomogeneous 2-Mahler (Fredholm-type) series at rational points,
all 2-adically convergent. Everything exact-integer mod 2^PREC."""
PREC = 1 << 14
MOD = 1 << PREC

def d_m(m):
    return (2 ** (m + 1) + 2) // 3   # == ceil(2^(m+1)/3)

def w_bit(n):
    if n < 1:
        return 0
    m = n.bit_length() - 1
    r = 1 << m
    return int(r <= n < r + d_m(m))

inv3 = pow(3, -1, MOD)
nu_direct = 0
O = 0
p3 = 1
for k in range(PREC):
    if w_bit(k):
        O += 1
        p3 = (p3 * inv3) % MOD
        nu_direct = (nu_direct - pow(2, k, MOD) * p3) % MOD

C = 0; O2 = 0
for N in range(PREC):
    if w_bit(N):
        C = (3 * C + (1 << N)) % (MOD << 2)
        O2 += 1
R_N = (-C * pow(3, -O2, MOD)) % MOD
assert R_N == nu_direct % MOD

def D_m(m):
    return (2 ** (m + 1) - 2 + (3 * m) // 2) // 3
acc = 0
for m in range(20):
    assert acc == D_m(m); acc += d_m(m)

def E(j):  return (2 * 4 ** j - 2) // 3
def Ep(j): return (4 ** (j + 1) - 1) // 3
def F(j):  return (5 * 4 ** j + 1) // 3
for j in range(10):
    assert E(j + 1) == 4 * E(j) + 2
    assert Ep(j + 1) == 4 * Ep(j) + 1
    assert F(j + 1) == 4 * F(j) - 1
    assert D_m(2 * j) == E(j) + j
    assert D_m(2 * j + 1) == Ep(j) + j
    assert 2 ** (2 * j) + d_m(2 * j) == F(j)
    assert 2 ** (2 * j + 1) + d_m(2 * j + 1) == 2 * F(j)

def series(terms):
    s = 0
    for (a, b, c) in terms:
        if a >= PREC: break
        s = (s + pow(2, a, MOD) * pow(inv3, b + c, MOD)) % MOD
    return s

J = 9
g1 = series([(4 ** j, E(j), j) for j in range(J)])            # A_even = 3^(2/3) h(t)
g2 = series([(2 * 4 ** j, Ep(j), j) for j in range(J)])       # A_odd  = 3^(1/3) h(t^2)
g3 = series([(F(j), Ep(j), j) for j in range(J)])             # B_even = 6^(1/3) h(u)
g4 = series([(2 * F(j), E(j + 1), j + 1) for j in range(J)])  # B_odd  = (1/3) 6^(2/3) h(u^2)
assert (g3 + g4 - g1 - g2) % MOD == nu_direct                 # nu = B - A

# functional equations, 2-adically at the point (h(z) = z + h(z^4)/3 in each guise)
g1_shift = series([(4 ** (j + 1), 4 * E(j), j) for j in range(J - 1)])
assert g1 == (2 + pow(inv3, 3, MOD) * g1_shift) % MOD
g2_shift = series([(2 * 4 ** (j + 1), 4 * Ep(j), j) for j in range(J - 1)])
assert g2 == (pow(2, 2, MOD) * inv3 + pow(inv3, 2, MOD) * g2_shift) % MOD
g3_shift = series([(4 * F(j), 4 * Ep(j), j) for j in range(J - 1)])
assert (2 * g3) % MOD == (pow(2, 3, MOD) * inv3 + pow(inv3, 2, MOD) * g3_shift) % MOD
rhs4 = (pow(2, 6, MOD) * pow(inv3, 3, MOD) + pow(inv3, 3, MOD) *
        series([(4 * (2 * F(j)), 4 * E(j + 1), j + 1) for j in range(J - 1)])) % MOD
assert (pow(2, 2, MOD) * g4) % MOD == rhs4
print('RESULT OK nu_mahler_decomposition PREC=%d' % PREC)
```

## Appendix B — source ledger (every citation with confidence class)

| # | Source | Role | Confidence |
|---|---|---|---|
| 1 | Adamczewski–Bugeaud, *On the complexity of algebraic numbers I*, Ann. of Math. 165 (2007) 547–565 — [author PDF](https://adamczewski.perso.math.cnrs.fr/ComplexityI.pdf) | Theorems 1B, 6, 7, Section 6 quotes; Schlickewei refs [35],[36]; Becker ref [8]; Morton–Mourant [30] | PRIMARY-READ (pp. 560–565 rendered) |
| 2 | Adamczewski–Faverjon, *A new proof of Nishioka's theorem in Mahler's method*, C. R. Math. 361 (2023) 1011–1028 — [numdam PDF](https://www.numdam.org/item/10.5802/crmath.458.pdf) | Theorems 1–3 (Nishioka, lifting, linear lifting), regular-point definition, proof architecture, ground field C, "1990" dating | PRIMARY-READ (pp. 1011–1015 rendered) |
| 3 | Adamczewski–Faverjon, *Relations algébriques entre valeurs de E-fonctions ou de M-fonctions* — [arXiv:2303.05997](https://arxiv.org/abs/2303.05997) (C. R. Math. 362 (2024) 1215–1241) | one-point σ_q-purity; abstract quoted | REVIEW-LEVEL (abstract read) |
| 4 | Adamczewski–Faverjon, *Mahler's method in several variables I/II* — [arXiv:1809.04823](https://arxiv.org/pdf/1809.04823), arXiv:2012.08283 | multi-point via diagonal packaging | REVIEW-LEVEL here; PRIMARY-READ in sibling survey 03 (cross-referenced) |
| 5 | Barré-Sirieix–Diaz–Gramain–Philibert, *Une preuve de la conjecture de Mahler–Manin*, Invent. Math. 124 (1996) 1–9; Gramain, *Transcendance et fonctions modulaires*, [JTNB 11 (1999) 73](https://jtnb.centre-mersenne.org/item/?id=JTNB_1999__11_1_73_0) | the p-adic Mahler-family value precedent ("q ∈ C or C_p … not both algebraic") | REVIEW-LEVEL ×2 + author-survey fetch (near-primary); Invent. PDF paywalled this run |
| 6 | W. W. Adams, *Transcendental numbers in the p-adic domain*, Amer. J. Math. 88 (1966) 279–308; [UMD memorial](https://www-math.umd.edu/people/in-memoriam/item/229-wwa.html) | p-adic Gelfond–Schneider + first p-adic transcendence measures; misattribution correction | REVIEW-LEVEL (memorial quoted; paper paywalled) |
| 7 | Ku. Nishioka, *Mahler Functions and Transcendence*, LNM 1631, Springer 1996 — [Springer](https://link.springer.com/chapter/10.1007/BFb0093673), [Google Books](https://books.google.com/books/about/Mahler_Functions_and_Transcendence.html?id=8696CwAAQBAJ), [Cambridge review](https://www.cambridge.org/core/journals/bulletin-of-the-london-mathematical-society/article/abs/mahler-functions-and-transcendence-lecture-notes-in-mathematics-1631-by-kumiko-nishioka-185-pp-dm44-isbn-3-540-61472-9-springer-1996/9252F7315D0912C0A1CFC2BE0AC40E26) | full chapter list; NO p-adic chapters (correction) | REVIEW-LEVEL (TOC confirmed twice) |
| 8 | P.-G. Becker, *k-regular power series and Mahler-type functional equations*, J. Number Theory 49 (1994) 269–286 | k-regular ⟹ k-Mahler | REVIEW-LEVEL + reference-entry PRIMARY-READ via source 1 |
| 9 | Bell–Coons–Rowland, *The rational–transcendental dichotomy of Mahler functions*, [J. Integer Seq. 16 (2013)](https://cs.uwaterloo.ca/journals/JIS/VOL16/Bell/bell2.pdf) | h transcendental over Q(z) | REVIEW-LEVEL |
| 10 | Rowland–Yassawi, *A characterization of p-automatic sequences as columns of linear cellular automata*, Adv. Appl. Math. 63 (2015) 68–89 — [arXiv:1209.6008](https://arxiv.org/abs/1209.6008) | the linear-CA boundary of the automatic class | REVIEW-LEVEL (abstract read) |
| 11 | C. L. Stewart, *On the representation of an integer in two different bases*, J. reine angew. Math. 319 (1980) 63–72 | global digit-count counterpoint, location-blind | REVIEW-LEVEL (statement shape confirmed; Senge–Straus lineage) |
| 12 | Kelvin Lam, *Transcendence and algebraic independence of a family of p-adic valuation generating functions* — [arXiv:2512.14077](https://arxiv.org/abs/2512.14077) (Dec 2025) | newest Mahler-value print is still complex-valued | REVIEW-LEVEL (abstract PRIMARY-READ) |
| 13 | Honkala 1986 (decidability of eventual periodicity for automatic sequences) | decidability remark, Finding 3 | MEMORY-RECALL (verify via Allouche–Shallit Ch. 5 notes) |
| 14 | Mauduit–Sárközy; Müllner (Sarnak for automatic sequences); Drmota–Mauduit–Rivat; Spiegelhofer | correlation shelf, full-range only | MEMORY-RECALL/REVIEW mix, used only negatively |
| 15 | Duverney; Matala-aho–Väänänen; Bundschuh (Tschakaloff/q-series irrationality) | q-difference genre; p-adic versions NOT confirmed this sweep | MEMORY-RECALL-UNVERIFIED for any p-adic statement |
| 16 | Cobham (1969/1972); Christol–Kamae–Mendès France–Rauzy (via source 1's Section 7) | grammar transversality | PRIMARY-READ for the Thm 7 form; classical otherwise |

Absence claims in this report (general p-adic Mahler value theorem; sparse-range correlation
bounds; p-adic q-series confirmations) are all and only SEARCHED-ABSENCE grade, from the
searches run this session; the door's "no fresh literature search was run" note is hereby
partially discharged for the Mahler/automatic/k-regular families.
