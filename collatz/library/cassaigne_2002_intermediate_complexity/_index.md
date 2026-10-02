---
name: library/cassaigne_2002_intermediate_complexity
title: "Cassaigne (2002): infinite words of intermediate complexity"
desc: |
  Cassaigne (2002), DLT 2002, LNCS 2450, pages 173–184: PDF held; claims
  checked. Theorem 3 (page 178) gives, for each admissible growth
  function phi, a uniformly recurrent word on {0, 1} with
  log_2 p(n) ~ phi(n); its Example phi(n) = sqrt(n) (pages 183–184) is
  the instance L527's strip_zero_entropy_closure route cites, and the
  route's record agrees with the print. Theorems 1–2 bound p(n)
  two-sidedly without uniform recurrence. No proof read; no claim
  consumes the paper.
tags: []
sources: []
license: reserved
created: 2026-09-09T17:55:27Z
updated: 2026-09-22T19:22:22Z
---

# Cassaigne (2002): infinite words of intermediate complexity

[[library/_index|..]]

[[library/cassaigne_2002_intermediate_complexity/cassaigne_2002_intermediate_complexity.pdf|cassaigne_2002_intermediate_complexity.pdf]]: ...

***

## Source and access

Julien Cassaigne, *Constructing infinite words of intermediate
complexity*, in Masami Ito and Masafumi Toyama (eds.), *Developments in
Language Theory*, 6th International Conference, DLT 2002, Kyoto, Japan,
September 2002, Revised Papers, Lecture Notes in Computer Science
**2450**, Springer, 2003, pp. 173–184. DOI
[10.1007/3-540-45005-X_15](https://doi.org/10.1007/3-540-45005-X_15);
Crossref records the editors, the pages, the 2003 publication year and
the ISBNs 978-3-540-40431-6 and 978-3-540-45005-4 but no volume number;
the print's first-page footer, "M. Ito and M. Toyama (Eds.): DLT 2002,
LNCS 2450, pp. 173–184, 2003. © Springer-Verlag Berlin Heidelberg 2003",
carries the volume number the corpus cites. The first page prints the
title, the author's affiliation (Institut de Mathématiques de Luminy,
CNRS UPR 9016 / FRUMAM, Marseille) and the abstract: two constructions
of infinite words whose complexity function grows faster than any
polynomial and slower than any exponential, the first simple but not
uniformly recurrent, the second uniformly recurrent with the growth of
the complexity function chosen in a large family. The held file is the
publisher's PDF, Springer's per-chapter download, fetched
2026-09-22 through `https://doi.org/10.1007/3-540-45005-X_15` (the
chapter is not open access; the file prints no license notice, and this
card claims no redistribution right). It has 12 PDF pages carrying the
printed pages 173–184, the
publisher's typeset file with a reliable text layer; no download stamp
or license notice is printed. Held as
[cassaigne_2002_intermediate_complexity.pdf](cassaigne_2002_intermediate_complexity.pdf):
248,822 bytes, SHA-256
`8c18853ca74e4b2c2041e17ae569db2273b9c0abb5060863c9ee54d2ed960ce7`.

## Digest and reading status

The chapter constructs infinite words over {0, 1} whose complexity
function grows faster than every polynomial and slower than every
exponential, and the corpus consumes one instance of its second
construction. Section 1, "Introduction" (pages 173–174), fixes the
conventions the results use: A is a finite alphabet and u in A^N an
infinite word indexed by N; a factor of u is a block of consecutive
letters of u; the complexity function p_u: N -> N counts the factors of
u of length n, is nondecreasing, and satisfies 1 <= p_u(n) <= #A^n and
p_u(m + n) <= p_u(m) p_u(n) (page 173); the topological entropy is
h_top(u) = lim ln p_u(n)/n (page 173); a word has intermediate
complexity when h_top(u) = 0 but ln p_u(n)/ln n is unbounded (page
174); ln is the natural logarithm, log the logarithm in base 2, and
A_2 = {0, 1} the alphabet of most words considered (page 174). The
introduction says a typical intermediate complexity function would grow
like 2^{sqrt n}, that the author was "not able to achieve"
p_u(n) ~ 2^{sqrt n} (page 174), and that the chapter therefore asks only
for the weaker log p_u(n) ~ sqrt n. Page 176 defines a recurrent word as
one each of whose factors appears infinitely many times, and a uniformly
recurrent word as one each of whose factors appears in every sufficiently
long block of the word, the systems such words generate being the
minimal ones; page 178 writes g(t) << f(t), or f(t) >> g(t), for
g(t)/f(t) -> 0 as t -> +infinity. The print does not define ~; this
digest reads it as the ratio tending to 1, the sense in which Theorem
1's two-sided bound yields its "consequently" clause.

**First construction (Section 2, pages 174–177).** Theorem 1 (page
174): with c a binary word of maximal complexity, p_c(n) = 2^n (the
binary Champernowne word is the print's instance), with
q_k = c_{k-1} c_{k-2} 00 c_{k-3} 0000 ... c_0 0^{2k-2}, of length k^2,
and with u = q_1 q_2 q_3 ..., one has
2^{ceil(sqrt n)} <= p_u(n) <= n^2 2^{ceil(sqrt n)} for every n >= 1, so
that log p_u(n) ~ sqrt n. Proposition 1 (page 176): infinitely many
factors of the shape 1 0^h 1 1 occur in u, each exactly once, so u is
not recurrent. Theorem 2 (page 176): the word u' obtained
by applying j -> q_{j+1} letter by letter to the dyadic valuation word v
is recurrent and obeys the same two-sided bound, hence
log p_{u'}(n) ~ sqrt n. Here v = v_1 v_2 v_3 ... on the alphabet N has
v_n the exponent of 2 in n, equivalently v is the limit of the words
z_1 = 0, z_{j+1} = z_j j z_j (page 176). Between Proposition 1 and
Theorem 2 the text says that uniform recurrence is blocked by the spacer
blocks 0^h and needs the construction of Section 3 (page 176, restated
at the opening of Section 3 on page 177). So the first construction
delivers the two-sided form, with the polynomial factor n^2 outside the
exponent, but for no word the print presents as uniformly recurrent: it
states that u is not uniformly recurrent (page 176) and, for u', implies
the same through that spacer-block remark, with no labeled statement.

**Second construction and Theorem 3 (Section 3, pages 177–184).**
Theorem 3 (page 178): let phi: R+ -> R+ satisfy (i) phi(t) >> log t;
(ii) phi is differentiable except possibly at 0; (iii) phi'(t) << t^{-beta}
for some constant beta > 0; (iv) phi' is decreasing. Then there is a
uniformly recurrent infinite word u in A_2^N with log p_u(n) ~ phi(n).
The binary alphabet is part of the statement. The paragraph after the
theorem says phi(n) = n^alpha is admissible for every 0 < alpha < 1,
"which includes the case phi(n) = sqrt n" (page 178), that slower
functions such as (log(n + 3))^2 also work, and that a function
oscillating slowly between n^{1/4} and n^{3/4} is possible. Checks made
here for phi(t) = sqrt t: (i) sqrt t / log t -> infinity; (ii) phi is
differentiable on (0, infinity); (iii) phi'(t) = 1/(2 sqrt t), and
phi'(t)/t^{-beta} -> 0 for every 0 < beta < 1/2; (iv) phi' is
decreasing. So the theorem's hypotheses hold for the consumed instance.
The proof (page 178) first normalizes phi to phi(0) = 0, phi(1) = 1 and
phi(t) > log t for t > 0, then defines a substitution
psi: N* -> A_2* and prefixes x_k of v together: psi(0) = 0, psi(1) = 1;
x_k is the longest prefix of v with
|psi(x_k)| <= max(phi^{-1}(k + 1) - phi^{-1}(k) - 1, 0); and for
j >= 1, psi(2j) = psi(x_{floor(log j)}) 0 psi(j) and
psi(2j + 1) = psi(x_{floor(log j)}) 1 psi(j); the word is u = psi(v).
At statement level the proof runs through Lemma 1 (u is well defined,
page 178), Lemma 2 (|x_k| is nondecreasing and tends to infinity, page
179), Lemma 3 (|psi(j)| is nondecreasing and, for j >= 1, depends only
on floor(log j) and obeys an explicit two-sided bound, page 179), Lemma
4 (u is uniformly recurrent, page 180), the quantities
k(n) = min{k : |psi(2^k)| >= n} and m(n) = min{k : |psi(x_{k-1})| >= n}
(pages 180–181), Lemma 5 (k(n) ~ phi(n), and m(n) << n^alpha for some
alpha > 0, page 181), the counts pi(n) and sigma(n) of the length-n
prefixes and suffixes of the words psi(j) (page 181), Lemma 6
(sigma(n) = 2^{k(n)} and pi(n) <= 1 + m(n) 2^{k(n+2)}, page 182) and
Lemma 7 (log p_u(n) ~ phi(n), page 182); the print closes the proof of
Theorem 3 by combining Lemmas 1, 4 and 7 (page 183).

**The Example (pages 183–184).** For phi(n) = sqrt n the bound on x_k
becomes |psi(x_k)| <= 2k, since (k + 1)^2 - k^2 - 1 = 2k. The print
lists psi(0) through psi(8) and x_0 through x_12 (with
x_10 = x_11 = x_9), notes that psi(0) to psi(7) suffice to compute up to
x_181, prints the start of u = psi(v), and closes with the statement
that this u is uniformly recurrent with log p_u(n) ~ sqrt n (page 184).
The Example applies the recursion to sqrt n itself, without the proof's
normalization; sqrt t equals log t at t = 4 and t = 16 and is smaller
between them, so the normalized inequality phi(t) > log t is not
literally satisfied by sqrt t there. Whether this touches the listed
values is a question for a proof reading and was not examined here.

**What the print delivers.** The consumed form is asymptotic
equivalence: log_2 p_u(n)/sqrt n tends to 1 for a uniformly recurrent
binary word. That is stronger than the exponent form
log_2 p_u(n) = Theta(sqrt n) and weaker than p_u(n) ~ 2^{sqrt n} or a
two-sided bound with constants outside the exponent; the introduction
says the sharp form was not achieved (page 174), and the two-sided
bounds of Theorems 1 and 2, with the factor n^2 outside the exponent,
are proved for u and u' only, of which the print states that u is not
uniformly recurrent (page 176) and implies the same for u' through its
spacer-block remark, with no labeled statement.

**Hooks.**
[[research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/_index|L527's
strip_zero_entropy_closure route]] names Theorem 3 with the Example
phi(n) = sqrt n as the citation that could discharge one standing
obligation of its counterexample class W_F, the uniformly recurrent
binary stream of factor complexity 2^{Theta(sqrt m)} whose bits feed
the class's spacered cell corridors, and seconds it by
[[library/greenfeld_moreira_zelmanov_2024/proposition_1_2|Greenfeld–Moreira–Zelmanov's
Proposition 1.2]]. The route's record of this source -- Theorem 3, the
worked example, a uniformly recurrent binary word, log_2 p(n) ~ sqrt n,
and the introduction's statement that the sharp form was not achieved
-- agrees with the print clause by clause; here the binary alphabet
stands in the statement of Theorem 3, whereas for the seconding source
the alphabet size is read from the proof. The route's caveat that the
print delivers only the exponent form log_2 p(n) = Theta(sqrt n)
understates this print, which gives the asymptotic equivalence; the
weakening is the route's own and costs it nothing, since the Theta form
is all its collision arithmetic consumes. Its statement that neither
print delivers p(n) asymptotically 2^{sqrt n} with constants outside the
exponent agrees with page 174 for this source. The route classes the
obligation as dischargeable by citation, at tier 0, and no claim
consumes the paper. The route's link to this card carries the label
"carded, claims checked"; the
[[library/greenfeld_moreira_zelmanov_2024/_index|Greenfeld–Moreira–Zelmanov
card]] repeats the route's reading and records this card's read status
for Theorem 3; and its Proposition 1.2 page repeats the reading and
the caveat and links this card without a standing. Two
research leads under g1_tower_kill_l527 name Cassaigne without this
paper: equal_composition_debruijn_class cites Cassaigne–Chekhova (2006)
and Cassaigne–Gheeraert–Restivo–Romana–Sciortino–Stipulanti (2024),
neither held, and signed_presentation_inequality lists the bare surname
among classical sources on recurrence as a currency distinct from
complexity; this card claims neither as a hook.

**Read status: claims checked.** Read clause by clause on the page
images: the introduction's definitions and its remark on the sharp form
(pages 173–174); Theorem 1 (page 174); the recurrence definitions, the
word v, Proposition 1 and Theorem 2 (page 176); the << notation,
Theorem 3, the paragraph after it, the construction's recursion and
Lemma 1 (page 178); Lemmas 2 and 3 (page 179); Lemma 4 and the
definition of k(n) (page 180); the definition of m(n), Lemma 5 and the
definitions of pi(n) and sigma(n) (page 181); Lemmas 6 and 7 (page
182); and the Example (pages 183–184). No proof was read as a proof; the
proof pages were scanned only to locate the statements. The standing is
therefore claims checked for the statements named here and unread for
every proof, and no result page is extracted. A reader taking the
chapter to proof level should start with Lemmas 4 and 7 and with the
Example's relation to the proof's normalization, and record the outcome
on this card.
