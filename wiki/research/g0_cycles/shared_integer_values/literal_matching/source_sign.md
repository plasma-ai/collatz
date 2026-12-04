---
name: research/g0_cycles/shared_integer_values/literal_matching/source_sign
desc: Exact source and displacement identities, conditional cyclic sign transport, and the remaining uniform comparison.
created: 2026-10-28T05:01:44Z
updated: 2026-12-04T02:12:50Z
---

# research/g0_cycles/shared_integer_values/literal_matching/source_sign

***

For a word e of length K put S_j=sum_(i<j)e_i, E=S_K and

$$
C=\sum_{j<K}3^{K-1-j}2^{S_j},\quad D=2^E-3^K>0,\quad
Q=2^{E+1},\quad \xi=C/D.
$$

The least positive integer realizing the whole exact odd exponent word
is r=C D^(-1) modulo Q in [1,Q). All realizations are r+tQ with
t>=0. If r' is its endpoint, then

$$
C-Dr=Q\Delta,\qquad \Delta=(r'-r)/2,\qquad
\gcd(D,C)=\gcd(D,\Delta).
$$

The desired sign r>xi is a sufficient cycle exclusion. Its failure
means that some realizing positive integer y is at most xi. The case
y=xi is precisely integer closure; the case y<xi is a nonclosed
nondecreasing path. Thus a uniform sign estimate is stronger than the
cycle target. This decomposition does not refute the estimate or the
route to it.

A nontrivial integer cycle has every odd value at least five and
E<2K. Rotation at a maximum of S_j-Ej/K gives
S_j<=floor(Ej/K), including across the cyclic wrap. In particular it
satisfies the ceiling caps. For any capped word,

$$
\xi\leq B=\frac{\bar C}{D},\qquad
\bar C=\sum_{j<K}3^{K-1-j}2^{\lceil Ej/K\rceil}.
$$

These are reductions, not additional strict inequalities for the
integral source. If xi=n is a positive integer, the least residue
gives Delta=D floor(n/Q). Integral closure therefore gives D dividing
Delta, and gives Delta=0 only when n<Q.

## Conditional cyclic transport

Attach subscripts i to the rotations, keeping D and Q fixed. Exact
successor matching gives integers m_i such that

$$
r_{i+1}=\frac{3r_i+1}{2^{e_i}}-m_i2^{E+1-e_i},\qquad
2^{e_i}\Delta_{i+1}=3\Delta_i+m_iD.
$$

Put f_i=floor((3r_i+1)/Q) and
tau_(i+1)=floor(r_(i+1)/2^(E+1-e_i)). Taking the low part of the
successor shows m_i=f_i-tau_(i+1), with f_i in {0,1,2}.
Multiplying by 3^(K-1-i)2^S_i and telescoping gives

$$
\Delta_0=\sum_{i<K}3^{K-1-i}2^{S_i}m_i.
$$

Under the explicit hypothesis H_i: 3xi_i+1<Q, adjacent nonnegative
displacements force f_i=tau_(i+1)=m_i=0. If every H_i holds and every
Delta_i is nonnegative, cyclic transport then forces every Delta_i=0.
If Delta_i<0<=Delta_(i+1), H_i instead forces m_i=f_i in {1,2}:
re-entry requires overflow of the least integer lift. The hypotheses H_i
are not established uniformly here. In particular these conditional
identities do not exclude the all-zero branch.

## Exact calibrations and limitations

The following actual capped paths have least lift equal to their seed.
Their displacement is negative:

| seed | K | E | endpoint | Delta |
| --- | --- | --- | --- | --- |
| 27 | 37 | 59 | 23 | -2 |
| 31 | 35 | 56 | 23 | -4 |
| 41 | 37 | 59 | 35 | -3 |
| 47 | 35 | 56 | 35 | -6 |
| 63 | 34 | 54 | 61 | -1 |
| 71 | 32 | 51 | 61 | -5 |
| 73 | 37 | 59 | 61 | -6 |

Seed 7 reaches 13 in three odd steps with total exponent four, not
five. Seed 257 reaches 263 in seventeen odd steps with total 27, but
fails a prefix cap. Neither refutes the full capped sign.

An exact finite check follows every odd seed from 3 through 100001 to
one. Among its nondecreasing positive-gap prefixes, 148 occur before
the caps are imposed and none survives every cap. The maximum odd
stopping time in this finite set is 129. This is the finite source
challenge reproduced by the
[[research/g0_cycles/shared_integer_values/literal_matching/evidence/_index|evidence entry point]].
No extrapolation or larger unguarded fixed-width scan is a premise.

A proposed shorter-failure induction is still unproved. If K has a
positive logarithmic gap smaller than every shorter positive gap, a
hypothetical integer cycle at that gap cannot contain a shorter
positive-gap nondecreasing segment: the segment's required gap would
exceed the whole cycle's sum of log_2(1+1/(3n)). This is a conditional
obstruction to that induction's supplier, not an actual counterexample
to the induction statement. No integer cycle has been supplied by
this argument.

The
[[theory/g0_cycles/L8664_short_boundary_sign/_index|short two-sided residue estimate]]
is false. Its counterexample leaves the full sign open. The
[[research/g0_cycles/shared_integer_values/literal_matching/transport|complete path recurrence]]
retains the middle matching that the short observation lost.
