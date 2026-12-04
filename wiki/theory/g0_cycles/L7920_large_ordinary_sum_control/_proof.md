---
name: theory/g0_cycles/L7920_large_ordinary_sum_control/_proof
desc: "Ordinary sum traces, large rational source values and a signed-trace magnitude floor do not imply a unit half target."
tags: []
sources: []
created: 2026-10-28T01:50:00Z
updated: 2026-10-28T01:50:00Z
---

# theory/g0_cycles/L7920_large_ordinary_sum_control/_proof

***

The exact input is
[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/assets/sum_cycle.json](../../../research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/assets/sum_cycle.json).
It specifies a positive odd sum row S, positive heights H and exponents
alpha, with t=559 and sum alpha=886. The executable proof checks every
equation

    2^alpha_i S_(i+1)=3S_i+1+2^H_i,
    alpha_i+H_(i+1)-H_i>=1.

Rotate the input so its designated edge is last. That edge has
alpha_(t-1)>H_(t-1). Define a positive 2t-word by

    first half:  alpha_0,...,alpha_(t-2),alpha_(t-1)+H_0;
    second half: alpha_i+H_(i+1)-H_i for i<t-1,
                 followed by alpha_(t-1)-H_(t-1).

Its actual signed half-heights are H followed by -H. Unrolling the sum
equations gives D|rho(w). Set d=M/gcd(M,rho(w)) and
X_0=d*rho(w)/(DM). Direct ordinary iteration verifies all 1118 exact
valuations, positivity, return to X_0, and X_i+2^H_i X_(i+t)=dS_i.
It computes gcd(M,rho(w))=247 and gcd(X_0,d)=1.

There are exactly two strict sign changes in h. An even repetition of w
would make all half-heights zero. For an odd repetition factor m>1,
h would repeat m times, so its number of strict sign changes would be
divisible by m, contrary to the value two. Thus w is primitive. The
retained heights take values 1,2,3,4, so absolute height is nonconstant.

Exact rational comparisons, not floating-point tests, give

    min_i X_i/d > 3375,
    min_i |X_i-2^H_i X_(i+t)|/d > 19/10.

Each signed trace has reduced denominator d>1. All sum traces are the
retained ordinary S_i. Approximate minima 3375.754 and 1.902 are only
descriptions of these exact inequalities.

To exclude an ordinary positive half target, let m be its minimum odd
value. Multiplying its literal equations yields

    2^a = product_i (3+1/x_i) <= (3+1/m)^t.

The largest integer satisfying 2^a*m^t <= (3m+1)^t is 45088, checked
by exact integer bisection and both boundary inequalities. For every
odd m<=45088, the checker iterates exactly t literal steps. If an
intermediate value drops below m, m cannot be the minimum of this
target; if the cumulative valuation exceeds a, it cannot have total a.
Otherwise it tests both return and total. No candidate passes. This is
a complete finite decision of the stated half cell, with no orbit cap.

For the signed word v in the statement,

    rho_minus(v)=(3^559-238*2^554)/5

is divisible by 247. Its first value is rho_minus(v)/247 because
d=M/247. The checker retains its sign, verifies every exact valuation
of -3y+d and verifies full return after total 886. This establishes a
signed negative-multiplier target; it does not create a positive unit
target.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/evidence/_index|the exact source-shadow evidence]] reconstructs both cycles from the retained arrays and checks
every displayed property. No discovery search or cached verdict is needed.
