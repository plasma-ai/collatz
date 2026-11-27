---
name: theory/models_computation/guarded_mod8/L1235_large_order_finite_reader_normality
desc: "Large multiplicative order gives rational-tail normality for every fixed finite strongly connected reader, including composite denominators."
tags: []
sources:
  - "N. M. Korobov, On the distribution of digits in periodic fractions, Matematicheskii Sbornik 89(131) (1972), 654-670 (English translation: Mathematics of the USSR-Sbornik 18 (1972), 659-676), identity (4), Lemma 2 and Theorem 3; carded on the library card korobov_1972_sbornik"
  - "M. Z. Garaev, On distribution of elements of subgroups in arithmetic progressions modulo a prime (in Russian), Trudy Matematicheskogo Instituta imeni V. A. Steklova 303 (2018), 59-66, displays (1)-(2), pp. 59-60; carded on the library card garaev_2018_steklov"
  - "E. Kowalski, Exponential sums over small subgroups, revisited, arXiv:2401.04756v2, p. 2; carded on the library card kowalski_2024_exponential_sums_small_subgroups"
  - "O. Carton, A direct proof of Agafonov's theorem and an extension to shifts of finite type, arXiv:2005.00255v3, Lemma 6 (p. 8), Corollary 7 (p. 9) and the automaton of p. 10; carded on the library card carton_2020_direct_proof_agafonov_theorem"
  - "O. Carton and E. Orduna, Preservation of normality by transducers, arXiv:1904.09133v1, Lemmas 5 and 6 (p. 6); carded on the library card carton_orduna_2019_preservation_normality_transducers"
  - "V. N. Agafonov, Normal sequences and finite automata (in Russian), Doklady Akademii Nauk SSSR 179 (1968), 255-256, the Theorem (p. 256); carded on the library card agafonov_1968_normal_sequences_finite_automata"
id: L1235
statement: |
  For an odd integer q>1, let P=ord_q(2) and
  A(q)=sum_(d divides q) d^(-1/2). Every unit numerator's cyclic binary
  rational tail has h-word frequency error at most
  2/q+sqrt(q)A(q)(1+log q)/P, for every h. If q tends to infinity and
  P/[sqrt(q)A(q)(1+log q)] tends to infinity, then for every fixed finite
  strongly connected deterministic binary reader, all state and fixed
  forward-window frequencies on every compatible joint cycle converge
  to their fair-bit stationary rates, uniformly in the unit numerator
  and reader cycle. Reader periodicity is allowed. In particular a fixed
  power advantage P>=q^(1/2+epsilon), epsilon>0, suffices. This does not
  establish a supply of Collatz walls with these reduced denominators.
status: proved
tier: 0
depends_on: []
created: 2026-10-25T02:32:00Z
updated: 2026-11-25T22:24:09Z
---

# theory/models_computation/guarded_mod8/L1235_large_order_finite_reader_normality

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1235_large_order_finite_reader_normality/_proof|_proof]]: Character sums and a cyclic Poisson argument prove finite-reader normality for large-order composite tails.

***

The [complete argument](_proof.md) states the definitions, hypotheses and proof.

The proof is written out in full and quotes no result without proof. [[theory/models_computation/guarded_mod8/L1225_full_order_tail_group_normality/_index|L1225 gives the full-order prime special case for ordinary group readers]]; it is context, not a premise of this proof. The conditional wall application retains its separate endpoint and relevance hypotheses.

**Literature.** Attribution only: the proof consumes nothing from the sources
below, which hold the method of its first half and the qualitative form of the
transfer of Section 2.
[[../library/korobov_1972_sbornik/_index|Korobov (1972) holds the window
bound's method]] (pages cited as Russian / English, read on the page images
of both editions). Reading the digits of the tail through dyadic windows, as
Section 1 does, is
[[../library/korobov_1972_sbornik/identity_4|his identity (4)]] at base 2: the
starts of a digit block in the first P places of the period of a/m are the x<P
with a q^x mod m in a window (h_1,h_2] (655 / 660, and display (14),
657-658 / 662-664). His Lemma 2 (662-663 / 667-668) bounds the complete sum
over the orbit of a unit under multiplication by q by sqrt(m), averaging its
square over the orbit against the sum over all residues, the Parseval step of
Section 4, and then partial sums of the orbit by sqrt(m)(1+ln m). As printed
it assumes m>=2, (q,m)=1, (b,m)=d, P<=tau and d<m/m', with m' his display (8);
for squarefree m, primes included, m'=m and no d qualifies, although the
proof's case (b,m)=1 does not use the condition. His Theorem 3 (663-664 /
668-669; proof 664-665 / 669-670) counts a block in any part P<=tau of the
period, the whole period included, with error O(m^(1/2+epsilon)), the
constant depending only on epsilon. Its proof is the finite Fourier inversion
of Sections 1 and 4 (his display (23)), with the frequencies split by their
greatest common divisor d with m (his display (24)). The two treatments of
that split differ: Korobov applies Lemma 2 to the frequencies with d<m/m' and
the trivial bound to the rest, which is why he needs every alpha_nu>=2, while
Section 4 bounds every frequency through the reduced modulus m/d. As printed
the theorem assumes m=p_1^(alpha_1)...p_s^(alpha_s) with every alpha_nu>=2,
which excludes every m divisible by a prime to the first power only, so every
squarefree m and every prime. The completion step from a bound on sums over a
subgroup to the count of a coset in an interval is standard:
[[../library/garaev_2018_steklov/_index|Garaev (2018) calls it "the standard
procedure"]] (displays (1)-(2), pp. 59-60 of the Russian original), and
[[../library/kowalski_2024_exponential_sums_small_subgroups/_index|Kowalski's
survey writes the subgroup sum through the characters trivial on it and
states the bound sqrt(p) from Gauss sums, as Section 1 does]] (arXiv v2,
p. 2). So the window bounds are Korobov's method throughout. For a prime
modulus, (1) is the case (b,m)=1 of Lemma 2's proof combined with Theorem 3's
inversion. The printed statements do not cover q divisible by a prime to the
first power; (4) follows there by applying the case (b,m)=1 of Lemma 2's proof
at each modulus m/d inside Theorem 3's inversion, a routine step that
Section 4 writes out with characters. The qualitative form of the transfer of
Section 2 is classical: on a normal sequence, a deterministic strongly
connected automaton visits each state with its stationary frequency, with no
aperiodicity assumed.
[[../library/carton_2020_direct_proof_agafonov_theorem/_index|Carton (2020)
states it as his Corollary 7]] (arXiv v3, p. 9) and says it is borrowed from
Schnorr and Stimm (1972);
[[../library/carton_orduna_2019_preservation_normality_transducers/_index|Carton
and Orduna state it as their Lemma 5]] (arXiv v1, p. 6) and call it Lemma 4.5
of Schnorr and Stimm, whose paper was not read. Taking the maximum over start
states, as (3) does, is in Carton's Lemma 6 (p. 8), which bounds the words on
which some start state gives some state a bad frequency, and whose idea he
says is borrowed from Schnorr and Stimm. The enlarged reader of Section 2, a
state together with the next ell bits, is the automaton Carton builds on his
p. 10, with the stationary law pi(x)2^(-ell) he gives there. Carton and
Orduna's Lemma 6 (p. 6) gives the resulting window frequencies.
[[../library/agafonov_1968_normal_sequences_finite_automata/_index|Agafonov's
note (1968), of whose selection theorem Carton gives a proof,]] states nothing
on state frequencies. Display (3) has the form of Carton's proof of
Corollary 7, which averages the worst deviation over start states across
blocks and adds the block-frequency error: Section 2 uses cyclic windows where
he uses aligned blocks, and the mean of the worst deviation over start states
where he counts bad words. So a finite bound of the form (3) follows from his
proof once his Lemma 6 is made explicit (the corpus's reading, not
independently reviewed). As far as the sources read show, the corpus's own
content is the explicit bound E B_L<=C_f/sqrt(L) of Section 2, which makes
that lemma explicit, and the rate O(1/sqrt(log p)) it gives when
P>=p^(1/2+epsilon); the reset-word step of the synchronizing lifts; and the
conditional wall application of Section 3. The bound is proved through the
Poisson equation, a standard tool for Markov chains, where Carton's Lemma 6
cites the ergodic theorem with a threshold that is not explicit. A credit
check does not prove novelty. The Carton
and Carton-Orduna papers are unrefereed preprints as read, and the card
records only what they state. The credited statements are claims checked on
the Korobov, Garaev, Kowalski, Carton and Carton-Orduna cards; their proofs
are not verified there.

## Standing and scope

Proved, tier 0, author-recorded. No independent verification, formal proof
or acceptance is asserted. This is neither a proof nor a refutation of
YAH Conjecture 4.13. Computational checks support the written argument
only at the finite domains they explicitly enumerate.

## How to verify

Read the argument. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/finite_lift_comparison/evidence/main.py`.

[[research/models_computation/guarded_mod8_termination/finite_lift_comparison/evidence/_index|The evidence account states exact domains, arithmetic and limitations]].

## Roadmap

The stated result is complete at author standing. [[research/models_computation/guarded_mod8_termination/configuration_frontier|The configuration frontier retains arithmetic wall supply, actual boundary relevance and the missing termination sequence]].
