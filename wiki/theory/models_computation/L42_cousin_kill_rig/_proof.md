---
name: theory/models_computation/L42_cousin_kill_rig/_proof
desc: |
  Proof of L42 (the 3n-1 kill rig): the even and odd segment
  inventories of D' (a-phase, pivot, b/c-phase, endpoint, exact
  step counts, side conditions), their composition into an exact
  simulation of the 3n-1 shortcut T' on E(n) = a^(n-1), the
  20-step immortal encoding cycle at E(5), and the sign-gate
  corollary.
tags: []
sources: []
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T20:31:40Z
---

# theory/models_computation/L42_cousin_kill_rig/_proof

[[theory/models_computation/L42_cousin_kill_rig/_index|..]]

***

Throughout, D' = {a -> cb, b -> a, c -> aaa} with deletion number 2,
and a step reads the head letter, deletes the first two letters, and
appends the head's production; a word halts when its length drops
below 2 (tag conventions as in
[[theory/models_computation/L17_tag_system_equivalence/_index|L17]]).
E(n) = a^(n-1); T'(n) = n/2 for even n, (3n - 1)/2 for odd n.

## (i) Even-length segment

For k = 2s, s >= 1, the run from a^k reaches a^(3s) = a^(3k/2) in
exactly k steps, through the inventory: after j steps the word is
a^(k-2j) (cb)^j for 0 <= j <= s (the a-phase), and (cb)^(s-j) a^(3j)
at step s + j for 0 <= j <= s (the c-phase).

*a-phase.* From a^(k-2j) (cb)^j with k - 2j >= 2 the head is a; the
step deletes two a's and appends cb, giving a^(k-2j-2) (cb)^(j+1) —
induction from j = 0. At j = s - 1 the word a^2 (cb)^(s-1) still has
head a, and the step lands exactly on (cb)^s, the c-phase j = 0 word.

*c-phase.* From (cb)^(s-j) a^(3j) with s - j >= 1 the head is c; the
deleted pair is the leading cb, the appended aaa extends the a-tail:
(cb)^(s-j-1) a^(3j+3). At j = s the word is a^(3s), pure.

*Counts and side conditions.* Steps: s + s = k. Every a-phase word
has constant length k >= 2; every c-phase word has length
2(s-j) + 3j = 2s + j >= 2 — no premature halt. A-phase words with
j >= 1 and c-phase words with j < s contain c, so only the start and
the endpoint are pure-a.

## (ii) Odd-length segment

For k = 2s + 1, s >= 1, the run from a^k reaches a^s = a^((k-1)/2) in
exactly k + 1 steps, through the inventory: a-phase words
a^(k-2j) (cb)^j for 0 <= j <= s as in (i); the pivot at step s + 1;
b-phase words b (cb)^(s-j) a^j at step s + 1 + j for 0 <= j <= s; the
endpoint a^s at step 2s + 2.

*Pivot.* At j = s the a-phase leaves a (cb)^s (odd k leaves a single
leading a). The head is a, and writing a (cb)^s = a c b (cb)^(s-1),
the deletion removes the pair (a, c) — the leading a and the c of the
first cb — leaving b (cb)^(s-1); appending cb gives b (cb)^s, the
b-phase j = 0 word.

*b-phase.* From b (cb)^(s-j) a^j with s - j >= 1 the head is b; the
step deletes (b, c) — the leading b and the c of the next cb — so the
b of the consumed pair becomes the new head, and appends a:
b (cb)^(s-j-1) a^(j+1). At j = s the word is b a^s; the final step
has head b, deletes (b, a), and appends a: a^(s-1) a = a^s.

*Counts and side conditions.* Steps: s (a-phase) + 1 (pivot) + s
(b-phase) + 1 (final) = 2s + 2 = k + 1. Lengths: a-phase constant
k >= 3; the pivot output has length 2s + 1 = k >= 3; the b-phase word
at j has length 1 + 2(s-j) + j = k - j >= s + 1 >= 2; the final
pre-step word b a^s has length s + 1 >= 2. Every word from the
a-phase j = 1 through b a^s contains b or c, so only the start and
the endpoint are pure-a.

## (iii) Composition

E(n) with odd n >= 3 has even length k = n - 1 >= 2, and segment (i)
lands on a^(3(n-1)/2) = E(3(n-1)/2 + 1) = E((3n-1)/2) = E(T'(n)) in
n - 1 steps. E(n) with even n >= 4 has odd length k = n - 1 >= 3, and
segment (ii) lands on a^((n-2)/2) = E(n/2) = E(T'(n)) in n steps.
Base cases: E(1) (empty) and E(2) = a have length < 2, halted — and
T' fixes 1 and maps 2 -> 1, so "the orbit reaches {1, 2}" and "the
orbit reaches 1" coincide; E(3) = a^2 runs segment (i) to a^3 = E(4),
matching T'(3) = 4; E(4) = a^3 runs segment (ii) to a = E(2),
matching T'(4) = 2.

The side conditions of (i)/(ii) — no premature halt, no intermediate
pure-a word — make the segments compose exactly: the run from E(n)
halts iff some visited pure-a word E(n_j) has length < 2 iff some
orbit value n_j lies in {1, 2}, and the pure-a words visited are
exactly E(n_0), E(n_1), E(n_2), ... in orbit order (n_0 = n,
n_(j+1) = T'(n_j)). For every halting start n >= 3 the halting word
is E(2) = a; E(1) is reached only from n = 1 itself. So D' computes
T' on the encoding E exactly as De Mol's D computes the 3n+1 shortcut
on a^n.

## (iv) The immortal encoding cycle

T'(5) = 14/2 = 7, T'(7) = 20/2 = 10, T'(10) = 5: a positive 3-cycle
of T'. By (iii) the run from E(5) = a^4 visits E(7) = a^6 and
E(10) = a^9 and returns to a^4 after (5-1) + (7-1) + 10 = 20 steps
(5 and 7 odd: n - 1 steps each; 10 even: n steps), never halting; the
orbit is periodic, hence immortal. The machine evidence enumerates
the 20 words of the cycle and re-verifies each (all lengths >= 2;
exactly three pure-a words on the cycle: a^4, a^6, a^9; first return
to a^4 at step 20 and at no earlier step). Termination of D' on its
encoding set — a fortiori on any invariant containing a* — is
therefore FALSE, with the 20-word cycle as an explicit finite
certificate.

## Corollary (the sign gate)

Suppose an argument scheme, applied to (D, a^n), certifies
termination on the reachable set, and its validity is preserved by
the substitution [a -> bc becomes a -> cb, encodings shifted by one].
The substituted argument certifies termination of D' on its
encodings, which is false by (iv). So no sound termination argument
for D is preserved by the substitution: a sound argument must consume
the orientation of the pivot pair — equivalently, the sign of the
additive constant. QED.

## Remark: why the flip is necessary

Within the schema c -> a^p on De Mol's wiring, an odd input n lands
on (p n + p - 2)/2: multiplier and additive constant are coupled
through p, so p = 3 forces the constant +1, and no choice of
production length reaches 3n - 1 (the constant -1 arises only at
p = 1, with multiplier 1). The pivot flip breaks the coupling by
exchanging which parity class runs the 3x phase — in D the odd-n
segment grows (a^n -> a^((3n+1)/2)) and the even-n segment halves; in
D' the even-length segment (i) grows and the odd-length segment (ii)
halves. The sign of the additive constant is exactly the orientation
of the appended pair plus the unit encoding offset.
