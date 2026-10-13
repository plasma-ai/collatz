## 2026-10-13T02:45Z render repair from the paper's TeX: 23 equation labels and 24 equation references now read as printed; one broken inline formula rejoined

- Pages 1-11, display math: the 23 equation labels pandoc left inside display
  math, such as `\label{eq:folner}`, became the numbers the PDF prints beside
  those equations, from `\tag{1.1}` to `\tag{A.6}`; KaTeX rejects `\label` in
  math.
- Pages 3-11, prose: the 24 equation references left as label keys, such as
  "(eq:folner)", now read as printed, such as "(1.1)".
- Page 6, prose: the inline formula
  `$\varphi_{I,J}(g) =\varphi_{I_1,I_2}(h_{I,J}g)$` was broken across two lines,
  which renderers do not read as math; it is rejoined onto one line, and only
  the line break changed.
- Source of the numbers: the paper's TeX in `.tex/` was compiled, and its pages
  hold the same characters as the held PDF's. Equation numbers come from its
  `.aux`, and each reference from the text the compiled PDF prints at it; each
  such text is also found in the held PDF's text.
- Open: the repair was made and checked by script, with replaced references
  checked in context against the held PDF's text; the text was not reread in
  full. Every math span now renders under KaTeX, no raw LaTeX is left outside
  math, and a word diff of the prose against the previous text shows only the
  replacements above.
