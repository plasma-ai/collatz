## 2026-10-13T02:45Z render repair from the paper's TeX: 41 equation labels, 38 equation references and one cross-reference now read as printed; 78 macro uses expanded

- Pages 6-38, display math: the 41 equation labels pandoc left inside display
  math, such as `\label{eq:transformed}`, became the numbers the PDF prints
  beside those equations, from `\tag{2.1}` to `\tag{A.1}`; KaTeX rejects
  `\label` in math.
- Pages 6-39, prose: the 38 equation references left as label keys, such as
  "(eq:operator)", now read as printed, such as "(2.2)".
- Page 20, prose: the cross-reference left as a bracketed label key,
  "[alg:orient-loop]", now reads as printed, "O2".
- Pages 7-37, math: the paper's own macros that pandoc left unexpanded, which
  KaTeX does not know, are expanded as the paper's preamble defines them:
  `\ensuremath{X}` as `X`, which is what TeX makes of it inside math (73 uses);
  `\floor{x}` as `\lfloor x\rfloor` (five uses).
- Source of the numbers: the paper's TeX in `.tex/` was compiled, and its pages
  hold the same characters as the held PDF's. Equation numbers come from its
  `.aux`, and each reference from the text the compiled PDF prints at it; each
  such text is also found in the held PDF's text.
- Open: the repair was made and checked by script, with replaced references
  checked in context against the held PDF's text; the text was not reread in
  full. Every math span now renders under KaTeX, no raw LaTeX is left outside
  math, and a word diff of the prose against the previous text shows only the
  replacements above.
