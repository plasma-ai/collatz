---
name: theory/g0_cycles/L11661_twisted_roots_do_not_force_fold/_proof
desc: "Exact argument and scope of L11661."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11661_twisted_roots_do_not_force_fold/_proof

***

For the asserted source, D=2^16-3^10=6487=13*499 and C(w)=85865=13*6605.
Thus v13(D)=1 is fully cancelled. Its literal integer orbit is

    (6605,10157,15485,23477,35465,53447,20105,30407,11465,17447).

The sums of 2^S_j 3^(-j) over even and odd indices are both zero modulo
13. Hence z^2-1 divides Q(z/3); both order-dividing-two characters vanish,
not merely an unspecified extra root. The prime 13 exceeds K, and m=2
divides K and A. The source minimum also exceeds 13 times its forcing.

A proportional target must have five positive exponents summing to eight.
Its determinant is 2^8-3^5=13. There are binomial(7,4)=35 such ordered
words. Exact enumeration in the
[[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|retained replay]]
checks that none has C(f)=0 modulo 13. Since 499 is prime to 13,
none is integral at the source forcing. This proves the refutation.

Without the count-divisibility guard there is an earlier kind of failure:
w=(1,1,1,1,1,2,1,1,8), K=9,A=17,D=111389,C=20387,p=29,d=3841.
All three index-class sums vanish modulo 29, but 3 does not divide A.
The replay retains this control too. Neither counterexample is ordinary;
simultaneous cancellation of the whole source determinant is not tested by
one prime. Extra prefix characters do not themselves realize a shorter
positive exponent word.
