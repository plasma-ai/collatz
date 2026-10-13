## 2026-10-13T02:45Z render repair from the paper's TeX: nine equation labels and 20 equation references now read as printed; 30 macro uses expanded

- Pages 1-12, display math: the nine equation labels pandoc left inside display
  math, such as `\label{eq:objective}`, became the numbers the PDF prints beside
  those equations, from `\tag{1}` to `\tag{9}`; KaTeX rejects `\label` in math.
- Pages 1-12, prose: the 20 equation references left as label keys, such as
  "(eq:objective)", now read as printed, such as "(1)".
- Pages 1, 5, 7, 8 and 9, math: the paper's own macros that pandoc left
  unexpanded, which KaTeX does not know, are expanded as the paper's preamble
  defines them: `\ensuremath{X}` as `X`, which is what TeX makes of it inside
  math (30 uses).
- Source of the numbers: the paper's TeX in `.tex/` was compiled, and its pages
  hold the same characters as the held PDF's. Equation numbers come from its
  `.aux`, and each reference from the text the compiled PDF prints at it; each
  such text is also found in the held PDF's text.
- Open: the repair was made and checked by script, with replaced references
  checked in context against the held PDF's text; the text was not reread in
  full. Every math span now renders under KaTeX, no raw LaTeX is left outside
  math, and a word diff of the prose against the previous text shows only the
  replacements above.
