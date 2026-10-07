---
name: shparlinski_2014_exponential_functions_prime_power
title: "Shparlinski (2014): distribution of exponential functions modulo a prime power"
desc: |
  Shparlinski (2014), J. Number Theory 143, 224–231: for fixed p and g
  coprime to p, upper bounds on the number of m in a length-M interval
  with a g^m in a length-N interval mod q = p^α, (MN)^{1/3+o(1)} for
  MN < q^{3/2} (Theorem 1, page 226) and M^{1−γ/(4η²)} log N, M^η = N
  (Theorem 2), from Korobov's 1972 bounds, applied to the exponential
  pseudorandom generator; reconstructed by L528's
  korobov_repetend_reformulation route. PDF held; Theorems 1–4 and
  Corollary 5 claims checked; proofs unread.
tags: []
sources: []
license: reserved
created: 2026-09-22T11:41:29Z
updated: 2026-10-07T19:40:48Z
---

# Shparlinski (2014): distribution of exponential functions modulo a prime power

[[_index|..]]

[[shparlinski_2014_exponential_functions_prime_power/shparlinski_2014_exponential_functions_prime_power.pdf|shparlinski_2014_exponential_functions_prime_power.pdf]]: ...

***

## Source and access

Igor E. Shparlinski, *Distribution of exponential functions modulo a
prime power*, Journal of Number Theory **143** (2014), 224–231. DOI
[10.1016/j.jnt.2014.04.010](https://doi.org/10.1016/j.jnt.2014.04.010).
The running head reads "Journal of Number Theory 143 (2014) 224–231";
the first page gives the author's affiliation as the Department of Pure
Mathematics, University of New South Wales, Sydney, records "Received
11 December 2013; Received in revised form 12 April 2014; Accepted 12
April 2014; Available online 5 June 2014; Communicated by David Goss",
and carries the classification "MSC: 11A07, 11B50, 11K45" and the
keywords "Exponential function; Prime power". The held file is the
publisher's PDF, fetched 2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/S0022314X14001498/pdfft`
(the article's PDF link on ScienceDirect, whose per-request query
string is not recorded). It has 8 PDF pages
carrying the printed pages 224–231, the publisher's typeset file with a
reliable text layer; the first page prints "© 2014 Elsevier Inc. All
rights reserved." and no license notice. Held as
[shparlinski_2014_exponential_functions_prime_power.pdf](shparlinski_2014_exponential_functions_prime_power.pdf):
284,592 bytes.

The paper's inputs (2) and (3) are Theorems 3 and 5 of Korobov's
Mat. Sb. 89 (1972) paper, its reference [7], carded at
[[korobov_1972_sbornik/_index|Korobov (1972)]] with Theorems 4
and 5 transcribed; the author's other papers on the shelf,
[[bourgain_konyagin_shparlinski_2012_cosets_small_subgroups/_index|Bourgain–Konyagin–Shparlinski (2012)]]
and
[[vdp_shparlinski_1996_glasgow/_index|van der Poorten–Shparlinski (1996)]],
are separate sources, as are the 1999 Konyagin–Shparlinski book and the
2016 open-problems survey the consumers name, neither held. The
consumers record that no preprint of the paper was found.

## Digest and reading status

Igor E. Shparlinski, *Distribution of exponential functions modulo a
prime power*, J. Number Theory 143 (2014) 224–231. The held file's eight
PDF pages carry the printed pages 224–231 (file page = printed page −
223); page numbers below are printed ones. The text layer keeps the
prose but flattens the displays (exponents, fraction bars and case
braces run together), so every statement below was read on page images
rendered from the held file; only the reference list (page 231) was
read in the text layer.

**The counted object (page 224).** For integers u, v, M, N the paper
writes I = [u + 1, u + M] and J = [v + 1, v + N] (display (1)), and for
integers a and q ≥ 2 with gcd(q, ag) = 1 it defines T_{a,q}(I, J) as the
number of m ∈ I for which a g^m is congruent modulo q to some n ∈ J: the
number of exponents in a window of length M whose power of g lands in a
residue window of length N. The base g ≥ 2 is a fixed integer, the
modulus is q = p^α for a fixed prime p, α is taken large, and τ is the
multiplicative order of g mod q (page 225).

**What is recalled from Korobov (page 225).** Two estimates from
Korobov's 1972 paper, reference [7], are restated as displays (2)–(4).
Korobov's Theorem 3 gives, for M ≤ τ and N < q, T_{a,q}(I, J) = MN/q +
O(q^{1/2+o(1)}) (2), nontrivial once min{M, N} > q^{1/2+ε} for a fixed
ε > 0 and an asymptotic formula once MN ≥ q^{3/2+ε}. Korobov's Theorem 5
gives, for M ≤ τ^{2/3} and N < q, T_{a,q}(I, J) = MN/q + O(M^{1−γ/ρ²}
log q) (3), with ρ defined by M^ρ = q and γ = 1/(3 · 10⁶) (4) and an
implied constant depending only on g and p; (3) is nontrivial from
M ≥ exp(c (log q)^{2/3} (log log q)^{1/3}) on, c an absolute constant.
The page also records the order bound q > τ ≥ c(p, g) q with a constant
c(p, g) > 0 depending only on p and g; this is the only place c(p, g)
appears in the paper. The paper places its results as the prime-power
analogue of the prime-modulus bounds of references [1] and [2], reached
by a different route: Korobov's estimates and the freedom the modulus
p^α leaves in choosing parameters (page 225), which the proofs use by
working at a divisor p^β of q (pages 226–228). Page 225 also sets up the
generator of Section 3: u_0 ∈ {1, …, τ}, u_n ≡ g^{u_{n−1}} (mod q) with
1 ≤ u_n ≤ q − 1 (display (5)), and for an integer k ≥ 1 the sequence
ξ_n^{(k)} ∈ {0, …, 2^k − 1} of the k lowest binary digits of u_n.

**Conventions (page 226).** g and p are fixed and α is large throughout;
implied constants in O, ≪ and ≫ may depend on g, p and the positive
parameter ε.

**The dilated count and Theorem 1 (page 226).** Section 2 opens by
introducing, for the Section 3 application, a variant T_{a,b,q}(I, J)
with T_{a,q} = T_{a,1,q}. The defining sentence describes the variant as
T_{a,q} "except that now m ∈ b · J = {bj: j ∈ J}" (page 226), a clause
that, read literally, sends the exponent variable m into a dilate of the
residue window J and leaves I with no role. The paper's use fixes the
reading: in the proof of Theorem 3 (page 229) the exponent u_n "belongs
to 2^k · I and the residue of αg^{u_n} modulo q belongs to J", so the
dilation acts on the exponent window and the residue window stays an
ordinary interval. This digest therefore reads T_{a,b,q}(I, J) as the
number of m ∈ I with a g^{bm} ≡ n (mod q) for some n ∈ J, the exponents
drawn from b · I, and records the printed letter J in the defining
clause as a slip for I. The other reading, a dilated residue window
b · J, would make T_{a,b,q} equal to T_{ab^{−1},q} whenever gcd(b,
q) = 1 and would give the paper's page-227 remark, that Korobov's
argument extends to T_{a,b,q} when gcd(b, p) = 1, nothing to extend; the
paper does not use it. Theorem 1 (page 226): let p be a fixed prime and
g ≥ 2 a fixed integer coprime to p; for q = p^α with α sufficiently
large, for intervals I, J of the form (1) with MN < q^{3/2}, and
uniformly in the integers a, b with gcd(ab, q) = 1, T_{a,b,q}(I,
J) ≤ (MN)^{1/3+o(1)} as MN → ∞. The bound is uniform in the multiplier a
and in the exponent dilation b; the proof (pages 226–227) applies (2),
in the extended form the page-227 remark asserts, at a divisor s = p^β
of q chosen near (MN)^{2/3}, a method pointer and not a verified step.
Two remarks frame the theorem. Before it (page 226) the paper notes that
(2) is nontrivial only for min{M, N} > q^{1/2+ε}, that one may assume
min{M, N} ≤ q^{1−δ} for a fixed δ > 0 since no nontrivial bound on
T_{a,b,q} is possible otherwise, and that one may therefore assume
MN < q^{3/2}. After it (page 227) the paper prints the range in which
the bound is nontrivial as N^{1/2+ε} ≤ M ≤ N^{2+ε} for a fixed ε > 0.
Arithmetic puts (MN)^{1/3} below both M and N exactly when
N^{1/2} < M < N², so the printed upper end N^{2+ε} lies outside the
range in which the bound beats min{M, N} and reads as a slip for
N^{2−ε}; recorded as a fact about the print, with no bearing on the
theorem. Outside that range the paper points to (3), which gives a
nontrivial estimate for N up to exp(c (log M)³/log log M), c absolute
(page 227).

**Theorem 2 (page 227).** Let p be a fixed prime and g ≥ 2 a fixed
integer coprime to p; for q = p^α with α sufficiently large, for
intervals I, J of the form (1) with M, N ≤ q, and uniformly in the
integer a with gcd(a, q) = 1, T_{a,q}(I, J) ≪ M^{1−γ/(4η²)} log N, with
η defined by M^η = N and γ the constant of (4). The theorem concerns the
undilated count only. A gap in the printed hypotheses: the condition M,
N ≤ q admits N = q, where J contains every residue class modulo q, so
T_{a,q}(I, J) = M exactly, while for M = q^θ with a fixed θ ∈ (0, 1) the
right side is, up to the implied constant, M · q^{−γθ³/4} · α log p,
which is o(M) as α grows; so the statement fails as printed in that
case. The page-226 remark restricts only min{M, N}, which for N = q and
M ≤ q^{1−δ} is M, so the remark does not exclude the case, and the print
states no other restriction on N. Recorded as a fact about the print,
not repaired here; no page uses the statement in an argument. One
unverified observation on the proof (page 228), glanced at to locate the
gap and not checked: the printed choice of the auxiliary modulus,
s ≤ M^γ < ps, gives ϑ ≤ γ for the exponent defined by M^ϑ = s, so the
next line's bound ϑ ≤ 2η holds (the proof first assumes N ≥ M^{1/2}, so
2η ≥ 1), but it gives MN/s < p N M^{1−γ}, not the term M^{1−γ} that the
final display puts in place of MN/s; that term fits a choice of s near
N M^γ (which also gives ϑ = η + γ ≤ 2η), and a divisor of q of that size
exists only when N M^γ ≤ q, which is where a restriction on N of that
shape would enter. No hypothesis is supplied here.

**Section 3: the generator (pages 228–230).** The sequence (5) is
eventually periodic: there are T ≥ 1 and ℓ ≥ 0 with u_n = u_{n+T} for
all n ≥ ℓ (display (9)); with T and then ℓ least, the trajectory is u_0,
…, u_{ℓ+T−1}, of length L = ℓ + T (the print's subscript reads
u_{ℓ+t−1}, a lower-case t where the sentence defines T), the tail being
the first ℓ terms and the cycle the remaining T. For N ≤ L, ν_k(N) is
the number of distinct values among ξ_0^{(k)}, …, ξ_{N−1}^{(k)}; since
each k-bit value corresponds to at most q/2^k residues, ν_k(N) ≥ N 2^k/q
(display (10)), which the paper calls asymptotically optimal when
L ≥ N = q^{1+o(1)}, since ν_k(N) ≤ 2^k. Theorem 3 (page 228): let p ≥ 3
be a fixed prime and g ≥ 2 a fixed integer coprime to p; for q = p^α,
any k and all N ≤ L, ν_k(N) ≥ N^{1/2} q^{o(1)} · 2^k q^{−1/2+o(1)} if
k ≤ r/4 and ν_k(N) ≥ N^{1/2} q^{o(1)} · 2^{k/3} q^{−1/3} if k > r/4,
with r the bit length of q (the first case prints an inner o(1) that the
outer q^{o(1)} absorbs; the second prints none). The proof (page 229)
counts consecutive pairs (ξ_n^{(k)}, ξ_{n+1}^{(k)}), writes u_n = 2^k
x + λ for a pair (λ, μ) that repeats, and, with α the inverse of 2^k
modulo q, bounds the repeat count by the number of x in an interval of
length 2^{r−k} for which α g^λ (g^{2^k})^x lands modulo q in an interval
of the same length, a count of the T_{a,b,q} kind with b = 2^k; (2) is
applied with M = N = 2^{r−k} when k ≤ (r − 3)/4 (necessarily in the
page-227 extended form, since the exponents are dilated) and Theorem 1
when k > (r − 3)/4, and the cut is moved to r/4 because the two bounds
agree there. Method pointer only; not verified. For the full trajectory
n = 0, …, L − 1, V_k(ω) is the number of occurrences of a k-bit string
ω, and Ω_k(U) is the set of strings ω with V_k(ω) ≥ U (page 229).
Theorem 4 (page 230): same hypotheses; for q = p^α, #Ω_k(U) is bounded
by U^{−1} q^{o(1)} · 2^{−k} q if k ≤ r/4 and by U^{−1}
q^{o(1)} · 2^{k/3} q^{2/3} if k > r/4, with r the bit length of q. The
display prints the relation as ≥; the sentence introducing it (page 229)
announces an upper bound on the frequency of a string, the proof
(page 230) bounds W = Σ V_k(ω) ≥ #Ω_k(U) U from above, and Corollary 5
is derived (page 230) from the value of U at which the bound forces
#Ω_k(U) < 1, which needs an upper bound; the printed sign is recorded as
a slip for ≤. Corollary 5 (page 230): same hypotheses; for q = p^α and a
k-bit string ω, V_k(ω) ≤ q^{o(1)} · 2^{−k} q if k ≤ r/4 and
V_k(ω) ≤ q^{o(1)} · 2^{k/3} q^{2/3} if k > r/4. Theorems 3 and 4 and
Corollary 5 require p ≥ 3 where Theorems 1 and 2 allow any prime; the
paper gives no reason, and this digest reads the condition as the
coprimality gcd(2^k, q) = 1 that Theorem 1 with b = 2^k needs. They
state no separate largeness condition on α; the page-226 convention
covers them.

**Hooks.**
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/korobov_repetend_reformulation/_index|L528's korobov_repetend_reformulation route]]
("What would upgrade this route") cites the paper by journal, volume and
DOI, records that its full text was closed and no preprint existed when
the rider was written, places Theorems 1 and 2 on pages 226–227, and
reconstructs the paper's statement at quantifier level, marking the
reconstruction as not redone against the print. The page placement is
right. The reconstruction's sourced statement, in the route's words
"T(b,N;ν) ~ c(p,g)·N at p^ν for windows N > p^{θν}, θ > 1/2 fixed", is
an asymptotic with a main term; the paper's own theorems are one-sided
upper bounds with no main term, (MN)^{1/3+o(1)} and M^{1−γ/(4η²)} log N.
The route's shape is that of the recalled Korobov estimate (2) with the
exponent window the whole period, M = τ: the main term is then (τ/q) N
with τ/q ≥ c(p, g) by the page-225 order bound, and the threshold
N > q^{1/2+ε} is (2)'s nontriviality condition; in the print c(p, g) is
the constant of that order bound and appears in no theorem. The route's
"anchor-uniform" matches the theorems' uniformity in the multiplier a
(and, in Theorem 1, in the dilation b). Its "no repulsion clause"
matches the print in this sense: no statement about the least exponent
m with a g^m in J, and no lower bound on the hit counts T, appears in
the paper; the paper's bounds on T are the upper bounds of Theorems 1
and 2 and the recalled two-sided asymptotics (2) and (3), and the lower
bounds it does prove, (10) and Theorem 3, concern the number of distinct
k-bit values of the generator, not T. These are differences between two
records; the route's reconstruction is unchanged and its link carries
this card's read status.
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/prime_power_conductor_frontier/_index|L568's prime_power_conductor_frontier lead]]
(first inventory bullet) records the paper's existence after an earlier
inventory had found none, and describes Theorems 1 and 2 (pages
226–227) as upper bounds on the number of m in an interval with a g^m in
an interval modulo p^α, built on Korobov's bounds. The print agrees:
that is Theorem 2 and the b = 1 case of Theorem 1, whose general case
draws the exponents from the dilate b · I, and both proofs rest on (2)
and (3). The lead left open whether the theorems touch its repulsion
question (least representatives forced large); the print contains no
statement of that kind, as recorded above. The lead's desc and bullet, its index
row and the echo in the leads ledger carry this card's read status.
On [[number_theory_exponential_sums|the exponential-sums
shelf]] the card's line states the two bounds as the print has them
with this read status. The shelf places the paper beside
[[korobov_1972_sbornik/_index|Korobov (1972)]], whose card
states Theorem 5 in its block-count form (N_P = P/q^n +
O(r P^{1−γ/r²} ln P) with P^r = p^α and the same γ) and summarizes
Theorem 3 from Korobov's introduction only; the passage from those forms
to the displays (2) and (3) here was not checked. Beside it sits
[[bourgain_konyagin_shparlinski_2012_cosets_small_subgroups/_index|Bourgain–Konyagin–Shparlinski (2012)]].
No theory page names the paper; no page consumes a statement of it in a
proof.

**Read status: claims checked** for Theorems 1 and 2 with the
definitions and conventions they rest on — display (1) and T_{a,q} (page
224), the recalled (2)–(4) and the order bound (page 225), the
implied-constant convention and the definition of T_{a,b,q} in the
reading recorded above (page 226) — and for Theorem 3, Theorem 4 and
Corollary 5 with the generator (5) (page 225), the trajectory, ν_k(N)
and (10) (page 228) and V_k(ω), Ω_k(U) (page 229); each read clause by
clause on the page images of printed pages 224–230. **Unread:** every
proof (pages 226–230; the lines glanced at for the method pointers and
the two print observations were not checked, and no proof grade
applies); Korobov's original Theorems 3 and 5 behind (2) and (3), not
compared with the restatements here; the references other than [6] and
[7], read only as bibliography entries (page 231).
