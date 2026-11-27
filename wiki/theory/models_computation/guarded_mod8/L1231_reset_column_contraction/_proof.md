---
name: theory/models_computation/guarded_mod8/L1231_reset_column_contraction/_proof
desc: "A positive gap between reset-word column subspaces gives contraction uniform in all ancillary letter twists. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:13:28Z
---

# theory/models_computation/guarded_mod8/L1231_reset_column_contraction/_proof

Let Lambda be a finite base, H a finite group, and let a letter b
send (q,l) to (q sigma_b(l), f_b(l)). Assume pi is a strictly positive
stationary probability for the average of the two base maps. Fix a
unitary representation rho of H on V and use the pi-weighted norm on
V^Lambda. At position t allow arbitrary unitaries tau_t(b) on any
ancillary Hilbert space. The normalized transfer is

    (A_t v)_l = (1/2) sum_b [rho(sigma_b(l)) tensor tau_t(b)] v_(f_b(l)).

For a word w of length n, let B_w be its single-word operator, so the
normalized product A_1...A_n is 2^-n sum_w B_w. Stationarity and
unitarity give the exact variance identity, with y=A_1...A_n v,

    ||v||_pi^2-||y||_pi^2
       = 2^-n sum_(|w|=n) ||B_w v-y||_pi^2.              (LOSS)

Indeed the average of ||B_w v||_pi^2 is ||v||_pi^2, since the base
chain preserves pi. In particular every normalized step is a contraction.

Suppose a word w resets the base to one state a. Its accumulated phase
is a map sigma_w:Lambda->H. Define the isometry

    Phi_w z = (rho(sigma_w(l)) z)_(l in Lambda),

and let P_w=Phi_w Phi_w^*. Every B_w v belongs to the range of
Phi_w tensor I: the word's ancillary product is common to all initial
base states. Thus its summand in (LOSS) is at least
||(I-P_w tensor I)y||_pi^2.

Let S be a finite SET of distinct reset words of the same length n.
If sum_(w in S)(I-P_w) >= gamma I with gamma>0, summing just these
terms proves

    ||A_1...A_n||_pi^2 <= 1/(1+2^-n gamma).               (BLOCK)

This holds in every ancillary dimension and for independently chosen
unitaries at every position. Grouping into blocks gives uniform
exponential contraction for arbitrary lengths, with the incomplete
block bounded by one. No scalarization or commutation of the twists
is assumed.

Right-padding a reset word preserves its column subspace: after the
base resets, the additional group increment is independent of the
initial base state and acts as a common right unitary on Phi_w. Words
of different lengths may therefore be padded to equal length before
testing the projection inequality. Remove duplicate words and compute
gamma for that actual set; duplicated summands cannot be counted twice
in (LOSS).

For two scalar phase profiles of unit pi-norm and overlap magnitude
c<1, the two projections have ||P+Q||=1+c. Hence
(I-P)+(I-Q)>=(1-c)I, also after tensoring with any ancillary space.
This gives the two-profile special case of (BLOCK).

The criterion is sufficient. Failure of its projection gap does not
prove that every uniform multi-step bound fails. It presupposes a
deterministic group lift and a stationary base norm; it is not a theorem
for every non-deterministic 0/1 relation monoid.
