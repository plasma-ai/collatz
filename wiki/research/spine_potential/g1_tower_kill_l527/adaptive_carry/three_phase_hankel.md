---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel
desc: |
  A nonlinear test of the H1 arithmetic supplier: exact seed nonvanishing
  and content divisors, with the primitive-size and all-H1 links still open.
tags: []
sources: []
created: 2026-10-25T01:16:04Z
updated: 2026-10-26T12:21:47Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel

***

The target remains
[[theory/spine_potential/L527_g1_tower_kill/_index|the full L527 tending-depth exclusion]],
not just a monotone schedule. The all-reset Hankel construction is a test of
the missing arithmetic norm input in the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters|whole-target sketch]].
Its special-schedule results are author-recorded, tier 0. The primitive
margin of this one-point family remains open. A different
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|mixed-grid family proves irrationality of the compatible bank and excludes the entire three-phase schedule at author standing]].
The orbit-selected extension needed for L527 remains open.

## End-to-end argument with exact standing

| Link | Standing | Mathematical content |
| --- | --- | --- |
| 1. H1 gives recurrent pd anchors and tending clearance; all banks use one integer M. | Held at L577/L601's recorded standing. | H1 is eventually always at pd times, not at every run. |
| 2. Deep-run mass at pd exits exceeds 2/5. | Proved in L1453. | The all-times strengthening is false on shallow-burst words. |
| 3. Fixed-term concentration excludes the specified expanding schedules. | Conditional on L1452's published input. | Diffuse bounded-increment tapes and long shallow bursts require more. |
| 4. Actual growing affine images have bounded index after rank two. | Proved in L1455. | No second-minimum or admissible-root estimate follows from index alone. |
| 5. Every residual integer H1 tape supplies cofinal valid bounds on the same M tending to infinity. | **Open: unknown.** | The complete root-aware form is equivalent to L527. Its explicit tool is affine-image reduction with a root check. |
| 6. Such bounds contradict the finite integer M. | Proved conditional implication. | L1451 gives the affine interface; the polynomial interface below keeps exact nonvanishing. |
| 7. The alternative actual-chain linear-loss assertion U implies L527. | Proved implication, open antecedent. | U's converse from L527 remains unresolved; no strictly weaker keystone is confirmed. |

[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies the anchor theorem]],
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601 supplies the integer-slice formulation]],
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies the mass and U implication]],
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 supplies fixed-term concentration]],
[[theory/g1_tower/L1455_growing_carry_image_index/_index|L1455 supplies the actual image and full supplier equivalence]],
and [[theory/g1_tower/L1451_affine_carry_certificates/_index|L1451 supplies finite root-aware evaluation]].
No theorem in this page assumes that H1 makes all run depths tend to infinity.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_grouping|joint-image
and grouping tests]] leave Link 5 open: universal odd moduli reduce to
coefficient content, while useful grouping gains depend on the endpoint of
the actual integer orbit. A nonlinear determinant can retain many rows
without restricting itself to a short affine direction.

## Repeated-depth series and published coverage

For h>=1 fix `d_j=d+ceil(j/h)`, g=1, and put q=3/2,
`z=2^(d+1)/3^d`. If l=ha+r with 0<=r<h, then

```
phi_h(l)=h a(a+1)/2+r(a+1),
F_h(z)=sum_(l>=0)z^l q^(-phi_h(l)),
rho=-3^(-d)F_h(z),
F_h(z)=sum_(r=0)^(h-1)(z/q)^r f_(q^h)(z^h q^(-r)),
f_Q(x)=sum_(a>=0)x^a Q^(-a(a+1)/2).
```

These follow by splitting residues modulo h. They imply
`F_h(qz)=1+z+...+z^(h-1)+z^h F_h(z)`. A positive integer realizing
the entire tape must equal rho in Q_2. The real and 2-adic sums both
converge, but equality to a rational in one completion does not identify
the sum in the other. Real convergence is used only to bound coefficients.

The h=1 ramp is covered by a
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/derivation|self-contained author-standing argument]].
The one-point Väänänen–Wallisser window also satisfies
`1-log2/log3<3/8<(3-sqrt5)/2`; using its two-point threshold for this
one-point case would be incorrect.

For h=2, the published
[[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Rochev Theorem 1.1]]
applies with base Q=q^2, polynomial P(y)=y, points z^2 and z^2/q,
derivative orders 1, and place 2. The ratio q is not a power of Q,
and both points are nonzero. The parameter is lambda=log2 3. The
source constants are alpha=5/24, beta=7/54, gamma>beta, so its threshold
is greater than `189/116>8/5>log2 3`, the last comparison following
from `3^5<2^8`. Thus the two values and 1 are linearly independent on
that published premise, excluding a rational value of the displayed
nonzero combination. The English statement on printed pp.179–180 is
statement-checked; its full proof is not re-derived here. This is imported
published coverage, not a new source theorem or an audited source proof.

For h=3 the same statement has alpha=7/54, beta=3/32, and
`gamma=3/32+Z(5,4)+Z(5,5)`, where
`Z(a,b)=pi^(-2)sum_(n>=0)(an+b)^(-2)`. The integral bound and pi^2>9
give `Z(5,4)<1/80`, while `Z(5,5)=1/150`. Hence gamma<11/81,
and the threshold `(43/54)/(2/3-gamma)` is less than 3/2.
Since `3^2>2^3`, lambda=log2 3 is larger. This family is outside this
particular inspected window. No claim about absence of all other literature
is intended. The proof of the determinant bounds below is supplied in-tree;
the source's difference and Hankel mechanisms provide comparison, not an
unaudited imported premise for those new claims.

## The construction and the link it moves

Fix h=3. With `mu=-3^d M` define

```
v_j(M)=q^phi_3(j)[mu-sum_(l=0)^j z^l q^(-phi_3(l))],
D_(n,a)(M)=det(v_(i+j+a)(M)).
```

Clear rational denominators and divide the full integer coefficient gcd,
obtaining the primitive polynomial P_(n,a). Every row and every coefficient
uses the same formal M. If rho is the compatible seed and the valuation V
of P(rho) is finite, a positive integer M=rho has P(M) nonzero. Thus
`2^V<=M^deg(P)||P||_1`. This needs a finite exact valuation, not merely
a lower divisibility bound, which would also hold at zero.

[[theory/g1_tower/L1464_three_phase_hankel_valuation/_index|L1464 proves the
exact valuation on every order n=7b and shift a>=-n/4]]. There are seven
Fourier nodes per three successive tail levels. Complete packets give a
unique least determinant term, so seed nonvanishing follows at once. The
unshifted raw cubic valuation is 17/294. A separate assertion that every
polynomial has no positive integer roots is unnecessary. This closes the
admissible-root gap on this particular family only.

Finite primitive coefficients and modular evaluation give, for d=1,
n=70, `degree=70,H=104347,V=109250`, where H is the bit length of the
coefficient 1-norm. Therefore that single certificate excludes M<=2^70.
The full table and runnable evidence are on L1464. This finite result
makes no claim that its margin grows without bound.

## Arithmetic content and the exact failure of the estimate

Write `p_j=phi_3(j)+dj` and `w_j=q^(dj)v_j`, with X=mu. Then

```
w_j=q^(d+ceil(j/3))w_(j-1)-2^j,
W_n(q,X)=det(w_(i+j)),
A_n(M)=2^(E_n+d n(n-1))W_n(3/2,-3^d M),
E_n=sum_(i<n)phi_3(2i).
```

[[theory/g1_tower/L1465_three_phase_hankel_content/_index|L1465 proves two
cofinal polynomial dividends]]: a q-power of leading degree 23/600 times
n^3, and cyclotomic powers whose total leading degree is

```
C=pi^(-2)sum_(k>=1)[3(k+ceil(k/2))]^(-2).
```

Their proof uses exact sparse shift operators, including negative auxiliary
indices, and a formal Fourier rank argument at roots of unity. Generic
coefficient gcds at orders 7,14,21 have been computed in full by interpolation.
Integer specialization has additional odd content at those orders, so the
generic factors must not be confused with the full arithmetic content.

[[theory/g1_tower/L1466_three_phase_norm_estimate_gap/_index|L1466 proves the
resulting norm comparison and its limitation]]. The positive cubic margin
needed by this estimate would require an odd-content rate exceeding
`(2/9)log2 3-247/882`. The proved lower rate leaves the expression

```
eta=247/882-(2/9-23/600-C)log2 3 < -8531/5292000.
```

It is a negative lower estimate, not an upper bound on the actual margin.
A shift repair was tested analytically over the whole range a/n>=-1/4.
It still has a negative certified leading expression, bounded above by
`-845401/4543182000`. Exact negative-shift finite certificates remain
positive; there is no inconsistency, because the asymptotic estimate is
only a lower estimate.

The separate
[[theory/g1_tower/L1467_three_phase_primitive_margin/_index|primitive-margin supplier]]
is open: are `(V_n-H_n)/deg(P_n)` unbounded over positive-degree n=7b?
A proof would exclude this special integer tape. Its converse is unknown,
and it has not been certified strictly weaker than the whole target.
Even solving it would not give an orbit-selected construction for general
H1 tapes with shallow bursts.

## Failed linear comparison and why the nonlinear test was run

A direct signed kernel uses
`R_n(X)=product_(j=1)^n(1-q^j X)=sum C_k X^k` and

```
I_(n,m)=sum_(t>=1)R_n(q^(-t))z^(t+m)q^(-phi_h(t+m))=B F_h(z)-A,
B=sum_k C_k q^(km+h k(k+1)/2)z^(-hk),
A=sum_k C_k q^(km+h k(k+1)/2)z^(-hk)
              sum_(l=0)^(m+hk)z^l q^(-phi_h(l)).
```

The shift identity for phi_h proves this formula. Put
`E=(h+1)n(n+1)/2+nm` and
`D=2^((d+1)hn+E)3^(dm+phi_h(m))`. It clears A and B:
the q-exponents in A range from -phi_h(m) to hn(n+1)/2+nm,
C_k's denominators are cleared by `2^(n(n+1)/2)`, and z's exponents
range from -hn to m. The first n terms of I vanish. For t>n, each
factor `1-q^(j-t)` is a 2-adic unit and the t=n+1 term has uniquely
least valuation. Therefore

```
v2(D I)=(d+1)hn+E+(d+1)(n+m+1)+phi_h(n+m+1).
```

For m/n tending to beta>=0, the raw valuation has quadratic coefficient
`A_h=(h+1)/2+beta+(1+beta)^2/(2h)`, whereas the integer coefficient
height has coefficient `log2(3)B_h`,
`B_h=(h+1)/2+beta+beta^2/(2h)`. To see the latter, the k=n term of
B dominates geometrically at the real place: the ratio to the preceding
term grows as `q^(hn+m+O(1))`. The real identity for A bounds it on
the same scale; it does not identify the real and dyadic values of F_h.
At h=3 the difference decreases for beta>=0 and has maximum
`13/6-2log2 3<-5/6`. Thus this unnormalized linear estimate fails.
Odd primitive content can improve it and remains an additional unproved
input. This is a precise failure of that comparison, not a theorem
against every signed kernel.

Grouping all three phases before taking Hankel determinants was also
finite-tested. Its tested margins became negative; that diagnostic is not
used as an asymptotic premise. Retaining every intermediate reset instead
has the exact valuation and finite certificates above. The full generic
content test, the arithmetic specialization comparison, and the shifted
window repair are completed first tests. Their missing input is the actual
primitive-size rate, not a separate integer-root test.

## Controls, post-mortem and continuation

For multiplier a and offset eta use `y=(a-2)x+eta=2^d m`. The reset is
`2^(d'+g)m'=a^d m+eta(2^g-1)`. At a=5 retain
`2^d m=eta mod3`; at eta=-1 retain the carry signs. The 3x-1 fixed
point x=1 has y=0 and lies outside the positive-bank chart. Other known
cyclic controls have bounded depths and do not satisfy the schedule.
The divisor algebra and dyadic packet valuations largely persist under
these changes. Multiplier 5 raises the real-height cost; positive offset
and positive integer M enter the actual bank and norm interpretations.
Shared parity algebra alone proves no orbit exclusion.

The serious failed attempt now has a named broken link: exact seed
nonvanishing and substantial content are available, but the proved primitive
norm estimate does not force cofinal bounds. The actual supplier is unknown,
not false. The whole-target H1 selection link is likewise unknown. This
replaces an unproductive repetition of index or root tests by a precise
arithmetic-size problem.

Two possible continuations have completed first tests. One seeks an
arithmetic specialization surplus beyond the generic coefficient gcd;
the exact n=7,14,21 comparisons exhibit such surplus, without a rate theorem.
A second seeks a sharper actual determinant norm; exact primitive pencils
through n=70 and negative shifts demonstrate finite margins, while the
present triangle estimate remains insufficient. They would need a theorem
on cofinal growth, followed by an orbit-selected substitute for the periodic
Fourier structure. Neither is an established supplier, and no new unrun
mechanism is being used as a conclusion.

An alternative [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/aligned_coefficient_lattice|aligned coefficient-lattice construction]]
has an author-proved positive mean-volume saving and an exact quadratic
first-derivative loss. Its missing input is a small spanning family or a
short squarefree polynomial on a cofinal sequence. The finite squarefree
tests and explicit volume countermodels keep that norm/nonvanishing gap
separate from this page's fixed-polynomial supplier and the all-H1 selection.
