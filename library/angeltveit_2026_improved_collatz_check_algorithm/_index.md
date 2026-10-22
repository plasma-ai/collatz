---
name: angeltveit_2026_improved_collatz_check_algorithm
title: "Angeltveit (2026): An improved algorithm for checking the Collatz conjecture for all n < 2^N"
desc: |
  An algorithm for verifying that every n < 2^N reaches 1 under the
  shortcut map: a recursion that adds one high bit at a time to classes
  sharing their low bits (Algorithm 2), four sieves (descent, mod 9
  preimage, path merging, odd-even-even) and lookahead bitvectors, run on
  a GPU to 2^60. The return-time census route on L526 ports Algorithm 2
  and the path-merging sieve (Lemmas 2.7-2.8) into its evidence and
  credits the paper as prior art. PDF read; claims checked, proofs not
  verified.
tags: []
sources: []
license: reserved
created: 2026-10-19T00:00:33Z
updated: 2026-10-19T07:38:05Z
---

# Angeltveit (2026): An improved algorithm for checking the Collatz conjecture for all n < 2^N

[[_index|..]]

***

## Source and access

Vigleik Angeltveit, *An improved algorithm for checking the Collatz
conjecture for all n < 2^N*, preprint arXiv:2602.10466v1 [math.NT],
11 February 2026, 13 pages and a one-page table; DOI
[10.48550/arXiv.2602.10466](https://doi.org/10.48550/arXiv.2602.10466).
The arXiv record lists v1 as the only version and gives no journal
reference (https://arxiv.org/abs/2602.10466, read 2026-10-18). The file
read is arXiv's PDF of v1, whose first page is stamped
`arXiv:2602.10466v1 [math.NT] 11 Feb 2026`, fetched from
https://arxiv.org/pdf/2602.10466v1. The PDF prints no license or
copyright notice, and no download stamp appears on its pages. The arXiv
record for v1 names arXiv's non-exclusive distribution license
(http://arxiv.org/licenses/nonexclusive-distrib/1.0/, read 2026-10-18),
so every other right is reserved.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

File pages 1–13 carry printed pages 1–13, and file page 14 carries
Figure A.1, whose table overprints its page number; every page number
below is both the printed and the file page. The paper works with the
shortcut map T(n) = n/2 for even n and (3n + 1)/2 for odd n (page 1).

**Algorithm and computation (pages 1–4).** Algorithm 1 (page 2) has
three steps: (1) a recursive search over the N − A least significant
bits that excludes residue classes by the descent, path-merging and
odd-even-even sieves and computes T^{N−A} on the survivors; (2) one
bitwise `and` of a precomputed lookahead bitvector of length 2^B with a
mod 9 bitvector, which settles the top A bits by looking B more steps
ahead; (3) direct iteration of what survives until it falls below its
start. The paper reports Rust and CUDA/OpenCL implementations
(github.com/vigleik0/collatz), a GPU run checking every n < 2^60 in 24.4
hours (page 3), and agreement with Barina's table of path records below
2^60 (page 4). These computations are reported, not rerun here.

**Sieves (pages 4–6).** Lemma 2.1 (the parity pattern of the first k
steps depends only on n mod 2^k) and Lemma 2.3 (page 4) are credited to
Oliveira e Silva (1999). Lemma 2.3: if n = n_0 + a 2^k with a >= 0 and
f = f_k(n_0) is the number of odd steps among the first k steps from
n_0 (Definition 2.2), then T^k(n) = T^k(n_0) + 3^f a. Corollary 2.4
(pages 4–5) follows: T^{k+1}(n_0 + 2^k) is (3(T^k(n_0) + 3^f) + 1)/2
when T^k(n_0) is even and (T^k(n_0) + 3^f)/2 when it is odd, since
adding the odd number 3^f flips the parity. Theorem 2.5 (page 5, the
descent sieve): if n_1 = n_0 + a 2^k with a >= 0 and T^k(n_0) < n_0,
then T^k(n_1) < n_1. Page 5 calls precomputed descent sieves standard
and says that adding more significant bits inductively "appears to be
new". Lemma 2.6 (page 5, the mod 9 preimage sieve): n ≡ 2 (mod 3)
gives n = T((2n − 1)/3), and n ≡ 4 (mod 9) gives n = T^3((8n − 5)/9);
the paper calls this "another standard sieve" and adds "See for example
[3, Section 3.3]", [3] being Barina (2025); the 3^k sieve is Barina's
Section 3.2, which page 2 cites, and his Section 3.3 is the 2^k sieve.
Lemma 2.7 (page 5, the path-merging sieve): if m = T^k(n) and
m ≡ 2 (mod 3), the path of n joins that of (2m − 1)/3,
so n converges if (2m − 1)/3 does; the sieve drops n when also
(2m − 1)/3 < n, by induction on the starting value (page 6). Lemma 2.8
(page 6): if at least one odd step precedes m = T^k(n), then
m ≡ 2 (mod 3) exactly when an even number of even steps follow the last
odd step. Page 6 works the example n = 15, whose sixth iterate 20 is
T(13), so every n ≡ 15 (mod 64) is dropped, 79 included. Lemma 2.9
(page 6, the odd-even-even sieve) is credited to Hercher (2023,
Lemma 9).

**Algorithm 2 (page 7).** The state is (n_0, m, k, f) with n_0 < 2^k,
m = T^k(n_0) and f = f_k(n_0), started at (3, 8, 2, 2), so only the
class n ≡ 3 (mod 4) is searched. A state stops when a sieve drops n_0
or when k reaches M = N − A, where it is output. Otherwise an even m has
the children (n_0, m/2, k + 1, f) and
(n_0 + 2^k, (3(m + 3^f) + 1)/2, k + 1, f + 1), and an odd m has the
children (n_0, (3m + 1)/2, k + 1, f + 1) and
(n_0 + 2^k, (m + 3^f)/2, k + 1, f); the print drops the opening
parenthesis of the last child. The path-merging test counts the even
steps since the last odd step and applies Lemma 2.8 in place of a
mod 3 computation.

**Lookahead and the rest (pages 7–12, file page 14).** Section 4 uses
485/306 > log 3/log 2. Theorem 4.1 (page 8): if f = f_k(n),
485f <= 306k and T^m(n) >= 99781 for 0 <= m <= k, then T^k(n) < n
(read with k >= 1: at k = 0 the hypotheses hold and the conclusion
fails); the paper takes the conjecture as verified up to 99781.
Definitions 4.2–4.3 (the dips of a B-bit block), Theorem 4.4 (page 9)
and the bitvectors BV_i build that bound, and the path-merging and
odd-even-even tests, into Step (2). Section 5 (page 10) counts the
survivors for N = 35, ..., 45 (Figure 5.1); Section 6 (page 11)
discusses the GPU; Section 7 (pages 11–12) runs the same algorithm for
negative integers through T'(n) = n/2 or (3n − 1)/2, and Appendix A
(Figure A.1, file page 14) lists 68 path records for T'.

**What the corpus consumes, checked.** The route's evidence ports the
state, start and branch table of Algorithm 2 and the path-merging test
of Lemmas 2.7–2.8. Algorithm 2's start state and both branch pairs were
checked against Lemma 2.3 and Corollary 2.4, and those against direct
iteration as algebra; Lemma 2.8 was checked (after an odd step the value
(3x + 1)/2 is 2 mod 3, and each halving swaps the residues 1 and 2), as
were Lemma 2.6, Lemma 2.7 and the page-6 example. The evidence's
programs use the same start state and branch formulas, and prune a
class by the page-6 rule. The ports rely on page 6's remark that the
path-merging test depends only on the last k bits of n, which the print
argues only for the residue, from Lemma 2.3 under the hypothesis
k >= 1. The residue claim needs f >= 1 rather than k >= 1 (at n_0 = 2,
k = 1 one has f = 0 and T(2 + 2a) = 1 + a), and Algorithm 2 always has
f >= 2. The print does not argue that the comparison (2m − 1)/3 < n is
uniform over the class either; by the card's own check it is:
T^k(n_0) > 3^f n_0/2^k when f >= 1, so the comparison can hold only if
3^f < (3/2)2^k, which gives 2·3^{f−1} < 2^k, and then every lift
n_0 + 2^k a has merging predecessor (2m − 1)/3 + 2·3^{f−1} a below it.
That is the margin the path-merging evidence asserts at each prune, so
its assertion cannot fail.

**Attribution.** The print claims as new the inductive addition of high
bits (page 5) and presents the path-merging sieve, Algorithm 2 and the
lookahead bitvectors with no earlier source. It credits Lemmas 2.1 and
2.3 to Oliveira e Silva, the mod 9 preimage sieve to Barina and Lemma
2.9 to Hercher. So the corpus's credit to this paper for the
shared-prefix recursion and the path-merging cut matches the print,
while for the mod 9 cut the print itself names Barina as an earlier
source. The print contains no cycle-closure budget: its count-based
exclusions (Theorems 4.1 and 4.4) are descent and path-joining tests in
a convergence census, built on 485/306 and the floor 99781; apart from
the trivial cycle, cycles appear only in Section 7's list of the
negative-integer cycles and in a cited cycle-length bound (page 2). For
the literature item L619 leaves open, this source therefore holds no
budget cut of L619's kind.

Prospective consumers:
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/_index|the
return-time census route on L526, whose gap r2 fences the path-merging
and mod 9 cuts out of its cycle census and credits this paper for the
recursion behind its cost ceiling]];
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/_index|its
evidence index]];
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/shared_prefix_miniport/_index|the
shared-prefix mini-port, which transcribes Algorithm 2 with the descent
sieve only]];
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/pathmerge_miniport/_index|the
path-merging mini-port]] and
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/pathmerge_miniport/DESIGN_NOTE|its
design note, which port Lemmas 2.7–2.8 classwise]];
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/corner_block_tiling/_index|the
corner-block tiling battery, whose lineage sentence credits the
recursion and path merging to this paper and records that it cites the
3^k sieve of Barina (2025) as an example of the mod-9 cut]]; and
[[../wiki/theory/g0_cycles/L619_corner_prefix_budget_exclusion/_index|L619,
whose novelty scope names this paper as prior art and whose open
literature item names it as the recorded frontier]]. The ports are
engineering data; no claim card depends on a statement of this paper.

**Read status: claims checked** — Algorithms 1 and 2 (pages 2 and 7),
Lemmas 2.1 and 2.3, Corollary 2.4, Theorem 2.5, Lemmas 2.6–2.8, the
page-6 path-merging rule and its example, Theorem 4.1, and the
attributions of pages 2, 4–6, all read clause by clause on the page
images, with Lemma 2.3, Corollary 2.4, Lemmas 2.6–2.8, Theorem 4.1 and
the example checked as arithmetic. Unread at that grade: the
bitvector construction of Section 4 beyond Theorem 4.1, Sections 5–7
and Appendix A. The reported computations were not rerun, no proof is
verified beyond the arithmetic named, and this card extracts no result
page.
