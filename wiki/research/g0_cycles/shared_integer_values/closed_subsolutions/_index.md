---
name: research/g0_cycles/shared_integer_values/closed_subsolutions
desc: >-
  Greatest integer subsolutions preserve overlapping exact prefixes; their
  quantized losses expose the remaining literal-forcing and descent gaps.
tags: []
sources: []
created: 2026-10-28T00:02:33Z
updated: 2026-10-28T00:02:33Z
---

# research/g0_cycles/shared_integer_values/closed_subsolutions

[[research/g0_cycles/shared_integer_values/_index|..]]

[[research/g0_cycles/shared_integer_values/closed_subsolutions/evidence/_index|evidence/]]: Exact prefix-envelope constructions, physical controls, critical floor replay, literal-return windows and signed residue carries.

[[research/g0_cycles/shared_integer_values/closed_subsolutions/literal_descent|literal_descent]]: Literal-power remainders preserve integer cycles and can lower the original maximum, but the tested floor corrections do not supply them uniformly.

***

The shared-value construction has an explicit integer relaxation: close
the successor inequalities, then require increasingly long exact prefixes
at every phase. Coordinatewise maximum preserves these conditions.
[[theory/g0_cycles/L8660_cyclic_prefix_envelopes/_index|L8660]] proves
the resulting greatest-subsolution construction and its loss divisibility.
[[theory/g0_cycles/L8661_depth_four_nonliteral_closure/_index|L8661]]
shows why even four exact steps at every phase need not give a literal
closed unit cycle. These are author-recorded results, not a solution of
the positive cycle problem.

The other possible consumer is an actual smaller literal return. Its
[[research/g0_cycles/shared_integer_values/closed_subsolutions/literal_descent|integrality implication and finite supplier tests]]
retain the original maximum rank. The supplier is open.
All finite statements below have
[[research/g0_cycles/shared_integer_values/closed_subsolutions/evidence/_index|reconstructible exact evidence]].

## Source and whole argument

Let e=(e_0,...,e_(K-1)) be a positive integer word, with cyclic indices,
E=sum e_i, S_j=sum_(i<j)e_i, and

```text
D=2^E-3^K>0,
N_0=sum_(j<K) 3^(K-1-j) 2^S_j,
3y_i+1=2^e_i y_(i+1),       y_i=N_i/D>0,
g=gcd(D,N_0).
```

The other numerators are the rotated versions. The same closed rational
source is integral exactly when g=D. A nontrivial positive integer cycle
has every odd value at least three. The
[[research/g0_cycles/shared_integer_values/coupled_pencils/adjacent_firing|adjacent-firing identity]]
extracts g, including all prime powers; it does not bound it below D.
The fixed certificate in
[[theory/g0_cycles/L2526_strict_coupled_pencil_supplier/_index|L2526]]
also needs to exclude completion by false-root powers on rational sources.
Those two strictness questions are distinct.

The present sketch constructs greatest integer subsolutions below y,
adds actual prefix constraints, and either derives a nonzero loss on
every nontrivial source or supplies a smaller literal component.
The construction and its loss identities are proved. The universal
nonzero-loss estimate and the smaller-component supplier are open.
Rephrasing integrality as zero loss does not prove its exclusion.

## Max closure and the greatest subsolution

For a fixed integer cutoff L>=1, call z a subsolution when

```text
z_i>=L,                    2^e_i z_(i+1)-3z_i<=1.
```

Iterating these inequalities one lap gives D*z_i<=N_i at every phase,
so z<=y. If z,w are subsolutions, their coordinatewise maximum v is a
subsolution: in row i choose whichever input supplies v_(i+1). Replacing
its predecessor by the possibly larger v_i only decreases the left side.
This proof also works after restricting each coordinate to any fixed
set of allowed integers. A coordinatewise maximum is one of its two
input values, so it stays allowed. Exact valuation conditions do not
break max closure.

For residue classes A_i=a_i+m_i Z, let pi_i(t) be the greatest member
of A_i at most t. Start at z_i=pi_i(floor(y_i)), and cyclically replace

```text
z_(i+1) <- min(z_(i+1), pi_(i+1)(floor((3z_i+1)/2^e_i))).
```

Every feasible vector is below every iterate, by induction. The sequence
decreases in a finite integer box until either a coordinate drops below
L, proving emptiness, or a full pass changes nothing. In the latter
case the terminal vector is feasible and dominates every feasible
vector: it is the greatest subsolution. This is an exact algorithm for
each fixed word, not a uniform emptiness theorem.

The ordinary version permits L=0 and A_i=Z. Zero is feasible, and the
greatest subsolution is a fixed point of the ordinary floor map, with

```text
r_i=3z_i+1-2^e_i z_(i+1),       0<=r_i<2^e_i.
```

For exact valuation e_i, use

```text
A_i={z: 3z+1 == 2^e_i (mod 2^(e_i+1))}.
```

These are odd residue classes. Since the successor is also odd, every
loss is a nonnegative multiple of 2^(e_i+1), rather than necessarily
being smaller than 2^e_i. The literal equation still requires loss zero.

In balanced coordinates, with (Sv)_i=v_(i+1), the relation to legal
stabilization is M=diag(2^epsilon)S-3I=L_+ S, where
L_+=diag(2^epsilon)-3S^(-1). Firing column j of M is the firing at vertex
j-1 of L_+. The normalized nonnegative off-diagonal matrix has spectral
radius 3/2^(E/K)<1; this is not a spectral-radius assertion about L_+
itself. The reindexing identifies the existing stabilization, without
adding a strictness theorem.

## Exact local valuations still admit slack

An ordinary example is e=(1,1,3), whose greatest floor-cycle is (3,5,8).
For e=(1,1,1,1,4), the greatest odd subsolution is (7,11,17,25,37).
Neither is a literal return. On all 93474 primitive words in the two
stated total-exponent cells through K=11, the ordinary construction has
64053 nonintegral zero vectors, 29420 nonintegral nonzero vectors,
and the integral word (2). There are 1535 nonintegral words retaining
a positive odd subsolution. These finite counts illustrate the failed
suppliers; the explicit counterexamples decide them. Even every exact
valuation can hold:

```text
e=(4,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3),
z=(165,31,47,71,107,161,121,91,137,103,155,233,175,263,395,593,445).
```

This primitive word has K=17, E=27 and D=5077565. Its greatest
valuation-constrained subsolution is the displayed z. All rows are
literal unit rows except closure, where 3*445+1=8*165+16. The actual
successor is 167. All values are odd and at least 31, including the
prescribed last valuation three, but the last loss is 16.

For every closed subsolution, direct substitution gives

```text
N_0-Dz_0=sum_(j<K)3^(K-1-j)2^S_j r_j,
g=gcd(D,N_0-Dz_0).
```

The displayed example has weighted deficit 268435456. At the greatest
ordinary subsolution, all losses vanish if and only if y is integral:
an integral y is itself the greatest feasible vector, and zero losses
give the unique rational solution. For a nongreatest subsolution,
nonzero loss does not exclude integrality: e=(2), y=1, z=0 has loss one.
Thus an unconditional positive greatest-floor deficit would still be
the positive-cycle exclusion itself.

## Overlapping prefixes quantize every loss

For b>=1, prescribe the next b labels of the same cyclic word at phase i.
Set

```text
Q_(i,b)=2^(sum_(j<b)e_(i+j)),
N_(i,b)=sum_(j<b)3^(b-1-j)2^(sum_(h<j)e_(i+h)),
A_(i,b)={z: 3^b z+N_(i,b) == Q_(i,b) (mod 2Q_(i,b))}.
```

The coefficient 3^b is odd, so this is one residue class. It is exactly
the class of odd starts with those b exact valuations and an odd
endpoint. This follows by iterating the affine rows; conversely,
reduction to successive prefix moduli forces each indicated quotient
to be odd. Positivity of a starting value preserves positivity of its
actual successors.

Use A_(i,b) in the greatest-subsolution construction. The true successor
w_i=(3z_i+1)/2^e_i and the chosen z_(i+1) have the same (b-1)-prefix
class. For b=1, both are odd. Hence

```text
w_i-z_(i+1) is divisible by 2Q_(i+1,b-1),
r_i=2^e_i(w_i-z_(i+1)) is divisible by 2Q_(i,b),
```

where Q_(i,0)=1. The class at phase i+1 actually prescribes b steps,
so in particular supplies the required b-1 steps. This is the extra
constraint provided by overlapping the domains around the same matching.

If 2Q_(i,b)>3y_i+1 for every i, positivity of z_(i+1) and z_i<=y_i
give 0<=r_i<3y_i+1<2Q_(i,b). Thus all r_i vanish. The envelope is
therefore empty or equals an actual integer source. The sufficient
condition 2^(b+1)>3 max(y)+1 follows from e_i>=1.
No argument here chooses the empty alternative for every nontrivial
unit source. This is the exact remaining link.

The construction strengthens the finite-domain realization discussed
under fixed-row deletion in
[[research/g0_cycles/shared_integer_values/_index|shared integer values]]:
it uses monotone inequalities and overlapping itinerary congruences.
Both constructions retain the unresolved integer-cycle alternative at
full closure. Their convergence on fixed nonintegral data is not a
uniform exclusion argument.

## A depth-four countermodel

The 17-row example is removed at depth two. The following actual path
from 463 ends instead at 479:

```text
e=(1,1,1,3,1,2,6,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1,2,1,2,1),
z=(463,695,1043,1565,587,881,661,31,47,71,107,161,121,91,137,
   103,155,233,175,263,395,593,445,167,251,377,283,425,319).
```

Close it back to 463. It has K=29, E=46, D>0, minimum 31 and
maximum 1565. Every row except closure is exact, while
3*319+1=2*463+32. At every phase the next four exact valuations of
z_i agree with the cyclic word. In particular the four labels starting
at the closing phase have sum four, so their loss quantum is 32.
The greatest depth-four subsolution is exactly z; depth five is empty.
The defining arrays are retained and freshly reconstructed, including
every rotated domain and the closing row. This proves L8661 and refutes
the inference from depth-four maximality to literal forcing one.

The bounded constructor checks all odd starts 3<=n<10001, follows their
actual path to one with a 1000-step guard, and retains prefixes whose
affine multiplier is below one but whose odd endpoint is at least its
start. There are 148 such segments. Their first empty prefix depths are
2 for 16 segments, 3 for 53, 4 for 55, and 5 for 24. These are finite
counts, not a universal depth-five assertion. The terminology is also
discussed in
[Rozier and Terracol, *Paradoxical behavior in Collatz sequences*](https://arxiv.org/html/2502.00948v3).
No result from that manuscript is used as a premise; the retained paths
and congruences are checked directly.

## Tests on actual lane and critical sources

The five two-mark lane tests have (ell,marks) equal to
(5,{0,3}), (5,{0,4}), (17,{6,13}), (17,{2,16}) and (65,{16,19}),
with the source definition from
[[research/g0_cycles/shared_integer_values/coupled_pencils/_index|the coupled-pencil family]].
Their greatest ordinary floor-cycles have minimum 25, maximum 68, and
loss counts 25ell,17ell,8ell,ell at losses 0,1,2,5 respectively.
Their odd and valuation-constrained envelopes with cutoff three are
empty. The uniform theorem L2524 already excludes integral sources in
this family. A floor-loss vector is not a stabilized forcing vector;
no transfer of L2524's elimination polynomials to arbitrary losses has
been established.

For the
[[research/g0_cycles/shared_integer_values/coupled_pencils/critical_cells|critical source]]
K=47468, E=75235, take T_i=ceil(Ei/K), epsilon_i=T_(i+1)-T_i,
marks r_i=1 at {1,5,6,11} and zero elsewhere, and
e_i=epsilon_i+r_(i+1)-r_i. Its greatest ordinary floor-cycle has
minimum 8895481, maximum 26327255, and loss counts

```text
0:17113, 1:16681, 2:6841, 3:6831, 5:1, 6:1.
```

The exact scalar iteration needs 405040 laps; odd and valuation
projections with cutoff three are empty after 63420 and 16681 laps.
For prefix depths 5,8,16,24, the coordinatewise envelope is empty
after 189,7,1,0 sweeps respectively. Depth 24 is already empty in
the initial projected box. These are successful first tests of the
prefix repair, not a unit-source-wide estimate. The fixture's known
g=1 cannot be assumed as an extra hypothesis for an unknown integer
cycle.

The scalar computation is exact: begin with the greatest allowed
phase-zero integer below y_0, propagate around the word, and repeat.
The unprojected return contracts by 3^K/2^E. If the boundary has
modulus m_0, its gap below y_0 is less than m_0, so the first projected
return cannot exceed the boundary. Subsequent returns decrease by
monotonicity. Every feasible subsolution is below every resulting lap.
A fixed lap is consequently the greatest subsolution. The compiled
version is compared with coordinatewise iteration on three small words
in each of the ordinary, odd and valuation modes; exact Python arithmetic
replays every final critical row and its weighted-deficit identity.

## Controls and failure standing

The physical rows are retained for 3x-1 through 5 and 17, 5x+1 through
13 and 17, offset five through 187, and offset 59 through 217. The last
has odd values (217,355,281,451,353,559). For a positive-D integral
physical source, its greatest constrained subsolution is the source,
with zero loss. Positive offsets with D>0 give positive y. Signed
3x-1 controls have D<0 and use the sign-dual matrix
3I-diag(2^e)S; they are not put into the positive-D unit theorem.

The operational claim that unit forcing admits no nonzero nonnegative
integer subtraction leaving a nonnegative configuration is false:
the ordinary (1,1,3) floor-cycle already supplies one. No energy theorem
is assumed to turn this false claim into a strict certificate.

The scoped failures are loss of literal forcing in shallow envelopes,
unproved transfer from loss vectors to carry elimination, and absence
of an integer-specific descent supplier. Longer overlapping prefixes
retain more actual itinerary information and have the successful tests
above. A useful continuation must couple that information to the actual
carry constraints or to an admissible literal return, beyond merely
recognizing the zero-loss branch. Neither a target proof nor a barrier
against every such coupling is claimed.
