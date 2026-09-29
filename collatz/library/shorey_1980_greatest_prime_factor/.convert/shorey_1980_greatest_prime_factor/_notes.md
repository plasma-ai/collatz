## 2026-09-23T12:58:04Z repair by the repair pass: full rewrite of the marker2-ocr seed against the scan (3 scan pages = journal pp. 21-25)
canonical after: sha256 ec3898889c61c0dfd44e1bbbf7048ade5988cd4372d1ed2ffdacd593dbf164cd
- Scan pages are landscape double-page spreads with no text layer; every half-page was rendered to PNG and read. The only sibling rendering is marker2-ocr.md, identical to the seed; marker was skipped (scan).
- Removed the tail of the preceding paper (Knight and Webb, journal p. 20: references [6]-[7], "WASHINGTON STATE UNIVERSITY", received lines "(884)") that the seed opened with, and the journal masthead "ACTA ARITHMETICA XXXVI (1980)". Title promoted to a level-1 heading; References kept as level 2. Section numerals "1." and "2." set in bold as in the paper so they do not render as a list; THEOREM, COROLLARY, "Proof of the theorem" and "Remarks" labels set in bold.
- Restored two dropped lines: "Set r = r_1 + r_2 - 1. We can choose r independent units eta_1, ..., eta_r such" (p. 22 last line, before "that (2)") and "It follows from (11) and (12) that max(|beta_1'|, |beta_2'|) > exp(3/2 m^{2cc_17}). Hence" (p. 24 last line, before "by (7)").
- Equation (1): wx^m corrected to wz^m; its conclusion "m < c_1" set as the display the paper uses. Corollary: ">=_{a,b,n}" corrected to "\gg_{a,b,n}" and "constant implied by \gg"; c's^n corrected to c'z^n twice.
- Proof, p. 22: vvs^m corrected to vwz^m; roots a_1..a_q corrected to alpha_1..alpha_q throughout; constants restored to the paper's numbering (coefficients <= A^{c_3}, house(alpha_i) <= A^{c_4}, |D| <= A^{c_6}, R <= A^{c_7}, h <= A^{c_8}, norm of the ideal <= A^{c_9}; the seed had c_2 for all of these); house notation (overline of the absolute value) restored for alpha, eta_j and pi_k'; complex conjugate bar restored in alpha^{(i+r_2)} = conj(alpha^{(i)}); "N <= n^q" read from the glyph as n^n (superscript has no descender); "a^{(q)} is real" corrected to alpha^{(i)}.
- Proof, p. 23: (2) c_s corrected to c_5; the doubled subscript under the two products over 1 <= i < j <= q removed; s = m/|m, {...}| corrected to s = m/(m, {k_1, ..., k_q}); pi_{k_i} corrected to pi_k' (prime) in the factorisation of beta_i^h; prime ideals set as \mathfrak{p} and the p-adic absolute values subscripted with \mathfrak{p}; the embedding max written with tau on the left and max over sigma on the right (the seed had (s) and no sigma).
- Proof, p. 24: exponents m^{c_17}, m^{c_19}, m^{c_20}, m^{c_24} corrected to m^{cc_17}, m^{cc_19}, m^{cc_20}, m^{cc_24} (c times c_i, as printed); (11), (12) and the following line corrected from m^{2c_21} to m^{2cc_17}; "m < c_22" after (12) corrected to m < c_23; all (r) superscripts corrected to (tau); beta'_1^{(h)} / beta'_2^{(h)} corrected to beta_1'^h / beta_2'^h in (7) and in the inequality after "by (7)".
- References: [1] "y^3 = x^3 + h" corrected to "y^2 = x^3 + k"; [6] "Abschliessung von Finheiten" corrected to "Abschaetzung von Einheiten". Address block and received line "(903)" kept as the paper's end matter.
- Double spaces around inline math and the seed's "(x, y) = d" line unchanged in substance; no prose altered.
- Open: nothing left unread; the one uncertain glyph is the exponent in "N <= n^n" (p. 22), read at 1200 dpi from a ~3 px/pt scan where n and q differ only by a descender.

## 2026-09-23T13:07:29Z repair by the repair pass: fix round 1, corollary hypothesis e^e, upright prime ideals, bold Q on p. 22
canonical after: sha256 a2b62c969612a151208398b52d002a7188172b561aff5c57dfa154de5b28b1b1
- All five printed pages (journal pp. 21-25 on the three landscape scan pages) were re-read against the previous canonical at 300 dpi; the four verifier items were checked at 600-1600 dpi. No sibling rendering other than marker2-ocr.md exists; the scan has no text layer.
- Corollary (p. 22, line 2 of the statement): "m > e^c" corrected to "m > e^e". At 1200 dpi the superscript is a closed loop with a crossbar, the same shape as the italic base e; the italic c glyphs in "constants c, c_1" (p. 21, Theorem) are open crescents. The error came from the OCR seed and was carried through the first repair unrecorded; log log m > 1 also needs e^e.
- Prime ideals (pp. 23-24): the nine \mathfrak{p} occurrences (p_1, ..., p_t; [pi_k] = p_k^h; "Let p be any prime ideal"; the four p-adic absolute-value subscripts in the two displays after it) set as \mathrm{p}, the upright roman p the page prints; the italic rational prime p in "a rational prime p <= B" and "p-adic" is unchanged.
- Rationals (p. 22): "Set K = Q(alpha_1, ..., alpha_q) and [K:Q] = N" now uses \mathbf{Q} in both places, matching "f(x, y) in Q[x, y]" on p. 21 (bold at 1600 dpi) and the paper's bold Z; the p. 22 Q glyphs show the heavier left arc and tail of the bold face with a lighter impression than p. 21.
- Nothing else changed: the theorem, equations (1)-(14), the unnumbered displays, the remarks and the references were compared line by line with the page images and agree with the previous canonical.
- Open: the exponent in "N <= n^n" (p. 22) is still read as n; at 1600 dpi the superscript shows no descender, so n^q cannot be confirmed from the scan. Both bounds hold mathematically. No page was left unread.

## 2026-09-29T06:08Z passage check after the repair: house bars, prime-ideal subscripts, bold Q and Z, page-turn duplicate, "(903)" restored

canonical after: sha256 4f62eb9774d95c8026e31433e26eb2f1eba6e4bc74e2c8085da7c2a4ed4ee670

- Front matter and labels (pp. 20-21): survived. The preceding paper's tail and
  the journal masthead are absent; the title is the level-1 heading, References
  is level 2, and "1.", "2.", THEOREM, COROLLARY, "Proof of the theorem" and
  "Remarks" are bold.
- Two restored lines (p. 22 last line, p. 24 last line): survived. "Set r = r_1
  + r_2 - 1. We can choose r independent units ... such that" and "It follows
  from (11) and (12) that ... Hence by (7)" are present and joined to their
  continuations; the stray "that" beside the first is fixed below.
- Equation (1) and the corollary (pp. 21-22): survived. wz^m, the display
  "m < c_1", \gg_{a,b,n}, "constant implied by \gg" and both c'z^n agree with
  the page.
- Proof, p. 22: re-applied in part. vwz^m, alpha_1, ..., alpha_q, the constants
  c_3, c_4, c_6, c_7, c_8, c_9, the conjugate bar in alpha^{(i+r_2)}, n^n and
  "alpha^{(i)} is real" survived. The house notation was lost: the repair put
  the bar inside the absolute value (the absolute value of a conjugate); the
  page prints the bar over the whole |alpha_i| (p. 22), |eta_j| in (2) (p. 23)
  and |pi_k'| in (4) (p. 23), and all three are restored as \overline{|...|},
  matching the unchanged "Here \overline{|alpha|} denotes" on the same line.
- Proof, p. 23: re-applied in part. c_5 in (2), the single subscript under each
  product, s = m/(m, {k_1, ..., k_q}), pi_k' in the factorisation of beta_i^h
  and the tau/sigma embedding max survived; the prime ideals are \mathfrak p as
  the repair set them. The two p-adic subscripts in the display "log
  max(|beta_1|_p^h, |beta_2|_p^h) >= -A^{c_16}" (p. 24, top) were set as the
  italic rational prime p; at 600 dpi the page prints the upright prime-ideal p
  there, the same glyph as in the display before it, and both are restored as
  \mathfrak p in the repair's face.
- Proof, p. 24: survived. The exponents m^{cc_17}, m^{cc_19}, m^{cc_20},
  m^{cc_24}, the m^{2cc_17} in (11), (12) and the line after, m < c_23, the
  (tau) superscripts and beta_1'^h / beta_2'^h in (7) and after "by (7)" agree
  with the page.
- References and end matter (p. 25): re-applied in part. [1] "y^2 = x^3 + k",
  [6] "Abschaetzung von Einheiten" and the address block survived; the received
  lines survived in the repair's italics, but the printer's mark "(903)" at the
  right of the second line was dropped and is restored after it.
- "(x, y) = d" (p. 21): survived; the repair's spacing inside inline math
  stands.
- Open glyph "N <= n^n" (p. 22, first record): survived as n^n; at 600 dpi the
  superscript still shows no descender.
- Corollary hypothesis "m > e^e" (p. 22): survived.
- Upright prime ideals (pp. 23-24): re-applied in part, see the p. 23 bullet.
  Seven of the nine occurrences are \mathfrak p in the repair, which stands as
  its choice of face; the two italic subscripts on p. 24 are the ones restored.
- Bold Q on p. 22: re-applied. The repair set "K = Q(alpha_1, ..., alpha_q)"
  and "[K:Q] = N" as \mathbb{Q} while keeping \mathbf{Q} for "f(x, y) in
  Q[x, y]" on p. 21; the page prints the same bold face in all three, and both
  p. 22 occurrences are back to \mathbf{Q}.
- Line-by-line agreement of the theorem, (1)-(14), the unnumbered displays, the
  remarks and the references (second record): survived; re-read against the
  three spreads and no further difference found.
- Open glyph n^n (p. 22, second record): survived, as above.
- Page-turn duplicate (pp. 22-23), not in the earlier records: the repair kept
  "such that" at the end of p. 22 and also the "that" that opens p. 23 as a
  one-word paragraph before (2); the stray paragraph is removed.
- Bold Z on p. 23, not in the earlier records: "b_{i,j} in Z" was \mathbb{Z}
  while "x, y, m in Z" on p. 21 is \mathbf{Z}; the page prints the same bold Z
  in both, so it is set as \mathbf{Z}.
- Open: only the n^n exponent (p. 22) as recorded above; no page was left
  unread. The repair's formatting stands where it differs from the earlier
  canonical: "by" and the author line as separate paragraphs, displays on their
  own lines between $$ fences, references as paragraphs rather than a list,
  "Gelfond-Baker" with a hyphen, \cdots in g(x, y) and the fraction form of the
  display after "by (7)".
