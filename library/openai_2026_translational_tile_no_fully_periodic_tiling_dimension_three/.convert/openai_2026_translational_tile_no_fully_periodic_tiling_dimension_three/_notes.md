## 2026-10-13T02:55Z render repair from the paper's TeX: 32 equation labels, 35 equation references, 19 cross-references and 49 bare cross-reference numbers now read as printed; 20 macro uses expanded

- Pages 7-25, display math: the 32 equation labels pandoc left inside display
  math, such as `\label{word:line-maps}`, became the numbers the PDF prints
  beside those equations, from `\tag{2.1}` to `\tag{7.7}`; KaTeX rejects
  `\label` in math.
- Pages 7-25, prose: the 35 equation references left as label keys, such as
  "(word:line-maps)", now read as printed, such as "(2.1)".
- Pages 2-25, prose: the 19 cross-references left as bracketed label keys, such
  as "[sec:stacking,sec:geometry]", now read as printed, such as "Sections 6 and
  7".
- Pages 2-25, prose: the 49 cross-references that pandoc resolved itself kept
  only the number, without the name the PDF prints, such as "of 1.1"; they now
  read as printed, such as "of Theorem 1.1". The four such references inside a
  figure's drawing, which the transcription does not carry, have nothing to
  repair.
- Pages 7-23, math: the paper's own macros that pandoc left unexpanded, which
  KaTeX does not know, are expanded as the paper's preamble defines them:
  `\abs{x}` as `\lvert x\rvert` (12 uses); `\norm{x}` as `\lVert x\rVert` (eight
  uses).
- Source of the numbers: the paper's TeX in `.tex/` was compiled, and its pages
  hold the same characters as the held PDF's. Equation numbers come from its
  `.aux`, and each reference from the text the compiled PDF prints at it; each
  such text is also found in the held PDF's text.
- Open: the repair was made and checked by script, with replaced references
  checked in context against the held PDF's text; the text was not reread in
  full. Every math span now renders under KaTeX, no raw LaTeX is left outside
  math, and a word diff of the prose against the previous text shows only the
  replacements above.
