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
