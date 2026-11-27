---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/transfer
desc: |
  Formal H1 controls, the positive-clock repair and the cofinal rational-rank result without a modular premise.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/transfer

***

## H1 does not automatically give the source hypotheses; a positivity repair

### A simple mod-3 and real-place obstruction

The formal parity word with odd-run lengths d_j=3^j and following even
runs g_j=2*3^j has run-start times t_j=3(3^j-1)/2. At those times

    3d_j-2t_j=3.

Inside an odd run the score drops by 5 per step, and on an even state
it is -2t. Consequently precisely the run starts are present-dominated,
with depth tending to infinity. This is a formal H1 word.

In the reset-source chart with d_0=1 its support and coefficients are

    p_j=sum_(i=1..j)d_i=(3^(j+1)-3)/2,
    c_(p_j)=(2^(2*3^j)-1)2^(3^j-1).

Their 3-orders are j+1. Thus reduction modulo 3 is zero, and after any
fixed division by a power of 3 it is eventually zero. The real terms
c_(p_j)(2/3)^p_j do not even tend to zero. These are exact failures of
two unproved transfer inputs, not an integer realization.

### No fixed-prime repair follows from formal H1

There is a stronger example. Set d_0=1, g_j=(j+2)!, and recursively

    d_(j+1)=floor((5d_j+2g_j)/3),
    t_(j+1)=t_j+d_j+g_j,  t_0=0.

Writing b_j=3d_j-2t_j, one has b_(j+1)=b_j-r_j, 0<=r_j<=2.
Every interior odd-run score is at most b_j-5<b_(j+1), and every
score in the following even run is below b_(j+1), because
3d_(j+1)>2g_j. The b_j are nonincreasing. Hence again exactly the
run starts are pd, and d_j tends to infinity.

For the literal source, c_(p_j)=(2^g_j-1)2^G_j, where
p_j=sum_(i=1..j)d_i and G_j=sum_(i<j)g_i. For every fixed odd prime
p and every k, g_j is eventually divisible by (p-1)p^k. Repeated
binomial expansion gives 2^g_j=1 modulo p^(k+1). Therefore
v_p(c_(p_j)) tends to infinity at EVERY fixed odd prime. At p=2 the
growing factor 2^G_j has the same effect. Every fixed-prime reduction
of every tail is a polynomial, even after dividing any fixed content.
PCHAR cannot obtain its hypothesis by simply changing the fixed prime.

The real series diverges as well. Direct induction gives d_j<=g_(j-1)
for j>=5, so p_j<=G_j+C for a fixed C. Since 2/3>1/2,

    c_(p_j)(2/3)^p_j >= 2^(g_j-C-1) -> infinity.

The finite driver checks the score identities, prime reductions and
term lower bounds, but the preceding argument proves the infinite facts.

### The first positivity repair succeeds on these controls

For the actual shortcut map on one positive integer N, an odd step
multiplies x+1 by 3/2 and an even step does not increase x+1. If S is
the total number of odd steps through an exit, then

    x_exit+1 <= (3/2)^S (N+1).

If g even steps follow, 2^g divides the positive integer x_exit, so

    2^g <= x_exit < (3/2)^S (N+1),
    g < S log2(3/2)+log2(N+1).                         (POS)

For the factorial example g_j/S_j tends to infinity, contradicting
(POS) for any fixed N. For the geometric example, g_j/S_j tends to
4/3, still greater than log2(3/2), so the same fixed-integer bound
excludes it. No separate finite realizers are substituted for N.

This is a successful repair of these countermodels, not the whole
transfer. It proves that the formal-source counterexamples can be
filtered using actual positive-integer information. It does not prove
real convergence, nonrational reduction at some fixed prime, or SC on
the remaining integer H1 words. No source hypothesis or unperformed
size estimate is supplied by excluding these particular controls.

**Consequence for [GAP B] and [GAP S].** They remain separate open
links. An arbitrary-H1 version of TAIL/PCHAR/ARCH is not proved. The
argument cannot silently replace them by the unit-gap ramp hypotheses.

## Short-row mass does not select regular depth windows

The recorded Thue unit-gap word d_j=1+j+t_j, t_j=popcount(j) mod 2,
g_j=1, satisfies the selector's local good and short conclusions:
D_i=d_i, A_i=1, and local length is O(i) while N_i is Theta(i^2).
For every fixed epsilon, all sufficiently late natural complete rows
are good and short, and their depth-mass ratio tends to one. The word
has formal H1: run-start scores eventually decrease; any pd interior
point must precede the next run's overtaking score and retains a fixed
positive fraction of the current depth. It is not asserted to be the
orbit of an ordinary integer.

There is no seven-depth exact fixed-h ramp in this word. Thue has runs
of length at most two, so an h=1 ramp would require an impossible long
constant Thue block. Every five-letter Thue block contains 01 (a block
without 01 consists of a run of 1s followed by a run of 0s, each of
length at most two). Thus it contains a depth increment 2, which no
h>=2 ramp has. The [simultaneous construction](approximation.md) therefore
cannot be justified from the selector's displayed structural conclusions.
The ordinary-integer premise might supply more; that implication is open.

The script `evidence/util/short_selector.py` tests the numerical structural
ratios through index 255 (local length/clock 515/33537 there) and checks
the forbidden phase transitions. This is a guard control, not an integer
H1 counterexample.

## Convergent slow gaps and rational rank

[[theory/g1_tower/L3301_slow_gap_formal_control/_index|L3301]] gives a stronger
formal control: positive-clock compatibility and real convergence both hold,
but every fixed prime-power reduction is eventually polynomial. The infinite
word is not asserted to have one positive integer seed.

### Rational full rank does survive

**Proved consequence of the held field lemma.** Any reset source with
infinitely many nonzero coefficients and arbitrarily long zero blocks
is nonrational over Q: a rational series satisfies a fixed finite-order
linear recurrence after a finite prefix, and a sufficiently long zero
block would force all subsequent coefficients to vanish.

An actual positive H1 orbit supplies these long blocks through its
unbounded odd-run depths and has infinitely many even steps. An
eventually all-odd positive orbit would force its positive x+1 to be
divisible by every power of two. Thus every fixed tail has a nonrational
formal series over Q. Apply the field argument of L3297 over Q, without
any modular character premise. For each fixed 1<t<2 there are cofinally
many D with L=floor(tD)+1 at which the literal Gamma(D,L) has full
constraint rank and evaluation rank two at 2/3.

This repairs the rational-rank guard for the literal replacement
source. It is not the missing full-rank theorem for the original
aligned polynomial lattice. It gives neither a quantitative location
of these cuts in moving selected windows nor two short evaluated
directions. The fixed-prime character obstruction is therefore a reason
to use two paid directions or another guard, not a reason to declare
all rational rank unavailable.

## A fixed ternary modulus dichotomy

For a literal reset source with arbitrarily long zero intervals, reduction
modulo 3^r is rational with denominator having unit constant coefficient
if and only if it is polynomial. Indeed, an eventual recurrence of fixed
length propagates a sufficiently late zero interval to an all-zero tail.
Conversely a polynomial is rational. Since each supported coefficient is
2^G(2^g-1), it vanishes modulo 3^r exactly when 2*3^(r-1) divides g:
for odd g the ternary order is zero, and for even g it is 1+v3(g/2).
Thus the rational case is precisely eventual divisibility of every g by
2*3^(r-1). This is a structural dichotomy, not a proof that an integer H1
orbit lies in the nonrational case. Subtracting the old polynomial tail
may spend degree comparable to the entire preceding odd clock.

The formal family d_j=(j+4)^2 and
g_j=2*3^floor(log_3(j+1)) is a further control for this dichotomy:
its ternary orders grow only logarithmically while every fixed-modulus
reduction eventually vanishes. The stronger all-prime control in L3301
already tests the same missing inference. Neither family is an integer
H1 counterexample or an input to the positive-orbit conclusion.
