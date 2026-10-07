---
name: research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/conductor_cyclotomic_barrenness
desc: |
  Open lead (obstruction): the corner conductor Delta = 2^A - 3^K has NO
  prime in any accessible cyclotomic family -- exact modexp-gcd
  negatives close the 3-side family below 1.2e17, the 2-side families,
  and doubly-small-order pairs to 1200 -- the cheap half of the
  corner_window larger-conductor reopening lane is closed for
  residue-shaped instruments. Folded in: the power-residue forced-class
  law -- conductor scarcity is FORCED and future hunts sieve in the
  forced classes. Lead language.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T13:25:00Z
updated: 2026-10-07T21:11:25Z
---

# research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/conductor_cyclotomic_barrenness

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/_index|..]]

***

**Status: open.**

Negative knowledge about the corner conductor's multiplicative
structure, filed as the fence any residue-shaped instrument must read
before hunting structure in Delta. Tier-0 throughout. Filed on
[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index|L573]] because
the sieve's mechanism (the primitive root z = 2 * 3^{-1}) is the
machinery this fence prices; L573 stands proved at tier 0 as an
author-recorded repair of a statement an independent audit refuted as
stated (its predecessor counterexample is kept on the card's
refutation page) -- this lead is about the corner conductor's
arithmetic, not L573's statement surface, and consumes nothing from
its statement.

Setting: corner cell (K, A) = (205632218873398596256,
325919355854421968365), Delta = 2^A - 3^K > 0. New corner constants
(certified factorizations, Miller-Rabin certified factors):

    K = 2^5 * 53 * 121245412071579361        (P17 := 121245412071579361)
    A = 5 * 137 * 6899 * 8581 * 8037028991

## The barrenness package (exact negatives, all exit-determining)

Five modexp-gcd legs, total cost under 5 CPU-minutes (the largest, a
1.9M-bit gcd, 239 s):

1. **The 3-side structured family is EMPTY.**
   gcd(Delta, 3^3392 - 1) = 1 (one 5377-bit modexp-gcd;
   3392 = 2^6 * 53). Since every divisor of 2K not divisible by P17
   divides 3392, NO prime divisor of Delta has ord_p(3) | 2K unless
   ord_p(3) is a multiple of P17 -- forcing p > 1.2e17. The corner's K
   is cyclotomically hostile by its own factorization.
2. **The accessible 2-side families are empty.** gcd(Delta, 2^d - 1) =
   1 for d = 1370 (2*5*137), 68990 (2*5*6899), 85810 (2*5*8581), and
   1890326 (2*137*6899) -- covering every ord_p(2) dividing any of
   these. Honest coverage gap, stated: ord_p(2) multiples of 137*8581,
   of 5*137*6899 jointly, of 6899*8581, or of 8037028991 are out of
   this method's reach (moduli of 2.4M-8e9 bits).
3. **No doubly-small-order prime exists.** For ALL pairs
   1 <= e2, e3 <= 1200: gcd(2^{e2} - 1, 3^{e3} - 1) contains no factor
   above 2e8 (1.44e6 gcds exhausted -- Ailon-Rudnick/BCZ-shaped
   smallness in action). With the door's recorded exhaustive sweep
   below 2e8, NO prime with both orders <= 1200 divides Delta: the
   joint <2,3>-compact quotient a both-primes instrument would act on
   does not exist at the corner in any accessible range.
4. **AP lotteries at the huge divisors: zero.** Primes q == 1 (mod e)
   for e in the P17-multiple family (k <= 8000), the 8037028991-family
   (k <= 20000), and the medium 2-side divisors (k up to 4e5): no
   q | Delta found (each candidate direct-tested by 2^A == 3^K mod q).
5. **The one known conductor prime is lattice-generic and
   coset-degenerate.** p = 17218217 (2^A == 3^K == 5853653 mod p,
   verified; p - 1 = 2^3 * 53 * 40609): ord_p(2) = 40609,
   ord_p(3) = p - 1 (3 a primitive root), <2,3> the FULL unit group --
   coset minimum 1, the transported coset geometry maximally
   degenerate. It would NOT be found by any cyclotomic family; only
   the brute sieve finds it.

Genericity contrast (the barrenness is generic to corners, not special
to this one): at cell (306, 485) -- exponents with rich divisor
structure -- gcd(Delta', 3^612 - 1) = gcd(Delta', 2^970 - 1) = 1 as
well; its smallest prime 929 has orders (464, 928), lattice-generic
again. The same gcd(2^a - 1, 3^b - 1) smallness that the
bcz_gcd_upper_bound door consumes as the moving-target G0 route FORBIDS
structured conductors here: one coin, and the door owns the valuable
side.

**What the fence closes.** The "find a structured second conductor
prime cheaply" lane of the corner_window door's larger-conductor
reopening condition is closed for EVERY residue-shaped instrument: the
price of that reopening is now a brute sieve past 2e8 at ~1/q yield
with no structured shortcut on the 3-side below p > 1.2e17, none on
the accessible 2-side, and none doubly-structured up to order 1200.
Not an exclusion instrument -- it excludes instruments, not integers --
and its cost ~ 0 against a whole speculative lane deleted.

## The power-residue forced-class law (folded in; independent
## convergence of two survey legs, both verified at 17218217)

From g = 2^s 3^r with g^K == 2 and g^A == 3 mod every p | Delta: for
every d | K, 2 is a gcd(d, p-1)-th power residue mod p, and for every
d | A, 3 is a gcd(d, p-1)-th power residue. Concretely at the known
prime: gcd(32, p-1) = 8 with 2^{(p-1)/8} == 1 (mod p), and
gcd(53, p-1) = 53 with 2^{(p-1)/53} == 1 -- **2 is an 8th AND a 53rd
power mod 17218217** (an a-priori 1-in-4 event at the octic layer among
p == 1 mod 8, confirmed). By the independent smooth-root construction
(A odd hence invertible mod 32, v2(K) = 5): for every e <= 5 there is
an explicit smooth z_e = 3^u 2^v with z_e^{2^e} == 2 (mod Delta), so 2
is a 32nd-power residue modulo every prime divisor of the corner Delta
-- verified at p = 17218217 (square, quartic, and 32nd-power legs) and
at every prime divisor of five small corner-parity cells. This extends
the quadratic-symbol law of
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]] (tier 0) to the
full divisor structure of (K, A). Consequences: prime divisors of the
corner Delta are restricted to p == 7 (mod 8) or p == 1 (mod 2^j) with
2 a 2^{min(j,5)}-th power residue -- heuristic eligible-prime density
<= 3/8 at the quartic layer and thinner above. Conductor scarcity is
FORCED, not accidental -- the honest pricing datum for the
larger-conductor reopening -- and any future conductor hunt sieves in
the forced power-residue classes (a class-density accelerator).

## Lens

Instrument-excluding fence; sign enters ONLY through which conductor
(2^A - 3^K vs 3^K - 2^A) is factored. The law and the gcd negatives
consume only 2^A == 3^K (mod p) -- sign-blind by construction, deciders
about Delta's primes, twin-safe: a barrenness statement excludes
instruments, not integers, so there is nothing a twin cycle could
falsify, and no kill is claimed anywhere on this page. Fences: the
wall's counting/relaxation/local rows are not implicated (no exclusion
claimed); the corner_window bar -- scores zero and says so; its value
is pricing, in the door's own currency.

## Evidence and what would upgrade this

Evidence legs (each exit-determining, recomputation-shaped): assert
gcd(Delta, 3^3392 - 1) == 1; assert the four 2-side gcds == 1; re-run
the 1.44e6 pair-gcd exhaustion with the < 2e8 threshold assert; the
two modexp legs at 17218217 (8th and 53rd power); the smooth 32nd-root
identity check. Probe code homes under this entry's evidence/ when
carried. Upgrades: minting the power-residue law as a claim under
L73's area (one page + the modexp legs); any structured prime found in
the stated coverage gaps would sharpen the fence's boundary (not
refute it -- the gaps are declared); incorporating the fence into the
corner_window door's reopening condition.

**2026-10-06 (library note; the power-residue law agrees).** The release
preprint
[[../library/openai_2026_primitive_roots_every_admissible_integer_base/_index|OpenAI (2026), primitive roots for every admissible integer base]]
claims, unconditionally, at least c x/(log x)^2 primes p in every large
open dyadic interval (x, 2x) with ord_p(2) = p - 1 (an unrefereed
manuscript; claims checked, proof not verified). The
[[research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/_index|conditional-routes
market under L315]] reads its Artin row's reservoir from that preprint,
asks (THIN-ARTIN) for rungs whose conductor has such a prime divisor, and
records the row as killed for L568's every-rung target by L73 (vi). This
fence answers for the corner cell: the power-residue law above makes 2 a
32nd-power residue modulo every prime divisor p of the corner Delta, so
the index of <2> in F_p^* is divisible by 2^{min(5, v_2(p - 1))}, at least
2, and no such divisor has primitive root 2 -- in agreement with L73 (vi),
which already forces (2|p) = 1 here because A is odd and K is even, and
with the one known conductor prime 17218217, where
ord_p(2) = 40609 = (p - 1)/424 and 3, not 2, is the primitive root. The
corner cell therefore cannot serve THIN-ARTIN's first increment, and the
preprint changes nothing on this page. Lead metadata unchanged.
