---
name: theory/g0_cycles/L7911_positive_equal_total_half_words
desc: "Every positive even-length word of even total admits two positive equal-total half words by changing only their last letters."
tags: []
sources: []
id: L7911
statement: |
  Let t>=1 and a>=t be integers, and let e be a positive integer
  word of length 2t and total 2a, with
  h_i=sum_(j=0)^(t-1)e_(i+j)-a and cyclic indices. Some i satisfies
  0<=h_i<e_(i+t-1). At this cut, subtracting h_i from the last letter
  of the first half and adding it to the last letter of the second
  gives positive t-words v,w of total a, with unchanged half numerators
  A=rho(v), B=rho(w). Conversely every such pair and
  0<=h<last(w) reconstruct a positive word of total 2a.
  If D=2^a-3^t>0, M=2^a+3^t, L=2^h and d is positive odd,
  its rational forcing-d cycle satisfies
  D(x_0+L*x_t)=d(A+L*B) and M(x_0-L*x_t)=d(L*B-A).
  It is ordinary exactly when D divides d(A+L*B) and
  M divides d(L*B-A). Primitivity and changing absolute height
  are separate conditions on the reconstructed source.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:16:11Z
---

# theory/g0_cycles/L7911_positive_equal_total_half_words

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7911_positive_equal_total_half_words/_proof|_proof]]: A sign-crossing cut equalizes the half totals, and the two conductor congruences exactly reconstruct ordinary source values.

***

Here rho(v)=sum_j 3^(t-1-j)2^(v_0+...+v_(j-1)). It does not
read the last letter. The [proof](_proof.md) establishes the cut
for every word; no search or source integrality assumption is needed
for that part.

**Standing.** Author-recorded proof, tier 0. This parametrizes the
source and does not supply a half-word whose numerator is divisible
by D. Odd t is not needed for this lemma.

**How to verify.** Read the proof and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|normal-form and quotient evidence]],
which includes six complete finite word cells and the source controls.

## Roadmap

The cut is always available. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/normal_forms|normal-form transfer account]]
keeps the remaining full-D target selection separate from the two
congruences that reconstruct the source.
