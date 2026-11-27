---
name: research/g0_cycles/cyclic_lag_minors/contextual_heights/selector_limits
desc: "Correct weighted cyclic-pair scope, four-corner valuations, integer-valued polynomial failures and the unproved strict-target step."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/contextual_heights/selector_limits

***

Discarding suffix-array pairs unless both suffixes begin in the first copy
of a doubled word can miss a cyclic pair. Second-copy suffixes
can intervene between valid first-copy neighbors. Inspecting only
lexicographically adjacent suffixes can also miss a **height-weighted** maximum;
a high leaf can hide two low leaves in the same prefix class. Such filtering does not compute the cyclic weighted optimum.

The retained implementation orders the cyclic shifts themselves. At each LCP component it
retains the two lowest-height phases. This computes the complete maximum
of LCP(i,j)-max(H_i,H_j) in the declared logarithmic model. It was checked
against every pair in 148 short randomized tests, including periodic
words. No 64-row or low-phase cutoff is used in this corrected search.

On six declared random words, the longest repeats are

    A=4000:   24,23;
    A=64000:  30,37;
    A=256000: 37,37.

The best admissible log2(m) thresholds in the same numerical model are
12.842,10.712; 10.383,10.236; and 12.965,10.183. Thus the small sample
still suggests a bounded-scale one-sided pair effect; it does **not**
establish a universal constant or a barrier for mixed-prime affine forms.
The long-3 paid pure-two margin is approximately -17.54. The five
fixed stress words still fail that particular max-height pure-two test.

There are further limits on the interpretation. The random words have odd
density about 0.631, so independent unbiased-bit estimates 2^(-L) are not
their literal collision probabilities. Overlapping windows are dependent.
The chosen totals have small actual minima in several cases; increasing
the minimum while freezing a unit word is not an operation on a closed
source. Such experiments cannot supply an almost-every-word theorem for
the ordinary-source remainder.

### Cube family — valuation proved; negative coverage claim not established

The four-corner identity below holds under its equal-count prefix
hypotheses. A search keeping only one occurrence of each prefix/suffix type,
one earlier suffix per prefix pair, at most 2000 phases and 64 rows does
not exhaust the family. Using a rational-source sign oracle also leaves
interval nonvanishing unpaid. Such restricted failures do not prove a
uniform negative coverage theorem.

### Integer-valued polynomials — first test fails as a nonvanishing repair

The binomial polynomial binom(x,N) is integral on ordinary x. For a
nonintegral positive rational x in Z_2 intersect Z_3, its real size tends
to zero with N and its two- and three-adic factors are at most one. On
19/5, N=8 already gives norm 209/1953125. Its limitation is nonvanishing: for an ordinary integer x with 0<=x<N, it is
exactly zero. The missing root-avoidance hypothesis is false in that
range. Moreover the homogeneous expression

    product_(j=0)^(N-1)(x-jc)/N!

need not be integral at a changed forcing. At the literal clearing
(x,c)=(19,5), the N=8,16,32 tests are nonintegral. Treating the factorial
as a free integer-valued basis change would violate the clearing rule.
This repair is not used further.

## Limits of other proposed suppliers

* A least-residue window eventually detects a nonordinary rational phase:
  let x=r/q>0 be in lowest terms, with odd q>1, and let H>=x.
  If 2^h>qH, then 2^h>r and the least lift is
  (r+j2^h)/q with 1<=j<q. It therefore exceeds H.
  Ordinary phases never fail a correct interval containing themselves.
  This is a scoped equivalence, not a prohibition on proving a supplier.
* The coarse carry identity is valid when the residues and carries come
  from the actual source and literal multiplier. The claim that its
  nondeterministic quotient is a strict ordinary target is still
  **unproved**. It has no demonstrated rank decrease or preserved
  nontrivial unit-forcing target.
* The fixed-number-of-terms S-unit truncation proposed in this construction
  has not supplied the needed height exponent. Its failed test does not
  exclude different moving-dimensional estimates. No such estimate is
  imported here.
* There is no proof that every global identity or polynomial zero
  estimate reduces to phase coincidences or positive least-residue forms. That exclusivity assertion must not be
  retained as a theorem or as a universal impossibility statement.

## Four-corner valuation identity

In one primitive positive ordinary unit source, take four distinct phases
i1, i2, i3 and i4 whose forward windows begin:

- ac at i1 and ac′ at i2;
- a′c at i3 and a′c′ at i4.

Here |a|=|a′|=ℓ, a and a′ have the same odd count k, and |c|=|c′|=n.
Let y_j be the label ℓ rows after i_j. Since

    x_{i_j} = (2^ℓ y_j − s_{a or a′})/3^k,

the cube combination is

    Θ = x_{i1} − x_{i2} − x_{i3} + x_{i4}
      = 2^ℓ[(y1 − y3) − (y2 − y4)]/3^k.

Both y1≡y3 and y2≡y4 hold modulo 2^n. So 2^{ℓ+n}|Θ, and Θ is an
integer with |Θ|<2·max label. If sign(y1−y3)≠sign(y2−y4), then Θ≠0,
because both differences are nonzero by primitivity. To use this without knowing the source, those opposite signs must be
certified on the whole independently bounded minimum interval. A
nonzero Θ with 2·max label<2^{ℓ+n} is then a strict certificate.

It never needs a repeated factor of length ℓ+n, only the four corner
factors. That is the gain over pairs on structured words.



## Coarse quotient identity and its missing descent

For a literal source of multiplier mu and forcing c let R_i be its least
residue modulo 2^h and y_i=(x_i-R_i)/2^h. The actual rows imply

    2*y_(i+1)=mu^b_i*y_i+epsilon_i,
    epsilon_i=(mu^b_i*R_i+c*b_i-2*R_(i+1))/2^h.

For the unit multiplier-three case epsilon_i belongs to {-1,0,1,2};
other multipliers retain their native values. Closing gives

    (2^A-mu^K)*y_0
      =sum_i epsilon_i*mu^(K-k_(i+1))*2^i.

An ordinary minimum below 2^h makes y_0=0. The quotient rows can have
zero labels and varying signed forcing; no strict nontrivial ordinary
unit target follows. For multiplier five through 13 at h=4, the native
carry vector is (4,0,1,-1,0,-1,-1), and its closed numerator is
100+4-8-32-64=0. This is a control on the identity, not a new target.
