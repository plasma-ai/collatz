## 2026-10-13T02:45Z render repair from the paper's TeX: 48 equation labels and 37 equation references now read as printed; one broken inline formula rejoined

- Pages 2-19, display math: the 48 equation labels pandoc left inside display
  math, such as `\label{eq:rate-and-lyapunov}`, became the numbers the PDF
  prints beside those equations, from `\tag{1.1}` to `\tag{5.11}`; KaTeX rejects
  `\label` in math.
- Pages 6-19, prose: the 37 equation references left as label keys, such as
  "(eq:entropy-scale-comparison)", now read as printed, such as "(2.3)".
- Page 19, prose: the inline formula
  `$\varphi_{uv}=\varphi_u\circ\varphi_v =\varphi_v\circ\varphi_u=\varphi_{vu}$`
  was broken across two lines, which renderers do not read as math; it is
  rejoined onto one line, and only the line break changed.
- Source of the numbers: the paper's TeX in `.tex/` was compiled, and its pages
  hold the same characters as the held PDF's. Equation numbers come from its
  `.aux`, and each reference from the text the compiled PDF prints at it; each
  such text is also found in the held PDF's text.
- Open: the repair was made and checked by script, with replaced references
  checked in context against the held PDF's text; the text was not reread in
  full. Every math span now renders under KaTeX, no raw LaTeX is left outside
  math, and a word diff of the prose against the previous text shows only the
  replacements above.
