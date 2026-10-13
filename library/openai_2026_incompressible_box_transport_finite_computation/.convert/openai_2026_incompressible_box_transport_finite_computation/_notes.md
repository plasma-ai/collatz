## 2026-10-13T02:45Z render repair from the paper's TeX: 48 equation labels, 43 equation references, four cross-references and one reference in a display now read as printed; four broken inline formulas rejoined

- Pages 3-75, display math: the 48 equation labels pandoc left inside display
  math, such as `\label{eq:box-NS}`, became the numbers the PDF prints beside
  those equations, from `\tag{1}` to `\tag{48}`; KaTeX rejects `\label` in math.
- Pages 7-70, prose: the 43 equation references left as label keys, such as
  "(eq:p2-step)", now read as printed, such as "(2)".
- Pages 7, 19, 47 and 75, prose: the four cross-references left as bracketed
  label keys, such as "[lem:p2-realization]", now read as printed, such as
  "2.2".
- Page 64, display math: the reference `\ref{bc:ordered}` left in a display's
  text now reads "13.1", as printed.
- Pages 28, 41, 60 and 72, prose: four inline formulas were broken across two
  lines, which renderers do not read as math, such as
  `$\theta_1, \theta_2,\theta_3$`; each is rejoined onto one line, and only the
  line breaks changed.
- Source of the numbers: the paper's TeX in `.tex/` was compiled, and its pages
  hold the same characters as the held PDF's. Equation numbers come from its
  `.aux`, and each reference from the text the compiled PDF prints at it; each
  such text is also found in the held PDF's text.
- Open: the repair was made and checked by script, with replaced references
  checked in context against the held PDF's text; the text was not reread in
  full. Every math span now renders under KaTeX, no raw LaTeX is left outside
  math, and a word diff of the prose against the previous text shows only the
  replacements above.
