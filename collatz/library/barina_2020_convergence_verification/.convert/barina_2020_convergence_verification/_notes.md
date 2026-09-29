## 2026-09-23T12:58:51Z repair by the repair pass: full rewrite of the marker seed into faithful Markdown (all 8 pages)

canonical after: sha256 a3c4a02e67543fc1792f3577704b6d8859d923ef016fbb9a12f2c8af66b84706

- Removed the manuscript cover line "The Journal of Supercomputing manuscript No. (will be inserted by the editor)" (page 1), which the seed carried as an H3 heading; kept "Received: date / Accepted: date" as it is body text of the manuscript.
- Moved the author affiliation block (page 1 footer: Centre of Excellence IT4Innovations ... E-mail) from the middle of the Introduction to directly under the author line.
- Normalised heading levels: H1 title; H2 for sections 1-6, Acknowledgement and References (the seed mixed H2 and H4).
- Joined three paragraphs that the seed split at page breaks with footnote text inserted between the halves: "By examining his program on our AMD | Ryzen Threadripper" (pages 2-3), "which is exactly 2 | gigabytes" (pages 5-6), "verify this conjecture for all | numbers below 2^68" (pages 6-7).
- Footnotes 1-5 became Markdown footnotes [^1]-[^5] with definitions after the references, following the library's other canonicals; the seed inlined them at page positions.
- Table 1 (page 7 float) placed directly after the paragraph that cites it instead of between the two halves of a sentence; cells "37<br>2" -> $2^{37}$ etc., speeds "1.31 × 1012" -> $1.31 \times 10^{12}$; caption kept below the table as in the PDF.
- Equations (1)-(5): the seed left each equation number on a stray line after the display; moved into \tag{}. Equation (6): restored the trailing comma present in the PDF. Equation (7) unchanged.
- Algorithms 1 and 2 (pages 4-5): the seed's code blocks had the exponents of 3^α/2^α (line 5/4) and 2^β (line 8/7) detached onto separate lines; rewritten as step lists with inline math in the format the Barina 2025 sibling canonical uses.
- All inline mathematics converted from <sup> HTML or bare digits to LaTeX; exponents the seed flattened to digits: 266.4, 227.3, 225.7, 271, 272.3, 240.25, 229.9, 262.3, 245.67, 224.78, 268, 240−34, 19×2 58; also T k (n), T<sup>2</sup> (n), n 2, O(2^N), Max(n), odd(n_L), αs.
- Hyphenation: "state-ofthe-art" -> "state-of-the-art" (page 2); reference 11 "recordholders" -> "record-holders" (the PDF breaks the line at "record-"; the published title of the 1999 paper carries the hyphen).
- Diacritics: "Tom´as" -> "Tomás" (page 3, twice); reference 1 "Uber die L¨ange ... Die ¨ Wurzel" -> "Über die Länge nicht-trivialer Collatz-Zyklen. Die Wurzel".
- References: one numbered list (the seed had item 1 as a paragraph and 2-12 as bullets); rejoined the DOIs split at line ends in refs 9 and 12 and the year range "(1963– 1999)" in ref 2; $3x+1$ in math where the PDF sets x in italics (refs 2, 3, 11, 12), plain text where it is roman (refs 6, 8, 9).
- Stripped marker's internal anchors (<span id="page-..."> and (#page-...) links on citations and section references).
- Kept the PDF's own glyphs and wording: the author's closing-quote pairs (”interlaced”, ”e-Infrastruktura CZ”, ”IT4Innovations ... LM2015070”), curly apostrophes in "Post’s" and "Ulam’s", "(2000-2009)" with a hyphen, and the prose as written ("have indeed be checked", "This also include", "The largest know path record").
- Checked by a word-sequence diff of the canonical's prose against the pymupdf text layer of all 8 pages (running headers dropped, line-end hyphens rejoined): the only differences are the intended ones above.
- Open: nothing unreviewed. All 8 pages were read; pages 3, 4, 5, 7 and 8 were also checked against 150 dpi page images for the equations, algorithm superscripts, Table 1 and reference diacritics. The placement of Table 1 and of the affiliation block is a layout choice recorded here, not a text change.

## 2026-09-29T06:09Z passage check after the repair: three page-turn splits, Table 1 and the roman "3x+1" of three references re-applied; three line-end hyphens rejoined

canonical after: sha256 a9449fd2ac0ee3d036095271356bc1a2e52340b78c065fdfa331e741053a7c0d

- Cover line (page 1): survived. The repair also drops "The Journal of
  Supercomputing manuscript No. (will be inserted by the editor)" and keeps
  "Received: date / Accepted: date" as body text.
- Affiliation block (page 1): stands as the repair placed it, at its page-1
  footer position between the Introduction's first and second paragraphs; a
  layout choice under the rule, not a misreading, so the move under the author
  line is not re-applied.
- Heading levels: survived (H1 title; H2 for sections 1-6, Acknowledgement and
  References).
- Page-turn joins: re-applied, all three. The repair split "on our AMD | Ryzen
  Threadripper" (pages 2-3) around the footnote 1 body, "exactly 2 | gigabytes"
  (pages 5-6) around the footnote 4 body, and "for all | numbers below 2^68"
  (pages 6-7) around the footnote 5 body, Table 1 and its caption. Each
  sentence is rejoined; each footnote body now follows the paragraph that
  carries its marker, keeping the repair's page-position footnote style.
- Footnotes [^1]-[^5]: markers survived. The repair defines them at their page
  positions rather than after the references, and that stands.
- Table 1 (page 7): cells survived ($2^{37}$ and the other sieve sizes, the
  speeds as $1.31 \times 10^{12}$ etc., caption below the table). Placement
  re-applied: the float sat inside the sentence "for all | numbers below 2^68"
  and is back directly after the paragraph that cites it.
- Equations (1)-(7): survived (numbers in \tag{}, trailing comma in (6); every
  case line agrees with pages 3-5 and 7).
- Algorithms 1 and 2 (pages 4-5): survived as step lists with the exponents of
  $3^\alpha / 2^\alpha$ and $2^\beta$ intact.
- Inline mathematics: survived; every exponent in the list (2^66.4 through
  19 x 2^58), $T^k(n)$, $T^2(n)$, $n^2$, $O(2^N)$, Max(n), odd(n_L) and the
  alphas checked against the pages.
- Hyphenation "state-of-the-art" (page 2) and "record-holders" (reference 11):
  survived.
- Diacritics "Tomás" (page 3, twice) and reference 1: survived.
- References (page 8): the numbered list, the rejoined DOIs of references 9 and
  12 and "(1963–1999)" in reference 2 survived. Re-applied the roman "3x + 1"
  of reference 6 and "3x+1" of references 8 (twice) and 9, which the repair set
  as $3x+1$: at 300 dpi and in the PDF's font layer the x there is the roman
  text font, while references 2, 3, 11 and 12 use the math italic and keep
  $3x+1$.
- Marker anchors: survived (none present).
- The PDF's own glyphs and wording: survived (the closing-quote pairs, the curly
  apostrophes in "Post’s" and "Ulam’s", "(2000-2009)", "have indeed be
  checked", "This also include", "The largest know path record").
- Other defects fixed (page 4): the paragraph before Algorithm 1 kept three
  line-end hyphens inside words ("con- sidering", "di- visions" and
  "precom- puted"); rejoined to "considering", "divisions" and "precomputed" as
  the page reads.
- Word-sequence diff of the pre-repair canonical against the checked one: the
  only remaining differences are the layout choices above, the multi-line
  display formatting, and spacing inside inline math.
- Open: the three paragraphs of page 4 ("We have realized", "Thus the
  multiplying", "There is seemingly") are still transcribed with a hard line
  break (two trailing spaces) at every page line, unlike every other paragraph;
  left as the repair made them, since the check does not reflow.
