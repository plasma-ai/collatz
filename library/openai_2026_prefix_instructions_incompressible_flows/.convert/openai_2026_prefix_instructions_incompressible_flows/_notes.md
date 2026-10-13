## 2026-10-13T02:45Z render repair from the paper's TeX: 30 equation labels, 20 equation references and six cross-references now read as printed; two broken inline formulas rejoined

- Pages 2-52, display math: the 30 equation labels pandoc left inside display
  math, such as `\label{eq:sheets-ns}`, became the numbers the PDF prints beside
  those equations, from `\tag{1}` to `\tag{30}`; KaTeX rejects `\label` in math.
- Pages 8-52, prose: the 20 equation references left as label keys, such as
  "(eq:p2-step)", now read as printed, such as "(2)".
- Pages 9-51, prose: the six cross-references left as bracketed label keys, such
  as "[lem:p2-realization]", now read as printed, such as "2.2".
- Pages 9 and 18, prose: two inline formulas were broken across two lines, which
  renderers do not read as math, such as
  `$\Gamma_{\rm full}=\Gamma\sqcup\{\#,J\} \sqcup\{\rho_r\}_r$`; each is
  rejoined onto one line, and only the line breaks changed.
- Source of the numbers: the paper's TeX in `.tex/` was compiled, and its pages
  hold the same characters as the held PDF's. Equation numbers come from its
  `.aux`, and each reference from the text the compiled PDF prints at it; each
  such text is also found in the held PDF's text.
- Open: the repair was made and checked by script, with replaced references
  checked in context against the held PDF's text; the text was not reread in
  full. Every math span now renders under KaTeX, no raw LaTeX is left outside
  math, and a word diff of the prose against the previous text shows only the
  replacements above.
