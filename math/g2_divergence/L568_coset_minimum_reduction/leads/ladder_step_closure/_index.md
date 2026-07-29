---
name: g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure
desc: |
  Open lead: the exact conductor step identity
  e_k = 2^a e_{k-1} + 3^{K_{k-1}} e' explains the ladder's observed
  recurrences as step data and gives family closure across step
  changes, including the first irregular step -- deprecating the
  13-recurrence in favor of the law. Tier-0 lead material.
tags: []
sources: []
status: open
created: 2026-07-26T07:37:13Z
updated: 2026-07-26T07:40:35Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure

[[g2_divergence/L568_coset_minimum_reduction/leads/_index|..]]

***

**Status: open.** Author-recorded, exact at all
eight consecutive certified rung pairs: with
(a, c) = (A_k - A_{k-1}, K_k - K_{k-1}) and e' := 2^a - 3^c, the
signed errors satisfy **e_k = 2^a e_{k-1} + 3^{K_{k-1}} e'**, with
gcd(D_k, D_{k-1}) = 1, gcd(D_k, 6) = 1, gcd(e', D_{k-1}) = 1
throughout. The e' sequence along the ladder is +1, -1, -139, +13,
-7153, -7153, -7153, e_6: the skip step uses the omitted
semiconvergent's error (-139 = e(11,7)); three consecutive steps share
e' = -7153 -- so any minima recurrence with those constants (the
observed 13-recurrence) is STEP DATA, not law -- and the step changes
to (a, c) = (65,41) exactly at rung (149,94), the first structural
break, precisely where the source program records the observed
recurrence and collapse lemma dying.

**In-tree law.** The identity is an instance of the word-general
bilinear concatenation law
[[g0_cycles/L337_necklace_gcd_package/_index|L337 (N1) proves for
all words -- D(uv) = 3^{|v|} D(u) + 2^{E_u} D(v), which with u the
step word (E_u = a, |u| = c) and v the rung word reads
e_k = 2^a e_{k-1} + 3^{K_{k-1}} e' exactly]] -- quantified over all
words, so it covers every step change, the (149,94) structural break
included, at L337's recorded standing (proof in-tree, author's tier
0, adversarial pass owed). The gcd riders have their general law in
the same package: N5 opens with consecutive-determinant coprimality
on the convergent ladder, and N6 bounds cross-level prime sharing by
gcd(D_i, D_j) | gcd(2^d - 1, 3^d - 1) at the slope determinant d.

**Closure check (executed).** The earlier exact certificate is
preserved: at modulus 1738366812781, the transported twist lies in <2>.
The two remaining computable steps distinguish the strict and signed criteria.
For H = <2> in (Z/D)^* and x = e' e_(k-2)^(-1) mod D_(k-1), preserving each
sign coset requires x in H, whereas preserving the unordered two-sign family
requires x in H union (-H).

At the (84,53) step, D_(k-1) = 420491770248316829 =
19*29*17021*44835377399 and x = 374237426643346734.  Strict closure fails:
modulo P = 44835377399, ord_P(2) = 22417688699 and x^ord_P(2) = -1.  Signed
closure holds, with -x = 2^1926357457633994 mod D_(k-1).  Thus this failure is
a sign swap, not a new coset index.  At (149,94), x = 1, so strict closure
holds.  No computed step forces an e'-index beyond the two signs.

**The 3-index condition.** If I = phi(D)/ord_D(2) and q is the order of 3H in
(Z/D)^*/H, then q divides I and also q divides K because 2^A = 3^K mod D.
Hence q divides gcd(K,I), so gcd(K,I)=1 forces 3 in H.  The antecedent fires at
(84,53), where I=32.  It fails at (149,94), where I=1920 and gcd(94,I)=2;
there q=2 exactly.  Indeed 343 divides D, ord_343(2)=147, and
3^147=-1 mod 343, proving 3 not in H, while 9 is a checked power of 2 modulo
D.  The previous prose that every computed 3-index collapses to an anchor
translation is therefore false at (149,94) and is replaced by this
conductor-by-conductor statement.

**Upgrade.** The closure criterion has been checked at every currently
computable step.  The open piece is a general proof that the transported twist
lies in +/-H at every deeper step.  The (84,53) certificate suggests a precise
target: strict closure is detected by quadratic characters of the previous
conductor's prime factors, while signed closure asks that their pattern be
consistent rather than trivial.  The lead remains open and still dies in
relevance if the transport route dies.

**Evidence scope.** All factorizations multiply back and their factors are
prime; orders are checked for minimality from factorizations of the relevant
group orders, and the displayed membership witnesses are verified by modular
exponentiation.  These are finite tier-0 checks, not a proof at uncomputed
rungs.

**Sign-site.** The identity is conductor arithmetic among realizer
denominators |2^A - 3^K| -- the +1's shadow -- and is the algebraic
carrier of the transport law's recursion.
