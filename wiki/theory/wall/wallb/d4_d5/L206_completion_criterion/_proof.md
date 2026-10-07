---
name: theory/wall/wallb/d4_d5/L206_completion_criterion/_proof
desc: |
  Proof of L206: Lemma A by term-by-term valuation counting and
  unfolding, Lemma B by the unfolding identity forward and an
  explicit witness construction backward (two bridging bar
  identities), Lemma C by congruence reduction, Theorem D by
  level-1 reduction plus the LTE order lift, and the gap-terrain
  confinement by combining the three.
tags: []
sources: []
created: 2026-07-24T03:00:00Z
updated: 2026-10-07T19:30:10Z
---

# theory/wall/wallb/d4_d5/L206_completion_criterion/_proof

[[theory/wall/wallb/d4_d5/L206_completion_criterion/_index|..]]

***

Conventions as on the claim page: q an odd prime power, c in
{+1, -1}, odd v mapped to (q v + c)/2^e with e = nu_2(q v + c);
INTO-1 chains v_0 -> ... -> v_r = 1 all-odd; ORBIT words;
E_i = e_0 + ... + e_i, E = E_{r-1};
rho(V) = sum_{i=0}^{r-1} q^{r-1-i} 2^{E_{i-1}} (E_{-1} = 0);
bar_q(r) = (q^r - 2^r)/(q - 2).

## Lemma A (blind bar)

On the odd domain every letter has e_i >= 1 (q v + c is even for odd
v and odd q), so E_{i-1} >= i for every i, and term by term

rho(V) = sum_{i=0}^{r-1} q^{r-1-i} 2^{E_{i-1}} >= sum_{i=0}^{r-1} q^{r-1-i} 2^i
= (q^r - 2^r)/(q - 2) = bar_q(r).

Equality forces E_{i-1} = i for all i <= r - 1, i.e.
e_0 = ... = e_{r-2} = 1: the all-ones PREFIX. The last letter e_{r-1}
never enters rho (the largest exponent appearing is E_{r-2}), so no
condition falls on it; at r = 1 the prefix condition is vacuous.

For the unfolding identity, multiply v_{i+1} = (q v_i + c)/2^{e_i}
through: 2^{e_i} v_{i+1} = q v_i + c. Multiply the i-th relation by
q^{r-1-i} 2^{E_{i-1}} and sum over i = 0..r-1; the internal terms
telescope and v_r = 1 leaves

2^E = q^r v_0 + c rho(V),

equivalently the margin identity m'(V) = 2^E - q^r v_0 = c rho(V).
The q = 3 case is clause (I) of
[[theory/wall/wallk/L185_blind_bar_attainment/_index|L185]] with its margin
identity, verbatim; the general-q argument is the identical word
arithmetic.

## Lemma B (completion criterion)

**Forward.** A bar-attaining chain has rho = bar_q(r), so the
unfolding identity reads 2^E = q^r v_0 + c bar_q(r): reducing mod q^r
gives 2^E == c bar_q(r) (mod q^r).

**Equivalence of the two congruence forms.** From
(q - 2) bar_q(r) = q^r - 2^r == -2^r (mod q^r) we get
c bar_q(r) == u*_q(c) 2^r (mod q^r) with
u*_q(c) = -c (q - 2)^{-1} mod q^r; q - 2 is invertible because
gcd(q - 2, q) divides 2 and q is odd. Since 2 is a unit, dividing by
2^r moves within <2>: solvability of 2^E == c bar_q(r) is exactly
membership u*_q(c) in <2>.

**Membership test.** (Z/q^r)^* is cyclic (odd prime-power modulus),
so {x : x^d = 1} with d = ord_{q^r}(2) is the unique subgroup of
order d, which is <2>: membership is decided by u*^d == 1 (mod q^r).

**Backward (explicit witness).** Let E solve the congruence. Shifting
E within its coset mod ord_{q^r}(2) preserves the congruence, so
take E >= r with 2^E - c bar_q(r) >= q^r. Define, for 0 <= i <= r,

v_i = (2^{E-i} - c bar_q(r-i)) / q^{r-i}   (bar_q(0) = 0, so v_r = 1).

Two bar identities drive the verification, both immediate from the
geometric form: for 1 <= i <= r - 1,
bar_q(r) = q^{r-i} bar_q(i) + 2^i bar_q(r-i), and for k >= 1,
bar_q(k) - 2 bar_q(k-1) = q^{k-1}. The first shows each numerator
2^{E-i} - c bar_q(r-i) is divisible by q^{r-i} (subtract 2^i times
the defining congruence of v_0's numerator), so every v_i is an
integer; it is odd because 2^{E-i} is even (E - i >= r - i >= 1 for
i <= r - 1) and c bar_q(r-i) is odd, while v_r = 1. The second
identity at k = r - i, in the form
q bar_q(r-i) = 2 q bar_q(r-i-1) + q^{r-i}, gives for 0 <= i <= r - 2

q v_i + c = (q 2^{E-i} - c q bar_q(r-i) + c q^{r-i}) / q^{r-i}
= 2 (2^{E-i-1} - c bar_q(r-i-1)) / q^{r-i-1} = 2 v_{i+1}

with v_{i+1} odd, so e_i = 1 exactly; and at the last step
bar_q(1) = 1 gives q v_{r-1} + c = 2^{E-r+1} - c + c = 2^{E-r+1}, so
e_{r-1} = E - r + 1 and the chain lands
at v_r = 1. The realized word is ORBIT (1^{r-1}, E - (r-1)), whose
rho equals bar_q(r) by Lemma A's equality case. QED.

The evidence leg constructs every attaining cell's witness exactly
this way and replays it forward under the map (within the stated
replay cap; capped cells carry the exact congruence certificate).

## Lemma C (threshold structure)

Suppose the bar is attained at (q, r, c), i.e.
2^E == c bar_q(r) (mod q^r) solves. Reduce mod q^{r-1}: the first
bridging identity at i = 1 gives
bar_q(r) == 2 bar_q(r-1) (mod q^{r-1}), so
2^E == 2 c bar_q(r-1) (mod q^{r-1}) and E - 1 solves the level-(r-1)
congruence (the factor 2 is absorbed in <2>). Attainment is therefore
downward-closed in r, and each (q, c) failure set is a final segment
[r*_q(c), infinity) with r*_q(c) in {1, 2, ...} u {infinity}.

## Theorem D (dichotomy at non-Wieferich bases)

Let q = p^a with w_p := nu_p(2^{ord_p(2)} - 1) = 1.

**Level-1 reduction.** Mod q, q - 2 == -2, so
u*_q(c) == -c (-2)^{-1} == c 2^{-1} (mod q). Hence u* in <2> mod q
iff c in <2> mod q: always for c = +1, and for c = -1 exactly when
-1 in <2> mod q.

**Lift.** By the lifting-the-exponent lemma (p odd, p | 2^{d_1} - 1
for d_1 = ord_p(2)): nu_p(2^{m d_1} - 1) = w_p + nu_p(m), so
ord_{p^k}(2) = d_1 p^{k - w_p} for k >= w_p. At w_p = 1 the subgroup
<2> mod p^k has order d_1 p^{k-1}, whose p-part is the FULL p-Sylow
subgroup of the cyclic group (Z/p^k)^*; a cyclic group's p-Sylow is
unique, so <2> contains the kernel of the reduction
(Z/p^k)^* -> (Z/q)^* for every k >= a. Membership of u* mod q^r
therefore reduces to membership mod q for every r, and with the
level-1 reduction: c = +1 attains at every r; c = -1 attains at
every r iff -1 in <2> mod q.

**The empty side.** When c = -1 and -1 not in <2> mod q, more is
true than bar-failure: any INTO-1 chain of any length has a final
step q v_{r-1} + c = 2^{e_{r-1}}, forcing 2^e == c (mod q) -- and
solvability of that congruence in e is exactly c in <2> mod q. So
the INTO-1 inventory at (q, -1) is EMPTY at every r >= 1. QED.

## Consequence (gap-terrain confinement)

A gap cell is a cell with nonempty INTO-1 inventory whose
rho-infimum strictly exceeds the bar. Theorem D is a trichotomy at
non-Wieferich odd prime powers: (+1, any r) attains;
(-1, -1 in <2>) attains at every r; (-1, -1 not in <2>) is empty at
every r. Attaining cells have gap 0; empty cells have no gap value
at all (the infimum over an empty inventory is undefined -- the
inventory discipline of the claim page). So no gap cell exists at
any (r, c) over non-Wieferich odd prime powers, and the hunted
object g_q(r; c) in (0, infinity) can only live over Wieferich-type
bases (w_p >= 2). The known-exemplar cells 1093, 3511 are decided at
[[theory/wall/wallb/d4_d5/L210_wieferich_collapse/_index|L210]]; the
remaining Wieferich prime-power cells are closed by L251's
stabilization theorem under the known-primes fence.
