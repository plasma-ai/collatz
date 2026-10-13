## 2026-10-13T02:45Z render repair from the paper's TeX: 53 equation labels and 53 equation references now read as printed

- Pages 4-20, display math: the 53 equation labels pandoc left inside display
  math, such as `\label{geom:volume-hypotheses}`, became the numbers the PDF
  prints beside those equations, from `\tag{2.1}` to `\tag{5.1}`; KaTeX rejects
  `\label` in math.
- Pages 5-20, prose: the 53 equation references left as label keys, such as
  "(geom:jet-map)", now read as printed, such as "(2.2)".
- Source of the numbers: the paper's TeX in `.tex/` was compiled, and its pages
  hold the same characters as the held PDF's. Equation numbers come from its
  `.aux`, and each reference from the text the compiled PDF prints at it; each
  such text is also found in the held PDF's text.
- Open: the repair was made and checked by script, with replaced references
  checked in context against the held PDF's text; the text was not reread in
  full. Every math span now renders under KaTeX, no raw LaTeX is left outside
  math, and a word diff of the prose against the previous text shows only the
  replacements above.
