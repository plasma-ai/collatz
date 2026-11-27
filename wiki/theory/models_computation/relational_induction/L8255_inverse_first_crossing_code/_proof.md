---
name: theory/models_computation/relational_induction/L8255_inverse_first_crossing_code/_proof
desc: "Product weights and a crossing-time tail bound prove the exact quadratic word-code estimate."
created: 2026-10-28T04:55:00Z
updated: 2026-10-28T04:55:00Z
---

# theory/models_computation/relational_induction/L8255_inverse_first_crossing_code/_proof

***

For an inverse word w, let l be its length, k its odd-inverse count, and

    M(w)=2^l/3^k.

For rho>1, let C_rho consist of words whose multiplier first drops strictly
below 1/rho on their last letter. Each proper prefix has multiplier at least
1/rho. These are formal inverse words, with inverse E multiplier 2 and
inverse O multiplier 2/3; carries are not included in M.

The claimed weighted-code identity is:

    4/(9 rho^2) <= sum_(w in C_rho) 3^(-k(w)) <= 1/rho^2.       (1)

Assign product probabilities Q(E)=1/4 and Q(O)=3/4. For a word,

    Q(w)=3^k/4^l,      3^(-k)=Q(w) M(w)^2.

At first crossing the final letter is O, so

    2/(3rho) <= M(w) < 1/rho.

The first-crossing cylinders are disjoint. They have total Q mass one:
put q=(sqrt(2)+sqrt(6))/4<1. Then E_Q[sqrt(M_l)]=q^l, and the probability
of not yet crossing is at most sqrt(rho)*q^l, since such a path has
M_l>=1/rho. The bound tends to zero. Summing the displayed identity proves
(1). The finite exact rational calculation through length 300 at
rho=2,4,8,16,32,64 corroborates it; rho^2 times the truncated sums is
approximately .7353,.6700,.7064,.7354,.7142,.7119.

For each fixed inverse word with k O letters, its integrality condition is
one residue modulo 3^k. Thus (1) also describes a first moment under uniform
3-adic endpoint measure for that formal code. It is not the claimed expected
number of all actual positive heads below an original price. It counts
first crossings of a multiplier, not all inverse descendants; it discards
the carry in the actual head; and it imposes no forward source conditioning.
An exchange of an unbounded word union with natural density on positive
integers would also need its own argument. None is supplied here.

Verification is author-recorded. The code calculation is a calibration; the product-measure argument proves the infinite sum.
