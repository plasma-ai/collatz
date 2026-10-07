---
name: theory/wall/chains/L224_c2b_theorem_r6/_proof
desc: |
  Proof of L224: the general-r frames of L245 (lattice, last-letter
  reading, V-table exactness, blocked floor) instantiated at r = 6;
  the exact table over Z/486 with its prefix-cap-20 exactness gate;
  the census face by contrapositive of realization-with-equality;
  the five window closures by exact arithmetic and 11 peel
  certificates; assembly with the bar and non-very-high confinement
  theorems, then with L245 and Direction A into C2'b for all r <= 6.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T20:29:10Z
---

# theory/wall/chains/L224_c2b_theorem_r6/_proof

[[theory/wall/chains/L224_c2b_theorem_r6/_index|..]]

***

Conventions as on the [claim page](_index.md): q = 3, INTO-1 odd
chains, full extraction, ORBIT words, margin identity
2^E - 3^r v_0 = c rho. Throughout r = 6, so delta_3(6) = 3^5 = 243,
bar_3(6) = 3^6 - 2^6 = 665, the candidate lattice has spacing
2 3^6 = 1458, the table period is ord(2 mod 3^6) = 2 3^5 = 486, and
the Theorem W floor constant is 3^6 - 3 2^5 = 633.

## 0. What is imported, and what is new

Every frame used below is a general-r theorem proved elsewhere;
nothing structural is re-derived at r = 6.

- **Lemma Q** (one odd lattice;
  [[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]]): on a realized
  (r, E, -1) class, every realized rho and every blocked-undercut
  candidate rho* is odd and == -2^E (mod 3^r); candidates below
  mu_-(r, E) march down one lattice of spacing 2 3^r. It consumes the
  level-0 congruence rho == c 2^E (mod 3^r) (C2'a, cited as L186).
- **Lemma R** (last-letter reading;
  [[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]]): for a fixed
  prefix P = (e_0, ..., e_{r-2}) and sign c, realization of
  (P, e_last) depends on e_last only through 2^{e_last} mod 3^r, so
  it is invariant under e_last -> e_last + 2 3^{r-1}; and
  rho(P, e_last) = rho(P) never reads the last letter.
- **Theorem V frame** (V-table;
  [[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]]): with V(r, m) =
  min{rho(P) : P completes at m} over m in Z/(2 3^{r-1}), every
  realized (r, E, -1) chain has rho >= V(r, E mod 2 3^{r-1}), and if
  2^E > V(r, m) the class is realized with mu_-(r, E) = V(r, m)
  exactly. The exactness ARGUMENT (a prefix cap suffices as soon as
  2^cap exceeds the executed table maximum) is general; the gate is
  instantiated per r on the executed table.
- **Theorem W** (sharpened blocked floor;
  [[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]]): every blocked
  chain of (r, E + delta_3(r), +1) has rho* >= 2^{E+1} + 3^r -
  3 2^{r-1}.
- **Peel completeness**
  ([[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]] Theorem X,
  resting on the L212 peeling inverse): the greedy 2-adic peel of a
  positive integer rho is complete — if it fails, rho is not the rho
  of ANY word of length r, for any E, any sign.
- **Confinement** (L216, Theorems Dbar and Dnvh, general r):
  Direction B holds outright on every bar-attaining class (mu_- =
  bar_3(r)) and on every non-very-high class (mu_- <= 2^{E+1}).
- **Direction A** (L213, Theorem S+, general r): every realized
  (r, E, +1) class transports to (r, E + delta_3(r), -1) with
  equality of minima; Corollary B reduces C2'b to Direction B on
  high -1 classes, which the confinement above narrows to very-high
  non-bar -1 classes.

What is new at r = 6 is exclusively the EXECUTED OBJECTS: the table
(Section 1), the census (Section 2), and the closures (Section 3).
The evidence leg calibrates first — it rebuilds the r = 3..5 tables
and must reproduce the committed L245 numbers exactly before making
any r = 6 statement — so the two instances of the procedure stand on
one engine.

## 1. The exact V-table at r = 6

Build V(6, m) for m in Z/486 over all 5-letter prefixes P with
E_4 = e_0 + ... + e_4 <= 20, recording for each residue m the minimal
rho(P) over prefixes that complete at m (by Lemma R, completion at m
is well-defined: it holds for one e_last == m - E_4(P) (mod 486) iff
it holds for every such e_last, and rho does not read e_last). The
executed table witnesses every residue — 486 of 486 — with

V_max(6) = 35957.

**Exactness.** Any prefix with E_4 > 20 has rho(P) >= 2^{E_4} > 2^20
= 1048576 > 35957 = V_max(6), so no prefix beyond the cap can improve
any entry: the table is exact unconditionally. (The gate is one
executed comparison — V_max(6) < 2^20 — and it is checked, not
presumed.)

By the Theorem V frame, for every E: rho >= V(6, E mod 486) on every
realized (6, E, -1) chain, and whenever 2^E > V(6, E mod 486) the
class is realized with mu_-(6, E) = V(6, E mod 486) exactly. The
r = 6 column of the mu table is therefore closed-form eventually
periodic with period 486.

## 2. The complete very-high census at r = 6

**The bound.** If a realized (6, E, -1) class is very-high — mu_- >
2^{E+1} — then 2^E <= V(6, E mod 486). This is the contrapositive of
realization-with-equality: were 2^E > V(6, E mod 486), Section 1
would give mu_-(6, E) = V(6, E mod 486) < 2^E < 2^{E+1}, contradicting
very-highness. Since V(6, m) <= 35957 < 2^16 everywhere, very-highness
forces 2^E <= 35957, i.e. E <= 15. (The kernel package carries this
bound at general r as `veryHigh_bound`; at r = 6 the prose route above
suffices, because the executed table is exact. L245's Theorem B face
is proved there for r in {3, 4, 5} only and is not consumed here.)

**The strip.** A single backward enumeration from v = 1 lists every
realized (6, E, -1) class with E <= 30 — comfortably past the bound —
with its full chain set; the executed strip is cross-checked against
the table (mu >= V on every realized class; mu = V with realization
on every class with 2^E > V). Reading off the classes with mu_- >
2^{E+1}:

- bar-attaining: (6, 6), mu_- = 665 = bar_3(6) — the all-ones word
  (1, 1, 1, 1, 1, 1), the fixed chain of the c = -1 map at v_0 = 1;
- non-bar, with minimal words and initial values from the executed
  output:
  (6, 8): mu_- = 1931, word (3, 1, 1, 1, 1, 1), v_0 = 3;
  (6, 10): mu_- = 6995, word (5, 1, 1, 1, 1, 1), v_0 = 11;
  (6, 11): mu_- = 8887, word (2, 5, 1, 1, 1, 1), v_0 = 15;
  (6, 12): mu_- = 17045, word (1, 7, 1, 1, 1, 1), v_0 = 29;
  (6, 13): mu_- = 20239, word (2, 1, 7, 1, 1, 1), v_0 = 39.

Because very-highness forces E <= 15 and the strip covers E <= 30,
the list is complete for ALL E: these six classes, and no others (in
particular nothing at E = 9, 14, or 15), are the very-high classes at
r = 6. All five non-bar witnesses forward-replay to 1 and satisfy the
margin identity, the level-0 congruence, and oddness.

## 3. Closure of the five windows

Let (6, E) be one of the five non-bar very-high classes. By L213
Corollary B, a C2'b failure at (6, E, -1) requires a blocked chain of
(6, E + 243, +1) with rho* < mu_-(6, E). By Lemma Q, rho* is odd and
== -2^E (mod 3^6); by Theorem W, rho* >= 2^{E+1} + 633. So every
candidate lies on one explicit lattice of spacing 1458 inside the
window [2^{E+1} + 633, mu_-(6, E)). Exact arithmetic per class:

- **(6, 8)**: floor 1145, mu_- = 1931. The lattice == -2^8 == 473
  (mod 729) has odd points 473 + 1458 k = 473, 1931, 3389, ...; none
  lies in [1145, 1931). The window is EMPTY — closed by alignment
  alone, no peel needed. (This is the one hand-checkable closure: two
  lattice points bracket the window.)
- **(6, 10)**: floor 2681, mu_- = 6995; candidates {4079, 5537}.
- **(6, 11)**: floor 4729, mu_- = 8887; candidates {5971, 7429}.
- **(6, 12)**: floor 8825, mu_- = 17045; candidates {9755, 11213,
  12671, 14129, 15587}.
- **(6, 13)**: floor 17017, mu_- = 20239; candidates {17323, 18781}.

Each of the 11 candidates is fed to the greedy 2-adic peel, which is
complete (Section 0): every one FAILS. Therefore none of the 11 is
the rho of any word of length 6 — for any E, any sign — and in
particular none is realized as a blocked +1 chain. The exact
realization test at the (6, E + 243, +1) partner (the cascade branch,
which would decide a peeled candidate one way or the other) is armed
in the evidence but never reached: no candidate peels. As a positive
control, the peel run on each census witness's own rho succeeds and
recovers its prefix partial sums exactly, so peel failure is a
finding, not a peeler defect.

## 4. Assembly

**Theorem (Direction B at r = 6, uncapped).** Direction B holds on
every realized (6, E, -1) class, for every E.

*Proof.* Take a realized (6, E, -1) class. If mu_-(6, E) = bar_3(6),
apply Theorem Dbar (general r). Else if mu_-(6, E) <= 2^{E+1}, apply
Theorem Dnvh (general r). Otherwise the class is very-high non-bar;
by Section 2 it is one of the five listed, and by Section 3 no
blocked undercut exists there. No case carries an E-cap. QED.

**Theorem (C2'b for all r <= 6).** The mu-shift identity holds at
q = 3 on every realized class with r <= 6, in both directions,
uncapped: mu_{-c}(r, E + 3^{r-1}) = mu_c(r, E) whenever (r, E, c) is
realized.

*Proof.* Direction A is L213 Theorem S+ at every r. Direction B: for
r <= 2 it is L216 Theorem D2; for r <= 5 it is
[[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]]'s assembly; for
r = 6 it is the theorem above. By L213 Corollary B the two directions
combine into the identity on every realized class with r <= 6. QED.

## 5. Remarks at general r (data and scoped identities, NOT claims)

Two executed observations frame the residual; neither is a claim row.

1. **Tail-family coefficients.** The tail family word_T(r, E) =
   (E - r + 1, 1, ..., 1) has rho_T = 3^{r-1} +
   2^{E-r+1}(3^{r-1} - 2^{r-1}) and satisfies the exact identity
   rho_T - (2^{E+1} + 3^r - 3 2^{r-1}) = 2^{E-r+1} K_r + C_r with
   K_r = 3^{r-1} - 3 2^{r-1} and C_r = 3 2^{r-1} - 2 3^{r-1}
   (machine-verified at r = 3..6, E = r..25); its realization at
   c = -1 holds iff E == r (mod 2) on every strip instance. K_3 = -3
   < 0: at r = 3 the tail family sits BELOW the Theorem W floor on
   its whole parity class, closing those windows outright. K_4, K_5,
   K_6 = 3, 33, 147 > 0: from r = 4 on, no all-E tail closure exists
   and the per-r window step is essential. The r = 3 shortcut is an
   accident of small r.
2. **The trailing-one ladder.** Appending a trailing 1-letter maps
   realized (r, E, -1) chains to realized (r + 1, E + 1, -1) chains
   with the SAME v_0 (backward: (2 · 1 + 1)/3 = 1) and rho' = 3 rho
   + 2^E — a realization injection, proved at every r. On the
   executed censuses, EVERY inherited very-high non-bar minimum
   satisfies mu_-(r+1, E+1) = 3 mu_-(r, E) + 2^E exactly (r = 4 -> 5:
   3·179 + 64 = 601, 3·635 + 256 = 2161; r = 5 -> 6: 3·601 + 128 =
   1931, 3·2161 + 512 = 6995, 3·2621 + 1024 = 8887, 3·4999 + 2048 =
   17045), and the census grows by new top classes only (counts
   2/4/5 at r = 4/5/6). What is proved: the injection. What is NOT
   proved: that it sends minima to minima, nor that the new-top
   count stays bounded. That gap is exactly the door content of
   [the r >= 7 frontier](../../../../research/wall/chains/c2b_theorem_r6_l224/doors/r7_frontier/_index.md).

## What would refute this page

- A calibration mismatch: the engine failing to reproduce the
  committed r <= 5 objects (tables 18/54/162 witnessed with V_max
  329/2011/8807, the nine-class census, the candidate lists, both
  peel failures) — that would impugn the shared engine before any
  r = 6 statement.
- A (P, e_last, c) pair violating Lemma R's period at r = 6.
- An unwitnessed residue in Z/486, or V_max(6) >= 2^20 (exactness
  loss), or a prefix beyond the cap improving an entry.
- A census class with mu < V, or mu != V above the threshold, or an
  unrealized class above the threshold.
- A SIXTH very-high non-bar class at r = 6, at any E.
- A candidate list differing from the five pinned windows, or any of
  the 11 peels succeeding — and decisively, a peeled candidate
  REALIZED at its (6, E + 243, +1) partner, which would be a
  certified C2'b counterexample.
- Any blocked +1 undercut of mu_-(6, E) at any E.
