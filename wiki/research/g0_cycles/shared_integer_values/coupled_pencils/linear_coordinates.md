---
name: research/g0_cycles/shared_integer_values/coupled_pencils/linear_coordinates
desc: >-
  Integral cut cofactors, dyadic return residues, Fourier and Green identities, with exact finite integer-spacing tests and their limits.
tags: []
sources: []
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:40:00Z
---

# research/g0_cycles/shared_integer_values/coupled_pencils/linear_coordinates

These auxiliary identities and counterexamples use the [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|same closed literal source]]. They supply no uniform strict certificate. All necessary inputs and exact checks are in [[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|the evidence home]].

## Exact cut and return identities

### Cut cofactors: identities proved, integrality claim false as written

For P_x=sum x_i 2^T_i X^(K-1-i), coefficient comparison proves

    (X-3)P_x = P_f + x_0 F_0.

The upper identity with G_+=P_x+(x_0/3)X^K is also correct, but G_+
need not be integral when x is integral. On the physical offset-five word
(1,2,2), balanced normalization has x_0=37 and the extra coefficient is
37/3. The literal unit fixed point gives the same error with coefficient
1/3. Indeed an ordinary literal unit cycle has 3 not dividing x_0,
by its incoming row. The valid integral upper cofactor is

    Gplus = 3P_x+x_0 X^K,
    (X-3)Gplus = 3P_f+x_0 F_+.

The neutral identity above needs no division by three. The source denominators
are prime to six, so this cleared normalization detects integrality
without introducing a spurious division by three. `evidence/util/source_diagnostics.py`
checks the physical counterexample exactly.

### Literal returns: the dyadic factor is necessary

If f'=f-Mu has entries 2^r_i, the literal returned word satisfies

    2^r_0 N'_0 = N_0-Du_0.

Only when r_0=0 is the unscaled numerator residue preserved. The retained
actual eight-state return has

    e=(2,5,1,1,1,1,1,1), e'=(2,1,2,1,2,1,2,2),
    D=1631, N_0=90223, N'_0=17255, u_0=13, 2^r_0=4.

The residues are 518 and 945, not equal; 4*17255=90223-13*1631.
Full gcd preservation survives, since D is odd. The target still lies
in the same (K,E) cell, but the full literal-return class is larger than
one unscaled residue class. L2496 already states the correct formula.

### Fourier identity: remove the extra beta

Let beta=2^(E/K), b_i=2^S_i beta^(-i), z_i=y_i b_i and zeta^K=1.
The row equation is beta*z_(i+1)-3z_i=b_i, so

    sum_i y_i b_i zeta^(-i)
       = (sum_i b_i zeta^(-i))/(beta*zeta-3).

There is no beta in the numerator. In particular
m=mean(z)=mean(b)/(beta-3). The finite actual-error diagnostic below uses the rational source
directly; its radius is a separate a priori bound.

### Certificate dominance: proved only with its actual scope

Lemma R is correct for D-parts. For p^k exactly dividing D, let
v=v_p(g), and let A_p be the minimum, over the members being intersected,
of the sum of valuations of their d>1 cyclotomic factors. Then

    v_p(gcd(D,C)) = min(k,v+A_p).

If v=k the equality follows by saturation; otherwise every true d=1
piece has valuation exactly v. This proves the formula without treating a
truncated valuation as an untruncated one. It neither bounds C itself nor
proves a strict bound unavailable. C<D implies gcd(D,C)<D; the reverse
implication is false for arbitrary integers, and has not been supplied
for these members. Foreign primes outside D are invisible to Lemma R.

The order sets for degrees K and K+-1 have no nontrivial common order;
the two opposite degrees share order two when K is odd. However different
orders in the opposite spectra need not be coprime: K=5 allows orders four
and six. In residue characteristic p, a d>1 cyclotomic factor can also
reduce at the true root when p divides d. Keep the full multiplicity
formula, without interpreting every d>1 factor as a distinct residue root.

This factor accounting supplies neither a strict inequality nor a
prohibition on constructing one from the actual carry map.

### The proposed comparison minimum bound is false

The primitive word

    (1,1,3,1,1,3,1,2,2,1,2,2)

has K=12, E=20, D=517135 and min N_i=2137157, whereas
K*3^(K-1)=2125764. Thus y_min<=K*3^(K-1)/D is false even in the stated
minimum-three domain. There are eleven failures in the finite domain.
The valid elementary bound is y_min<=1/(beta-3), obtained by multiplying
the rows. The odd-integer spacing refinement below is strictly sharper
for a primitive integer cycle of length greater than one.

## Integer inequalities and finite tests

### Prefix and balanced detectors

`evidence/util/source_diagnostics.py 13` reconstructs every primitive necklace in the following
domain: 3<=K<=13, E=ceil(K log2 3) or one larger, every phase
at least three. It uses integer powers to choose E, exact numerator
transport, and the lexicographically least cyclic representative.
There are 12625 words.

- L2187's r<=K geometric hypothesis is applicable to 11415. A complete
  residue-bucket prefix search, stopped when it constructs a nonzero
  witness, supplies a detector for every one. Only 1677 have q>H;
  hence the sufficient denominator bound is far from necessary on this
  domain. The zero count in the output records zeros encountered before
  that early stopping, not absence of zeros in those prefixes.
- 12330 words contain both exponents one and two. The actual four-vertex
  Bezout construction and exponent-class rounding reconstruct a
  balanced form of value 2/q with coefficients <=6*2^e_max on every one.
  The other 295 words are outside those hypotheses. Example: on (1,2,2),
  coefficients (1,1,-2) give 2/5. At q=1 the same construction gives two
  and has core one. It cannot resolve the integer branch.

These tests retain actual coefficient witnesses. Neither proves q>1 for
an arbitrary cycle. The
four-state, dense ten-state, offset-five seventeen-state and 27-transient
controls retain their previously recorded exact-zero scopes.

### Green-kernel integer rounding

Put

    h_j=beta^(K-1-j) 3^j/D, j=0,...,K-1,
    hbar=1/(K(beta-3)), m=mean(b)/(beta-3).

Solving the closed recurrence gives

    z_i=sum_j h_j b_(i-1-j),
    y_i=m/b_i+delta_i.

Subtracting hbar and centering b at (max b+min b)/2 gives the proved bound

    |delta_i| <= R,
    R=(max b-min b)/(2 min b) * sum_j |h_j-hbar|.

This uses only the word, its real root and the unit forcing; it does not
use a computed distance of the actual y to an integer. If the intervals
[m/b_i-R,m/b_i+R] admit no odd integer, or admit unique odd integers
that repeat or fail an actual row, a primitive ordinary cycle is excluded.

The initial real diagnostic finds 616 exclusions. Every one is rechecked
by `evidence/util/profile_intervals.py`, using an exact 64-bit dyadic enclosure for
beta, integer kth-power comparisons, and rational interval arithmetic.
Thus these 616 exclusions are exact, not floating-point evidence. Only
26 words have this a-priori R<1/2, and 331 have R<1. The 3329 actual
errors below 1/2 in the direct diagnostic are not a substitute for this radius.
The remaining 12009 words are not claimed to fail the criterion; this
particular sufficient test simply does not certify them.

For physical multiplier a and forcing c, replace 3 by a and multiply the
radius by |c|, with m=c*mean(b)/(beta-a). Nine literal controls are checked
with their actual forcing and values: unit fixed point, both 3x-1 cycles,
both 5x+1 cycles, short and seventeen-state offset-five cycles, offset-59
and offset-47. All values lie in their exact bands and all controls survive.
No closing Fourier identity is imposed on the 27 transient.

### Distinct odd-integer spacing

If the K source values are distinct positive odd integers with minimum a,
their increasing rearrangement has y_(j)>=a+2j. Multiplying the literal
unit rows therefore gives the necessary inequality

    2^E <= product_(j=0)^(K-1) (3+1/(a+2j)).

The right side decreases strictly with a and is smaller than
(3+1/a)^K for K>1. This yields a stronger upper bound on a than the plain
product bound. Exact fraction arithmetic excludes 5514 words of the
12625-word domain by this necessary condition. It remains a finite test,
not a reduction of the whole target to finitely many words. For positive
physical c the corresponding product uses 3+c/(a+2j), and the retained
integer controls pass it. Negative forcing reverses the monotonicity;
the positive-forcing inequality is not applied there.

These inequalities use ordinary integer spacing and exact literal rows.
They do not give a uniform exclusion or a uniform small Green radius.
The general strict-divisor gap therefore remains open.
