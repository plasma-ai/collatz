---
name: theory/models_computation/L274_per_r_buchi_definability/_proof
desc: |
  Proof of L274 (per-r Buchi definability): the telescoping
  identity (T_j), unit-clearing of the variable divisions into a
  fixed-modulus suffix tower, backward positivity (R-b), the tower
  collapse (R-a), TWIN-DISJ, the cycle-face reduction CYC-A, and
  the sign-consumption localization. Domain facts of the committed
  INTO-1 convention re-derived on-page.
tags: []
sources: []
created: 2026-07-23T17:54:11Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L274_per_r_buchi_definability/_proof

***

## 1. Domain, re-derived

The committed INTO-1 odd-chain convention at q = 3, FULL
EXTRACTION, ORBIT words (a cross-area commitment consumed here as
an interface; every fact used is derived below from the backward
recurrence alone). A word w = (e_0, ..., e_{r-1}) with e_i >= 1
encodes a backward walk: v_r = 1 and
v_j = (2^(e_j) v_{j+1} - c)/3 for j = r-1 down to 0. The word is
REALIZED iff every v_j is an odd positive integer. Write
E_i = e_0 + ... + e_{i-1} (E_0 = 0), E = sum_i e_i, x_i = 2^(E_i)
(so x_0 = 1), X = 2^E, and
rho(w) = sum_{i=0}^{r-1} 3^(r-1-i) 2^(E_i).

Two convention pins are load-bearing and part of the statement:

- **v_j = 1 mid-chain is ALLOWED.** The committed engine accepts
  v = 1 at every interior step; Lemma REG therefore carries no
  properness clause. The alternative convention (excluding
  v_j = 1 mid-chain) defines a DIFFERENT language and is not the
  committed domain.
- **Positivity is X - c rho > 0.** The sign-symmetrized form
  c (X - c rho) > 0 is a distinct, wrong convention: it kills
  every minus chain — on the r <= 4, E <= 20 sweep it
  misclassifies exactly the 217 realized minus-sign rows, so
  agreement with simulation drops to 12173 of 12390. The evidence
  carries this as a mutation leg.

Iterating the forward relation 3 v_j + c = 2^(e_j) v_{j+1} from
v_0 upward gives, for every j = 0..r (downward induction from
j = r, where the empty sum gives 3^0 x_r v_r = X with x_r := X,
v_r = 1), the telescoping identity

(T_j) 3^(r-j) x_j v_j = X - c sum_{i=j}^{r-1} 3^(r-1-i) x_i.

At j = 0 this is the margin identity 3^r v_0 = X - c rho, i.e.
2^E - 3^r v_0 = c rho.

## 2. Lemma REG: realized <=> (i) + (ii) + (iii)

**Realized => (i)-(iii).** (i) is the letter bound e_i >= 1. For
(ii): by (T_j) the integer 3^(r-j) x_j v_j equals the right-hand
side; since x_j is a power of 2 and v_j an integer, reducing mod
3^(r-j) gives X - c sum_{i>=j} 3^(r-1-i) x_i == 0 (mod 3^(r-j)).
(iii) is (T_0) with v_0 >= 1.

**(i) + (ii) => realized (and (iii) is automatic — Lemma R-b).**
The one nontrivial move is UNIT-CLEARING. Intermediate
integrality asks 3^(r-j) | (X/x_j - c rho_j) with rho_j the
x_j-normalized suffix sum — a variable division (a shape rejected
by expressibility audits of this logic: the divisor depends on
the witness). But x_j is a power of 2, hence a UNIT mod 3^(r-j):
multiplying through by x_j preserves the 3-adic divisibility and
clears every quotient, leaving exactly (ii) — congruences on
linear forms with FIXED moduli 3^(r-j) and FIXED coefficients
3^(r-1-i). Formally, given (i) and (ii), define for each j

v_j := (X - c sum_{i=j}^{r-1} 3^(r-1-i) x_i) / (3^(r-j) x_j).

The denominator's 2-part divides the numerator term-by-term
(x_j | x_i for i >= j and x_j | X, by (i)); its 3-part divides by
(ii); and gcd(2, 3) = 1. So each v_j is an integer, and
consecutive (T_j) differ by exactly the backward recurrence, so
the v_j satisfy it with v_r = 1.

*Oddness (no extra clause).* The numerator divided by x_j is
(X/x_j) - c (3^(r-1-j) + even): X/x_j is even (E > E_j), the
i = j term 3^(r-1-j) x_j / x_j = 3^(r-1-j) is odd, and every
i > j term is even after division by x_j. So the quotient by x_j
is odd; dividing by the odd 3^(r-j) keeps it odd. Every v_j is
odd.

*Positivity (Lemma R-b).* v_r = 1 >= 1; backward,
v_j = (2^(e_j) v_{j+1} - c)/3 with v_{j+1} >= 1 an integer gives
numerator >= 2 - 1 = 1, and 3 | numerator forces numerator >= 3,
so v_j >= 1. All v_j are odd positive integers: w is realized,
and (iii) holds automatically. QED.

## 3. The formula Phi_r^c and 2-automaticity

Real_r^c := {(X, rho) : some realized w has these values} is
defined by the existential FO(N, +, V_2) formula

Phi_r^c(X, rho) = EXISTS x_1 ... x_{r-1} : pow2(X) AND pow2(x_1)
AND ... AND pow2(x_{r-1}) AND 2 x_0 <= x_1 AND 2 x_1 <= x_2 AND
... AND 2 x_{r-1} <= X AND the register equality
rho = 3^(r-1) x_0 + 3^(r-2) x_1 + ... + 3^0 x_{r-1} AND [the r
congruences of (ii)] AND X - c rho > 0,

with x_0 the constant 1 and pow2(y) := (V_2(y) = y). Every atom
is Presburger except pow2, which is the V_2 fixpoint predicate.

**The register-equality conjunct is LOAD-BEARING.** Without
rho = sum_i 3^(r-1-i) x_i the display is extensionally wrong:
(X, rho) = (16, 1) at r = 2, c = -1 satisfies the remaining
conjuncts via the witness x_1 = 8 (chain and tower and positivity
all hold), while Real_2^- at X = 16 is exactly {(16, 11)}. The
evidence carries this as a mutation leg (the formula without the
conjunct admits (16, 1); with it, membership matches the backward
simulation on the full sweep).

By the Buchi-Bruyere-Hansel-Michaux-Villemaire theorem, every
FO(N, +, V_2)-definable relation is 2-automatic: Real_r^c is
recognized by a synchronized two-track lsd-first automaton for
every fixed r. Emptiness, per-class emptiness, and bounded-value
queries on a regular relation are decidable, so every per-class
floor question ("exists realized (X, rho) with X == t (mod 3^r)
and rho < B") is decidable. The template's only r-dependence is
the constants 3^(r-1-i), 3^(r-j) and the variable count —
constants only. E enters realization only through 2^E mod 3^r, a
VALUE-sort congruence on X, so no base-3 exponent predicate is
consumed and no Cobham-Semenov conflict arises at fixed r.

## 4. Lemma R-a (tower collapse)

Levels j >= 1 of (ii) are implied by level 0: for i < j the
dropped term 3^(r-1-i) x_i has 3-exponent r-1-i >= r-j, so the
level-0 and level-j linear forms are congruent mod 3^(r-j), and
level 0 mod 3^r implies level j mod 3^(r-j). Hence

Real_r^c = {chain (i)} AND {X == c rho (mod 3^r)}, with (iii)
automatic (R-b) —

ONE congruence. Level 0 is the register congruence
rho == c 2^E (mod 3^r), the fact identified elsewhere as C2'a
(the old corpus's L186 band); the identification is not
load-bearing — level 0 is (T_0) reduced mod 3^r, derived above.
R-a licenses the decider architecture: a word-shape automaton
crossed with a single mod-3^r congruence tracker.

## 5. Corollary TWIN-DISJ

At fixed (r, E) the realized word sets of the two signs are
DISJOINT: level 0 reduced mod 3 reads rho == c 2^E (mod 3), and
2^E != -2^E (mod 3) since 2^E is a unit mod 3. The twin split is
a theorem of the encoding, not an empirical observation. (On the
r <= 4, E <= 15 sweep: 0 words realized for both signs, 80 for
+1 only, 88 for -1 only.)

## 6. Lemma CYC-A (cycle face and A-range reduction)

The per-m cycle sentence at sign c ("exists odd x >= 1 and an
m-letter word with total A such that the chain through x returns
to x") is the same encoding with anchor v_m = x in place of
v_m = 1. Level 0 becomes the cycle equation
x (2^A - 3^m) = c rho, and the same unit-clearing + collapse +
backward-positivity arguments give: the sentence holds iff some
m-composition of A has D | rho with rho/D odd, where
D = |2^A - 3^m| (then x := rho/D). Range reduction, from the
register extremes 3^m - 2^m <= rho <= 2^(A-m) (3^m - 2^m)
(all-ones word vs maximal letters; the identity
sum_i 3^(m-1-i) 2^i = 3^m - 2^m is machine-checked):

- c = -1: 2^A < 3^m, so A in [m, floor(m log2 3)] — finite.
- c = +1: 2^A > 3^m. Exactly one A has 3^m < 2^A < 2 * 3^m
  (A* = the least such A). For every A >= A* + 1:
  2^A - 3^m >= 2^(A-1), so any anchor satisfies
  x <= 2^(A-m) (3^m - 2^m) / 2^(A-1) = 2 (3^m - 2^m) / 2^m — an
  A-FREE bound; membership of a bounded x on an m-cycle is one
  forward simulation. Per m, the sentence is decided by the A*
  word check plus finitely many simulations.

Instance record (machine leg): c = -1 SAT at every m <= 7 with
witness sets exactly the three known cycles ({1}; {1, 5, 7};
{1, 17, 25, 37, 41, 55, 61, 91} at m = 7), zero strays, each
cycle's minimum element at its primitive m (1/5/17 at
m = 1/2/7); c = +1 nontrivial UNSAT at every m <= 7.

## 7. Where sign arithmetic is consumed

The claim localizes the consumption of c exactly:

- c enters the TOWER through level 0 (rho == c 2^E mod 3^r);
  flipping c negates every congruence class, and TWIN-DISJ makes
  the twin split a theorem of the encoding.
- Order-coupled VALUE data enters through (iii), the ray
  selection: automatic on the INTO-1 face (R-b) but load-bearing
  on the cycle face, where it selects the sign of D.
- In the forward reading the atoms are e = v_2(3v + c); the
  2-adic pole |v - (-c/3)|_2 moves with c (the pole datum of the
  old corpus's L146/L234 band — context, not consumed).
- The argument FAILS for 3n - 1 exactly as required: the same
  template at c = -1 is SAT on the cycle face with witnesses
  1/5/17 and generates the OTHER mu column
  (mu_-(2, 10) = 11 != 7 = mu_+(2, 10), reproduced decider-side).

## 8. The prepend transport (instances proved; general r not ours)

With Phi(L) := {(2^k X, 3^r + 2^k rho) : (X, rho) in L, k >= 1}
(same-shift pair closure plus addition of the constant 3^r on the
rho track), the identity

Real_{r+1}^c = Phi(Real_r^c) INTERSECT {X == c rho (mod 3^(r+1))}

holds at r = 1, 2, 3 and the r = 4 -> 5 probe instance, both
signs — 8/8 machine-verified as exact automaton-level language
equalities by complete product reachability, no length caps; with
both sides minimized first, every instance is witnessed by
isomorphic canonical automata (547 / 544 states at the
r = 4 -> 5 probe for c = -1 / +1).
Derivation of the general identity: orbit words prepend at the
v_0 end — w' = (e_new,) + w gives
rho(w') = 3^r + 2^(e_new) rho(w) and X(w') = 2^(e_new) X(w);
realization of w' is realization of w plus integrality of the one
new backward step, and X' - c rho' =
2^(e_new) (X - c rho) - c 3^r = 3^r (2^(e_new) v_0 - c) shows the
new step's
integrality is exactly the level-0 congruence lift mod 3^(r+1).
PREPEND(r) at general r is a NAMED CONJECTURE owned by the area
holding the r >= 7 residual — the derivation sketch is essentially
complete as mathematics, and the conjecture status is deliberate
scope conservatism, not doubt; only the r <= 4 instances are
results of this claim. The trailing-one ladder shadow
tau(X, rho) = (2X, 3 rho + X) satisfies
tau(Real_r^-) SUBSET Real_{r+1}^- at r = 1..4 (complete
emptiness) — the inclusion itself has a one-line proof: appending
the tail letter 1 at c = -1 sends (X, rho) to exactly
(2X, 3 rho + X) — maps every fixture mu-witness (43 classes,
r <= 3) to a realized partner-class pair, and preserves class
minima on exactly the 14 of 41 in-cap partners whose minimum is
inherited (the fixture figures are data recorded from claims
owned elsewhere, not machine-carried by this claim's evidence;
the inclusion is).

## 9. Machine record

The evidence (`evidence/main.py`) re-authors the following legs;
figures are from executed output, exact integers throughout.

- Encoding == simulation: (i)-(iii) vs fresh backward simulation
  on all 12390 (word, sign) pairs, r <= 4, E <= 20 — 0
  mismatches; v_0 values exact via (T_0).
- R-a: level-0-only verdict == full-tower verdict on the same
  sweep, 0 splits. R-b: 0 violations on all realized rows.
- TWIN-DISJ: r <= 4, E <= 15 — both = 0, only+ = 80, only- = 88.
- Register-equality mutation: dropping the conjunct admits
  (16, 1) at r = 2, c = -1; with it, formula membership matches
  simulation everywhere.
- Positivity-convention mutation: c (X - c rho) > 0 kills all
  minus-sign realized rows; X - c rho > 0 matches simulation.
- Cycle face (CYC-A): c = -1 SAT m <= 7, witnesses exactly the
  three known cycles, minima 1/5/17 at primitive m; c = +1
  nontrivial UNSAT m <= 7; register-extreme identity checked.
- Diagonal cells: (r, E = r) at c = -1 is one-word (all-ones,
  v_0 = 1) with mu_-(r, r) = 3^r - 2^r, r <= 4 (values
  1/5/19/65).
- Automaton membership sweep (full mode): the synchronized
  two-track lsd-first product (word-shape x level-0 congruence
  tracker, licensed by R-a) agrees with simulation on the full
  sweep; minimized state counts 5/13/46/158 at r = 1..4 for
  c = -1 and 5/13/45/156 for c = +1 (547 / 544 at r = 5, built
  only as prepend-probe targets).
- Prepend instances (full mode): the sec. 8 language equalities,
  8/8 by complete emptiness both directions, uncapped.

Runtimes are documented on the evidence page; `--quick` covers
everything except the automaton sweep and the prepend instances.
