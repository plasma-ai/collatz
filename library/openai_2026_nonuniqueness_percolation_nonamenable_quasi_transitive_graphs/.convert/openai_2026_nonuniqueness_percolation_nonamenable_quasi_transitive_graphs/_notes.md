## 2026-10-13T02:55Z render repair from the paper's TeX: 73 equation labels, 122 equation references, one cross-reference and 63 bare cross-reference numbers now read as printed; two broken inline formulas rejoined and five lost groupings restored

- Pages 6-50, display math: the 73 equation labels pandoc left inside display
  math, such as `\label{eq:critical-triangle}`, became the numbers the PDF
  prints beside those equations, from `\tag{1.1}` to `\tag{10.2}`; KaTeX rejects
  `\label` in math.
- Pages 10-51, prose: the 122 equation references left as label keys, such as
  "(eq:s01)", now read as printed, such as "(2.1)".
- Page 36, prose: the cross-reference left as bracketed label keys,
  "[pre:mass-transport,pre:walk]", now reads as printed, "Lemmas 2.7 and 2.9".
- Pages 3-50, prose: the 63 cross-references that pandoc resolved itself kept
  only the number, without the name the PDF prints, such as "in 2.1"; they now
  read as printed, such as "in Lemma 2.1".
- Pages 42 and 48, prose: two inline formulas were broken across two lines,
  which renderers do not read as math, such as `$L\ge L_{\mathrm{type}}$`; each
  is rejoined onto one line, and only the line breaks changed.
- Pages 29 and 30, math: pandoc expanded the paper's `\E` (`\mathbb E`) inside
  `\widehat\E` without a group, leaving `\widehat\mathbb E`, which puts the hat
  on `\mathbb` alone and does not render; the five uses are now
  `\widehat{\mathbb E}`, as TeX reads the source.
- Source of the numbers: the paper's TeX in `.tex/` was compiled, and its pages
  hold the same characters as the held PDF's. Equation numbers come from its
  `.aux`, and each reference from the text the compiled PDF prints at it; each
  such text is also found in the held PDF's text.
- Open: the repair was made and checked by script, with replaced references
  checked in context against the held PDF's text; the text was not reread in
  full. Every math span now renders under KaTeX, no raw LaTeX is left outside
  math, and a word diff of the prose against the previous text shows only the
  replacements above.
