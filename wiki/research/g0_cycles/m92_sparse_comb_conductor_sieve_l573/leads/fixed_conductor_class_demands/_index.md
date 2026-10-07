---
name: research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands
desc: |
  Lead (obstruction): the class-level demand any fixed prime p | Delta
  forces at the corner is x-free -- b_A - S = Delta identically, so
  closure gives S == b_A == 0 (mod d) for every d | Delta -- its whole
  power is counting against the admissible completion set, which fails
  at every depth: p = 17218217 is the only prime factor of Delta below
  2e8, an exhibited L575-admissible 2^28 family surjects onto Z/p, the
  counting/sweep crossover at k ~ 48.3. Its surviving shape, a
  structural omission proof, is closed in both frames by the sibling
  lead structural_omission_reduction.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T10:05:00Z
updated: 2026-10-07T22:28:39Z
---

# research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/_index|..]]

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands/evidence/_index|evidence/]]: Four runnable legs: the x-free identity scan (all 32766 words
A <= 14, 51 closing orbits both signs, 0 divisor violations), the
instrument + 2^28-word saturation family driver (24/24 checks; all
17218217 residues attained, 12 zero-hits), its independent-formula
verifier (14/14, normalized-q derivation, no imports from the
driver), and the conductor sieve (p = 17218217 the only prime
divisor of Delta below the limit; v_p = 1).

***

## The instrument (exact, sound, and author-recorded)

For a length-k shortcut prefix sigma with L619's integer pair (f, b),
and a completion with corner totals (K, A), put
C(eps; sigma) = sum over even completion steps i of 2^i 3^{K-f_i}.
The recursions give b_A = 3^{K-f} b + C; at closure L619/L371(i) give
the exact sign-site identity b_A = (x+1) Delta. Hence every prime
p | Delta forces the class-invariant demand
C == r(sigma) := -3^{K-f} b (mod p) — r is a genuine class map (the
length-k shortcut parity word is exactly one residue class mod 2^k,
L118(A)), and a class dies under this modulus only if NO admissible
completion attains its demand. The demand is a sound necessary
condition: at the twin cell (K, A) = (7, 11), where 3^7 - 2^11 = 139
is prime and a real 3n-1 cycle exists (x = -17 in signed convention),
b_A = 2224 = 16*139 == 0 (mod 139) — the transported demand passes a
genuine cycle, as a necessary condition must. Candidate proof,
author-recorded; the evidence directory carries an independent-formula
verifier (`independent_verify.py`, no imports from the driver) beside
the construction driver.

## The x-free identity

(i) b_A(eps) - S(eps) = Delta identically — every parity word, no
closure hypothesis (telescope V_i = 2^i 3^{K-f_i} from V_0 = 3^K to
V_A = 2^A: an even step adds the b-summand, an odd step subtracts the
S-summand). (ii) In the affine family (3x + c)/2^e, closure gives
c·b_A = Delta (x_c + c); at c = 1 this is L619's b_A = (x+1) Delta.
(iii) Hence for every divisor d | Delta and every c coprime to d,
every closing word satisfies S == b_A == 0 (mod d) — with NO
dependence on x. On the all-odd bar classes the degeneration is
total: an all-odd prefix has b = 0, so r(sigma) = 0 identically at
every depth — the "class-level" demand carries no class information
exactly where the census's walling brick lives.

## The counting brick

Because the demand is x-free, none of its power comes from the
closure algebra: class death is a pure size-and-structure question
about the admissible completion set against d. Necessary for any
kill: the class's admissible completion count < d; where the
admissible completions surject onto Z/d, the demand kills nothing.
At the corner this fails by almost 4 bits (2^28 against 2^24.04),
exhibited: d = p = 17218217 ~ 2^24.04, while one explicit sub-family of L575-admissible
completions (corner counts, word-rung 92, every gap inequality,
strict min-rotation, rational fixed point in (T + 2^58, X*)) has
2^28 members whose residues cover ALL p classes, exactly 12 hitting
the demanded value (verified twice by independent routes — different
closed form for S, different meet-in-the-middle split, different
saturation algorithm). The family is pinned at first deviation 73 and
is therefore candidate-empty by L575(ii)'s sharpened cap (s_1 <= 72)
— its role here is exactly and only to exhibit surjectivity of the
admissible SUPERSET, which is what the counting necessity consumes;
it proves nothing about candidate-realizable completions. The
same-prime lift is unavailable: v_p(Delta) = 1 exactly
(Delta mod p^2 = 167629587334115 != 0), and a demand mod p^2
reintroduces x mod p — it stops being a class predicate. And the
conductor cannot be enlarged: p is the ONLY prime factor of Delta
below 2e8 (exhaustive two-modexp sieve; the statement is "no prime
below the limit", never "no other prime" — the limit is a cheap,
unbounded parameter; the sibling lead
[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/structural_omission_reduction/_index|structural_omission_reduction]]
extends the limit to 1e11). The counting necessity in general is
folklore-shaped and carries an open primary-source check; rigorous
here as "surjectivity kills the demand", which is what is exhibited.

## The total-cost verdict

Reach bound: a shared-prefix class of depth k has at most
(X* - t_0)/2^k = 2^{72.345-k} candidate-realized completions (each
window integer realizes at most one). Against p = 2^24.04 the
crossover sits at k ~ 48.3: below it the admissible superset provably
swamps the modulus (no counting margin); above it the class's entire
window population (< 2^23.35 integers) is individually sweepable for
less than any completion enumeration (~2^{0.95(A-k)} words at every
depth). Every ENUMERATIVE fixed-conductor certificate is therefore
dominated at every depth. The corner_window door records the same
verdict against its bar of candidate-relevant integers per odd step.

## What this is not

Not a twin/lens kill: the two-completion pinch's wall covers exactly
what the twin's cycles falsify, and the twin has no cycles at
Delta > 0 cells (closure gives x < 0 there) — the twin duty is
discharged by the cell's sign. The demand also passes the
affine-covariance test: it reads d | c·b_A, which evaporates at the
transport target c* = Delta, as it must (at c = Delta every word has
the integer candidate x = S(w)). The x-freeness is a soundness PASS
for the instrument and a power ceiling for the route — both, exactly.

## Reopening conditions

1. **A reach theorem on candidate-realizable completions** — the gap
   is the admissibility filter, not the modulus: the instrument
   becomes decisive exactly when its admissible set is provably cut
   below d. The claim-sized first target: a STRUCTURAL OMISSION
   lemma — a proof, not an enumeration, that the candidate-realizable
   reach of some shallow all-odd class misses the demanded residue.
   The sibling lead structural_omission_reduction closes this lemma in
   both frames: refuted by witness in the word frame, and equivalent to
   the corner kill itself in the point frame.
2. **A larger conductor** — every further prime factor of Delta
   multiplies d; same program as (1) from the opposite end.
3. **A demand keeping the x-dependence** — anything modulo Delta
   itself is the full integrality condition, g1's real target,
   untouched here.

## Dependencies and novelty

Consumes L619's (f, b) recursion and closure identity (proved|0, own
chain), L371(i) (tier 0) as the identity's carrier, L2 (tier 1),
L118(A) (tier 0) for the class-cylinder fact, L575 (proved|0) for the
admissibility caps. Identity (i) is L619's B_A in integer form — the
closure-free telescope, the x-free/counting reading, and the corner
instance that makes the counting fail are the contribution. The
mechanism is L573's conductor test re-coordinatized (b_A = S + Delta
with p | Delta makes the demand identical to S == 0 mod p): the new
content is the split of the carry into a class-fixed part and a
completion part, and the proof that this split gains nothing at fixed
conductor. Tier 0 throughout; standing labels per part as stated.
