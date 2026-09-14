# Rudolph focused source-fidelity map

Reviewer: the independent Codex surveyor at `main.f2_rj_source_fidelity_v2`.
Subject commit `6655b1716df715c0c7e36b51b1c4d3f763bec682`; tree
`d171f031f7c235b7330dc8dcd179c8854989bbb9`.
This map compares attribution and literal wording, not mathematical truth.

## Exact locator key

The following aliases denote complete repository-relative paths at that commit;
line numbers refer to the exact frozen Markdown bytes, with the first line 1.

- **S**: `collatz/library/rudolph_1990_x2_x3_invariant_measures/_index.md`.
- **T**: `collatz/library/rudolph_1990_x2_x3_invariant_measures/theorem_4_9.md`.
- **K**: `collatz/library/rudolph_1990_x2_x3_invariant_measures/corollary_4_10.md`.
- **C**: `collatz/research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/_index.md`, **only** original bytes `[12013,12792)`, represented by the 779-byte `consumer_excerpt.txt`. Relative offsets below are half-open and never include surrounding bytes.
- **PDF**: `collatz/library/rudolph_1990_x2_x3_invariant_measures/rudolph_1990_x2_x3_invariant_measures.pdf`, 463520 bytes, SHA-256 `9016e14ea8a3125dbea8532c6f8b2230fb24a33fe5e8818db8bcf0f7a7b57c85`.

`f/p` means one-based PDF file page / visible printed locator. The first page's
395 is the beginning of the article range in its journal header, rather than a
separate running page number. All cited primary wording was checked using own
images; full-page text aids supplied context and passage location. Exact image,
text and command identities are in `PRIMARY_READ_RECORD.json`. The page-399
measure-class glyph was additionally inspected in the own 400-dpi detail.

**MATCH** means the specified source-facing clause is supported as worded or
explicitly identified as explanatory notation. It never certifies a theorem or
an inference. **MISMATCH** would require a contradictory textual/notation
witness. **UNRESOLVED** here classifies an interpretation that the permitted
wording alone does not establish; the comparison itself is complete unless
expressly stated otherwise. **NOT_ASSESSED** identifies context or excluded
history/proof/application. No required passage was unreadable. No row imports
another paper, result, page, edition, or consumer proof.

## Literal numbered theorem

| ID | Subject locator and clause | Decisive primary wording / notation and locator | Result | Remaining limit |
| --- | --- | --- | --- | --- |
| A01 | T 17–22, 26–27: fixed p=2, q=3 and retained coprimality; S 23–25 | 11/405, Theorem 4.9 begins `If GCD(p,q)=1`. The account expressly presents a fixed special case. | MATCH | No arbitrary-base theorem is assessed; no need to reconstruct the source proof. |
| A02 | T 30: `\widehat\mu\in\widehat{\mathcal M}_0` | 11/405, Theorem 4.9 visibly prints hats on both the measure and class, with class subscript 0. | MATCH | Meaning of the class is compared separately below. |
| A03 | T 31: `\widehat\mu\ne\widehat m` | 11/405, theorem prints `\hat\mu\ne\hat m`. | MATCH | Identifying the hatted m with a particular lift is a separate interpretation, I01. |
| A04 | T 33, 38–40: entropy subscripts retain the lifted measure | 11/405, theorem has `h_{\hat\mu}(T,P)=h_{\hat\mu}(S,P)=0`. | MATCH | Source entropies have not been calculated. |
| A05 | T 33, 37–40: both T and S, and P in both terms | 11/405, the same line contains both T and S and explicitly retains P. | MATCH | No replacement by circle-map entropy or total entropy is inferred. |
| A06 | T 33: both displayed partition entropies equal zero | 11/405, the theorem's complete conclusion ends `=0`. | MATCH | A match to a printed conclusion does not establish that conclusion. |
| A07 | T 21–22, 38–40; S 54–59, 84–85: numbered versus circle wording | 11/405 has lifted measure, shifts and P; 1/395 abstract has original T0,S0 and no P. | MATCH | The correspondence or equivalence of these formulations is not proved. |

## Literal circle attributions

| ID | Subject locator and clause | Decisive primary wording / notation and locator | Result | Remaining limit |
| --- | --- | --- | --- | --- |
| B01 | T 44–50; K 46–51: original domain and multiplier maps | 1/395 abstract defines multiplication by p and q mod 1 on `[0,1)`; 2/396 Section 2 names `T0(x)` and `S0(x)` likewise. | MATCH | `R/Z` is the account's declared circle representation, not a literal source symbol. |
| B02 | S 4–6, 61–64; T 45, 53–58; K 46–52: Borel probability, both invariances | 5/399 Section 3: space of all `T0 and S0 invariant borel probability measures on [0,1)`. Abstract 1/395 says Borel and both invariances but does not itself say probability. | MATCH | The account correctly identifies Section 3 as supplying the explicit probability convention. |
| B03 | T 57; K 51: pushforward equations | 1/395 abstract and 5/399 explicitly say invariance under both original maps. | MATCH | Pushforward notation is explanatory rendering of the stated invariances, not source transcription or a new invariance law. |
| B04 | S 5, 62; T 60, 63–64; K 54–55: generated-semigroup ergodicity | 1/395 abstract: `ergodic for the semigroup they generate`; 5/399 identifies the extreme points of the joint invariant class as ergodic measures. | MATCH | The invariant-set characterization is separated in I05. |
| B05 | T 63–64: separate ergodicity is not a source hypothesis | The abstract's complete hypothesis on 1/395 requires ergodicity for the generated semigroup, without separate generator-ergodicity clauses. | MATCH | No implication between joint and separate ergodicity is proved. |
| B06 | S 61–63; T 66–74: outside Lebesgue, zero entropy under both original maps | 1/395 abstract: if the measure is not Lebesgue, `both T0 and S0 have entropy zero`. | MATCH | The dichotomy is compared to this explicit sentence, not derived from Theorem 4.9. |
| B07 | S 4–6, 63–64; T 75–82, 165–167: positive entropy for at least one generator | 1/395 introduction: `If either of the relatively prime pair has positive entropy ... then μ is Lebesgue measure.` | MATCH | No arbitrary semigroup-element entropy implication is asserted by this comparison. |
| B08 | T 83–85: no atomic classification of the zero-entropy alternative | 1/395 describes the atomic-or-Lebesgue conjecture; 2/396 says another method is needed for the 0-entropy case; 11/405 explicitly asks whether there are `0-entropy non-atomic invariant measures`. | MATCH | These exact statements support the open-status attribution; no conclusion about existence is reached. |
| B09 | T 83: measure-theoretic entropy terminology | 1/395 introduction uses positive entropy `with respect to μ`; 11/405 subscripts entropy by the measure. | MATCH | The label is explanatory terminology. No full definition of entropy or equivalence of entropy notions is verified. |

## Necessary explicit coding and measure definitions

| ID | Subject locator and clause | Decisive primary wording / notation and locator | Result | Remaining limit |
| --- | --- | --- | --- | --- |
| D01 | T 91–95: equal-interval labels and endpoints in the fixed pair | 2/396: `I_j=[j/(pq),(j+1)/(pq)]`, `j=0,...,pq−1`, and alphabet `Σ=(0,1,...,pq−1)`. | MATCH | The six labels are the commissioned fixed-pair specialization; no other bases assessed. |
| D02 | T 144–148: closed endpoints versus the word disjoint | 2/396 prints two closed square brackets while the preceding prose says `pq disjoint intervals`. | MATCH | The account reports the visible tension rather than proving disjointness or silently changing endpoint brackets. |
| D03 | T 95–98: follower direction for T and matrix entry | 2/396 defines `F_T(i)={j:i∈L_T(j)}` and says its elements are the subscripts of intervals covered by `T0(I_i)`; `a_{i,j}=1 iff j∈F_T(i)`. | MATCH | No transition matrix is computed; no inverse direction is substituted. |
| D04 | T 97–98: S followers and matrix | 2/396 similarly defines `F_S(i)` and `b_{i,j}=1 iff j∈F_S(i)`. | MATCH | The account's analogous definition follows explicit source wording, not a derived symmetry argument. |
| D05 | T 103: one-sided arrays and nonnegative indices | 3/397: `N={0,1,2,...}` and `Y⊆Σ^{N²}` consists of arrays `M_T-allowed on rows` and `M_S allowed on columns`. | MATCH | No claim that a coding construction satisfies these constraints is independently proved. |
| D06 | T 104: two-sided arrays | 4/398: `\hat Y⊆Σ^{Z²}` is the doubly infinite arrays with the same row and column rules. | MATCH | No closure or inverse-limit property is derived from this definition. |
| D07 | T 105: shift directions and reuse on both spaces | 3/397 calls T the left shift and S the down shift on Y; 4/398 reuses those names and directions on `\hat Y`. | MATCH | The word invertible in the account is classified separately, I06. |
| D08 | T 113–114, 144–145: one-sided coding map and Lemma 2.2 | 3/397 ends with Lemma 2.2's `natural almost 1-1 conjugation` and a φ(y) display; 4/398 continues `between (S,T,Y) and (S0,T0,[0,1))`. | MATCH | This is a statement/notation comparison, not a proof of conjugacy. |
| D09 | T 144–145: exactly one-to-one off V and two-to-one on V | 3/397 explicitly gives two representations on V; 4/398 final sentence of Lemma 2.2's proof says `φ is 1-1 off of V and precisely 2-1 on V`. | MATCH | The decisive explicit assertion is partly in a proof paragraph, which is permitted as wording. Its reasoning is not checked. |
| D10 | T 146–148: two consistent boundary choices | 3/397 boundary-coding prose says choosing the interval to the left/right must always choose left/right to satisfy the transition rules. | MATCH | No unique coding, endpoint case, or consistency is established independently. |
| D11 | T 138–142: exceptional set V | 2/396 prints `V={x∈[0,1):x=t/(p^n q^m), t,n,m∈Z}`. | MATCH | The account renames the integer exponents and specializes p,q; no rational-set membership is calculated. |
| D12 | T 112–115, 119–120: first-quadrant restriction and circle image | 4/398 names `\hatφ(\hat y)∈Y` as restriction to the first quadrant and `φ(\hat y)` as its image in `[0,1)`. | MATCH | The account's r and π names are explicitly explanatory; their identities are not literal source displays. |
| D13 | T 119–124; S 86–90: printed projection-notation tension | 4/398 immediately follows that distinction with `T0\hatφ=\hatφ T`, `S0\hatφ=\hatφ S`. | MATCH | The visible use of the restriction symbol with original maps is accurately disclosed. No typed repair is certified. |
| D14 | T 106: circle class `\mathcal M` | 5/399 first paragraph defines `\mathcal M` as all joint original-map invariant Borel probabilities on `[0,1)`. | MATCH | Weak compactness or convexity mentioned by the source receives no verdict. |
| D15 | T 107: `\mathcal M_0`, extreme points and ergodic measures | 5/399: `The extreme points, M0, are the ergodic measures.` | MATCH | The extreme-point/ergodic identification is compared as an explicit assertion, not proved. |
| D16 | T 108: description of the joint lifted probability class | 5/399 after Corollary 3.2: `Let M be the T and S invariant borel probability measures on \hat Y`. | MATCH | The table's class **symbol** differs; I07 addresses this explicitly instead of certifying a literal hatted-M definition. |
| D17 | T 109, 153–154: lifted ergodic class and zero exception | 5/399 same sentence names `\hat M_0`, `the ergodic ones, excluding the point mass at 0`. | MATCH | The source wording is preserved without resolving which symbolic-zero representation it intends. No point-mass evaluation. |
| D18 | T 36–37, 110: partition P | 5/399: `Let P be the partition of \hat Y according to symbol \hat y(0,0)`. | MATCH | The finite alphabet explains the account's finite-partition terminology; no entropy identity is derived. |
| D19 | T 150–151: Lemma 3.1's class and exceptional points | 5/399: `If μ∈M and x∈V, x≠0 then μ(x)=0`. | MATCH | Account's singleton notation is explanatory. No invariance argument or point mass is evaluated. |
| D20 | T 128–129, 151–153: Corollary 3.2's restriction and unique lift | 5/399: `Any measure μ∈M with μ(0)=0 lifts to a unique T and S invariant borel probability measure on \hat Y`. | MATCH | The exclusion is retained; the correspondence and uniqueness are not independently established. |
| D21 | T 126–129: inverse-limit wording | 5/399 Corollary 3.2 proof explicitly states `\hat Y is the inverse limit of Y under the action of (TS)`. | MATCH | This explicit description may be compared despite its placement in a proof. The claimed inverse-limit construction is not verified. |
| D22 | T 129–130: ergodic measures lift to ergodic measures | 2/396 introduction says any invariant and ergodic Borel measure on `[0,1)` lifts to an invariant, ergodic Borel measure on the symbolic cover. | MATCH | No combination with the unique-lift clause or zero exception is proved. |
| D23 | T 130–132: Lebesgue and projection notation | 10/404 Theorem 4.5 says `μ=m is Lebesgue measure`; its opening proof line says `μ=φ(\hat μ)`. | MATCH | Only these explicit notation clauses receive a verdict. The symmetric-point hypothesis/conclusion and the proof do not. |

## Literal Corollary 4.10 and separate circle attribution

| ID | Subject locator and clause | Decisive primary wording / notation and locator | Result | Remaining limit |
| --- | --- | --- | --- | --- |
| K01 | K 17–21: location, fixed pair, no repeated coprimality clause | 11/405 Corollary 4.10 follows Theorem 4.9 and its line has no GCD clause. | MATCH | Retaining the fixed-pair/coprimality context is disclosed; no arbitrary-base corollary is reviewed. |
| K02 | K 28, 33–38: unhatted μ in hatted `\mathcal M_0` | 11/405 visibly prints `μ∈\hat M_0`. | MATCH | The account retains the source ambiguity rather than transcribing an unhatted class as literal. |
| K03 | K 28: excluded unhatted m | 11/405 corollary prints `μ≠m`, without hats on these two measures. | MATCH | The source line is not made consistently lifted or consistently circle-typed here. |
| K04 | K 30, 35–36: original maps T0 and S0 | 11/405 prints `both T0 and S0`. | MATCH | Original maps have not been replaced by invertible two-sided shifts. |
| K05 | K 30, 56–59: μ-almost-sure qualifier | 11/405 ends `are μ-a.s. invertible`; 1/395 abstract also says `μ-almost surely invertible`. | MATCH | No global-invertibility claim is source-supported; measurable inverse unpacking is I08. |
| K06 | K 42–59: separate circle attribution with joint hypotheses | 1/395 abstract states the original-map almost-sure conclusion under both invariances and generated-semigroup ergodicity, outside Lebesgue; 5/399 supplies probabilities. | MATCH | This source attribution is independent of repairing the printed corollary's class glyph. No equivalence proof is attempted. |
| K07 | K 33–38; S 86–90: notation ambiguity identified | 5/399 puts `\hat M_0` in the lifted setup; 11/405 uses it with unhatted μ,m and original maps. | MATCH | Describes the visible mismatch of notation. No erratum or intended corrected theorem is accepted. |

## Page crosswalk, edition and holding

| ID | Subject locator and clause | Primary witness | Result | Remaining limit |
| --- | --- | --- | --- | --- |
| P01 | S 31–36: author, title and journal edition | File 1 header: `Ergod. Th. & Dynam. Sys. (1990), 10, 395–406`; title `×2 and ×3 invariant measures and entropy`; author `DANIEL J. RUDOLPH`. | MATCH | Journal abbreviation expanded by the account; no other edition consulted. |
| P02 | S 33–34: receipt and revision dates | 1/395: `Received 8 September 1987 and revised 22 October 1989`. | MATCH | Visible metadata only, not publication-history research. |
| P03 | S 35–36: DOI and CUP footer | 1/395 footer contains `https://doi.org/10.1017/S0143385700005629` and `Published online by Cambridge University Press`. | MATCH | Link not opened. |
| P04 | S 40–41: file length, hash and page count | Opaque pinned Git/byte checks give 463520 bytes and the selected SHA-256; selected pdfinfo gives 12 pages. | MATCH | No unselected page was decoded. |
| P05 | S 70, 78–79; T 44; K 42: file 1 / printed 395 | Own file-1 image shows article range 395–406 in the journal header; file 2 carries 396. | MATCH | File 1 has no separate running 395 glyph; the precise visible basis is the article header. |
| P06 | S 71, 78–79; T 91, 126: file 2 / 396 | Own file-2 image running header shows 396. | MATCH | No other passage coverage follows from pagination. |
| P07 | S 72; T 103: file 3 / 397 | Own file-3 image running header shows 397. | MATCH | Same limit. |
| P08 | S 73; T 104, 119: file 4 / 398 | Own file-4 image running header shows 398. | MATCH | Same limit. |
| P09 | S 74, 78–79; T 106–110; K 44: file 5 / 399 | Own file-5 image running header shows 399. | MATCH | Same limit. |
| P10 | S 75; T 130–132; K 76: file 10 / 404 | Own file-10 image running header shows 404. | MATCH | Only the named Lebesgue/projection wording is substantively compared. |
| P11 | S 76, 78–79; T 17; K 17: file 11 / 405 | Own file-11 image running header shows 405 and both selected numbered results. | MATCH | No result following onto file 12 is included. |

## Interpretive attribution and explicit limits

| ID | Subject locator and interpretation | Source support and boundary | Result | Classification / remaining limit |
| --- | --- | --- | --- | --- |
| I01 | T 36, 130–133: `\hat m` is the lift of Lebesgue probability | 11/405 uses `\hat m`; 10/404 explicitly names unhatted m as Lebesgue and `μ=φ(\hat μ)`; 5/399 states a conditional unique lift. | UNRESOLVED | The account assembles these passages to identify a lifted m. No direct definition of `\hat m` as the unique Lebesgue lift was found in this packet. Checking the assembled identification would require the lift/zero-mass correspondence excluded here. This is not a claim that the identification is false. |
| I02 | T 112–115, 118–124: r, φ, π and π=φ∘r | 4/398 explicitly supplies restriction and circle-image descriptions but mixes symbols in the next display. | MATCH | Declared explanatory names/composition. They are not presented as the printed consistently typed display. No correctness of a repaired construction is certified. |
| I03 | T 116–117: πT=T0π, πS=S0π and `π_*\hat μ=μ` | 4/398 printed display uses `\hatφ`; 10/404 gives projection wording. | UNRESOLVED | The account clearly labels the naming explanation, but its consistent commuting/pushforward identities require a correspondence beyond a literal transcription. No typed repair or lift proof was performed. |
| I04 | T 61; K 54–55: semigroup written `{T0^a S0^b:a,b≥0}` | 1/395 says generated semigroup; 2/396 names the multiplier maps. | MATCH | Declared explanatory description of the named semigroup, not a claimed literal source formula or entropy statement about every element. No additional result is inferred. |
| I05 | T 61–64: invariant-set characterization introduced by “Equivalently” | 1/395 says generated-semigroup ergodicity; 5/399 identifies ergodic measures, but neither prints this full measurable-set/modulo-null-set characterization. | UNRESOLVED | An explanatory equivalence, not explicitly supplied in this packet. No proof of its equivalence or joint/separate ergodicity implication is commissioned. |
| I06 | T 105: the two-sided shifts are invertible | 4/398 defines doubly infinite arrays and left/down shifts; 2/396 mentions a Z² subshift. | UNRESOLVED | Invertibility of those shifts is an explanatory consequence here; no independent inverse or preservation argument is performed. It is not substituted for the original-map conclusion. |
| I07 | T 98–108: hatted `\mathcal M` in the dictionary | The 5/399 defining line actually prints **unhatted** `\mathcal M`, followed by hatted `\mathcal M_0`; own 400-dpi crop makes the distinction clear. The table uses `\widehat{\mathcal M}`. | UNRESOLVED | There is a concrete glyph difference. The table's announcement that its notation “separates the spaces and the maps” supports an explanatory-normalization reading; it does not explicitly identify this particular source spelling change. Do not cite the table symbol as literal source transcription. This is not a demonstrated false definition or a mismatch in Theorem 4.9 itself. |
| I08 | K 56–59: measurable inverse up to almost-sure equality | 1/395 and 11/405 say `μ-almost surely invertible`, but do not print this expanded measurable-inverse definition. | UNRESOLVED | Conventional explanatory unpacking, not an independently checked consequence. The retained almost-sure rather than global qualifier matches (K05). |
| I09 | T 156–157: δ0 fixes support and has zero entropies | 2/396 defines the original maps; 5/399 refers to a fixed point and excludes the point mass at 0 in the lifted ergodic wording. No explicit δ0 entropy computation appears in the packet. | UNRESOLVED | Author's boundary reasoning. No map evaluation, entropy calculation or deduction is performed here. |
| I10 | T 157–161; K 62–66: every other jointly ergodic circle measure has no atom at zero, so it falls under the unique lift | 5/399 explicitly supplies only the zero-at-zero hypothesis and the excluded-point-mass wording; 2/396 states ergodic lifting. | UNRESOLVED | The account combines these into a boundary case analysis. That implication is not explicitly supplied by the compared statements and remains outside source-only assessment. |
| I11 | K 61–62: δ0 satisfies invertibility because both maps fix zero | Original maps are defined on 2/396 and the general almost-sure assertion is on 1/395. | UNRESOLVED | The particular example and its stated reason are not evaluated; no inverse is deduced. |
| I12 | T 148, 152–154, 160–161; K 66–68: no global endpoint uniqueness, no all-measures unique lift, no extra non-atomicity assumption | 3–4/397–398 explicitly retain two boundary representations; 5/399 Corollary 3.2 assumes μ(0)=0; the abstract's hypotheses do not impose non-atomicity. | MATCH | Literal limitations/hypothesis comparisons only. No classification of all atomic measures or selection over zero is proved. |
| I13 | S 64–66; T 165–171; K 89–91: arbitrary semigroup-element positive entropy is not supplied by this extraction | 1/395's positive-entropy sentence concerns `either of the relatively prime pair`; no compared statement in the seven pages explicitly states the broader hypothesis. | MATCH | The source account expressly preserves this as an attribution limit. Mathematical truth of the broader implication remains UNRESOLVED, not refuted and not absent from all literature. |
| I14 | T 74–85; K 42–59: separately cited circle statements versus derivation from lifted formula | 1/395 directly supplies the two original-map zero-entropy and almost-sure-invertibility statements and the positive-entropy introduction sentence. | MATCH | Their attribution can be compared directly without proving positive/zero-entropy/invertibility/lift equivalences. The source's word “Equivalently” receives no mathematical endorsement. |

## Consumer slice only

No affine-balance, AIR+, integer-origin or H1 wording occurs in these 779 bytes.
No missing application language is reconstructed from surrounding text. All
bytes were admitted for source-facing assessment; the standing label's historical
truth below is context rather than an independently audited fact.

| ID | Exact consumer locator | Primary/account comparison | Result | Remaining limit |
| --- | --- | --- | --- | --- |
| C01 | C original lines 228–229, relative `[0,144)`: p=2,q=3 and circle/measure-convention locators | 1/395 original-map abstract/introduction and 5/399 probability convention; account T 19–22, 44–58. | MATCH | Fixed-pair attribution only. |
| C02 | C lines 229–231, relative `[72,288)`: Borel probability, both multiplier invariances, joint semigroup ergodicity | 1/395 and 5/399 explicitly supply these qualifications; T 53–64 retains them. | MATCH | No separate generator-ergodicity assumption or consumer invariance proof is inferred. |
| C03 | C lines 231–232, relative `[217,333)`: at least one generator has positive entropy, yielding Lebesgue | 1/395 introduction uses either of the relatively prime pair; T 75–82, 165–171 separates that condition. | MATCH | No proof of the source implication. |
| C04 | C lines 232–234, relative `[288,478)`: broader semigroup-element wording explicitly unsupported here | The consumer itself quotes and disclaims the broader phrase; this agrees with T 165–171 and the narrower primary sentence on 1/395. | MATCH | It is not an affirmative broader source attribution. No entropy implication is tested. |
| C05 | C lines 235–237, relative `[478,712)`: account distinguishes circle statement from lifted Theorem 4.9 and its page | T 21–40 and 44–85 visibly separate them; 11/405 numbered line has lifted measure, shifts and P. | MATCH | No equivalence or circle transport is established. |
| C06 | C line 237, relative `[636,712)`: retains notation and point-mass qualifications | T 30–40, 109, 119–124, 150–161 preserve the numbered theorem's symbols and explicit zero/lift restrictions. | MATCH | This supports the focused preservation claim. It does not certify every explanatory glyph or derived point-mass claim; I01–I11 remain applicable. |
| C07 | C line 238, relative `[712,779)`: `claims checked; source proofs are not verified` | The frozen accounts explicitly declare these limits: S 47–51; T 183–200; K 72–82. | MATCH | MATCH concerns consistency of the stated attribution boundary. Historical performance of author checks and existence of any other proof audit are NOT_ASSESSED. This report does not use the label as its warrant. |
| C08 | C whole relative `[0,779)`: does the slice present the circle source as establishing a separate consumer law? | It states source hypotheses, conclusion, distinction and limitations; it contains no asserted consumer law or claimed proof of one. | MATCH | No surrounding consumer argument, status, affine relation, AIR+, H1, integer-origin or Collatz fact is assessed. |

## Deliberately unassessed context

| ID | Subject locator | Source or input boundary | Result | Reason |
| --- | --- | --- | --- | --- |
| N01 | S 42–43, 47–51, 68–82; T 183–191, 196–200; K 72–76, 81–82 | Accounts describe historical reading, text searches, proof standing and holding access. | NOT_ASSESSED | Own selected-page readability and exact identities are recorded; neither historical author access nor unencrypted-file status is certified. No author aids, intervening pages or prior records were read. |
| N02 | T 193–195; K 78–80 | Proofs visibly follow the selected results on 11/405. | NOT_ASSESSED | Their locations were observed; dependency use and proof validity receive no verdict. No proof from another page was sought. |
| N03 | S 94–109; T 173–179; K 84–91 | Descriptions of consumer use, open obligations, prospective claims and other sources. | NOT_ASSESSED | Context only outside C's exact excerpt. No consumer fact, countermodel, AIR+, H1, integer-origin bridge, claim standing or external result was adjudicated. |
| N04 | Other results and proofs encountered on file pages 1–5,10,11 | Full selected pages were permitted contextual reads. | NOT_ASSESSED | Only the rows above receive findings. No proof, entropy computation, coding deduction, point-mass evaluation, source theorem equivalence, or mathematical refutation was carried out. |

## Classification summary

All required literal comparisons have readable witnesses and are completed.
The supported literal clauses are A01–A07, B01–B09, D01–D23, K01–K07 and
P01–P11. No contradictory literal claim is established. The account's hatted-M
**symbol** differs from the explicit source glyph, but its explanatory status is
qualified under I07 rather than mislabeled a demonstrated false definition.

Unresolved source-facing interpretations are I01, I03, I05–I11. These are
completed classifications of mathematical or notational interpretations, not
missing source access. C01–C08 preserve the selected consumer's source-facing
boundary, subject to their row-specific limits. N01–N04 are explicitly outside
assessment. No source proof, application, equivalence, tier or historical author
coverage is accepted by inference.
