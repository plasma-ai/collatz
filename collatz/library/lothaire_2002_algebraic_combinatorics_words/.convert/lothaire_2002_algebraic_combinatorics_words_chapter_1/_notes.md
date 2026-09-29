## 2026-09-29T08:10Z display-delimiter check after the repair: the literal dollar letter in Problem 1.2.4 no longer reads as a display opener

canonical after: sha256 014ccce210d5853db71ee47c3074a08937a09e9dfa30e53922dab0aa24881d11

- p. 35, Problem 1.2.4: the inline math for the literal dollar letter was
  written `$\$$`, whose tail `\$$` reads as a `$$` display opener to a delimiter
  scanner, so the file held an odd number of `$$` (191) and every display after
  this line rendered in the wrong math mode. The page prints "let $ be a letter
  not in A" with an upright dollar sign inside the sentence and no display
  there. An empty group is inserted after the escaped dollar, `$\${}$`, which
  renders the same sign and removes the `$$` substring; the count is now 190,
  and the 95 displays pair with only mathematics between them. The same `$\$$`
  stood in the pre-repair text; nothing else in the repair's text is changed.
