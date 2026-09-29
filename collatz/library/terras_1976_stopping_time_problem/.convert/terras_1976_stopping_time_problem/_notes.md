## 2026-09-23T13:01:06Z repair by the repair pass: whole paper, printed pp. 241-252, rewritten from the scan

canonical after: sha256 02ee1b1673cfae806300e768cd767554db96fe92c963b8c18d26b0c6ab6c27d8

- Evidence: the marker2-ocr seed (the only rendering; marker was skipped as a scan) and all seven landscape PDF sheets, each rendered to PNG at 220 dpi as left and right halves, with 300-400 dpi crops for (13), (14), (17), (23), the set A definition on p. 243, the n(a, k) line on p. 246, and Tables A, B, C. No text layer exists.
- Removed the halves of sheets 1 and 7 that belong to neighbouring articles: the tail of Conway and Jones (printed p. 240, its references and address block) and the head of Cohn, The diophantine equations ... (printed p. 253). Also dropped the journal header "ACTA ARITHMETICA XXX (1976)", the p. 245 signature footer "3 - Acta Arithmetica XXX.3", and the typesetting number "(631)". Kept "Received on 24. 10. 1974".
- Author line: "RINO TERKAS" corrected to "RIHO TERRAS" (p. 241).
- Theorem numbering: the Periodicity theorem is 1.2, not 1.3 (p. 242). Section 1's run-in heading "1. The distribution function of chi" and section 2's heading are both level-2 headings; the title is the level-1 heading.
- Equation (0), p. 241, and the second limit in the proof of Theorem 1.11, p. 245: the limit variable is m -> infinity, not n. Added the missing subscript k -> infinity to "lim F(k) = 0" on p. 241.
- Equations (13) and (14) and the inequality line on p. 247: the denominator is sqrt(k)/2 (radical over k only), not sqrt(k/2); the integral in (14) runs from -infinity to x, not to infinity.
- Equation (17) and the proof of Corollary 2.3, p. 249: the maximum runs over i, so the entries are [i gamma], 3^{[i gamma]}/2^i, T^i n and chi(n) = i; the seed had k throughout.
- Corollary 2.7, p. 251: mu(k)/2 = 3^{[k gamma]}/2^k, not 3^{floor(k/2)}/2^k. Recursion for omega on p. 251: (3 omega(k) + 1)/2 with parentheses as printed.
- Equation (23), p. 251: greatest-integer brackets [ ... ] around omega(i-1)/(2 - mu(i-1)), not absolute-value bars.
- Proof of Theorem 2.4, p. 250: exponent fixed to 3^{c + (eta_{k-1})}/2^k (the seed put /2^k inside the exponent).
- Table B, p. 248: rebuilt as the printed 7-column grid 0..111 with the box marker on every k that is not a value of tau (0, 3, 6, 9, 11, 14, 17, 19, 22, 25, 28, 30, 33, 36, 38, 41, 44, 47, 49, 52, 55, 57, 60, 63, 66, 68, 71, 74, 76, 79, 82, 84, 87, 90, 93, 95, 98, 101, 103, 106, 109); the seed had a plain 1..6 header and no markers. The marker set was cross-checked against Theorem 2.1(c). Table C, p. 251: row k = 65 has m(k) = 868 (seed 808; the text on p. 252 also says 868), and the row read 1530 is 1539. Table A, p. 247: verified digit by digit, unchanged.
- Symbols: epsilon_i restored where the seed wrote e_i (set A and Corollary 1.4 on p. 243, equation (4), proof of Theorem 2.1 on p. 248); nu restored where the seed wrote v (Theorem 2.4 through Corollary 2.5 and the Mini-Max discussion, pp. 249-250); the interval in the set A definition is [1, 2^{(i_{k-1})}], not [1, 2^{(k-1)}]; greatest-integer brackets [x] used everywhere as printed instead of floor; "n = m mod 2^k" written as printed instead of "(mod 2^k)"; N written plainly throughout (the seed mixed N and blackboard N); "c(a, k) = 1" instead of ":= 1"; T^i n on p. 252 (seed T^k n).
- Structure: paragraphs split at the page breaks 241/242, 244/245, 250/251 and 251/252 rejoined; theorem, proposition, corollary and conjecture statements italicised and their labels bolded uniformly; "Proof." set plain uniformly; equation (3) set on one line.
- Left as printed (author's own text, not converter defects): the notation "Tn = (3^{X(n)} + X(n))/2" in the Garsia acknowledgement on p. 242 (missing n); "Proposition 1.9" cited for tau <= chi in the proofs of Theorems 1.9 and 1.11 (pp. 244-245); "n(a, k) = c(a, k)n(a, k) + c(a-1, k)n(a-1, k)" at the end of the proof of Theorem 1.14 on p. 246; the incomplete second inequality "P((S_k - k/2)/(sqrt(k)/2) <= x)" on p. 247; "monotonly" (Theorem 1.17); "From the fact the nu_{k-1} = 1" and "There remarks" (p. 250); "hat" for "that" in Theorem 2.10 (p. 251); "M. Gardener" in reference [1].
- Open: nothing unread; all twelve printed pages were compared line by line. Table B is rendered as a Markdown table with an empty header row because the print has no header; Table C's m(k) column was read from the scan and not recomputed.

## 2026-09-29T06:10Z passage check after the repair: printed p. 242 restored, Tn and T^k n as printed, parentheses on p. 244, "monotonly"

canonical after: sha256 85f2e38167a4f1187826fd70bcf288ba5edc493f266baf9c1ecb261b628c2367

- Neighbouring articles, journal header, signature footer and "(631)" (pp. 241,
  245, 252): survived. The canonical opens at the title and closes at "Received
  on 24. 10. 1974"; none of the removed matter is back.
- Author line "RIHO TERRAS" (p. 241): survived.
- Theorem numbering and headings (p. 242): re-applied with the restored page.
  The repair dropped printed p. 242 entirely (see below); its Periodicity
  theorem is back as 1.2 and section 1's run-in heading as the level-2 heading
  "1. The distribution function of chi", both as the earlier canonical had them;
  section 2's heading and the level-1 title survived.
- Limits m -> infinity in (0) and in the proof of Theorem 1.11, and the k ->
  infinity subscript on lim F(k) = 0 (pp. 241, 245): survived.
- Equations (13), (14) and the inequality line (pp. 246-247): survived;
  sqrt(k)/2 in all three and the integral from -infinity to x.
- Equation (17) and the proof of Corollary 2.3 (p. 249): survived with i
  throughout.
- Corollary 2.7 and the omega recursion (p. 251): survived; 3^{[k gamma]}/2^k
  and (3 omega(k) + 1)/2.
- Equation (23) (p. 251): survived with greatest-integer brackets.
- Proof of Theorem 2.4 (p. 250): survived; 3^{c + (eta_{k-1})}/2^k.
- Tables A, B and C (pp. 247, 248, 251): survived. Table A was re-read digit by
  digit; Table B is now an array display and carries the box marker on exactly
  the 41 non-values listed in the earlier entry; Table C has 868 at k = 65 and
  1539 in the last row but one.
- Symbols (pp. 243-252): survived; epsilon_i, nu, the interval [1,
  2^{(i_{k-1})}], greatest-integer brackets, "n = m mod 2^k", plain N, "c(a, k)
  = 1" and T^i n on p. 252 all as printed.
- Structure: re-applied in part. The 241/242 join went with the dropped page and
  is back; the 244/245, 250/251 and 251/252 joins survived. Formatting the
  repair changed stands: DEFINITION 0.1 unbolded, equation (3) on two lines
  inside one display, the set in Corollary 2.5 as a display, Table C's caption
  in bold, \tag{} on (5)-(11) and the Table B array.
- Left as printed: re-applied in part. "monotonly" (Theorem 1.17, p. 246) had
  been silently corrected to "monotonically" and is restored; the Garsia
  notation on p. 242 is back with the page; "Proposition 1.9" in the proofs of
  Theorems 1.9 and 1.11, the n(a, k) line ending the proof of Theorem 1.14, the
  incomplete second inequality on p. 247, "From the fact the", "There remarks",
  "hat" and "M. Gardener" survived.
- Dropped page, not in the earlier records: the repair's output for the second
  sheet began at the top of p. 243, so all of printed p. 242 was missing: the
  end of the introduction ("of F(k) for large k ..."), the Burroughs and Garsia
  paragraphs, the section 1 heading, the definition of X_k, Theorem 1.1 with its
  proof, the encoding-representation paragraph, Theorem 1.2 and the first half
  of its proof through the display "X_i(n + r2^k) = X_i(n)". The page was
  re-read line by line against the earlier canonical's text for it, which
  matches, and that text is inserted verbatim between "computing actual values"
  and "Thus if n = m mod 2^k".
- Subscripts on p. 241, not in the earlier records: the repair set Tn as T_n
  (four times), T^{k+1}n = T(T^k n) as T_n^{k+1} = T(T_n^k), and T^k n < n and
  T^k n = 1 as T_n^k; the page prints n as the argument, not a subscript, and
  all seven are restored.
- "PA" (p. 243): the repair set the proportion as P_A; the page prints PA with A
  on the baseline, restored.
- Proposition 1.7 and the proof of Theorem 1.9 (p. 244): the repair wrote
  rho_k(n)/[1 - lambda_k(n)] with square brackets, which this paper reserves for
  the greatest integer; the page prints round parentheses at both places,
  restored.
- Proof of Theorem 1.14 (p. 246): "zeros, and similarly" has the page's comma in
  place of the repair's semicolon.
- Epsilon on p. 247: the three epsilons in the proof of Theorem 1.17 ("Given
  epsilon > 0", "Phi(x) < epsilon", "< epsilon") were \epsilon; the page prints
  the same curly glyph the file sets as \varepsilon everywhere else, restored.
- Open: nothing; all twelve printed pages were re-read against the repaired
  text, and no duplicated block, unpaired $$ fence, illegible marker or
  misplaced front matter was found. The display gate and wiki lint were not run
  here.
