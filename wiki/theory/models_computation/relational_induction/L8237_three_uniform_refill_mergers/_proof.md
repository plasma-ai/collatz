---
name: theory/models_computation/relational_induction/L8237_three_uniform_refill_mergers/_proof
desc: "Author proof of L8237, including its exact arithmetic scope."
created: 2026-10-27T21:58:31Z
updated: 2026-10-27T21:58:31Z
---

# theory/models_computation/relational_induction/L8237_three_uniform_refill_mergers/_proof

***

Use E(x)=x/2 and O(x)=(3x+1)/2 for the forward maps, and their
signed versions E(a)=a/2, O(a)=(3a-1)/2 on auxiliary anchors. The
guard on w makes the word OOE V^r native from n, ending at z. Indeed
OOE sends n to 3*2^(11r)w-17, and V sends 2^11 v-17 to 3^7 v-17
with the displayed native parities. All source values are positive integers.

For P=EO V^s put D=11s+2. Its native guard makes

    u=(3^(K+1)w+19)/2^D

an integer, and its endpoint is 3^(7s)u-17: after EO, the value
plus 17 is (3^(K+1)w+19)/4, and each V divides this quantity by
2^11 and multiplies it by 3^7. The same affine interface appears in
[[theory/models_computation/relational_induction/L8234_post_exit_same_center_refill/_index|L8234's refill construction]],
whose stronger physical non-descent hypotheses are not needed here.
Maximality of the final run is also unnecessary.

Let p=19*2^17+1=2490369. Under the native signed map S, p reaches
17 for the first time after a word pi with length 239, odd count 140
and even count 99. Its exact word is retained in the evidence's
`assets/seed_words.json`; the checker reconstructs the trajectory and
checks every step, rather than accepting the three counts alone.

Starting at h=2^(K+18)w-1, the initial K+1 odd steps give

    sigma=2^17*3^(K+1)w-1=2^(11s+19)u-p.

If a signed anchor p_j has native next letter, T acting on 2^b v-p_j
has that same letter while b>=1 and sends the anchor to S(p_j).
There are at least 239 binary factors, because s>=20. Thus pi gives

    2^(11(s-20))*3^140*u-17.

Appending V^(s-20) gives 3^(7s)u-17, proving the first merger by
the native word O^(K+1) pi V^(s-20). Positivity follows as well
from the native positive trajectory starting at h.

For the other two clauses it suffices to check the seed words

    P_a=EO V^19 EO V,       P_b=EO V^12 EO V^5.

For a word W write k(W) for its odd count, d(W) for its length and
c_W for its nonnegative carry, so T_W(x)=(3^k x+c_W)/2^d.
The retained native words Q_a,Q_b have the following exact properties:

| Seed | d | k(P) | k(Q) | k(P)-k(Q) |
| --- | --- | --- | --- | --- |
| P_a | 224 | 142 | 124 | 18 |
| P_b | 191 | 121 | 103 | 18 |

In each row the full integer equality is

    3^(k(Q))-c_Q = 17*3^(k(P))-c_P.

The words, not merely their counts, are the witnesses in
`wiki/research/models_computation/relational_induction/refill_calculus/evidence/assets/seed_words.json`.
[[theory/models_computation/relational_induction/L8238_exact_anchor_decoders/_index|The exact integer-anchor decoder]]
reconstructs them and checks their full carries and native residues.
After O^(K+18), h has value 3^(K+18)w-1. Applying Q then gives
exactly T_P(z). Its native guard follows either from the decoder's
residue identity, or by integral reversal from the already native
endpoint: the final full power-of-3 divisibility implies every preceding
odd inverse divisibility. Doublings give even inputs and integral odd
inverses give odd inputs. A positive head excludes nonpositive intermediate
states, since neither inverse operation can leave the nonpositive half-line.
Appending further native V copies to both trajectories proves the stated
unbounded ranges of the last refill length.

Finally, all three clauses use the unchanged source price:

    h<n iff (2^(11r+3)-3*2^(7r+19))*w>44.

At r=5 the bracket equals 13*2^54; thereafter it is positive and
increases. Since w>=1, the inequality is strict. The exponent is 7r+19;
the retained r=15,s=20 mutation test with exponent 7r+18 fails a
native parity guard. That substituted head does not satisfy the prescribed
word identity.

The clauses therefore cover every positive integer in their binary and
original ternary guards, including each finite realization of
w=47*2^(-(11r+3)) modulo any 3^S. They do not assert that every
trajectory enters one of these three word families.
