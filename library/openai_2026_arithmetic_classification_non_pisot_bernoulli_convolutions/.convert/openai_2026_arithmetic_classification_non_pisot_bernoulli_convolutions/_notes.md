## 2026-10-13T02:45Z render repair from the paper's TeX: 90 equation labels and 89 equation references now read as printed; one broken inline formula rejoined

- Pages 1-34, display math: the 90 equation labels pandoc left inside display
  math, such as `\label{intro:series}`, became the numbers the PDF prints beside
  those equations, from `\tag{1.1}` to `\tag{A.26}`; KaTeX rejects `\label` in
  math.
- Pages 3-35, prose: the 89 equation references left as label keys, such as
  "(cls:criterion)", now read as printed, such as "(2.3)".
- Page 10, prose: the inline formula `$1/\beta\notin \mathcal C$` was broken
  across two lines, which renderers do not read as math; it is rejoined onto one
  line, and only the line break changed.
- Source of the numbers: the paper's TeX in `.tex/` was compiled, and its pages
  hold the same characters as the held PDF's. Equation numbers come from its
  `.aux`, and each reference from the text the compiled PDF prints at it; each
  such text is also found in the held PDF's text.
- Open: the repair was made and checked by script, with replaced references
  checked in context against the held PDF's text; the text was not reread in
  full. Every math span now renders under KaTeX, no raw LaTeX is left outside
  math, and a word diff of the prose against the previous text shows only the
  replacements above.
