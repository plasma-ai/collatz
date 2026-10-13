## 2026-10-13T02:55Z render repair from the paper's TeX: 225 equation labels, 119 equation references, 182 cross-references, 71 bare cross-reference numbers, 97 citations and 30 reference-list labels now read as printed; four broken inline formulas rejoined

- Pages 5-90, display math: the 225 equation labels pandoc left inside display
  math, such as `\label{alg:progression-conditions}`, became the numbers the PDF
  prints beside those equations, from `\tag{2.1}` to `\tag{A.12}`; KaTeX rejects
  `\label` in math.
- Pages 6-90, prose: the 119 equation references left as label keys, such as
  "(eq:kummer-frobenius-test)", now read as printed, such as "(2.5)".
- Pages 6-70, prose: the 182 cross-references left as bracketed label keys, such
  as "[sec:theta,sec:reflection]", now read as printed, such as "Sections 5 and
  6".
- Pages 8-86, prose: the 71 cross-references that pandoc resolved itself kept
  only the number, without the name the PDF prints, such as "in 5.1"; they now
  read as printed, such as "in Theorem 5.1".
- Pages 2-90, prose: the 97 citations left as bracketed BibTeX keys, such as
  "[ArtinHasse08, Section 17.2]", now read as printed, such as "[1,
  Section 17.2]".
- Pages 91 and 92, references: the 30 entry labels left as BibTeX keys, such as
  "[ArtinHasse08]", are now the numbers the list prints, [1] to [30].
- Pages 35, 37, 47 and 50, prose: four inline formulas were broken across two
  lines, which renderers do not read as math, such as
  `$\mathfrak p,\mathfrak p'$`; each is rejoined onto one line, and only the
  line breaks changed.
- Source of the numbers: the paper's TeX in `.tex/` was compiled, and its pages
  hold the same characters as the held PDF's. Equation numbers come from its
  `.aux`, and each reference and citation from the text the compiled PDF prints
  at it; each such text is also found in the held PDF's text.
- Open: the repair was made and checked by script, with replaced references
  checked in context against the held PDF's text; the text was not reread in
  full. Every math span now renders under KaTeX, no raw LaTeX is left outside
  math, and a word diff of the prose against the previous text shows only the
  replacements above.
