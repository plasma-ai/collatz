---
name: research/spine_potential/g1_tower_kill_l527/linear_loss_strength
desc: |
  The full actual-chain linear-loss supplier implies L527. Its converse
  requires extracting one integer H1 orbit from unbounded normalized finite
  losses and remains unresolved; no strict weakening or counterexample is proved.
  A reported form on successive pd anchors forces a size for the least
  integers of one ramp and a constant of at least 1.93.
tags: []
sources: []
created: 2026-10-24T21:56:23Z
updated: 2026-12-24T10:51:36Z
---

# research/spine_potential/g1_tower_kill_l527/linear_loss_strength

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

***

The full actual-chain supplier U implies
[[theory/spine_potential/L527_g1_tower_kill/_index|L527's exclusion of tending
depth along present-dominated times]]. The converse `L527 => U` is unresolved.
The exact missing implication is stated below. No actual-chain counterexample
to U, equivalence, or strict separation is established here.

In the ordinary implication order over the fixed shortcut map and the proved
background, `U => L527` makes U at least as strong as L527. It cannot establish
U as a strictly weaker sufficient statement. Failure to prove the converse
does not establish strict strength either. This is an author-recorded
comparison of the full supplier; it changes no claim's verification tier.

U also implies a linear floor for the even steps, uniform in the start.
[[theory/g1_tower/L15003_linear_loss_implies_linear_floor/_index|L15003
(tier 0) derives this floor from U at one epsilon below 1/log2(3), with any
slope A]]: there are `c>0` and `B'>=0` such that, for every `n>=1` and
`t>=0`, the first t terms of the orbit of n include at least
`c*t-B'*(1+b(n))` even ones, where `b(n)` is the bit length. The floor gives
the explicit form of
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984, an absolute
gap below odd density one]], which is open; so U is at least as strong as that
statement. By clause (c) of L15003, if U holds at one epsilon with a slope A
such that `max(A,alpha)<(1-epsilon)*alpha/(alpha-1)`, where `alpha=log2(3)`,
then no positive orbit tends to infinity.

The supplier is the alternative to the norm/root gap in the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters|growing-cluster
whole-target sketch]]. The deciding test is both implication directions with
the same positive-integer domain and all uniformity quantifiers retained.

## The two statements on the fixed map

Let `T(x)=(3x+1)/2` for odd positive integers and `T(x)=x/2` for even positive
integers. On the orbit of `n>=1`, put

```text
x_t=T^t(n),  a_t=v2(x_t+1),  B_t=3a_t-2t,
pd_n(t) iff B_t=max_(u>=t) B_u.

H1(n) iff for every V>=0 there is N such that
          every t>=N with pd_n(t) has a_t>V.

P := L527 := for every n>=1, not (x_t tends to infinity and H1(n)).
```

The future maximum is finite and attained on actual positive-integer orbits.
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies the
anchor form, pd-anchor recurrence and the exact tending-clearance equivalence]].
The natural-realizer argument on
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601 shows that H1 alone
forces divergence on this domain]]: pd recurrence and H1 force unbounded
states; a repeated state would make the deterministic orbit eventually
periodic and bounded; an injective sequence of positive integers tends to
infinity. Thus P is equivalently

```text
for every n>=1 there is V>=0 such that
for every N there is t>=N with pd_n(t) and a_t<=V.       (P)
```

V may depend on n. Neither this display nor H1 refers to tending depth along
all odd-run starts.

An anchor starts a maximal odd run. Select anchors `c_0<...<c_k`, `k>=1`,
on one actual orbit, with

```text
x_(c_i)+1=2^d_i m_i,  e_i=c_i+d_i,  m_i positive odd,
G_l=c_(l+1)-e_l>=1,
o_l=number of odd steps in that stretch.
```

If its x-coordinate affine carry is `C_l`, define, exactly as in
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452's
stretch-chain inequality]],

```text
A_l=2^G_l-3^o_l+C_l>0 odd,
2^(G_l+d_(l+1))m_(l+1)=3^(d_l+o_l)m_l+A_l,
K=sum_(l<k)(G_l+d_(l+1))=e_k-e_0,
X=2^K m_k,
R_epsilon=K-log2(m_0)-sum_(l<k)log2(A_l)-epsilon*log2(X).
```

All banks and tolls in each chain belong to that same trajectory. U is

```text
for every epsilon>0 there are finite A(epsilon),B(epsilon)>=0
such that for every k>=1, every n>=1, and every selected anchor chain,
R_epsilon <= A(epsilon)*k+B(epsilon).                    (U)
```

The constants depend only on epsilon, not on the orbit, starting anchor,
length, depths, gaps or selection. The letter A for the error coefficient is
distinct from the tolls `A_l`. The case `k=0`, if included, is automatic.
There is no H1 premise in U. Rebasings at `c_0` preserve these data, so the
same quantification can be made over all odd positive starting states with
`c_0=0`.

## What the fixed-term source supplies

[[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984), Theorem 2,
page 228, display (14), supplies the fixed-dimension premise]]. Its statement
requires integral coordinates with no vanishing nonempty subsum. For a fixed
dimension and place set it gives a positive constant depending on those data
and epsilon. It does not require primitive coordinates or S-unit coordinates.
Its printed statement and L1452's specialization have been checked; the
source proof and its external input are not rederived here.

In L1452's composed row the coordinates are the positive integers
`3^D m_0` and `3^alpha_l 2^beta_l A_l`, whose sum is X. Here
`D=sum_(l<k)(d_l+o_l)`, `alpha_l=sum_(h>l)(d_h+o_h)`, and
`beta_l=sum_(h<l)(G_h+d_(h+1))`. Positivity excludes vanishing subsums.
The maximum 2-adic norm is 1, while the sum has norm `2^-K`. For
`S={infinity,2,3}` and the source's place subset `{2}`, the product of S-norms
is

```text
(m_0 |m_0|_3) product_l(A_l |A_l|_3) <= m_0 product_l A_l.
```

The largest ordinary coordinate is at most X. Taking logarithms therefore
gives `R_epsilon<=c(k,epsilon)`, uniformly over actual chains for each fixed
k. This checks the source interface while retaining all outside-{2,3}
factors. It gives no linear bound in k. U asks for the existence of a linear
majorant for the actual losses, not for a favorable choice of an arbitrarily
enlarged source constant.

## The sufficient implication checks without an extra supplier

The proof of
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 uses pd exits
to turn U into the whole L527 conclusion]]. The following derivation also
shows that this implication needs no further S-unit input once U is assumed.

Suppose H1 holds for one positive integer. At every sufficiently late pd
anchor `c_i`, its exit clearance `Q_i` is positive. The first future anchor
attaining the maximum score after the exit is exactly the next pd anchor:
an earlier pd anchor would have to attain that same maximum earlier. Hence

```text
Q_i=3d_(i+1)-2G_i>0,  G_i<(3/2)d_(i+1).
```

Choose successive sufficiently late pd anchors as the selected chain. For
`F=sum_(i=1..k)d_i` and `N=e_k-e_0=K`, summing gives `F>(2/5)N`.
Every intervening non-pd run lies in a stretch G; it has not been deleted.
No lower mass assertion at intermediate times is needed.

Put `alpha=log2(3)`. In y=x+1 coordinates, an odd step multiplies y by 3/2
and an even step sends it to `(y+1)/2`. Starting the stretch at zero gives

```text
log2(A_l/2^G_l) <= (alpha-1)o_l <= (alpha-1)G_l.
```

Starting the actual orbit at `y_(c_0)=2^d_0 m_0>=1`, each step increases y
by at most 3/2. Since `c_k-c_0=N-d_k+d_0`, this also gives

```text
log2(X) <= alpha*(N+d_0)+log2(m_0).
```

Substitution in U yields

```text
alpha*F-(alpha-1)N
 <= epsilon*alpha*(N+d_0)+(1+epsilon)log2(m_0)+A(epsilon)k+B(epsilon).
```

Fix `epsilon=1/100` and its two constants. Choose an integer
`s>max(1,100*A(epsilon))`, and fix `c_0` beyond which every pd anchor has
depth at least s and positive clearance. Then `k<=N/s`. Since `3^5<2^8`,
`alpha<8/5`, and the coefficient of N on the left is greater than `1/25`.
The variable part on the right has coefficient less than
`2/125+1/100=13/500`, whereas `1/25=20/500`. The difference is greater
than `7/500`. All remaining terms are fixed because n and `c_0` are fixed.
Letting these recurrent pd exits tend to infinity is a contradiction.

This proves `U => no positive-integer H1 orbit => P`. In fact the single
epsilon `1/100` would suffice. H1 is used only on pd times and their
clearances; all-run tending depth is never assumed. The bounded-index and
certificate suppliers in the other branch of the sketch are unnecessary
for this implication.

## The exact converse question

For fixed epsilon and k define the nonnegative optimal loss

```text
C_epsilon(k)=sup over actual k-chains of max(0,R_epsilon).
```

The published fixed-term premise gives `C_epsilon(k)<infinity` for every
fixed k. Since `k>=1`, the constant B can be absorbed into A. Consequently

```text
U iff for every epsilon>0, sup_(k>=1) C_epsilon(k)/k < infinity.
```

For `epsilon>=1` the loss is already nonpositive, since `X>=2^K` and the
banks and tolls are positive integers. Failure of U is therefore exactly

```text
there is epsilon in (0,1) such that for every H>0
there is an actual chain with R_epsilon>H*k.             (not-U)
```

In particular choose the loss greater than `j(k+1)` for each positive
integer j. The fixed-k result forces the selected lengths `k_j` to tend to
infinity, and `R_epsilon/k_j` tends to infinity. Each chain has its own
actual positive-integer realizer; the statement does not say these
realizers coincide or the chains nest.

The precise missing implication is

```text
unbounded R_epsilon/k on actual finite chains for some epsilon in (0,1)
   => there exists one positive integer n satisfying H1.       (E)
```

Using the integer-slice equivalence above, (E) is the contrapositive needed
for `P => U`. No proof of (E), or actual family refuting U, is supplied by
the inspected material or the arguments below. This is the reason the
comparison cannot be completed; it is not a proof of nonimplication.

## Converse tests and their precise stopping points

**Pointwise recurrence gives no estimate here.** Negating H1 gives the
display (P): one bounded-depth pd subsequence for each integer orbit.
Its depth bound may depend on that integer, its successive visits may be
arbitrarily far apart, and it states no bound for the intervening finite
chain losses. A conversion of this recurrence into the uniform estimate
in U would be an additional theorem. Merely using (P) has not supplied it.

There is a useful elementary estimate that makes the limitation explicit.
A stretch begins with an even step, so its y-map sends zero first to 1/2.
Both subsequent maps preserve `[1/2,infinity)`. Thus

```text
A_l/2^G_l>=1/2,
R_epsilon<=F+k-log2(m_0)-epsilon*log2(X)<=F+k.            (1)
```

Every chain whose selected future depths are at most D consequently has
`R_epsilon<=(D+1)k`. In particular every eventually periodic actual orbit
has an orbit-dependent linear bound, uniformly over its anchor selections.
This does not give common constants for all orbits; even this elementary
argument requires more than the shallow pd subsequence asserted by P.
Conversely, a not-U family must have unbounded average selected depth
`F/k`. That is still a finite-family conclusion, not eventual-always
growth along the pd times of one integer.

**Finite-prefix compactness does not preserve the required domain.** Every
finite parity prefix has positive-integer lifts. A binary diagonal limit
of such prefixes is an itinerary with a 2-adic seed, which need not be a
positive integer. Even bounded starting banks do not fix the starting
state: `n_h=2^h-1` has bank 1 and realizes h initial odd steps, because

```text
T^t(n_h)+1=3^t 2^(h-t)   (0<=t<=h).
```

Its compatible seeds tend 2-adically to -1, rather than to a positive
integer. This example only diagnoses the proposed compactness step; it
is not a not-U witness. An extraction proving (E) must retain one actual
integer and prove H1's eventual-always quantifiers. Even after hypothetically
fixing that integer, estimate (1) supplies only unbounded selected average
depth, not those pd quantifiers.

**Inserting H1 changes the supplier.** If U were replaced by the assertion
that each H1 integer orbit has such constants (allowed to depend on that
orbit but uniform over its chains), P would imply it vacuously. Conversely
the same exit argument would rule out any such orbit, so that changed
assertion is equivalent to P. This is not a converse for full U, which also
quantifies over every other orbit and requires common constants. No ruling
for this restricted formulation is used as a ruling for U.

**The recorded obstructions do not furnish an actual not-U family.**
[[theory/g1_tower/L1454_bounded_increment_cluster_obstruction/_index|L1454
shows bounded fixed-size scores on a positional H1 class]], without an
infinite integer realizer or the source's particular constants.
[[theory/g1_tower/L1455_growing_carry_image_index/_index|L1455's bounded index
does not control the second direction or remove an admissible integer root]].
[[theory/g1_tower/L1456_carry_elimination_height_cost/_index|L1456 bounds
ordinary coefficient costs]], without identifying them with the full
S-adic error. Finally,
[[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457
refutes linear loss for unrestricted positive smooth sums]], which need not
satisfy the common reset clock, word-derived tolls or integer-bank conditions.
None proves (E), falsifies U on its domain, or establishes strictness.

## A reported form on successive pd anchors, and two things it forces

*Report.* The statement and its argument are from a working text. A
second reader judged that both numbered statements below stand as
worded. The argument was derived again for this page, step by step;
that is one reading and not a review, and nothing here has a tier.

**The form.** Keep the chain of anchors `c_0<...<c_k` and the notation
above, with `epsilon=1/100` and logarithms to the base 2. For the
stretch l let `z_l=G_l-o_l` be its number of even steps and
`Q_l=3d_(l+1)-2G_l`, and put

```text
Z=sum_(l<k) z_l,   S=sum_(l<k) Q_l,   delta=1-61*alpha/100,
E_k=R_epsilon-delta*K-(1+2*epsilon)*(alpha-1)*Z-alpha*S/10.
(CL): there is a real C with E_k<=C(k+1) for every n>=1, every k>=1
      and every chain of k+1 successive pd anchors with every Q_l>0.
```

Successive means that no pd anchor lies between two of them. On such
chains the three terms taken from `R_epsilon` are positive, so U gives
(CL). And (CL) gives L527: by the identity below
`E_k>=alpha*S/10+epsilon*alpha*(d_k-d_0)-(1+epsilon)*log2(m_0)`, so on
the chains from one fixed pd anchor `S/k` is bounded; but in the run
of `c_l` the time of depth a has the score 5a above the exit, so it
is pd exactly when `5a>=Q_l`, and under H1 this makes `Q_l` tend to
infinity. The working text has this implication; the second reader
read it and did not review it.

**Statement.**

1. *The least integers of one ramp.* Put `b_i=16+i`, `d_i=b_i^2` and
   `v_i=floor((3b_i-1)/2)`. Write 1 for an odd step and 0 for an even
   one, let `w_i` be 0 followed by `v_i` copies of `1^(b_i) 0`, and
   let `M(k)` be the least odd `m>=1` for which `2^256*m-1` follows
   the word `1^(d_0) w_0 1^(d_1) w_1 ... w_(k-1) 1^(d_k) 0`. If (CL)
   holds with the constant C, then for every `k>=1`,
   `log2(M(k)) >= c*k^2-(600+C)(k+1)/1.01`, where
   `c=(306+91*alpha)/404=1.114434622687...` The same bound holds for
   every odd m that follows the word.
2. *A lower bound for the constant.* Every C of (CL) is at least
   `(489*alpha+591-100*log2(679)-log2(644136294209))/200`, which is
   `1.930456557003...`

**The identity.** Let `D=sum_(l<k)(d_l+o_l)` be the number of odd
steps in `[c_0,c_k)`, and J the sum of `log2((x_t+2)/(x_t+1))` over
the even `x_t` with `c_0<=t<c_k`. In `y=x+1` an odd step is `3y/2` and
an even step is `(y+1)/2`, so `2^K m_k=3^D m_0 2^J`; and counting
steps, `D=K+d_0-d_k-Z` and `5 sum G_l=3K-S`. The toll is the sum,
over the even steps of the stretch at the positions s, of `2^s` times
3 to the number of odd steps after s. Its first term is `3^o_l`, and
the estimate `log2(A_l/2^G_l)<=(alpha-1)o_l` above is
`A_l<=2^z_l 3^o_l`. So `lambda_l=log2(2^z_l 3^o_l/A_l)` lies in
`[0,z_l]`. Substituting,

```text
E_k=alpha*S/10+sum lambda_l+epsilon*((2-alpha)Z-J)
    +epsilon*alpha*(d_k-d_0)-(1+epsilon)*log2(m_0).           (3)
```

Each even `x_t` is at least 2, so `0<=J<=(2-alpha)Z`. Hence, with
`gamma=1+epsilon*(2-alpha)` and
`W=alpha*S/10+gamma*Z+epsilon*alpha*(d_k-d_0)`,

```text
alpha*S/10+epsilon*alpha*(d_k-d_0)-(1+epsilon)*log2(m_0)
   <= E_k <= W-(1+epsilon)*log2(m_0),
```

and the upper bound exceeds `E_k` by
`sum log2(A_l/3^o_l)+epsilon*J`. All of this holds for any chain of
anchors of a positive integer, pd or not.

**The ramp.** In the stretch `w_i`, with `b=b_i`, `p=2^(b+1)` and
`q=3^b`: `G=1+(b+1)v`, `o=bv`, `z=v+1` and
`A=(q^(v+1)-p^(v+1))/(q-p)`. For even b this gives `Q=5b+3` and
`z=3b/2`; for odd b, `Q=4b+2` and `z=(3b+1)/2`. With `k=2h+r`, r in
`{0,1}`, the totals are `S=9h^2+144h+r(83+10h)` and
`Z=3h^2+47h+r(24+3h)`, and `d_k-d_0=k^2+32k`. So `W>=w*k^2` with
`w=153/200+91*alpha/400`. Here `log2(A/3^o)` is at most
`-log2(1-p/q)`, and these add to less than 1 over all `b>=16`; and
`J<1`, because the values of y at the even steps grow by a factor
above 2 from one to the next and the first is `3^256 m_0`. So for
every integer that
follows the word, on the prescribed anchors,

```text
E_k >= w*k^2-1.01*log2(m_0)-2.
```

On this word the prescribed anchors have decreasing scores, since
`Q<5b^2`, and an anchor inside `w_i` has a score at most `3b-2` above
the exit, below Q.

**The future may displace the last anchors.** The prescribed anchors
need not be pd on the orbit of the least integer. Let a positive
integer follow a word through `e_k`, with prescribed anchors whose
scores do not increase, with every anchor between `c_l` and
`c_(l+1)` strictly below `c_(l+1)` in score, and with every
`Q_l>0`. Put
`u_l=alpha*Q_l/10+gamma*z_l` and `mu=4*epsilon*alpha/15`, and let
`A>=0` have `u_l<=mu*d_(l+1)+A` for every l. If the number `E_k` of
the prescribed anchors exceeds `A*k`, then some chain of successive pd
anchors from `c_0`, with `1<=h<=k` hops and positive `Q`, has
`E_h>=E_k-A*k`. Take `c_0=0`. By (3) `E_k` is the sum of the
`ell_l=alpha*Q_l/10+lambda_l+epsilon*((2-alpha)z_l-J_l)`, which lie in
`[0,u_l]`, plus `epsilon*alpha*(d_k-d_0)-(1+epsilon)*log2(m_0)`.

- *The first anchor is pd.* A step multiplies y by at most `3/2`, so
  the score at t is at most `3(d_0+log2(m_0))-beta*t` with
  `beta=5-3*alpha>1/5`. A time that beats `c_0` comes after `e_k`,
  so `log2(m_0)>beta*e_k/3`, and `e_k` is at least the sum of the
  `d_l`, `1<=l<=k`. Since `mu+epsilon*alpha<(1+epsilon)*beta/3`, this
  gives `E_k<=A*k`.
- *If `c_k` is pd*, the prescribed anchors are successive pd anchors.
- *If not*, let `t` be the first time from `e_k` on with the largest
  score F; it is an anchor, of depth `d'`. Let j be the last index
  with the score of `c_j` at least F. Then `c_0,...,c_j,t` are
  successive pd anchors, and the new last `Q` exceeds `Q_j`. With
  `M=d_(j+1)+...+d_k`, comparing t with `c_k` gives
  `d'-d_k>2*d_k/3`, and comparing it with `c_(j+1)` gives
  `d'-d_k>2M/3-d_k`; so `d'-d_k>=4M/15`. The new chain gains
  `epsilon*alpha*(d'-d_k)>=mu*M` and loses at most `mu*M+A*(k-j)`.

On the ramp `u_l<=3b`, `mu>1/250` and `3b-(b+1)^2/250<600`, so
`A=600` serves.
With (CL), `E_k<=600k+C(k+1)` on the prescribed anchors, and the
bound of the ramp gives statement 1.

**The constant.** The orbit of `2^35-1` reaches 1 after 338 steps.
Its first two pd anchors are at the times 0 and 44, with the depths
35 and 12 and the scores 105 and `-52`; the anchors between them, at
36, 39 and 42, have the scores `-69`, `-75` and `-81`. The stretch is
`010010010`, so `K=21`, `Z=6`, `Q=18`, the toll is 679, and
`2^21*644136294209=3^38+679`. From the definition,
`100*E_1=489*alpha+591-100*log2(679)-log2(644136294209)`, and
`E_1<=2C`.

**What it does not give.** Whether (CL) holds, and whether the least
integers of the ramp are as large as statement 1 asks, are both open:
the working text poses the second as its next question. An unbounded
shortfall `(c*k^2-log2(M(k)))/(k+1)` would refute (CL), and with it U.
The witness of statement 2 is an orbit that reaches 1, so it bounds
a constant that is asked of all orbits, and says nothing of one asked
of divergent orbits only. On the cycle `1,2` the first k hops give
`E_k=(1+alpha/10)k`.

**What the second reader checked.** It followed each step, rebuilt
the least integers of the ramp for k up to 24 from the whole word,
and replayed them; it checked the displacement on 8,274 chains of
odd starts below 8192, of which 746 lost their last anchor. It used
a theorem of Evertse only for two side estimates of the working text
that are not restated here. For this page the least integers were
rebuilt for `k=1,2,4,8`, where the floor of `100*E_k` is `-64949`,
`-139403`, `-314564` and `-787621`, and the orbit of `2^35-1` was
followed to 1; the program is not in the repository.

## Controls and remaining standing

For odd multiplier q and offset `c=+1` or `-1`, the appropriate coordinate
is `y=(q-2)x+c`. Its maps are `y -> qy/2` and `y -> (y+c)/2`; the reset is

```text
2^(g+d')m'=q^d m+c(2^g-1).
```

The sign cannot be erased. For `c=-1` the positive-sum and positive-carry
estimates used above are not available as stated. The 3x-1 fixed point
x=1 has y=0 and lies outside the positive-bank chart. Its other cycles,
and all the bounded-depth cycles, do not satisfy H1. For example the
3x-1 cycle `5,7,10` has `(d,m,g)=(2,1,1)` and reset `8=9-1`.
For 5x+1 the additional state filter is `2^d m=1 modulo 3`; the cycle
`1,3,8,4,2` has `(d,m,g)=(2,1,3)` and reset `32=25+7`.

The concentration comparison also depends on q:
`p_q=log_q(q/2)<2/5` is equivalent to `q^3<2^5`. It holds for q=3
and fails for q=5. Thus the multiplier-5 analogue supplies no contradiction
by this comparison. These checks preserve the cyclic controls.

On the actual 3x+1 cycle `1,2`, selecting k successive anchors gives
`K=2k`, `m_0=m_k=1` and all tolls 1. Therefore
`R_epsilon=2(1-epsilon)k`; U needs a per-run coefficient at least
`2(1-epsilon)` when `epsilon<1`. This defeats a term-count-independent
error, while remaining compatible with U's linear error.

The checked conclusion is the sufficient implication. The source supports
fixed term count only. The converse remains open exactly at (E), and no
strictly weaker keystone is confirmed. Proving (E) would establish
equivalence; a genuine actual-chain family with unbounded normalized loss
would refute U. The present failure to obtain either is not an independence
theorem or a counterexample to the target.
