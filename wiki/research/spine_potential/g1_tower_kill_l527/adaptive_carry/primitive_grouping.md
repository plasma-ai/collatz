---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_grouping
desc: |
  Primitive grouping repairs the raw carry budget but exposes an integer-root
  obstruction. Exact failures, interleaved counterexamples, and the remaining
  H1 arithmetic supplier in the whole-L527 argument.
tags: []
sources: []
created: 2026-10-24T23:09:42Z
updated: 2026-10-25T01:19:08Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_grouping

***

The target is the whole
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 tending-depth
exclusion]], with depths tending to infinity along **present-dominated**
checkpoints. H1 is not just unbounded depth, nor does it force all run depths
to tend to infinity. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters|growing-cluster
argument]] gives the preceding whole-target sketch and its diffuse residuals.
The results here are author-recorded, tier 0. They do not prove or refute L527.

## The argument and the remaining link

For maximal odd runs beginning with `x+1=2^d m`, retain one positive
integer bank M and its entire reset cocycle:

```
2^(g_j+d_(j+1))m_(j+1)=3^d_j m_j+2^g_j-1,
m_j=(3^S_j M+E_j)/2^T_j.
```

Every prefix is realized by this same integer. Different finite realizers,
a compatible 2-adic lift and a rational seed are not substitutes for it.

| Link | Standing | Contribution or missing input |
| --- | --- | --- |
| 1. Integer H1 yields recurrent pd anchors, tending clearance and divergence. | Inherited from L577 and L601. | A bounded subsequence of an integer orbit forces eventual periodicity; its depths cannot satisfy H1. |
| 2. Deep pd runs occupy more than two fifths between sufficiently late pd exits. | L1453, author-recorded. | The restriction to exits is essential; an all-times density assertion is false. |
| 3. Fixed-term concentration excludes geometric selected-anchor shapes. | L1452, conditional on its published fixed-term input. | Covers the specified w_R and w* geometries, including allowed shallow fill, not every H1 tape. |
| 4. Growing carry images attain bounded index after rank two; rank one excludes integer H1. | L1455, author-recorded. | No uniform second-direction or root-exclusion estimate follows. |
| 5. Every residual H1 tape supplies cofinal valid root-aware certificate bounds tending to infinity. | **Open: arithmetic input unknown.** | The complete version is equivalent to L527; the tool is reduction of the actual affine carry image with an admissible-root check. |
| 6. Alternatively, actual-chain linear term-count loss U closes the whole target. | L1453 proves sufficiency; U is open. | The converse L527 implies U is unresolved. No equivalent or strictly weaker keystone is confirmed. |
| 7. Either supplier contradicts the retained finite positive integer M. | Conditional finite argument, L1451. | A nonzero integer certificate value is at least its modulus in absolute value. |

[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies the
anchor-clearance reduction]], and
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601 identifies the
integer slice]].
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies the
pd-exit mass and U-to-L527 implication]].
[[theory/g1_tower/L1455_growing_carry_image_index/_index|L1455 supplies the
image theorem and the full root-aware equivalence]], while
[[theory/g1_tower/L1451_affine_carry_certificates/_index|L1451 supplies the
finite certificate interface]]. The equivalence in Link 5 has no separate
referee confirmation here. U has only the sufficient implication: a converse
would need to extract one fixed-integer H1 orbit from unbounded normalized
losses of finite actual chains at fixed epsilon.

## Weighted nonvanishing: the exact limit

On g=1, carry-annihilating coefficients satisfy `sum c_j=0`, and the
form is `F(M)=sum c_j3^(d_j-1)m_j=UM+V`. Positive-bank weights and
later-bank 3-adic units give necessary conditions at any zero. They hold
at every positive integer zero, so cannot reject one by themselves. The
initial bank need not be a 3-adic unit. At depths `(1,1)`, the seed
`21/5` and next bank `17/5` give that boundary; at depths `(1,2,1)`,
`m_2-M=(-5M+17)/32` has positive unit-bank root `17/5`, which only
an exact integer-root check rejects.

[[theory/g1_tower/L1458_dominant_carry_slopes/_index|L1458 tests a genuine
nonvanishing repair]]. On a block of depths at least Theta, coefficients
bounded by `H<3^Theta/2^(Theta+1)-1` cannot cancel the last term.
But the same domination makes the affine slope large. On a nondecreasing
unbounded bounded-increment tape the strongest ceiling obtained from the
individual 2- and 3-valuations is at most
`2^h 9^d_i/P_i -> 0`. Thus this coefficient regime supplies no growing
bound. Additional cancellation beyond those valuation minima, or larger
coefficients with independent nonvanishing, is outside the obstruction.

## Primitive grouping keeps a missing term

On g=1, compose k resets as

```
2^K m_k=3^D M+sum_(l<k)3^alpha_l 2^beta_l.
```

For a positive partition into r group sums y_G, put `C=gcd_G y_G`
and let out remove primes 2 and 3. The exact budget identity is

```
B_raw=min_G v2(y_G)+sum_G log2 out(y_G),
B_prim=B_raw-r log2 out(C).
```

The fixed-term inequality, on the published premise used in
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]], applies
to the primitive coordinates and reads

```
K <= B_prim+epsilon log2(max_G y_G/C)+c(r,epsilon).
```

[[theory/g1_tower/L1459_primitive_grouped_budget/_index|L1459 proves the
raw depth-covering bound and the exact correction]]. Merging two carries
can increase B_raw while decreasing B_prim by the same amount. Its
constant-depth actual two-reset family does this at every depth. At depth
4, banks `(46895,118703,300467)` give primitive pair `(2722815,1)`;
the budget exponent falls from 46895 to 415, while the raw merged exponent
is 5299135. These are uniform finite-chain counterexamples; the bank varies
with depth.

Charging the common factor to the original bank works if the bank is a
singleton, but fails for merged banks: the actual bank-1 prefix with depths
`(17,1,1,5,2)` has outside common divisor 103. A prefix bank merge
permits charging to a restart bank; a moving restart is not a fixed constant.
Nor can optimal partitions be restricted to restarts:
[[theory/g1_tower/L1460_interleaved_grouping_counterexamples/_index|L1460
constructs actual chains at every constant depth]] where an interleaved
partition beats all three two-group restart splits in both budget and height.

Two restricted negative results survive. For fixed M and r on the diffuse
bounded-increment class of
[[theory/g1_tower/L1454_bounded_increment_cluster_obstruction/_index|L1454]],
a singleton bank forces `B_prim>=D log2 3-o(D)>K`. More generally,
`B_prim<=K` requires an exponentially large outside gcd and a macroscopic
depth span in every carry-only group. Even one span o(D) rules it out.
This does not cover global interleaving or growing r.

## The common factor returns to the integer-root direction

Write the bank group `y_*=A M+B` and let I be the gcd of all carry-only
outside parts. With `R=-B A^(-1) mod I`,

```
g=out(C)=gcd(I,M-R),
Lambda(I,R)={(U,V):UR+V=0 mod I},
ev_M(Lambda)=g Z, ker(ev_M)=(I/g)Z(1,-M).
```

[[theory/g1_tower/L1461_odd_carry_root_lattice/_index|L1461 proves this
exact bridge and its norm estimates]]. This is an odd congruence lattice,
not an identification with L1455's dyadic carry image. If
`g^2>(M^2+1)I`, its shortest direction is precisely the admissible
integer zero. Any independent direction, including a nonzero same-sign
form, has norm at least `g/sqrt(M^2+1)`. A useful two-group partition
whose bank contains the final carry eventually forces this situation on
a diffuse ramp, since `g^2/I>=M3^D/2^K -> infinity` for fixed M.

The same bank-1 orbit supplies a concrete cumulative test. One prefix has
`(I,R,g)=(1957,928,103)` and the next has `(7,1,7)`. Their CRT
intersection has `(13699,2885,721)`. The zero direction stays `(19,-19)`;
the shortest nonzero-value form becomes `(356,365)`, whose modulus bound
is `(721-365)/356=1`. Fresh coprime factors enlarge the second scale
while retaining the same root. No infinite H1 claim is made about this
finite example.

Local transport also has exact limits. Consecutive endpoint banks are coprime
on g=1, so no common factor can persist at every endpoint. Skipping can
retain factors on a constant-depth block. For adjacent-carry pair factors
`I(d)=3^d+2^(d+1)`, their gcd at depth difference Delta divides
`3^Delta-2^Delta`, and is 1 for Delta=1,2. This defeats free reuse of
one local discount across changing pair depths, without excluding global
regrouping.

## Other source tests and their scope

For the minimal period-two staircase `d_j=d_0+ceil(j/2)`, put
`q=3/2`, `Q=q^2`, `z=2^(d_0+1)/3^d_0`, `w=z^2/Q`. Summing
the cumulative increments gives `Phi_(2m)=m(m+1)` and
`Phi_(2m+1)=(m+1)^2`. Splitting the convergent 2-adic seed series
into even and odd terms therefore gives

```
nu=-3^(-d_0)[T_Q(w)+(z/q)T_Q(w/q)],
T_Q(x)=sum_(n>=0)x^n Q^(-n(n-1)/2).
```

The shared evidence checks the identity modulo `2^400`. This identity
does not imply irrationality. The published theorem in
[[../library/vaananen_wallisser_1989_tschakaloff_independence/_index|Väänänen–Wallisser
(1989)]] has, at two points and zero derivatives, window
`Gamma(2,0)=(5-sqrt(17))/4`. For its function `f(x)=T_Q(x/Q)`,
the arguments would be Qw and Qw/q. The required parameter at p=2 is
`gamma=1-log(2)/log(3)>1/3`, whereas `Gamma(2,0)<1/4`; thus
this window fails. The inequalities follow exactly from `3^2>2^3`
and `17>4^2`. The printed SATZ, p.200 display (2), was statement-checked
against the page image; its proof is not re-derived or used as a premise.
Neither the seed's rationality nor failure of every stronger theorem follows.
The stronger published Rochev Theorem 1.1 does cover this h=2 application,
with its imported-proof qualification; the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel|repeated-depth source comparison]]
gives the exact parameter check. The h=1 ramp also has a separate in-tree
argument. The three-phase case lies outside the particular Rochev window
inspected here, without a claim about all literature.

The [author-posted Evertse–Schlickewei Theorem 2.1](https://pub.math.leidenuniv.nl/~evertsejh/00-abssub.pdf)
gives a threshold and a number of covering subspaces, without a uniform
coefficient-height bound for that covering family in the inspected statement.
The [published Evertse–Ferretti Theorems 1.1–1.2, p.516](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf)
distinguish an effective exceptional subspace from ineffective interval
endpoints. Positive coordinates avoid the distinguished vanishing-subsum
space in this specialization, but may occupy those intervals. The resulting
inference is limited: those statements do not supply U's dimension-growing
error bound. They are statement checks, not new proof imports. The example
`(9,3,4)` only refutes a claim about all ladder relations; it does not
refute the distinguished-space description. Calling an effective k=2 form
exactly an effective four-term S-unit problem also needs a reduction:
endpoint banks need not be S-units.

## Controls, failure point and concrete continuations

For `(q,eta)=(3,1),(3,-1),(5,1)`, set `y=(q-2)x+eta` and
`B_j=2^(g_j+d_(j+1))`, `A_j=2^g_j-1`. The exact eliminations are

```
B_0 B_1 m_2=q^(d_0+d_1)M+eta(q^d_1 A_0+B_0 A_1),
B_0 B_1 B_2 m_3=q^(d_0+d_1+d_2)M
 +eta(q^(d_1+d_2)A_0+B_0 q^d_2 A_1+B_0 B_1 A_2).
```

The controls `(q,eta,d,g,M)=(3,1,1,1,1),(3,-1,2,1,1),
(5,1,2,3,1)` preserve the cycles `(1,2)`, `(5,7,10)` and
`(1,3,8,4,2)`. The last retains `2^d m=1 mod3`. Positive offset
is essential to the raw lower bounds; `(81,-9,-8)` sums to 64 in the
negative-offset control. Multiplier 3 enters the favorable upstream
comparison `2/5>log_3(3/2)`. Shared parity, gcd and lattice algebra
alone cannot settle the target.

The named broken link is now the H1 arithmetic input turning normalized
common-factor savings into useful nonzero evaluations or controlling the
second direction. Rank, index, sign selection and CRT accumulation do not
provide it. The error in using raw cost was a missing primitive divisor,
and the repair must keep it. Restart restriction removes genuinely better
partitions, while local pair transport misses global groups. These are
specific failures, not a theorem against all saturation methods.

The joint-image and early-bank tests have exact outcomes in the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_grouping|joint-grouping analysis]].
L1462 gives the full intersection formula and shows that universal odd
moduli reduce to coefficient content after normalization. L1463 gives
the exact endpoint-bank gcd; even two carry-only groups can have a gain
that varies with the finite realizer. The prefix-bank restart identity
holds without an initial-bank 3-adic-unit assumption. These repairs do
not supply the all-H1 arithmetic input.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel|nonlinear
Hankel test]] has a proved cofinal valuation and seed-nonvanishing law,
proved polynomial content dividends, and a failed cubic norm estimate.
Its actual primitive-size supplier and the arbitrary-H1 extension remain
open. The complete root-aware gap remains equivalent to L527; U's
converse remains unresolved. No strictly weaker hard step is claimed.
