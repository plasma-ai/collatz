---
name: theory/wall/sign_datum/L159_sign_datum_fragment_entailment/_proof
desc: |
  Proof of L159 (fragment entailment): Theorem 1 by the mod-8
  cycle induction and the product-split LTE computation, entirely
  in exponent arithmetic (zero port instances); Theorem 2 by
  finite computation with numerals; Lemma 4 both halves -- the
  fenced two-cut iff with automatic child oddness, and the exact
  failure-set characterization off the fence -- plus the
  sigma-parity forcing remark.
tags: []
sources: []
created: 2026-07-23T20:45:00Z
updated: 2026-10-07T19:52:54Z
---

# theory/wall/sign_datum/L159_sign_datum_fragment_entailment/_proof

[[theory/wall/sign_datum/L159_sign_datum_fragment_entailment/_index|..]]

***

Notation as on the claim page. All arithmetic below is exponent
arithmetic over the fixed base 3; no orbit instance, integrality
port, or rho-positivity port enters anywhere in Theorems 1-2 --
that zero-port-instance accounting IS clause (iii) of Theorem 1.

**Theorem 1 (fragment collapse).** Work in any fragment containing
A1 (exponent quantifier + exponent-inventory induction).

(i) A1 |- R1. Base: 3^1 == 3, 3^2 = 9 == 1 (mod 8). Step: from
3^N mod 8 the value 3^{N+2} == 9 * 3^N == 3^N (mod 8), so by
induction over the exponent inventory 3^N mod 8 cycles with the
parity of N: 3 for N odd, 1 for N even. In particular 7 (== -1
mod 8) is never attained, and since v2(3^{2^k} - 1) = 2 + k ->
infinity for k >= 1 by (ii), the closure reading follows: +1 is a
2-adic limit of <3>, -1 is separated from <3> at modulus 8.

(ii) A1 |- R2. Cap leg: for N odd, 3^N + 1 == 4 (mod 8), so
v2(3^N + 1) = 2; for N even, 3^N + 1 == 2 (mod 8), so v2 = 1.
Minus leg: for N odd, 3^N - 1 == 2 (mod 8), so v2 = 1. For N even
write N = 2M and factor

    3^N - 1 = (3^M - 1)(3^M + 1),

so v2(3^N - 1) = v2(3^M - 1) + v2(3^M + 1). Induction on v2(N):
if M is odd (v2(N) = 1), the summands are 1 and 2, total
3 = 2 + v2(N); if M is even, v2(3^M + 1) = 1 by the cap leg and
v2(3^M - 1) = 2 + v2(M) by the induction hypothesis, total
3 + v2(M) = 2 + v2(N). Along N = 2^k this is 2 + k, unbounded --
the standard LTE computation, reproduced inside A1.

(iii) Substitution. S_att(M_{3,+1}) is the cap leg with c := +1
and B = 2. S_att(M_{3,-1}) is refuted: for every B >= 1, the
exponent N = 2^B has v2(3^N - 1) = 2 + B > B (at B = 0 the
exponent N = 1 has v2(3 - 1) = 1 > 0). Both derivations used the
exponent inventory only: no integrality instance I_j, no
rho-positivity instance R_j, no sign-blind class data. Verdict
(A1, d* = 0), degenerately port-bounded. QED (Theorem 1)

**Theorem 2 (per-instance floor).** Fix a numeral N. 3^N mod 2^k
is a finite computation among closed terms, available in A0; each
instance of R1, R2, and of S_att's matrix v2(3^N + c) <= B at
fixed numerals N, B is decided by it. QED (Theorem 2)

**Lemma 4 (fenced two-cut generation step).** Fix c and write
x = 2^{sigma} v for the parent datum. Claim, ON THE FENCE (x
even): v' = (x - c)/3 is an odd positive integer iff (i) x == c
(mod 3) and (ii) x >= 3 + c.

Forward: if v' is a positive integer then x - c = 3v' gives (i),
and v' >= 1 gives x >= 3 + c, which is (ii). Backward: (i) makes
v' = (x - c)/3 an integer; x even and c odd make x - c ODD, and an
odd multiple of 3 has an odd quotient, so v' is odd -- oddness is
automatic, no third cut exists on the fence; (ii) gives
v' = (x - c)/3 >= 1.

OFF the fence (x odd, i.e. sigma = 0 with v odd): x - c is even,
so whenever (i) holds, v' = (x - c)/3 is even -- an even number
with odd divisor 3 has even quotient -- and the step NEVER
produces an odd child even though both cuts may hold. The failure
set -- odd parents where (i) and (ii) hold but the child fails
oddness -- is therefore exactly the odd x with x == c (mod 3) and
x >= 3 + c; and for odd x, the pair (x odd, x == c (mod 3)) is
the single congruence x == c (mod 6) (c is odd, so this is the
Chinese remainder combination of x == 1 == c mod 2 and x == c
mod 3). Least instance at c = +1: x = 7 -- cuts hold
(7 == 1 mod 3, 7 >= 4), child (7 - 1)/3 = 2 even. The fence is
load-bearing because the chain inventory of
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]] (P2) admits
sigma >= 0: the sigma = 0 odd-parent stratum is inside the
declared inventory, and there the parity cut is independent and
never satisfiable. At even parents sigma = 0 satisfies the fence
(x = v even), so the even-root partial-extraction stratum used by
[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]] (b) is
unaffected. QED (Lemma 4)

**Remark (sigma-parity forcing on the fence).** For odd v not
divisible by 3, the congruence cut 2^{sigma} v == c (mod 3) reads
(-1)^{sigma} v == c (mod 3) since 2 == -1 (mod 3): the parity of
sigma is a function of (v mod 3, c) -- consecutive admissible
exponents at a fixed parent differ by 2, never 1. For 3 | v the
congruence never holds and the parent has no odd child at any
sigma. This is the concrete-tree face of run-length-parity
content: which halving run-lengths are admissible is itself a
c-reading congruence fact.

**Where the port re-enters (for orientation only).** Theorem 1 shows the DATUM
needs no port; Lemma 4 shows each REALIZED generation step is two c-carrying
cuts over the same congruence arithmetic. The two are consistent: realizability
of a whole chain (which words the integral tree actually carries) is port data,
the per-step cut decomposition is not. Whether port data can SUBSTITUTE for the
missing exponent induction below A1 is exactly the open below-induction
proposition -- see the
[[research/wall/sign_datum/sign_datum_fragment_entailment_l159/doors/prop3_below_induction/_index|prop3_below_induction]]
door for the sketch and its named gap.
