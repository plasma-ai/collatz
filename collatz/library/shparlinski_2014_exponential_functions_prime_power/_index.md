---
name: library/shparlinski_2014_exponential_functions_prime_power
title: "Shparlinski (2014): distribution of exponential functions modulo a prime power"
desc: |
  I. E. Shparlinski (2014), J. Number Theory 143, 224–231: for fixed p
  and g coprime to p, upper bounds on the number of m in an
  interval of length M with a g^m in an interval of length N modulo
  q = p^α, (MN)^{1/3+o(1)} for MN < q^{3/2} (Theorem 1, page 226) and
  M^{1−γ/(4η²)} log N, M^η = N (Theorem 2), from Korobov's 1972 bounds,
  applied to the exponential pseudorandom generator; the prime-power
  paper L528's korobov_repetend_reformulation route reconstructed.
  Open-archive PDF held; unread.
tags: []
sources: []
created: 2026-09-22T11:41:29Z
updated: 2026-09-22T11:41:29Z
---

# Shparlinski (2014): distribution of exponential functions modulo a prime power

[[library/_index|..]]

[[library/shparlinski_2014_exponential_functions_prime_power/shparlinski_2014_exponential_functions_prime_power.pdf|shparlinski_2014_exponential_functions_prime_power.pdf]]: ...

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
string is not recorded), served without charge. It has 8 PDF pages
carrying the printed pages 224–231, the publisher's typeset file with a
reliable text layer; the first page prints "© 2014 Elsevier Inc. All
rights reserved." and no license notice. Held as
[shparlinski_2014_exponential_functions_prime_power.pdf](shparlinski_2014_exponential_functions_prime_power.pdf):
284,592 bytes, SHA-256
`bda90ddd331a386afe8e7950bdea3e6698e589e873b770edea40b71255cea179`.

The paper's inputs (2) and (3) are Theorems 3 and 5 of Korobov's
Mat. Sb. 89 (1972) paper, its reference [7], carded at
[[library/korobov_1972_sbornik/_index|Korobov (1972)]] with Theorems 4
and 5 transcribed; the author's other papers on the shelf,
[[library/bourgain_konyagin_shparlinski_2012_cosets_small_subgroups/_index|Bourgain–Konyagin–Shparlinski (2012)]]
and
[[library/vdp_shparlinski_1996_glasgow/_index|van der Poorten–Shparlinski (1996)]],
are separate sources, as are the 1999 Konyagin–Shparlinski book and the
2016 open-problems survey the consumers name, neither held. The
consumers record that no preprint of the paper was found.

## Digest and reading status

The abstract, the introduction (Section 1, pages 224–226), the section
headings and the statements named below were read in the text layer
when the file was filed, to identify the paper and locate its results;
nothing else was read. The abstract: for a fixed integer g ≥ 2, the
distribution of the powers g^n in the residue ring modulo a large power
of a fixed prime, with an application to the exponential pseudorandom
number generator modulo such prime powers. Section 1 (page 224)
defines, for intervals I = [u + 1, u + M] and J = [v + 1, v + N] (1)
and integers a, q ≥ 2 with gcd(q, ag) = 1, T_{a,q}(I, J) as the number
of m ∈ I with a g^m ≡ n (mod q) for some n ∈ J, takes q = p^α for a
fixed prime p and large α, and recalls (page 225) from Korobov [7]:
Theorem 3 there gives T_{a,q}(I, J) = MN/q + O(q^{1/2+o(1)}) for M ≤ τ
and N < q (2), τ the multiplicative order of g modulo q, which satisfies
q > τ ≥ c(p, g) q; Theorem 5 there gives, for M ≤ τ^{2/3},
T_{a,q}(I, J) = MN/q + O(M^{1−γ/ρ²} log q) (3) with M^ρ = q and
γ = 1/(3 · 10⁶) (4). The introduction places the results as a
modulo-p^α version of the prime-modulus estimates of
Bourgain–Garaev–Konyagin–Shparlinski and Cilleruelo–Garaev, by a
different method exploiting the structure of the modulus, and recalls
the exponential pseudorandom number generator u_n ≡ g^{u_{n−1}} (mod q)
(5) with the k least significant bits ξ_n^{(k)} of its terms. Section
2, "Distribution of residues", defines the variant T_{a,b,q}(I, J)
through the dilate b · J = {bj : j ∈ J} (page 226) and states Theorem 1
(page 226): for fixed p and fixed g ≥ 2 with gcd(p, g) = 1, q = p^α
with α large, and intervals of the form (1) with MN < q^{3/2},
uniformly over a, b with gcd(ab, q) = 1,
T_{a,b,q}(I, J) ≤ (MN)^{1/3+o(1)} as MN → ∞, nontrivial for
N^{1/2+ε} ≤ M ≤ N^{2+ε}; and Theorem 2 (page 227): with M, N ≤ q,
uniformly over a with gcd(a, q) = 1, T_{a,q}(I, J) ≪ M^{1−γ/(4η²)} log N
where M^η = N. Section 3,
"Distribution of values of the exponential pseudorandom number
generator" (page 228): Theorem 3 (page 228), for p ≥ 3, a lower bound
on the number ν_k(N) of distinct values among ξ_0^{(k)}, …,
ξ_{N−1}^{(k)}, namely N^{1/2} q^{o(1)} 2^k q^{−1/2} for k ≤ r/4 and
N^{1/2} q^{o(1)} 2^{k/3} q^{−1/3} for k > r/4, r the bit length of q,
improving the trivial ν_k(N) ≥ N 2^k/q (10); Theorem 4 (page 230), a
lower bound on the number #Ω_k(U) of k-bit strings appearing at least U
times in the full trajectory; and Corollary 5 (page 230), the upper
bound V_k(ω) ≤ q^{o(1)} 2^{−k} q for k ≤ r/4 and
V_k(ω) ≤ q^{o(1)} 2^{k/3} q^{2/3} for k > r/4 on the frequency of a
k-bit string. The references (page
231) include Bourgain–Garaev–Konyagin–Shparlinski 2013,
Cilleruelo–Garaev 2011, Kaszián–Moree–Shparlinski 2014, Korobov 1972
and Lagarias 1990. These statements were located and read at statement
level, not checked clause by clause against any consumer; no result
page is extracted, and no proof was read.

**Hooks.**
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/korobov_repetend_reformulation/_index|L528's korobov_repetend_reformulation route]]
cites the paper by journal, volume and DOI as a rider, recorded when
written as closed full text with no preprint, and reconstructs its
statement at quantifier level as an anchor-uniform windowed coset count
of equidistribution and concentration-count species with no repulsion
clause; that reconstruction was not compared with the print here, whose
Theorems 1 and 2 (pages 226–227) are upper bounds on the windowed
counts T_{a,b,q}(I, J) and T_{a,q}(I, J).
[[research/g2_divergence/coset_minimum_reduction_l568/leads/prime_power_conductor_frontier/_index|L568's prime_power_conductor_frontier lead]]
recorded, when written, that no Shparlinski 2014 prime-power paper
exists; this is that paper, and whether its theorems bear on the
lead's repulsion question was not examined here. On
[[library/number_theory_exponential_sums|the exponential-sums shelf]]
the paper sits beside
[[library/korobov_1972_sbornik/_index|Korobov (1972)]], whose Theorems
3 and 5 it applies, and
[[library/bourgain_konyagin_shparlinski_2012_cosets_small_subgroups/_index|Bourgain–Konyagin–Shparlinski (2012)]].
Prospective: no page consumes any statement of this paper.

**Read status: unread.** The abstract, the introduction and the section
and theorem headings were read to identify the file and locate its
results; no statement was checked clause by clause, no proof was read,
and this card extracts no result.
