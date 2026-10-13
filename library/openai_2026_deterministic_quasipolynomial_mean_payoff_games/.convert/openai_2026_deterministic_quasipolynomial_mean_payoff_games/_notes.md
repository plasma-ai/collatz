## 2026-10-13T02:45Z render repair from the paper's TeX: 34 equation labels and 28 equation references now read as printed; 10 macro uses expanded

- Pages 5-24, display math: the 34 equation labels pandoc left inside display
  math, such as `\label{eq:bias}`, became the numbers the PDF prints beside
  those equations, from `\tag{2.1}` to `\tag{9.2}`; KaTeX rejects `\label` in
  math.
- Pages 6-22, prose: the 28 equation references left as label keys, such as
  "(eq:operator)", now read as printed, such as "(2.3)".
- Pages 6, 8, 10 and 11, math: the paper's own macros that pandoc left
  unexpanded, which KaTeX does not know, are expanded as the paper's preamble
  defines them: `\ensuremath{X}` as `X`, which is what TeX makes of it inside
  math (10 uses).
- Source of the numbers: the paper's TeX in `.tex/` was compiled, and its pages
  hold the same characters as the held PDF's. Equation numbers come from its
  `.aux`, and each reference from the text the compiled PDF prints at it; each
  such text is also found in the held PDF's text.
- Open: the repair was made and checked by script, with replaced references
  checked in context against the held PDF's text; the text was not reread in
  full. Every math span now renders under KaTeX, no raw LaTeX is left outside
  math, and a word diff of the prose against the previous text shows only the
  replacements above.
