---
name: theory/wall/wallb/d4_d5/L249_affine_collapse/_proof
title: Proof of L249 (the general affine collapse; death of shapes s4 and s4b)
desc: |
  Proof of L249: the affine collapse by induction, the label
  transport and pointwise joint reconstruction, the memoryless
  corollary with the corrected q = 5 family structure, the CRT
  non-eating shares, the census identity with exact cell counts,
  the twin relabeling, and why the registered reader (and every
  residue-alphabet generalization) cannot support a decrease.
tags: []
sources: []
created: 2026-07-24T03:53:23Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L249 (the general affine collapse; death of shapes s4 and s4b)

***

**Standing.** L249 is refuted as stated (see the claim card): Section 3,
paragraph (a), prices word-side eating by the L204 exclusion ledger,
which was tier 0 at filing and has since been refuted as stated. The
surviving content is proved self-contained in L571.

Setting: Syracuse aggregation Syr_{q,c}(n) = (q n + c)/2^a with
a = v_2(q n + c) >= 1, on odd n of either sign; q odd >= 3,
c = +-1. Along an orbit n_0, n_1, ... write a_i for the i-th
valuation and A_k = a_0 + ... + a_(k-1), A_0 = 0.

## 1. The collapse identity

**Claim.** n_i 2^(A_i) = q^i n_0 + C_i for all i, where
C_0 = 0 and C_(i+1) = q C_i + c 2^(A_i), so that
C_i = c sum_(j<i) q^(i-1-j) 2^(A_j) is determined by the word
(a_0, ..., a_(i-1)) and c alone.

**Proof.** Induction on i. Base i = 0 is trivial. Step: by the
Syracuse recursion n_(i+1) 2^(a_i) = q n_i + c, so

n_(i+1) 2^(A_(i+1)) = (q n_i + c) 2^(A_i) = q (n_i 2^(A_i)) + c 2^(A_i)
= q (q^i n_0 + C_i) + c 2^(A_i) = q^(i+1) n_0 + C_(i+1). QED

**Label transport.** Fix m odd >= 3. Then 2 is invertible mod m,
hence so is 2^(A_i), and reducing the identity mod m:

n_i mod m = (q^i (n_0 mod m) + C_i) inv_m(2^(A_i)).

Every quantity on the right is a function of (n_0 mod m, word, c).
Since the parity data (a_i mod 2) are word data outright, the
entire joint sequence ((n_i mod m)_(i<=k), (a_i mod 2)_(i<k)) is a
pointwise function of (n_0 mod m, exact word, c). Consequently, for
any predicate Phi on joint sequences, membership of n_0 in
E_c(Phi) = {n_0 : Phi(joint sequence of n_0)} depends only on
(n_0 mod m, exact word): E_c(Phi) is EXACTLY an (initial-label
class) x (word data) set at every finite depth. No orbit-value
residue information survives beyond the initial label.

The collapse holds for every odd q >= 3, both signs c, and every
odd modulus m: it is family-uniform and modulus-uniform. (Machine:
the identity and transport at members ~2^180, all six (q, c), all
m in {3, 5, 7, 9, 15}; pointwise reconstruction over full windows;
predicate-level set equality.)

Fence: everything above is at finite depth k with explicit windows.
Infinite-horizon joint statistics are pointwise functions of
(n_0 mod m, full word, c) by the same identity, but a density claim
about them would require a tail argument (per-depth bounds do not
transfer to increasing unions), and none is made here.

## 2. The memoryless corollary and the family structure

At q == 0 mod 3 (q in {3, 9}): q^i == 0 mod 3 for i >= 1, and in
C_i only the j = i - 1 term survives mod 3 (every earlier term
carries a factor q). With 2 == -1 mod 3:

n_i == c 2^(A_(i-1)) inv(2^(A_i)) == c inv(2^(a_(i-1)))
== c (-1)^(a_(i-1)) mod 3 (i >= 1),

never 0. Past step 0 the mod-3 label reads (c, previous nu-parity)
alone -- the n_0-coefficient has died. This is the joint reader the
s4 shape registered as its sigma-variant datum, and the identity
exposes the death: at q = 3 the label reads c precisely because it
reads nothing dynamical. The pair (value mod 3, nu-parity)
"determines c" by being a c-labeled deterministic relabeling of the
parity word.

At q = 5: 5 == 2 mod 3 re-couples the label to n. One step gives
n_(i+1) == (5 n_i + c) inv(2^(a_i)) == (2 n_i + c)(-1)^(a_i) ==
(c - n_i)(-1)^(a_i) mod 3 (since 2 n == -n mod 3), and c is
recoverable from consecutive labels: c == n_i + (-1)^(a_i) n_(i+1)
mod 3. So the label sequence at q = 5 is genuinely
initial-label-dependent -- and STILL collapses, through the same
affine identity. The correct family statement is therefore:
memorylessness (the label forgetting n_0) is the q == 0 mod 3
special feature; the collapse (the label being word-affine in the
initial label) is family-uniform. There is no q = 5 forcing
statement left to fail separately: the same collapse kills the
shape across the family axis. (The shape's specification had
conjectured q = 5 "re-couples" as structurally different behavior;
execution sharpened this to the recurrence above.)

## 3. Why no s4 statement can support a decrease

A door-4 candidate must exhibit an explicit decrease off a small
exceptional set E. By Section 1, any E built from joint
value-residue statistics is an (initial-label class) x (word data)
set. The candidate can therefore consume exactly two coordinates,
and both are dead:

**(a) Word data carry no sign and eat at ledger costs.** Word
inventories are (q, c)-independent (the word<->class bijection is
the same for all six (q, c)) with sign content NONE -- the
committed verdict of the exclusion-ledger rows; word-side eating of
the killer families is priced exactly by L204's ledger. Anomalous
label statistics DO eat killer families, cheaply, as always: on the
climb anchor x_0 = 2^t (2w + 1) - 1 with word 1^K, the affine form
x_i = 3^i 2^(t-i)(2w + 1) - 1 gives labels x_i == -1 == 2 mod 3
CONSTANT for 1 <= i <= K at c = +1 (the twin anchor
y_0 = 2^t (2w + 1) + 1 under (3, -1) gives the negated constant
+1); mod 5 the climb label obeys x_(i+1) == 4 x_i + 3, hence
x_(i+2) == x_i: 2-periodic, at most two values, maximally
non-equidistributed. An exceptional set that excludes
non-equidistributed label behavior swallows the anchors -- through
its WORD component, at the committed costs. Eating is cheap and was
never the wall.

**(b) The initial label cannot eat and does not differ between
signs.** Three facts:

1. CRT NON-EATING. Every killer layer is parametrized as an
   arithmetic progression base + step * w with step a power of 2
   (CLIMB(t): 2^t (2w+1) - 1, step 2^(t+1); DESC likewise; the
   jump families are 2-power multiples of these), and
   gcd(step, m) = 1 for odd m. So over any m consecutive values of
   w the members meet every residue class mod m exactly once:
   every layer meets every initial-label class in EXACT 1/m
   shares. Cutting by the initial label removes a fixed 1/m
   proportion of every layer at every depth -- it can never remove
   a family. All eating power resides in the word coordinate.

2. CENSUS c-INDEPENDENCE. Over a full residue window (odd n_0 in
   [1, 3 * 2^N)), the joint census with cell key (n_0 mod 3,
   Syracuse word to depth M) satisfies: the odd n_0 realizing a
   given word are exactly one residue class mod 2^(A+1), because
   the Syracuse word is the T-parity word 1 0^(a_0 - 1) 1
   0^(a_1 - 1) ... 1 of length A + 1 (each Syracuse step of
   valuation a = one odd T-step + a - 1 even T-steps; the final
   letter 1 makes the last valuation exact), and length-k T-words
   biject with residue classes mod 2^k. (In the (3, +1) shortcut case, this is the parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) By CRT each regular cell
   counts exactly 3 * 2^N / (3 * 2^(A+1)) = 2^(N-A-1) -- c-free
   and q-free. The six (q, c) censuses are identical as dicts
   (one sha256 serializes all six). Every integer-side inventory a
   joint-reader statement can consume is c-independent.

3. TWIN RELABELING. From q(-x) + c = -(qx - c):
   Syr_(q,-1)(x) = -Syr_(q,+1)(-x) with equal valuations, so the
   conjugation s(x) = -x maps Syr_(3,-1) orbits of positives to
   Syr_(3,+1) orbits of negatives termwise with equal words. On
   every residue alphabet it acts as the FIXED RELABELING
   r -> -r mod m; on window constants, C_k is linear in c, so
   C_k^(q,-1) = -C_k^(q,+1) on the same word.

**Steelman, answered.** The memoryless identity
n_(i+1) == c (-1)^(a_i) mod 3 is sign-diagnostic: with c = +1
substituted it holds on the +1 family and fails on the twin. Does
that not exhibit consumable sign content? No: the identity is a
TAUTOLOGY of its own family -- true on every orbit of that family,
including any divergent one. Conditioning on a tautology excludes
nothing, so it contributes zero forcing content. A diagnostic
sentence (one that identifies which family you are in) is not a
decrease statement (one that constrains where orbits can go), and
the door's charge is decrease.

**The knife-edge.** Mentioning c is not reading c. The reader's
formula c (-1)^a mentions c, so it "transports verbatim" in the
trivial sense. The operative test -- committed on the door's other
rows -- is whether some INTEGER-SIDE quantity (census, budget,
validity domain, forced consequence) DIFFERS between the signs.
Here every such quantity is c-independent by facts 1-3: the
statement family is ONE word-statement composed with the forced
relabeling n_i <-> c (-1)^(a_(i-1)). Sigma-blind in the operative
sense; the registered reader's sigma-variance is notational.
(Interval-restricted censuses -- size-conditioned cells -- are
equal only up to a +-1 boundary term per cell edge, a
shift-unstable artifact no forcing statement can consume; fence
kept loud.)

## 4. s4b: general residue alphabets die the same death

The extension to value statistics mod m (any odd m, any q) was
registered and killed together with s4:

- The collapse is modulus-uniform and family-uniform (Section 1),
  so the reduction to (initial-label x word) sets holds verbatim.
- The honest decrease-relevant target -- equidistribution among
  units mod m off an anomalous exceptional set -- is
  negation-SYMMETRIC: the uniform distribution is invariant under
  r -> -r, so the statement transports verbatim to the twin;
  sigma-blind.
- A negation-ASYMMETRIC (biased) target does not escape either: by
  the collapse its truth set is an (initial-label x word) set whose
  inventory is c-independent (fact 2), and the twin carries it to
  the mirror-biased target's truth set by the fixed relabeling
  (fact 3). The biased family is generated by one word-level
  statement plus the relabeling -- the same kill as the main
  verdict. Note what is NOT used: no along-orbit equidistribution
  of labels is proven or needed (the census cell law is an
  initial-label x word inventory, not an along-orbit frequency law
  -- the climb anchor's constant label shows along-orbit
  equidistribution is false on thin sets).
- Eating stays cheap (the mod-5 2-periodic climb labels above) and
  forcing stays empty.

General grammar line: statement families closed under a fixed
alphabet relabeling with c-independent censuses carry no consumable
sign content. This is the measure-side mirror of the
relabeling-covariance no-go committed on the counting side (L53).

## 5. Verdict

This cannot work, because the map's own affine structure over
congruence alphabets collapses every orbit-value residue reader to
word data plus one initial label -- and the initial label neither
eats (exact 1/m CRT shares on every killer layer) nor differs
between the signs (identical censuses; twin action a fixed
relabeling). BAR-FAIL for s4 and s4b, at every odd modulus and
every family member. With the door's four registered shapes dead
(s1a/s2 at the ledger, s1b live as instrument only, s3 at the
pairing bound, s4/s4b here), door 4 is closed; what no shape
reached is order/positivity structure -- value data coupled to
orbit order, outside every congruence alphabet -- which is other
doors' terrain.
