---
name: theory/g2_divergence/L4867_terminal_small_center_cutoff/_proof
title: "Small centers cannot recur cofinally beside a bounded companion — proof"
desc: "Complete argument, hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# Small centers cannot recur cofinally beside a bounded companion — proof

***

Let X_t,Y_t be positive ordinary shortcut 3x+1 orbits, with X_t
tending to infinity and Y_t eventually periodic. Define
a_t=a_0+s_X(t)-s_Y(t) for any fixed integer a_0, and
c_t=Y_t-X_t/3^a_t. These definitions retain the same originals and clocks.

Let p be a period of the eventual Y cycle and q its number of odd steps.
The cycle cannot have q=0, since repeated halving has no positive fixed
point. Its affine identity is 2^pY=3^qY+C with C>0. Hence
lambda=3^q/2^p<1. At a fixed cycle phase t_0, multiplying the actual
input and odd-count recurrences yields

    X_(t_0+jp)/3^a_(t_0+jp)
      = [X_t_0/3^a_t_0] lambda^j
        product_(input odd steps t_0<=s<t_0+jp) (1+1/(3X_s)).

Since X_s tends to infinity, the logarithm of the product is o(j): for
every eta>0 all sufficiently late factors have logarithm at most eta/p,
and there are at most jp factors. The exponentially decaying lambda^j
therefore dominates. The ratio tends to zero along this phase, and hence
along all times, since there are only finitely many phases. Thus

    c_t=Y_t-X_t/3^a_t < Y_t,       Y_t-c_t -> 0.

In particular c_t>2/3 eventually, because Y_t is a positive integer.
All the special centers (3^a-kappa)/(2*3^a), for kappa=1,7,-1
and positive center, lie in (0,2/3]. They therefore occur only finitely
often in this conditional divergent-input/bounded-output situation.

## Consequence and limits

Boundedness of a positive ordinary deterministic orbit implies eventual
periodicity by repetition of a state. This proof permits any positive cycle;
it assumes neither that the only cycle is 1,2 nor that every orbit is bounded.
It does not establish the existence of the conditional pair X,Y.

A terminal half-source proof cannot rely solely on cofinal recurrence of
these small centers. Centers tending to the actual positive cycle integers,
a different separately paid original, or a common-future identity are not
excluded. The terminal family n_j=(2^(6j+8)-13)/9 has h_j reaching one
while an input endpoint exceeds its original; that finite observation proves
no eventual input convergence and supplies no divergent example here.

The sign of the cycle carry is essential. For 3x-1, the positive cycle
5,7,10 has multiplier 9/8>1 and negative carry, so lambda<1 is false.
For 5x+1 any positive cycle again has multiplier less than one, and an
analogous terminal-ratio statement holds. It excludes neither a divergent
quinary input nor its bounded companion, and is not a convergence theorem.
No computational evidence is needed for this finite-product argument.
