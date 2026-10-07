---
name: theory/wall/wallk/L185_blind_bar_attainment/_proof
desc: |
  Proof of L185 (blind bar attainment): the blind bar with its
  equality case, the explicit witness family built from the
  completion congruence 2^(2j-1) == -1 mod 3^r (2 a primitive root
  mod 3^r, LTE for exactness), death of the gap object at both
  signs, the scoped floor kill with the (2, 10) surviving-floor
  example, and the general-q power-residue reduction.
tags: []
sources: []
created: 2026-07-23T20:50:00Z
updated: 2026-10-07T22:45:16Z
---

# theory/wall/wallk/L185_blind_bar_attainment/_proof

[[theory/wall/wallk/L185_blind_bar_attainment/_index|..]]

***

Notation as on the claim page: q = 3 charter family, Syracuse block
form v -> (3v + c)/2^e with e = v_2(3v + c), INTO-1 odd chains
v_0 -> ... -> v_r = 1, orbit-order word V = (e_0, ..., e_{r-1}),
E_i = e_0 + ... + e_i, E = E_{r-1},
rho(V) = sum_{i=0}^{r-1} 3^{r-1-i} 2^{E_{i-1}}, margin identity
2^E - 3^r v_0 = c rho(V) on realized chains (downward induction on
the suffix, as in any block-form unrolling).

## (I) The blind bar and its equality case

Every letter satisfies e_i >= 1 (3v + c is even for odd v), so
E_{i-1} >= i and rho(V) >= sum_{i=0}^{r-1} 3^{r-1-i} 2^i =
3^r - 2^r (geometric sum; at general q the same display gives
(q^r - 2^r)/(q - 2)). The bound is strict as soon as some
e_i > 1 with i <= r - 2, because that inflates 2^{E_{j-1}} for
every j > i; conversely e_0 = ... = e_{r-2} = 1 forces
E_{i-1} = i for all i <= r - 1, hence equality. The last letter
e_{r-1} never enters rho (only E_{r-2} does), so the equality
class is "all-ones prefix", last letter free. The bar reads only
word data -- it is sign-blind in the atom classification of
[[theory/wall/wallk/L157_consumption_necessity_cells/_index|L157]]. QED (I).

## (II) Attainment at every r

Fix r >= 1 and c = +1.

*Step 1: the all-ones-prefix class is a 2-adic class.* If
e_0 = ... = e_{r-2} = 1 then unrolling v_{i+1} = (3 v_i + 1)/2
gives v_i = 2^{r-i} 3^i (t + 1) - 1 for a single parameter t + 1
(set by v_0 = 2^r (t + 1) - 1); conversely any v_0 == -1 mod 2^r
generates r - 1 ones: 3 v_i + 1 = 2(3^{i+1} 2^{r-i-1} (t+1) - 1)
has 2-adic valuation exactly 1 while r - i - 1 >= 1, since the
bracket is odd there. So the class at length r - 1 is exactly
v_0 == -1 mod 2^r.

*Step 2: completion into 1.* The chain ends v_r = 1 with last
letter e_{r-1} = 2j iff 3 v_{r-1} + 1 = 2^{2j}, i.e.
v_{r-1} = (2^{2j} - 1)/3 (integral and odd for every j >= 1). By
Step 1, v_{r-1} = 2 * 3^{r-1} (t+1) - 1, so the requirement is
3^r (t + 1) = 2^{2j-1} + 1: solvable in positive integers iff
2^{2j-1} == -1 (mod 3^r), and then t + 1 = (2^{2j-1} + 1)/3^r.

*Step 3: the completion congruence is always solvable.* 2 is a
primitive root mod 3^r: ord_{3^r}(2) = 2 * 3^{r-1} (induction up
the power tower: 2^2 = 4 == 1 + 3 mod 9 and lifting-the-exponent
keeps the 3-part growing by exactly one per level). Hence -1, the
unique element of order 2 in the cyclic group (Z/3^r)^x, is
2^{3^{r-1}}, and 2^x == -1 mod 3^r iff
x == 3^{r-1} (mod 2 * 3^{r-1}); every solution x = 2j - 1 is odd,
so the letter 2j is a genuine even completion exponent. The
minimal solution is 2j - 1 = 3^{r-1}, i.e. j = (3^{r-1} + 1)/2.

*Step 4: exactness and integrality.* By lifting the exponent,
nu_3(2^{3^{r-1}} + 1) = nu_3(2 + 1) + nu_3(3^{r-1}) = r exactly.
So t + 1 = (2^{3^{r-1}} + 1)/3^r is a positive integer prime
to 3, and v_0 = 2^r (t + 1) - 1 is a positive odd integer whose
chain realizes V = (1, ..., 1, 2j) and ends at 1.

*Step 5: the functional.* On that word,
rho = 3^r - 2^r by the equality case of (I), and
E = (r - 1) + 2j. The margin identity closes the replay:
2^E - 3^r v_0 = rho. Specializing r = 1, 2, 3, 4 gives
v_0 = 1, 3, 151, 26512143 -- the known minima of the
bar-attaining class. QED (II).

## (III) The gap object dies

g(r; +1) = 0 for every r by (II). For c = -1 the fixed chain at
1 (3*1 - 1 = 2, e = 1, back to 1) realizes the all-ones word at
every length, and rho(1, ..., 1) = 3^r - 2^r by (I)'s equality
case (all-ones has in particular an all-ones prefix); the margin
identity 2^r - 3^r = -(3^r - 2^r) confirms realization. So
g(r; -1) = 0 as well: g is identically zero at q = 3, and no
gap-based separation of the signs exists at the level of
(r)-indexed minima. QED (III).

## (IV) Floor kill, scoped

An r-only floor f(r) > 3^r - 2^r asserted for realized chains is
refuted at every r by (II)'s witness. For (r, E)-indexed floors:
Step 3's arithmetic progression makes the last letter 2j range
over an infinite set at fixed r, and each choice changes
E = (r - 1) + 2j while keeping rho = 3^r - 2^r; so every
bar-attaining (r, E) class (E = r - 1 + 2j, 2j - 1 in the
progression) carries a rho-minimal witness and refutes any
above-bar floor on that class. At-or-below-bar floors are word
arithmetic, already subsumed by (I). What is NOT killed: floors
on realized classes that are not bar-attaining. Example:
(r, E) = (2, 10) at c = +1. Bar attainment there needs a word
(1, 9) realized, i.e. 9v_0 = 2^{10} - 5 = 1019 by the margin
identity; 1019 == 2 mod 9, no solution. The class minimum is
mu_+(2, 10) = 7, word (2, 8), v_0 = 113 (113 -> 85 -> 1), while
the cousin's is mu_-(2, 10) = 11, word (3, 7), v_0 = 115
(115 -> 43 -> 1). Above-bar floors survive on such classes, and
per-class minima are sign-variant from (r, E) alone -- but that
variance is congruence-forced bookkeeping: see
[[theory/wall/wallk/L186_realized_class_congruence/_index|L186]], which pins
the two signs' realized rho values to disjoint residue classes
mod 3^r. A surviving floor claiming sign content beyond that
bookkeeping must either resolve the class-shift question recorded
there or read realized value data. QED (IV).

## (V) General q

The mechanism of (II) uses only: the all-ones-prefix unrolling
(with q in place of 3 the class is v_0 == -1/(q - 2) mod 2^r, the
fixed point of v -> (q v + 1)/2, unrolled as
v_i + 1/(q - 2) = (q/2)^i (v_0 + 1/(q - 2)); at q = 3 this is
Step 1's v_0 == -1 mod 2^r), completion
q v_{r-1} + 1 = 2^{e}, and the resulting requirement
2^E == rho (mod q^r) with rho = (q^r - 2^r)/(q - 2) fixed by the
equality case. Every v_0 = (2^E - rho)/q^r with E >= r lies in
that class, since rho (q - 2) = q^r - 2^r == q^r (mod 2^r).
Attainment at (q, r) therefore reduces to an
explicit power-residue condition: rho mod q^r lies in the cyclic
subgroup generated by 2. It holds at q = 9, r = 2
(2^13 == 11 mod 81; v_0 = 101, word (1, 12)) and q = 17, r = 2
(2^33 == 19 mod 289; v_0 = 29722957, word (1, 32)) -- so
attainment is not a q = 3 accident. The reduction is exact: by
(I)'s equality case only all-ones-prefix words reach the bar, so
where 2's power residues miss rho the bar is unattained and the gap
is positive wherever length-r INTO-1 chains are realized; which
(q, r) these are is open (see the doors). QED (V).

## Why the hypotheses are needed

INTO-1 and full extraction make the margin identity exact, and
orbit order makes rho blind to the last letter -- both are used in
(I)'s equality case. The doubly exponential witness growth
(v_0 ~ 2^{3^{r-1}+r}/3^r; the r = 4 chain already peaks at
89478485) is intrinsic to the completion congruence, which is why
value-fenced searches misread attainment: the theorem is about
realization of a word class, not about small starting values.
