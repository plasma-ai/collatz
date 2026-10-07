---
name: theory/g0_cycles/L136_q7_ladder_anatomy/_proof
desc: |
  Proof of L136: the exact anatomy of the Q7/Hercher per-m ladder --
  the epsilon floor (A), the exponential flip threshold (B), the
  unconditional per-round cap (C), monotone weakening of the whole
  per-m input family (D), the witness-form R4 no-go with empty
  exception list (E), the stall postdiction (F), and the certified
  floor-growth law (F').
tags: []
sources: []
created: 2026-07-23T16:50:00Z
updated: 2026-10-07T20:09:14Z
---

# theory/g0_cycles/L136_q7_ladder_anatomy/_proof

[[theory/g0_cycles/L136_q7_ladder_anatomy/_index|..]]

***

Conventions as on [the claim page](_index.md): shortcut map T; a
cycle traversal has n steps, K odd members, and m maximal odd runs
(local minima); Lambda = n ln 2 - K ln 3 is the natural-log margin;
delta = log_2 3 = 1.58496... is the Simons--de Weger ceiling base
(letter trap: NOT the margin). Throughout, X_0 = 695 * 2^60 (the
verification floor L183 attributes to the journal version of
Hercher's paper; the held arXiv v3 prints X_0 = 704 * 2^60 in
Definition 4, p. 2, and the proof of Theorem 23, p. 15), E = 7 * 10^11
(the m-free entry bound), LG := log_2((162/97) X_0) (certified
enclosure 70.18...), and S(j) := (delta^j - 1)/(delta - 1).

**Inputs.** The Q7 round formula below is the published per-m
exclusion machinery -- Hercher's Thm 21 margin bound (consumed as
repaired: L183, the Thm 21' repair, covers this consumer via the
machine-checked consumer map; the weakening flag stands, so coverage
is per-consumer, never automatic), Lemma 22 (the least-denominator
step), and Thm 23's usage (entry bound, floor, iteration); constants
are consumed verbatim from the printed line, never re-derived.
[SdW] Lemma 12 (Rhin) enters in its printed form
Lambda > e^{-13.3 (0.46057 + ln K)} (0.46057 = ln delta rounded up).
The ceiling K < c(m) m delta^m carries range anatomy (L116, the SdW
ceiling anatomy): c = 1.3993 on 78 <= m <= 90 and c = 1.4784 on
91 <= m <= 515619 only; every use below states its range. The cycle
equation and margin window are L2 and L3; Part E's chain-layer
composition consumes L5, the real relaxation barrier, alone among
sibling claims.

## The object: the Q7 round map

The per-m line proves "no m-cycles" by iterating a round map from
K_1 = E. Given a proven lower bound K_r on the odd length K of any
m-cycle at floor X_0, the printed steps produce a certified interval
(delta, delta + eps_r) containing the ratio n/K of any such cycle,
and Lemma 22 outputs the least denominator the open interval admits;
that denominator is the new proven bound K_{r+1}. Iterate until K_r
certifies above the ceiling c(m) m delta^m (no m-cycle exists) or
the map fixpoints. The formula, constants verbatim:

- m2*(K, m) = max{m2 <= m : S(m2) LG <= (m2/m) K},
- B1 = (97(m - m2*) + 73)/(54 X_0) if m2* <= m - 2; 3/X_0 if
  m2* = m - 1; 0 if m2* = m,
- v = (m2*/m) K (delta - 1)/(delta^{m2*} - 1),
- eps = (1/(3 K ln 2)) (B1 + 3/(2^v - 1) + 3(m2* - 1)/(2^v - 1)^delta).

**Lemma H-mono.** S(m2)/m2 is strictly increasing in m2 for
delta > 1, so the step-1 predicate S(m2) LG <= (m2/m) K holds
exactly on an initial segment {1, ..., m2*} and m2* is well defined.

*Proof.* With y = m2 ln delta, the claim reduces to showing
g(y) = e^y (y - 1) + 1 >= 0 for y >= 0 (the sign of the derivative
of (e^y - 1)/y). g(0) = 0 and g'(y) = y e^y >= 0. QED.

## Part A -- epsilon floor

**Claim.** For every K and every 1 <= m2* <= m - 1 (below the
flip, entered: K >= m LG; at m2* = 0 the round map stalls at entry
and eps is not evaluated), eps >= B1/(3 K ln 2)
>= 73/(162 ln 2 * K X_0).

*Proof.* The 2^v terms in the eps formula are nonnegative (v > 0
since m2* >= 1), so eps >= B1/(3 K ln 2). In the m2* <= m - 2
branch, B1 = (97(m - m2*) + 73)/(54 X_0) >= (97 * 2 + 73)/(54 X_0)
> 73/(54 X_0); in the m2* = m - 1 branch, B1 = 3/X_0 > 73/(54 X_0).
Either way B1 >= 73/(54 X_0), and dividing by 3 K ln 2 gives the
stated floor. QED.

Below the flip the Lemma-22 interval can therefore never be narrower
than 73/(162 ln 2 * K X_0) ~ 0.65/(K X_0). This is an identity-level
consequence of the printed formula; no sign of 2^n - 3^K is
consumed.

## Part B -- flip threshold

**Claim.** m2*(K, m) = m iff K >= T_flip(m) := S(m) LG
>= delta^{m-1} LG, exponential in m.

*Proof.* By H-mono the predicate at m2 = m is the last to hold;
there it reads S(m) LG <= K. The lower bound is
S(m) = (delta^m - 1)/(delta - 1) >= delta^{m-1} for delta > 1
(geometric sum, largest term). QED.

Only past the flip does B1 vanish and the interval width collapse
below the Part A floor -- the 2^{-v} regime that powers Thm 23's
final round. Certified samples (evidence, run to re-verify):
T_flip(91) = 1.90905...e20, T_flip(92) = 3.0257...e20,
ceiling(92) = 3.4302...e20. Within the anatomized bands (1.3993 on
78 <= m <= 90, 1.4784 on 91 <= m <= 515619) the flip threshold sits
below the ceiling for every m >= 86 and not before: the certified
comparison fails at m = 78..85 and holds from 86 on. So the endgame
regime is reachable in principle from m = 86; whether the pre-flip
ladder can carry K there is the race decided in Parts C and F.

## Part C -- unconditional per-round cap

**Claim.** K_{r+1} <= floor(1/eps_r) + 1; below the flip one round
multiplies the proven bound by at most ~0.7 X_0, and reaching
T_flip(m) from the m-free entry E takes Omega(m) rounds.

*Proof.* Any open interval (x, x + eps) contains a rational of
denominator q for every q > 1/eps: the open interval
(qx, qx + q eps) has length > 1 and so contains an integer. Hence
the least denominator admitted by the Lemma-22 interval -- and a
fortiori the Lemma-22 output, which never exceeds it -- obeys
K_{r+1} <= floor(1/eps_r) + 1. With Part A: in the m2* <= m - 2
branch, 1/eps <= 3 K ln 2 * 54 X_0/(97(m - m2*) + 73)
<= (162 ln 2/97) K X_0/(m - m2*), and 162 ln 2/97 = 1.1576...; in
the m2* = m - 1 branch, 1/eps <= K X_0 ln 2. Since m - m2* >= 2 in
the first branch, the single-round multiplier is at most
max(1.1576/2, ln 2) X_0 = ln 2 * X_0 < 0.7 X_0 up to the +1. From
K_1 = E, after r rounds the bound is at most E (0.7 X_0 * 1.01)^r
(the 1.01 absorbing the +1 terms), so reaching
T_flip(m) >= delta^{m-1} LG requires

r >= ((m - 1) ln delta - ln(E/LG)) / ln(0.71 X_0) = Omega(m)

rounds -- the m-dependence of the per-m line restated as an exact
round-count lower bound. QED.

Each round's actual gain against this cap is a continued-fraction
event of delta at a specific scale: the cap is attained only where
delta's CF has a giant partial quotient at the divergence index. The
observed calibration gains (successive ratios 7523 / 75.5 / 11.7 /
5.9 / 2.8 / 2.6) sit near the geometric mean sqrt(K X_0/(m - m2*))
of floor and cap. That is a calibration observation, not a claim: no
statement about delta's CF regularity is assumed or asserted
anywhere on this page. Sign note: the cap is sign-blind counting --
safe, because it upper-bounds what the method can derive rather than
excluding anything.

## Part D -- monotone weakening (the transfer collapse)

**Claim.** Fix the floor X_0 and entry E. Every input of the per-m
system weakens or stays fixed as m grows: for every K and every
m' > m >= 92,

1. Cor-5 margin upper bound Lambda < m/x_min: the threshold m/X_0
   is strictly increasing in m.
2. Thm-21/Q7 margin: for K < T_flip(92) (<= T_flip(m) <= T_flip(m')),
   m2*(K, m) is nonincreasing in m -- the step-1 predicate's RHS
   (m2/m) K shrinks while its LHS is m-free -- so m - m2* is
   nondecreasing, the branch constants order as in Part A, and
   B1(K, m) <= B1(K, m'). Hence the FLOOR of Part A is monotone:
   eps(K, m') >= B1(K, m')/(3 K ln 2) >= B1(K, m)/(3 K ln 2). (The
   full eps need not be compared across m -- the 2^v terms compete
   in direction -- so Part E's witness checks consume ONLY the
   monotone B1 floor: the witness inequality Lambda < B1(K, m)/3
   transfers verbatim to every m' >= m. For m > K/LG the step-1
   premise fails even at m2 = 1, m2* = 0, and Thm 21 imposes no
   constraint at all -- vacuously weaker.)
3. Ceiling c(m) m delta^m: strictly increasing within each anatomy
   band and across every band boundary — the constant jumps up at
   91 and 515620 and down at 527875035, where the delta factor
   still wins.
4. Entry E and floor X_0: m-free (static).
5. Margin lower bounds f(K): m-free by definition -- the heights of
   the two logarithms are the fixed log 2 and log 3, so every
   Baker/Matveev/Rhin-type statement, and any future improvement of
   their constants, is a function of K alone.

*Proof.* (1), (4), (5) are definitional. (2): if m2 satisfies
S(m2) LG <= (m2/m') K then a fortiori S(m2) LG <= (m2/m) K for
m < m', so m2*(K, m') <= m2*(K, m); with m' - m2*' >= m - m2*, the
B1 branches give B1 nondecreasing (branch m2* = m - 1 has value
3/X_0, below every m2* <= m - 2 value >= 267/(54 X_0)). (3): within
a band, c(m) m delta^m / (c(m) (m-1) delta^{m-1}) = delta m/(m-1)
> 1; at 91 and 515620 the constant increases (1.3993 -> 1.4784 ->
15.109); at the fourth boundary 527875035 the constant drops
(15.109 -> 15.108) but the ceiling value still increases across
it: delta * (15.108/15.109) * (m+1)/m > 1.584 > 1. QED.

This is the precise sense in which the per-m inputs cannot see m
except through bounds that loosen -- the structural core of the
transfer no-go.

## Part E -- witness theorem (the R4 no-go)

**Input family F(X_0, E).** A derivation is in F if it consumes
only: (i) margin lower bounds Lambda >= f(K) for true effective f
(any linear-forms-in-two-logs statement, current or future); (ii)
the margin upper bounds of the published line -- Cor-5's
Lambda < m/x_min and Thm-21/Q7's offset < eps(K, m), the interval
fed to Lemma 22, the strongest published form; (iii) the floor
x_min >= X_0; (iv) the m-free entry K >= E; (v) the ceiling
K < c(m) m delta^m with range anatomy as pinned; (vi) integrality of
the candidate: n/K is a reduced fraction with denominator dividing K
in the Lemma-22 interval (the CF quantization layer); (vii) real
chain+size templates in the class of L5, the real relaxation
barrier. Word/profile-resolved inputs (positional structure of the
parity word, run profiles, per-prime positional coupling) are
OUTSIDE F -- they are exactly the (N2) escapes.

**Theorem.** At X_0 = 695 * 2^60 and E = 7 * 10^11 there are
explicit upper-side convergents p/q of delta with E <= q <
T_flip(92) such that for EVERY m >= 92 the assignment
(n, K, x_min) = (p, q, X_0), extended by an L5 real chain template,
satisfies every constraint of F simultaneously. Consequently no
derivation within F excludes ANY single m >= 92 at this floor -- a
fortiori F cannot prove "no m-cycles for all but finitely many m".
The exception list is EMPTY: witnesses attaining M_w = 92 are
q = 77692117359936589403 (the m = 92 ladder's own stall value) and
q = 205632218873398596256 (the m = 91 ladder's round-6 output).

*Proof.* Fix such a convergent (p, q) and m >= 92. The checks, each
a certified inequality re-run by the evidence:

- (W1) E <= q < T_flip(92) <= T_flip(m) places every m >= 92 in the
  pre-flip regime at the witness, so Part A's B1 floor applies and
  m2*(q, m) <= m - 1.
- (W2) Lambda(p, q) = p ln 2 - q ln 3 < m/X_0 = m/x_min at
  x_min = X_0: Cor-5 is satisfied. The check at m = 92 transfers to
  all larger m by D(1).
- (W3) Lambda(p, q) < B1(q, m)/3 implies
  offset = Lambda/(q ln 2) < B1/(3 q ln 2) <= eps(q, m): Thm-21/Q7
  is satisfied. The check at m = 92 transfers to all larger m by
  D(2).
- Ceiling: q < T_flip(92) < ceiling(92) <= ceiling(m) (Part B
  samples and D(3); the ceiling increases in m past 91 across all
  band boundaries, including the constant down-jump at 527875035).
- Entry: q >= E. Floor: x_min = X_0.
- Margin lower bounds: Lambda >= f(q) holds for every TRUE f because
  (p, q) is a genuine integer pair -- f needs no checking, which is
  why the theorem covers the whole family (i) at once, including any
  future constant improvement.
- Quantization: p/q is reduced (consecutive convergents are coprime)
  with denominator q dividing K = q, and it lies in the Thm-21
  interval by (W3).
- Chain layer: L5 supplies a real chain+size template at every
  scale, in particular at x_min = X_0 with the witness's (n, K);
  the composition is consistent because L5's templates constrain
  only the real orbit layer while the F-side constraints involve
  only (n, K, x_min).

The evidence certifies (W1)-(W3) at m = 92 for both named witnesses
(and certifies that both are upper-side convergent denominators, so
Lambda > 0); Part D supplies the transfer. QED.

**Coverage tails.** Shallower upper-side convergents cover nested
tails exactly as Part D predicts, certified minimal at each step:
q = 130441933147714940 (~1.30e17) covers m >= 2467,
q = 397560349370386783 (~3.98e17) covers m >= 277,
q = 4640282259296926456 (~4.64e18) covers m >= 118,
q = 27444133206411171953 (~2.74e19) covers m >= 99 -- the tails nest
down to exactly 92 at the two named witnesses. The Lemma-22 outputs
are one-sided (upper-side) best approximants — not all are genuine
convergent denominators (of the seven printed [H] Thm-23
calibration outputs, rounds 1 and 7 are upper-side semiconvergents,
10 q_30 + q_29 and q_44 + q_43 respectively; the semiconvergent
corrigendum's qualifier is load-bearing here) — and the first
outputs past the stall are already witnesses (both Part E
witnesses are genuine convergents, indices 41 and 43).

**Consistency control.** At m = 91 the witness inequality (W3)
certifiably FAILS for q = 77692117359936589403 (Lambda > B1(q, 91)/3
= 364/(162 X_0)): no witness exists at m = 91, exactly as it must,
since the calibrated ladder EXCLUDES 91-cycles within F.

**Cousin log.** The theorem is a negative about an input family --
it proves too little, never too much: in the 3n-1 world the
analogous family also fails to exclude (as it must: cycles exist
there), with lower-side convergents playing the witness role. Where
sign enters the line itself: positivity of cycle elements enters
Thm 21's premise via the (162/97) X_0 constant and Cor-5's direction
Lambda > 0 (upper side); the witness respects both. No exclusion
statement is made, so the dead-on-sight test does not bite.

**Integrality log.** The no-go is proved against the INTEGER system:
the witness is an integer pair satisfying the quantization layer
(vi) -- strictly stronger than a real-relaxation satisfiability
statement, and independent of L5 except for the optional chain-layer
composition in (vii). The ladder DOES consume integrality (CF
denominators); the theorem shows that consumption still cannot
couple to m.

## Part F -- postdiction: the published frontier is the stall boundary

**Claim (exact runs).** At the published floor and entry, the ladder
at m = 92 reproduces the m = 91 rounds 1-5 verbatim (same outputs,
same m2* = 47/67/77/82/86), then at round 6 -- input
K = 77692117359936589403, m2* = 88, where B1 carries
97(m - m2*) + 73 = 461 against 364 at m = 91 -- the wider interval
yields the SAME Lemma-22 output as its input: the map fixpoints.
STALL, a factor ~3.9 below T_flip(92) and ~4.4 below ceiling(92).
The same happens at every larger m tested, with the stall value
falling as m grows (77692117359936589403 at m = 92..98;
27444133206411171953 at 100..110; 4640282259296926456 at 120..200)
because m2*(K, m) drops and the interval widens earlier. At m = 91
the round-6 interval was JUST narrow enough to cross one more CF
cell of delta (output 205632218873398596256 >= T_flip(91) =
1.90905e20): the flip fired, B1 vanished, and round 7 blew up past
the ceiling.

Hercher's frontier m <= 91 at X_0 = 695 * 2^60 is therefore the
exact stall boundary of the mechanism, reproduced to the round: one
CF cell of delta separates the published theorem from the wall, not
a scope choice. (Scope: these are exact runs of the Q7 formula at
specific m -- statements about THIS ladder at THIS floor, nothing
more; what other derivations can or cannot do is Part E's job.)
The proof is the certified computation: the evidence replays the
calibration gate (all seven printed rounds exact, the acceptance
condition for the implementation) and every run above.

## Part F' -- floor-growth law (the (N1)-shaped named inequality)

**Claim.** From [SdW] Lemma 12 in printed form, consecutive
convergent denominators of delta satisfy q_{j+1} < C q_j^{13.3} with
C = ln 2 * e^{13.3 * 0.46057}; hence among any two consecutive
upper-side convergents the denominator grows by at most the composed
exponent q_{j+2} < C^{14.3} q_j^{176.89}, and the interval
[A_1, C^{14.3} A_1^{176.89}] with A_1 = (162 ln 2/73) X_0 always
contains an upper-side convergent q whose Lambda is small enough
that Lambda < 73/(162 X_0) <= B1(q, m)/3 for every m >= 92 -- a
Part E witness with NO computation of delta's actual CF. Certified
consequence: for every m >= M_1 = 18823 a witness exists at this
floor unconditionally from the Rhin bound alone. Contrapositive, the
named inequality: for the family F to exclude m, the floor must
satisfy

X_0(m) > (73/(162 ln 2)) (T_flip(m)/C^{14.3})^{1/176.89}
= delta^{m/176.89 (1 + o(1))},

exponential floor growth with explicit constants.

*Proof.* Lemma 12's printed form gives, for any convergent p/q of
delta, Lambda > e^{-13.3 (0.46057 + ln q)} = c_0 q^{-13.3} with
c_0 = e^{-13.3 * 0.46057}. Rider (the printed lemma is stated for
m-cycle margins, and its printed proof routes through Lemma 8,
whose fudge consumes the verification floor — convergent pairs
carry no cycle and no floor to instantiate): for convergents the
same bound follows from Rhin directly, with the height conversion
ln(p/q) <= 0.46057 valid whenever q >= 261 (budget 9.25 * 10^{-6});
every application in this part is at q ~ 2 * 10^{20} scale, and
the opening clause at small q holds by trivial slack (the largest
early partial quotient is 55, far below C). Combined with the
convergent identity
Lambda(p_j, q_j) = q_j ln 2 |delta - p_j/q_j| < ln 2 / q_{j+1}, this
yields q_{j+1} < (ln 2/c_0) q_j^{13.3} = C q_j^{13.3}. Upper-side
convergents are every other index, so between consecutive upper-side
denominators q, q'' the bound composes: q'' < C (C q^{13.3})^{13.3}
= C^{14.3} q^{176.89}. Now take the first upper-side q >= A_1: then
q < Psi(A_1) := C^{14.3} A_1^{176.89}, and
Lambda < ln 2/q_next <= ln 2/q < ln 2/A_1 = 73/(162 X_0), which is
<= B1(q, m)/3 for every branch of B1 at m2* <= m - 1 (Part A). The
remaining witness checks are as in Part E provided q < T_flip(m),
i.e. provided Psi(A_1) <= T_flip(m); since T_flip(m) >=
delta^{m-1} LG this holds for all m past a certified threshold,
bisected monotonically (H-mono-type argument): the evidence
certifies Psi(A_1) < delta^{m-1} LG at m = 18823 and the reverse at
m = 18822, so M_1 = 18823 exactly. The contrapositive display is the
same chain solved for X_0. QED.

The 176.89-exponent form is what the Rhin constant can CERTIFY; the
exact runs of Part F show the TRUE requirement is far steeper -- the
observed stall obeys reach ~ X_0-scale against T_flip ~ delta^m,
i.e. verification cost ~ delta^m = 2^{0.66 m} per unit m of
frontier, matching the actual record (m = 91 at X_0 ~ 2^{69.4}).
Certified required-floor samples log10 X_0_req(m) at m = 10^3..10^6
are printed by the evidence's full mode. Both forms are floor growth
-- escape (N1); the alternative escape is (N2), word-aware margin
bounds, which no linear-forms statement provides (Part D, item 5).
The o(1) is effective. Cousin log: negative statement, sign-safe as
in Part E.
