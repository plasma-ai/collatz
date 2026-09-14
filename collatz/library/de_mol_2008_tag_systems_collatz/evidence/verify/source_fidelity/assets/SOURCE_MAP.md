# Clause map: frozen De Mol source account and consumer

Subject commit `6655b1716df715c0c7e36b51b1c4d3f763bec682`, tree
`d171f031f7c235b7330dc8dcd179c8854989bbb9`.
Primary SHA-256
`72ddd0fbecb7b023a44c2b85b66d5163288701ddeac2fb76ce015ea1467ba9bc`;
only one-based file pages 1, 2, 5, 6, 7, 8.

Exact path keys used below:

- **S** = `collatz/library/de_mol_2008_tag_systems_collatz/_index.md`.
- **T** = `collatz/library/de_mol_2008_tag_systems_collatz/theorem_2_1.md`.
- **C** = `collatz/theory/models_computation/L17_tag_system_equivalence/_index.md`,
  only whole-object bytes `[5756,6344)`, excerpt SHA-256
  `f5573698233838adf607ff8cb00767a9e6275efd3ba09144d547dfe1be64e7cc`.

S/T locators are inclusive source line numbers, obtained from the full frozen
files. C locators are **half-open relative byte intervals** in the raw excerpt;
they are not rounded to lines. All p. 2/5/6/7/8 locators below are both file
and printed page numbers; file page 1 has no printed numeric label.

MATCH means the indicated wording or disclosed attribution matches at the
stated level, never that its mathematical content was proved. UNRESOLVED
marks an unspecified convention, interpretation whose truth is outside this
review, or a source-facing ambiguity. NOT_ASSESSED marks context or excluded
correctness questions. There are no MISMATCH rows: no literal contradiction
was established. A missing-support statement is limited to this packet.
Images supply the notation/layout evidence; the independently extracted
page text was also read as an aid. Parentheses and typographic reflow in this
map describe the printed formulas; no algebraic substitution is being made.
In these plain-text transcriptions, `alpha` and `mu` name the visually read
Greek letters α and μ, `N` denotes the printed ℕ, and `C'` denotes the printed
C′. The source's Latin `v`, primes and subscript placement are retained; the
images supply the exact typography.

## Literal clauses and necessary explicit definitions

| ID | Subject locator and assertion | Decisive primary wording/notation and locator | Result and remaining limit |
| --- | --- | --- | --- |
| L01 | S28; T16: author and title | File p. 1 title: *Tag systems and Collatz-like functions*; author Liesbeth De Mol. | MATCH. Journal citation/history is separated in N01. |
| L02 | S34–37; T17: held manuscript date/footer | File p. 1 footer: “Preprint submitted to Theoretical Computer Science”; “22nd October 2007”. | MATCH. This supports the manuscript identity and displayed date, not a journal-edition comparison. |
| L03 | S34,41–44; T17: 17 pages, bytes/hash, password-free reading | `pdfinfo`: Pages 17, Encrypted no, File size 196655 bytes; independently hashed retained PDF has the commissioned SHA-256. All selected pages rendered without password. | MATCH for those mechanical facts. “Original filename” is historical context, N01. |
| L04 | S37–39,61–64; T17–25: file pagination and section locations | Images: file p. 1 title page without numeric label; file pp. 2,5,6,7,8 have the corresponding printed numbers. Section 1.1 starts on 2; section 2 opens on 5 and continues on 6; section 2.1/theorem/rules/displays are on 7, counts/explanation/final paragraph on 8 before 2.2. | MATCH. No positions on other pages or journal pages were inspected. |
| L05 | T29–31: theorem's function name | P. 7, Theorem 2.1: “The function C(n)”. | MATCH. The quotation retains C rather than substituting C-prime. |
| L06 | T31: reducibility wording and system name | P. 7, same sentence: “is reducible to a tag system” followed by `T_C`. | MATCH. No stronger kind of equivalence, uniqueness, or correctness claim is supplied by this comparison. |
| L07 | T31,159–160: numerical parameters | P. 7, same sentence: `mu = 3, v = 2`. | MATCH. Together L05–L07 cover the full quoted sentence, including its period. |
| L08 | T34,87: input domain and theorem's quantifier boundary | P. 7 paragraph immediately after theorem: `Let Sigma = {alpha,c,y} and n in N.` The theorem sentence itself has no additional written quantifier or endpoint exclusion. | MATCH for printed domain and placement. N's zero convention remains I01. |
| L09 | T34–35: unary input and one-iteration wording | P. 7 same paragraph: “each iteration of C(n)” corresponds to production of string `alpha^{C(n)}` from string `alpha^n` in `T_C`. | MATCH as reported source assertion. No simulation is verified. |
| L10 | T33,57–58: alphabet and meaning of mu | P. 2, section 1.1 first paragraph: finite alphabet `Sigma = {a_0,a_1,...,a_{mu-1}}` of `mu` symbols. | MATCH. T abbreviates the explicit indexed alphabet by Sigma and its size. |
| L11 | T33,58: deletion/shift parameter | P. 2 same paragraph: “a shift number v in N”; subsequent update deletes its first `v` symbols. | MATCH for shift name/domain and the descriptive synonym deletion number. No convention for v = 0 is supplied or selected. |
| L12 | T58–59: associated productions and empty words | P. 2: “a finite set of mu words defined over the alphabet, including the empty word” (epsilon glyph); each corresponds to a letter, followed by the indexed production display. | MATCH as explanatory paraphrase: “one production word ... for each symbol; production words may be empty”. This is not an exact quote of the source's finite-set wording. No additional distinctness or mandatory-empty-production condition is inferred. |
| L13 | T60–61,64–65: choose the existing leftmost symbol and append its production | P. 2 paragraph following the production display: given initial word `A_0`, tag the word associated with its leftmost letter at the end of `A_0`. | MATCH. The account's “pre-step head” explains which printed `A_0` is referenced; its code/equivalence assertions remain I02–I03. |
| L14 | T61,65: update order and deletion amount | P. 2 same sentence continues “and deletes its first v symbols.” | MATCH. The account reports append, then delete. No alternate algorithm was executed. |
| L15 | T61–62; S60–61: length-based halting clause | P. 2: iteration continues until halting, “i.e. produces a word A_i, after i iterations, having a length smaller than v.” | MATCH for the length criterion. The source's produced-word wording does not explicitly settle the initial-word/time-zero treatment; I12–I14. |
| L16 | T39; S76: named C's domain | P. 5, opening of section 2: `Let C : N -> N be defined by:` | MATCH. N is transcribed, not silently restricted to positive inputs. |
| L17 | T40: C's even clause | P. 5 piecewise display: `C(n) = n/2` if n is even. | MATCH. Literal clause only. |
| L18 | T40; S76–77: C's odd clause | P. 5 same display: `3n+1` if n is odd. | MATCH. No example or comparison value was calculated. |
| L19 | T41; S77: C-prime even clause | P. 6 middle display: `C'(2m) = m`. | MATCH. The image shows a prime; the extracted aid renders it as `0`. |
| L20 | T41; S78: C-prime odd clause | P. 6 next displayed line: `C'(2m+1) = 3m+2`. | MATCH. The identity of this printed text is distinct from verifying an interpretation of p. 7. |
| L21 | T41–42: described as an equivalent form | P. 6 sentence introducing that display: “following equivalent form of the 3n + 1-function”. | MATCH as an attribution of source wording; no equivalence argument assessed. |
| L22 | T43,52–53; S78–80: name variation | P. 7 theorem/prose use `C(n)` and `T_C`; p. 8 count sentence prints `C_T` and `C(n)`; later p. 8 again uses `T_C`. | MATCH. These literal names are not normalized into one another. |
| L23 | T71–74: construction alphabet and shift | P. 7 post-theorem paragraph: `Sigma = {alpha,c,y}`; Theorem 2.1 states `v = 2`, `mu = 3`. | MATCH. Source letters differ from the account's declared corpus letters; I05–I08. |
| L24 | T78, source-production column | P. 7 first rule: `alpha -> cy`. | MATCH. Renamed right-hand column is a declared dictionary, not a source quote. |
| L25 | T79, source-production column | P. 7 second rule: `c -> alpha`. | MATCH, with same dictionary limit. |
| L26 | T80, source-production column | P. 7 third rule: `y -> alpha alpha alpha`. | MATCH: exactly three alpha symbols are printed. No execution of that production. |
| L27 | T73,84,96: unary exponent and general repetition notation | P. 7 first post-theorem sentence: `A^i` denotes a string A repeated i times; same paragraph uses `alpha^n`. | MATCH. “Repetition, not arithmetic power” is an explanatory reading of this explicit definition. No n = 0 convention is supplied. |
| L28 | T96–98: circle-above-arrow notation | P. 7 same sentence defines `A --circle-above-arrow--> B` as string B produced from A “after all the letters from A have been erased.” | MATCH. Arrow meaning is erasure completion; no fixed elementary-step count is in this definition. |
| L29 | T103,106: even case and first displayed arrow | P. 7 even paragraph: n of form `2m`; first display `alpha^n --circle--> (cy)^{n/2}`. | MATCH. No enabled-input bound is printed in that case label. |
| L30 | T107: even second arrow | P. 7 next display `(cy)^{n/2} --circle--> alpha^{n/2}`. | MATCH. The account joins the consecutive source displays; I10. |
| L31 | T110,114–115: odd case and output text | P. 7 odd prose says n of form `2m+1`, output `alpha^{3((n-1)/2)+2}` and explicitly prints `(= alpha^{3m+2})`. | MATCH. The equality is copied from the printed prose, not established by this review. |
| L32 | T113: odd first arrow | P. 7 odd first display `alpha^n --circle--> y(cy)^{(n-1)/2}`. | MATCH. No tag step or boundary input tested. |
| L33 | T114: odd second arrow | P. 7 odd second display `y(cy)^{(n-1)/2} --circle--> alpha^{3((n-1)/2)+2}`. | MATCH. The account retains the leading y and both exponent expressions. |
| L34 | T118–119,125: even total count | P. 8 first two sentences: efficient simulation “for any n”; if n is even, `C_T needs n iterations` to simulate one iteration of C(n). | MATCH for the stated count. The qualified table's domain and C-prime labelling are I04/I11. |
| L35 | T119–120,126: odd total count | P. 8 same count sentence: “with n uneven, n + 1”. | MATCH for the count and odd/uneven paraphrase. No exception at n = 1 is separately printed there. |
| L36 | T128–129: even-case explanation summary | P. 8 middle paragraph, after “To return to our encoding”: source says only the letter c will be scanned in B. | MATCH as attribution of the explanation. Its preceding modulo argument was read as context and not checked. |
| L37 | T129–131: odd leading deletion and y scans | P. 8 same paragraph: “the first leading c being erased when the last alpha in alpha^n has been scanned”; “scan the sequence of letters y”. | MATCH as explanatory paraphrase. No scanning or erasure was independently simulated. |
| L38 | T131–135: stated odd aggregate and leading-alpha erasure | P. 8 same paragraph prints aggregate `alpha^{3((n-1)/2)+3}` and says leading alpha “will be erased after the last y has been scanned”, yielding the desired result; p. 7 supplies the displayed `+2` endpoint. | MATCH as a summary of the source explanation, not an exact quotation: account says “when” where source says “after”. The timing/count argument remains unverified; the source's desired result is read from its display, not derived here. |
| L39 | T139–144; S63–64: final reachability wording and target | P. 8 last paragraph before 2.2: “for any n”, whether `C_n` will ever lead to 1 after finitely many iterations reduces to whether `T_C` will ever produce `alpha`; then “a reachability problem for T_C”. | MATCH as the reported wording. C_n is literally subscripted and unexplained in that paragraph. “Whole one-letter word” explains the target in the surrounding word/string terminology; no first-arrival, initial-time or halting equivalence is verified. |

## Interpretive source attribution

| ID | Subject locator and assertion | Explicit source support / classification | Result and remaining limit |
| --- | --- | --- | --- |
| I01 | T87–88: zero membership unspecified; T141–142: C_n retained | Pp. 2,5–7 print N; these passages do not explicitly say whether 0 belongs to N. P. 8 prints C_n without explaining that notation there. | UNRESOLVED conventions, faithfully exposed rather than repaired. No required literal comparison is missing; neither meaning is supplied by inference. |
| I02 | T64–66: enabled length at least v and `w[v:]` followed by `P(w[0])` | P. 2 gives the word-based update and length rule, not this indexing code or an explicit “enabled” definition. | UNRESOLVED as an operational reformulation. The pre-step head is textually supported by L13; the indexing formula was not checked against tag behavior or L17. |
| I03 | T67–69: deleting first is equivalent if the production is taken from the old head; shorter words not enabled | P. 2 prints append-then-delete and a produced-word halting criterion. | UNRESOLVED inference/alternative-description claim; not a literally stated source equivalence. No operation was reordered or executed here. |
| I04 | T88–92,125–126: positive inputs; even `n=2m>=2`, odd `n=2m+1>=3`, `m>=1` | Source p. 7 prints n in N and the two parity forms; p. 2 supplies the length rule. It does not separately print these enabled-input inequalities. T91–92 expressly labels them interpretive restrictions. | UNRESOLVED mathematical restrictions, accurately disclosed as additions. No inequalities or endpoint values evaluated. Positivity of L17's actual domain is NOT_ASSESSED. |
| I05 | T74–82: alpha maps to a, c to b, y to c, with renamed rules `a->bc`, `b->a`, `c->aaa` | P. 7 supplies only the source alphabet and left-side rule column (L23–L26). The right-side column is expressly headed “Renamed production”. | MATCH as a declared renaming boundary, not a quotation. The actual corpus definition and operational equivalence are NOT_ASSESSED. |
| I06 | T82–84: source c becomes corpus b; T_C becomes D | No D or corpus naming convention is printed in the selected primary. The account expressly says “Under this renaming”. | MATCH as disclosed corpus nomenclature. No claim that the primary literally names D or that L17 uses exactly this definition is accepted here. |
| I07 | T84: alpha^n becomes a^n | Primary p. 7 defines repetition and uses alpha^n; a^n is the account's declared renamed notation. | MATCH as declaration. No separate verification of the encoding in L17. |
| I08 | T84–85: source C-prime is L17 T; source C is charter C | Pp. 5–6 supply source names/formulas; the selected source packet contains no L17 charter or T definition. | MATCH only as explicit dictionary attribution; consistency with actual L17 definitions is NOT_ASSESSED. |
| I09 | S4–6,20–22,76–80; T5–7,43–51: displays are shortcut C-prime outputs; odd block does not compute charter 3n+1 | Literal spelling is in L17–L20, L29–L33. T47–49 explicitly calls the C-prime block identification this account's interpretation. “Shortcut” is account terminology, not the name in the theorem. | UNRESOLVED mathematical identification/non-computation claims. I compared formula text side by side without substitution, arithmetic or equality checking. The disclosure of interpretation is clear on T; digest descriptions inherit that qualification, not independent verification. |
| I10 | T98–101: erasure block, not elementary-step notation; combine consecutive displays; no additional inventory asserted | The circle-above-arrow definition is L28; p. 7 prints two separate arrows in each parity case. | MATCH as explanation of the defined notation and declared editorial joining. This does not establish any inventory of intervening words or a universal positive block length. |
| I11 | T120–126: enabled-output/count table and `alpha^m = alpha^{C'(n)}` / `alpha^{3m+2} = alpha^{C'(n)}` | Source prints outputs/counts, but not this restricted C-prime-labelled table. | UNRESOLVED interpretation. Literal n and n+1 counts match L34–L35; mathematical identification and restriction do not thereby become source hypotheses. |
| I12 | S81–83; T146: target alpha halted “because 1<2” | Source p. 2 prints length smaller than v; p. 7 prints v=2; p. 8 names alpha. It does not separately print that inequality or the endpoint sentence. | UNRESOLVED inference. I did not evaluate the inequality or operational conclusion. S's summary is categorical; T's “By” identifies a derivation. |
| I13 | T147–149: n=1 starts at the halted target, zero tag steps; reachability includes starting word | Source supplies unary notation, length criterion and “ever produce alpha”, but no separately explicit initial-target or time-zero convention in this packet. | UNRESOLVED inference/convention choice. T says “Reading reachability as including the starting word”, which exposes the chosen interpretation. |
| I14 | T148,152–153; S82–83: no following unary block or further simulated cycle visits | No explicit source sentence with these operational endpoint conclusions occurs in the packet. P. 8's broad one-iteration/count wording remains unqualified there. | UNRESOLVED operational inference; no continuation was simulated or excluded by a new argument here. |
| I15 | T149–152: source does not separately state n=1 exception; account excludes odd block/count there | P. 7 each-iteration and parity statements, p. 8 “for any n” and count sentence, contain no separately printed n=1 exception. | MATCH for the attribution boundary and declared restriction. The truth or necessity of the restriction is I04/I12–I14, not accepted from absence alone. |
| I16 | T87–92,146–153 together: explanation versus source hypotheses | T explicitly distinguishes added restrictions from the quoted theorem and introduces the endpoint argument with “By” and “Reading”. | MATCH for that separation, with UNRESOLVED inferential content in the preceding rows. No hypothesis is retroactively inserted into the quoted Theorem 2.1. |
| I17 | S51–58; T157–160,168–169: rules/encoding/displays/counts/target are construction provenance, stronger L17 clauses not theorem clauses | L05–L09 give the complete theorem sentence and attached wording; L23–L39 locate the construction text. That sentence does not enumerate full inventories, first-arrival statements, ordered checkpoints or composition. | MATCH for the literal attribution limit. No inference about what follows mathematically from the theorem or what L17 proves is made. |
| I18 | T134–135: parity paragraph is source explanation, not new verification | Source p. 8 contains the described explanation, L36–L38. | MATCH for disclosed explanatory standing. Its argument was not validated. |

## Context and expressly unassessed claims

| ID | Subject locator | Primary/context reference | Result and remaining limit |
| --- | --- | --- | --- |
| N01 | S28–31,44–47; T24–25,51: journal citation, bibliography record, original filename, edition/erratum histories | P. 1 supplies the manuscript identity/footer; the journal/bibliography and comparison histories are not established by this packet. | NOT_ASSESSED as bibliographic/history claims. The account distinguishes them from file pagination. No outside location was opened. |
| N02 | S55–58; T157,162–167: L17 self-contained proof, stronger word lists, first arrivals, checkpoints, totals, halt location, orbit interleaving/composition/halting equivalence | These are the accounts' descriptions of an entirely excluded proof. | NOT_ASSESSED. No linked proof or surrounding consumer body was read; only the claimed application boundary is recognized in I17. |
| N03 | S60–74; T171–180: historical author claims-checked status, full-page reading and no proof verification | Those are authored history and standing labels, not evidence for this review. | NOT_ASSESSED as historical facts. The visible wording disclaims independent acceptance; no stronger historical warrant is inferred. |
| N04 | S69–74; T173–178: general definitions/2.2 are context; other pages/results unextracted | P. 6's general function definition, p. 7 introductory generalization discussion, and p. 8 section 2.2/Theorem 2.2 were actually read as allowed context only. | NOT_ASSESSED mathematically, including the minimal-condition remark on p. 8. No other PDF page was rendered/extracted or opened. No verdict on Theorems 2.2/2.3 or universality. |
| N05 | S16–22 and frontmatter; T frontmatter and links | Catalog and metadata labels introduce the frozen authored account; assessed substantive summary clauses are mapped above. | NOT_ASSESSED as navigation/history assertions. No catalog link expanded the read set. |

## Exact consumer slice: source-facing wording only

| ID | Consumer relative bytes and exact phrase/coverage | Comparison source | Result and remaining limit |
| --- | --- | --- | --- |
| C01 | `[0,74)`: “De Mol's three-symbol construction, parity displays and stated step counts” | P. 7 theorem/rules/displays and p. 8 count sentence, L07/L23–L35. | MATCH. The qualifier “stated” limits the count attribution; no count verification. |
| C02 | `[75,150)`: section 2.1, held 22 October 2007 manuscript, PDF pp. 7–8 | P. 1 footer; p. 7 section 2.1 and p. 8 continuation before 2.2, L02/L04. | MATCH. No journal pagination substituted. |
| C03 | `[151,238)`: link labelled “page-located source account” | The linked path is precisely the admitted T account, whose locations were compared in L04. | MATCH as source-account reference; its links to other material grant no access. |
| C04 | `[239,301)`: “records claims-checked provenance (source proofs not verified)” | S60–67,74 and T171–180 visibly make those limited standing declarations. | MATCH as report of declared source standing. NOT_ASSESSED as certification of author history or source-proof truth; no independent-acceptance or tier promotion is printed here. |
| C05 | `[317,369)`: “printed C versus displayed C-prime (= T) discrepancy” | Pp. 5–8 supply the literal names/formulas; T47–49 labels C-prime block identification an interpretation and T84 labels T corpus terminology. | UNRESOLVED attribution ambiguity. P. 7's displays do not themselves name C-prime or T. The phrase can summarize the account's qualified interpretation, but omits that explicit distinction within the slice. No mathematical dictionary/equality check. |
| C06 | `[374,446)`: “the n = 1 halt” + raw newline + “endpoint under the source's length convention (PDF p. 2).” | P. 2 explicitly supplies the length criterion, L15; T146–153 supplies the endpoint interpretation, I12–I15. | UNRESOLVED attribution ambiguity. “Under” can mark derivation, and the sentence attributes recording to the account; it is not a demonstrated misquote. The source page does not separately state n=1/initial halt, and this review gives no inferred endpoint acceptance. |
| C07 | `[447,588)`: starts “This is not a proof” + newline + “dependency”; continues inventories, first arrivals, composition and self-contained argument | Expressly commissioned context-only tail; exact raw bytes retained. | NOT_ASSESSED. No proof-dependency, inventory, first-arrival, composition or self-containedness finding is made. |

Other bytes within `[0,447)` are spacing, newlines and connectives joining
these phrases, including “including the” and “and”; they add no separate
source clause. The assessment boundary at byte 447 lies inside a physical
line, immediately before “This”. The raw excerpt ends in a space, not a newly
appended newline. No surrounding bytes were recovered for this map.

All required questions A1–A5, B6–B8 and C9 have explicit comparisons or
classifications above. There is no missing required literal clause. UNRESOLVED
inferences and conventions stay unresolved; these rows are not evidence that
their mathematical conclusions are false. See REPORT for the overall
COMPLETE_WITH_FINDINGS assessment and its limits.
