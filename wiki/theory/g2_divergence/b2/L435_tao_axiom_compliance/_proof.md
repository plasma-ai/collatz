---
name: theory/g2_divergence/b2/L435_tao_axiom_compliance/_proof
desc: |
  Proof of L435 (Tao-axiom compliance): theta = id verification plus
  CRT tight counting for the arithmetic members, cycle-plus-preimage
  constraint propagation for the T_3 impossibility, the Ax4^M
  relaxation theorem with its surviving algebra for mixed menus, the
  forced ghost recursion with the C4 = 13 split count and the
  envelope concentration bound for S*, and the index-conjugacy
  verification with the two-population count split for S_W.
tags: []
sources: []
created: 2026-07-23T22:55:00Z
updated: 2026-10-07T22:39:57Z
---

# theory/g2_divergence/b2/L435_tao_axiom_compliance/_proof

***

Axioms and derived structure (labels (C), (R), (S), L1, L1b, L1c)
per [[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433]]. Level-M
systems T_b -- modulus 2^j, odd offsets b(r) over the odd residues r
mod 2^j, well-definedness (WD), and non-degeneracy (Nd) for
j >= 2 -- and Lemma M per
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]]. All
shortcut normalization; on arithmetic members s = id, pi = parity,
and theta = id means theta_m(n) = n mod 3^m.

## (a) Arithmetic members with unit offset: both axioms are theorems

**Ax4.** For a j = 1 member T_b (odd b, (WD)), take theta = id
(embedding Z_{>=1} in Z_3) and beta = b. Even steps:
theta(T_b n) = n/2 = theta(n)/2 exactly. Odd steps:
theta(T_b n) = (3n + b)/2 = (3 theta(n) + b)/2 exactly. The offset
b is odd automatically and a 3-adic unit iff 3 does not divide b.
This settles genuine T (b = 1), T_minus (b = -1), and every j = 1
member with 3 not dividing b.

**Ax5, tight form, every Level-M member (any j, any odd offsets;
(Nd) as in Lemma M).** Fix k >= 0, m >= 0, w in {0,1}^k, c in
Z/3^m. By Lemma M Step 3 (L33), {n : V_k(n) = w} is a union of
exactly 2^j residue classes mod 2^(k+j). The phase condition
theta_m(n) = c is the single class n = c mod 3^m. Since
gcd(2^(k+j), 3^m) = 1, the Chinese remainder theorem makes the
joint condition a union of exactly 2^j residue classes mod
2^(k+j) 3^m, and #{n <= N : n = r mod Q} = N/Q + eps_r with
|eps_r| <= 1. Summing over the 2^j classes:

    |count(w, c, N) - N 2^(-k) 3^(-m)| <= 2^j

(stated <= 2^j + 1 for safety, matching Lemma M's constant style;
<= 3 for j = 1). No range restriction and O(1) slack -- far stronger
than Ax5 requires (C4 N^(1/2) in restricted ranges). QED (a), (b).

**Sign-blindness note (T versus T_minus).** By L1b scaling,
F_m^(-1) = -F_m^(+1) pointwise, so every distance-to-uniform and
every character-sum modulus of the T_minus offset structure equals
that of genuine T exactly. The Tao-grade axioms are sign-blind,
exactly like Ax1-Ax3: Tao-grade inputs cannot distinguish the two
systems, though their attractors differ (L33).

## (c) T_3 admits no unit phase

**Claim.** For T_3 (j = 1, b = 3: n/2 on even, (3n + 3)/2 on odd;
(WD) holds, T_3(1) = 3) there is NO pair (theta, beta) satisfying
Ax4 with beta a unit.

**Proof.** Orbit facts (machine-checked): T_3(1) = 3, T_3(3) = 6,
T_3(6) = 3, so {3, 6} is a cycle with word (1, 0), and 1 is an odd
preimage of 3. Suppose theta satisfies Ax4 with offset beta. Around
the cycle, by the composition algebra (C) with word (1, 0):
theta(3) = (3 theta(3) + beta)/4, i.e. 4 theta(3) =
3 theta(3) + beta, so theta(3) = beta. At the odd point 1:
theta(3) = theta(T_3 1) = (3 theta(1) + beta)/2, so
3 theta(1) = 2 theta(3) - beta = beta. Hence beta is in 3 Z_3: not
a unit. QED.

**The exclusion is principled.** For 3 | b the odd branch really
degenerates residues: for odd n, (3n + b)/2 = 0 mod 3 (the
numerator is divisible by 3 and 2 is a unit), so every odd step
lands in 3 Z. Correspondingly the offset functionals with 3 | beta
collapse into 3 Z/3^m (L433 (L1c)), and no Tao-grade
equidistribution can exist. Ax4's unit condition excises exactly the
degenerate offsets, and by the argument above no exotic re-phasing
can undo the degeneration. Note Ax5 does not need Ax4: the tight
count of (b) applies to T_3 via theta = id regardless.

## (d) Mixed offsets (j >= 2): failure as stated, and the Ax4^M
## relaxation

Let T_b have modulus 2^j, j >= 2, with offsets b(r) not all equal.
The canonical phase gives theta(T_b n) = (3 theta(n) +
b(n mod 2^j))/2 on odd steps: the additive constant varies with the
point, so no single beta satisfies Ax4 through theta = id. This
alone leaves exotic phases open; the decision procedure of
[[theory/g2_divergence/b2/L436_forced_phase_procedure/_index|L436]] closes
the question for the j = 2 Level-M instance with menu (1, 5) and for
the j = 2 map of the same form with menu (1, 7), which fails L33's
(Nd) (its odd residues 3 and 5 mod 8 both map to 0 mod 4) and so lies
outside Level M: NO pair (theta, beta) whatsoever satisfies Ax4 for
either -- unconditional finite certificates, machine-checked on that
page.
The general classification (conjecturally: no mixed instance
complies) is open as [GAP-J2a'], a door of L436.

**Relaxation Ax4^M (mixed phase), a theorem for all-unit menus.**
Replace the odd-branch rule by theta(Tx) = (3 theta(x) + beta(x))/2
where beta : X -> Z_3^x reads a FINITE menu of unit offsets from the
same 2-adic data as the map: for Level M, beta(x) = b(x mod 2^j),
requiring 3 not dividing b(r) for ALL r. With theta = id this holds
for every such Level-M system by the same one-line verification as
in (a) -- the offset consumed at an odd step of x IS b(x mod 2^j).
What survives of the derived structure: the composition algebra
(C)/(R) holds with beta replaced by the sequence of offsets consumed
along the word (each odd step contributes its own summand
b_t 3^(a-t) 2^(i_t) to R_w); stabilization (S) survives verbatim --
the surviving summands are the last m ones, each with its own unit
offset, and the value still depends only on the tail of the word.
What does NOT survive unchanged: the offset functionals become
INHOMOGENEOUS -- F depends on the offset word selected by the
orbit's 2-adic co-itinerary, so the single universal variable
F_m^beta is replaced by a family indexed by offset words in the
menu. The character-sum import of
[[theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434]]
([IMPORT-CS]) covers only the constant-offset case (Tao's +1,
transported to any single unit beta by exact scaling); character
decay for inhomogeneous offset words is covered by NO cited result.
That is **[GAP-J2b]** -- the exact missing piece for running the Tao
mechanism on mixed-offset systems; recorded as this claim's door.

## (e) The witness S*

S* = N (genuine T) disjoint-union the ghost ray G = {g_i : i >= 0},
with T(g_i) = g_(i+1), s(g_i) = d_i (d_0 = 4,
d_(i+1) = ceil(3 d_i / 2)), pi(g_i) = 1, per
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]; the two
parts are T-invariant and disjoint, and the ray is acyclic (s is
strictly increasing along it).

**(e1) Ax4: satisfied, fiat on the ghost.** On N take theta = id,
beta = 1 (theorem, as in (a)). On G define theta(g_0) := 0 and
extend by the forced recursion theta(g_(i+1)) :=
(3 theta(g_i) + 1)/2. This is well defined: a ray has one successor
per point, no merges with N, and no cycle closes, so no consistency
constraint ever arises. One beta = 1 serves both parts. This is
FIAT equipment -- the axiom asks existence, and we equip -- with
exactly one 3-adic degree of freedom (the seed theta(g_0)).

**(e2) Forced convergence of the ghost phase to -1.** From the
identity (3X + 1)/2 + 1 = 3 (X + 1)/2 in Z_3:
v3(theta(g_(i+1)) + 1) = v3(theta(g_i) + 1) + 1. With the seed 0
(v3(0 + 1) = 0): v3(theta(g_i) + 1) = i EXACTLY. Hence
theta_m(g_i) = -1 mod 3^m iff i >= m, and the stabilized value
along the all-ones word is -beta mod 3^m (the (S) closed form:
beta (3^m - 2^m) 2^(-m) = -beta mod 3^m). The point -1 is the
unique fixed point of X -> (3X + 1)/2 in Z_3, and the convergence
is forced by the recursion, not by the seed: ANY seed gives
v3(theta(g_i) + 1) = i + v3(theta(g_0) + 1) once the latter is
finite. The ghost's phase freedom is one 3-adic point; its tail
behavior is rigid.

**(e3) Ax5 with C4 = 13, all k and m.** Fix k, m, w, c and split
count(w, c, N) into the N-part and the G-part. N-part: tight CRT
count of (a), error <= 3. G-part: nonzero only for w = 1^k (ghost
itineraries are all-ones); the ghosts with s <= N number
count_G(N) <= 1 + 4.5 ln N (the certified chain of L34, using
(5/4)^9 >= e^2) <= 1 + 9 N^(1/2) (ln N <= 2 N^(1/2), ibid.). So the
per-box ghost excess is <= 1 + 9 N^(1/2) and the total error is
<= 3 + 1 + 9 N^(1/2) <= 13 N^(1/2) for all N >= 1. QED.

**(e4) Single-box concentration with a log-size floor.** (This fact
feeds the boundary capstone's kill lemma.) Envelope:
d_i <= 6 (3/2)^i - 2 for all i >= 0. Induction: with
e_i := d_i + 2, d_(i+1) = ceil(3 d_i / 2) <= (3 d_i + 1)/2 gives
e_(i+1) <= (3 d_i + 5)/2 <= (3/2) e_i, and e_0 = 6. Hence d_i <= N
whenever 6 (3/2)^i <= N + 2, so, using log2(3/2) < 117/200 (from
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] Fact 0a,
log2 3 < 317/200 -- no new non-rational inputs):

    count_G(N) >= (200/117) log2((N + 2)/6) - 1
               >= (17/10) log2 N - 6    for all N >= 4

(17/10 <= 200/117 since 17 x 117 = 1989 <= 2000; the constant 6
absorbs the additive log2 6 and the -1). By (e2), every counted
ghost with index i >= m lies in the box (1^k, -1 mod 3^m) at every
depth k (ghost itineraries are all-ones, (e3)) -- the SAME box for
all of them -- and at most m of the counted ghosts have i < m. So the
single box (1^k, -1 mod 3^m) carries ghost excess >= (17/10) log2 N - 6 - m:
logarithmically growing, concentrated, and forced (not an artifact
of the fiat seed, by (e2)). QED (e).

## (f) The two-track witness S_W

S_W per [[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]]:
X = Z_{>=1} = F disjoint-union G with F := 5 Z_{>=1}; on F,
T(5n) := 5 T0(n) and pi(5n) := n mod 2; G := Z_{>=1} minus
5 Z_{>=1} with T(g(n)) := g(T0(n)) and pi(g(n)) := n mod 2, where
g(4q + r) := 5q + r (r in {1, 2, 3, 4}) is the order isomorphism
Z_{>=1} -> G; s = id; T0 = genuine shortcut map. Both tracks are
T-invariant.

**(f1) Ax4: a theorem, via the index conjugacy.** Define
theta : X -> Z_{>=1} subset Z_3 by theta(5n) := n on F and
theta(g(n)) := n on G -- well defined and total, since the tracks
partition X and both parametrizations are bijective. By the
defining relations, EXACTLY:

    theta(T x) = T0(theta(x))  for all x in X,

and pi(x) = theta(x) mod 2 by the definition of pi on both tracks.
So for pi(x) = 0: theta(Tx) = theta(x)/2; for pi(x) = 1:
theta(Tx) = (3 theta(x) + 1)/2. Ax4 holds with beta = 1, one beta
across both tracks. The tag is THEOREM, not fiat: theta is
constructed from the system's own defining data, and the
verification is the two defining equations -- S_W is precisely a
disjoint union of two conjugate copies of genuine dynamics, and the
phase factors through the conjugacy.

**(f2) Ax5: theorem, tight, range-free.** Fix k, m, w, c. The box
condition pulls back through either track parametrization to the
SAME genuine-T0 condition on the index n: V_k(x) = w iff
V_k^(T0)(n) = w (the itinerary of x is the parity word of its
index, by the conjugacy and pi = index parity), and theta_m(x) = c
iff n = c mod 3^m. The index ranges are n <= floor(N/5) =: N_F on
the F-track (x = 5n <= N) and n <= N - floor(N/5) =: N_G on the
G-track (g is the order isomorphism onto G, so
#{n : g(n) <= N} = #(G cap [1, N]) = N - floor(N/5)). By the tight
CRT count for genuine T ((a), error <= 3 per population):

    count(w, c, N) = cnt_T0(w, c, N_F) + cnt_T0(w, c, N_G)
      = (N_F + N_G) 2^(-k) 3^(-m) +- 6 = N 2^(-k) 3^(-m) +- 6,

since N_F + N_G = N exactly. Error <= 7 stated for safety, all k
and m, no range restriction. QED (f).

**(f3) What the verdict means at the boundary.** S_W satisfies the
FULL Tao-grade axiom set with tight constants while its bad set
contains the F-track (lower density >= 1/5, L49). Every F-value is
a positive multiple of 5, and F is T-invariant, so no F-orbit value
is ever below 5 and none is ever 1; the only F-values below 15 are
the planted cycle points 5 and 10, so any dip below 15 is a visit
to the planted cycle. Nothing stronger is claimed here -- in
particular, neither "every F-orbit dips" (universally read, the
full Collatz conjecture on the index set) nor "the a.e.-guaranteed
dips reach the cycle" (equivalent to log-almost-every index
reaching the trivial cycle -- open). The precise transported
statement lives on the boundary capstone.

## Remarks

- Constants inventory: every numbered constant above is proved
  on-page, cited from L32/L33/L34 by name, or machine-checked in
  `evidence/main.py`; no floating point anywhere in the checks.
- The Ax5 tight proofs consume Lemma M Step 3 (L33), which requires
  (Nd) for j >= 2 (automatic for j = 1); the hypothesis rides along
  wherever j >= 2 verdicts are quoted.
- The compliance table deliberately proves MORE than Ax5 asks
  (O(1) versus C4 N^(1/2), range-free versus restricted): the tight
  forms are what the boundary capstone consumes, and they document
  that the axioms cost nothing on the systems that matter.
