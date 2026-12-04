---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/paired_selection
desc: "Unit bracketing and paired contraction fail as selectors; exact signed pair transport retains the simultaneous periodic conductor gap."
tags: []
sources: []
created: 2026-10-28T06:55:00Z
updated: 2026-10-28T07:03:39Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/paired_selection

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/paired_selection/evidence/_index|evidence/]]: Exact unit-return counterexamples, complete small paired-target languages and qualified finite residue counts.

***

The target is unchanged: one globally least primitive positive ordinary unit
cycle with totals (2t,2a), 3^t<2^a<4^t and nonconstant absolute half-height
should supply a legal periodic q with D|N(q). The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/_index|complete signed carry argument]]
has an exact finite decision operation and an open source-conditioned
existence step. The results below refute particular shortcuts to existence.

## Same-source notation

For a positive source word w of length 2t and total 2a, let x_i be its
closed rational unit phases, h_i the sum of the next t exponents minus a,
ell_i=max(-h_i,0), r_i=max(h_i,0), H_i=abs(h_i), and
alpha_i=w_i-ell_(i+1)+ell_i. Put

```text
P_i=2^ell_i*x_i, Q_i=2^r_i*x_(i+t), S_i=P_i+Q_i, U_i=P_i-Q_i,
D=2^a-3^t, M=2^a+3^t,
c_i=3^(t-1-i)*2^(sum_(j<i)alpha_j), N(q)=sum c_i*2^q_i,
F=N(0)+N(H)=D*S_0, M*U_0=N(r)-N(ell).
```

The source strands swap after t edges. A legal target q is periodic,
0<=q_i<=H_i and alpha_i+q_(i+1)-q_i>=1. Its rational normalized
return has R_0=f*N(q)/D at forcing f. All phases are positive. When f
is positive odd, D|f*N(q) makes every phase ordinary with actual height
q_i. This follows by writing N(q)=2^q_0*rho(v), where
v_i=alpha_i+q_(i+1)-q_i and rho(v) is odd.

The [[theory/g0_cycles/L2691_modular_transport_conductor/_index|complete source conductor split]]
gives den(S_i)=gcd(f,D) and den(U_i)=gcd(f,M) for the reduced source
denominator f. Ordinary unit S and U must belong to the same source.
Ordinary physical phases then follow because their denominators divide
both a power of two and the odd number D*M. These are exact membership
conditions, not independent residue choices.

## Unit return bracketing

[[theory/g0_cycles/L2719_unit_return_bracketing/_index|Consecutive unit entrances can straddle zero without a fixed point]].
Its counterexample has ordinary periodic S but no antiperiodic source
sign seam. Requiring an actual sign seam alone also fails to repair
bracketing: w=(1,1,1,5,3,1,1,1) gives

```text
alpha=(1,1,1,4), H=(1,3,3,3), S=(9,15,27,45),
U=(293,335,-229,-1075)/209.
```

The entire unit partial return has only 1->2->4->8->2 and
7->11->17->26->5. The surviving entrances straddle zero, but neither
is fixed. This example lacks the complete integer U premise.

Avoiding the fixed physical value one and using a contracting periodic
height branch does not remove cylinder jumps. The ordinary unit path

```text
165,31,47,71,107,161,121,91,137,103,155,233,175,263,395,593,445,167
```

has exact exponent word
v=(4,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3), total 27 and length 17.
Every phase exceeds one. Set alpha=v and q=0. Its affine multiplier
3^17/2^27 is below one, but its return defect is +2. The exact entrance
cylinder is x=165+2^28*z, with defect 2-2*5077565*z. At z=1 the
defect is negative, and no integer z gives zero. This is an ordinary
local branch, not a closed paired source. The missing implication must
control which branch contains its fixed point using both source conductors.

## Complementary contraction

Suppose q and p=H-q are both legal. Let R,R' be their positive rational
periodic solutions at actual forcing f, and define Z=f*S-R-R'. Then

```text
2^alpha_i*Z_(i+1)-3Z_i=f*kappa_i,
kappa_i=(2^q_i-1)*(2^p_i-1)>=0,
D*Z_0=f*K(q), K(q)=sum c_i*kappa_i.
```

Unrolling at each rotation gives a sum of positive weights times the
kappa_i. Thus for f>0 and D>0 every Z_i is nonnegative, and every Z_i
is positive if one height is interior. This proves a contraction of the
pair's sum in every phase.

If f*S and R are ordinary, the denominator of R'_0 is exactly
G/gcd(G,K), where G=D/gcd(f,D). It is the same in every phase, since
G is odd and prime to three. Positivity does not supply G|K.
[[theory/g0_cycles/L2720_complementary_full_u_targets/_index|An occupied size-qualified full-U strip can have no complementary target pair]]
even with all interior heights allowed. More generally the exact retained
small languages give:

| Strip | Legal words | Targets | Both complements legal | Target with legal complement | Both targets |
| --- | ---: | ---: | ---: | ---: | ---: |
| forcing 47 | 312 | 7 | 52 | 1 | 0 |
| forcing 2617 | 132 | 16 | 28 | 6 | 0 |
| corridor 233 | 84 | 12 | 14 | 3 | 0 |
| projection 233 | 191 | 26 | 26 | 4 | 0 |
| closure 2617 | 275 | 46 | 26 | 3 | 0 |

For boundary heights K=0 and complementary residues are opposites.
On the subfamily where both complements are legal, C(r)=C(-r).
If some H_i>0, boundary complementation has no fixed word, so C(0)
is even. This gives no positive lower bound. Interior heights introduce
K, and opposite residues no longer follow.

## Independent and signed pairs

Allow independent legal q,p. Among all unordered pairs of targets, with
repetition, the five strips above have 28,109,63,285,966 pairs satisfying
R_i+R'_i<=f*S_i in every phase. Thus independent choices repair the
complementary restriction in those examples. A local descent cannot supply
them by propagating that inequality:
[[theory/g0_cycles/L2721_local_pair_sum_descent/_index|a unit edge reverses the sign of a positive pair deficit]],
even with ordinary local S,U and every physical value greater than one.

Allowing signed Z removes this false invariant. Put V=R-R'. The full
periodic equations are

```text
D*Z_0=f*(F-N(q)-N(p)),
D*V_0=f*(N(q)-N(p)),
2^alpha_i*V_(i+1)-3V_i=f*(2^q_i-2^p_i).
```

Since D is odd, two ordinary targets are equivalent to simultaneous
divisibility of both f*(N(q)+N(p)) and f*(N(q)-N(p)) by D. The
source instead supplies an antiperiodic difference controlled by M.
More explicitly, its closure matrix is 2^a*I-3^t*J on (P_0,Q_0),
with forcing vector (N(r),N(ell)) and J the swap; its determinant is
D*M. Independent periodic targets use D*I, with determinant D^2.
The new periodic difference divisibility is not a consequence of merely
preserving the source's sum or its original M quotient.

All independent target pairs were checked. Respectively 0,27,15,66,115
have a negative Z in some phase and still satisfy the exact periodic
equations. These are actual repairs of the local positivity restriction,
not suppliers for an unknown source. Choosing p=q shows that unrestricted
paired existence is equivalent to the original target existence question.
No weaker keystone is obtained by this reformulation.

## Count audit and control limits

The [evidence](evidence/_index.md) also retains 25 exact word/forcing
inputs with 1<G<=20000. They give 1345 target words and

```text
sum (#legal words/G)=4984564822530311/3541841167865.
```

The strips belong to seven forcing/half-length cells, and all have at
least six targets. They are neither 25 independent cycle observations
nor a test of forced existence against rare absence. No conditional
distribution theorem relates these changed-forcing counts to an actual
ordinary unit source. A count/gate ratio is not a probability bound for
that source-conditioned problem. Incomplete searches for exact-period,
coprime targets also cannot exclude smaller-denominator or repeated targets.

The denominator-11, denominator-24917 and denominator-1753 controls fail
full U, as do the forcing-59 and forcing-2741 controls. W1016 and W2337
have full U and nonordinary unit S. L1077 lacks both conductors; L1078
is a local unattainability witness rather than a closed source. These
failures are checked for the actual source strands and paired operation.
Clearing denominators changes every literal forcing and does not repair
ordinary unit membership.

The ordinary 3x-1 primitive control totals (1,1),(2,3),(7,11), and
5x+1 totals (2,5),(3,7),(3,7), have no primitive even-even antecedent.
Doubling creates nonprimitive U=0 examples. The paired algebra extends
to other signs and multipliers: complementary positivity uses f/D>0.
Absent antecedents are not a sign or multiplier exclusion theorem.

## Standing and remaining link

The algebra, finite refutations and checks are author-recorded. They supply
neither independent verification nor the ordinary-unit B implication.
Complementarity fails as a general full-U selector; positive local descent
fails at unit forcing; the signed repair retains the complete target
conditions. The remaining link is a source-conditioned choice of legal
words that changes the antiperiodic M condition into the required periodic
D conditions. The complete S and U, original half length, positive phases
and global leastness must remain attached to one ordinary unit source.

Alternatively the
[[theory/g0_cycles/L2699_cyclic_cut_valuation_certificates/_index|strict cyclic-cut consumer]]
needs a source-conditioned upper bound and coverage theorem. Neither gap
is proved impossible by the failed local operations or finite counts.
The [evidence](evidence/_index.md) retains the exact inputs and rerun
procedure so these failures need not be rediscovered.
