---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/compact_positive_phase
desc: |
  An adaptive compact tent preserves the complete positive-cycle
  consumer and removes wider real windows. Its exact joint prefix
  and suffix formula gives a critical upper bound. A fixed-endpoint
  transfer composes a strict inverse estimate with the consumer.
  That strict estimate remains open; a scalar relaxation fails.
tags: []
sources: []
created: 2026-10-21T09:40:05Z
updated: 2026-10-21T09:40:05Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/compact_positive_phase

***

The target remains all of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526's
positive-cycle exclusion]]. A compact real window removes the tail
obligation of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/localized_coarse_phase|localized
kernel]] while preserving its complete conditional consumer. An actual
upper bound is proved below, but its exponent is too large. All new
arguments have author standing; no cycle exclusion or independent
verification is claimed.

## Compact support at the actual conductor phase

Use the literal carry convention of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced
route]]. Put

\[
 \begin{gathered}
 D=2^A-3^K>0,\quad N=\binom AK,\quad
 \lambda=3^K/2^A,\quad\delta=1-\lambda,\\
 q=3^m,\quad x(w)=S(w)/D,\quad
 r_q(w)=S(w)D^{-1}\bmod q,\\
 \theta_q(w)=\frac{S(w)q^{-1}\bmod D}{D}
           =\frac{x(w)-r_q(w)}q\pmod1,\\
 d_q(w)=\operatorname{dist}(x(w),r_q(w)+q\mathbb Z).
 \end{gathered}                                         \tag{1}
\]

The modular identity follows by writing `qh=1+jD` for
`h=q^(-1) mod D`. It retains the full conductor and literal `+1`
offset. For `0<tau<=1` define the periodic tent

\[
 K_{q,\tau}(t)=q\left(1-\frac{q\|t\|}{\tau}\right)_+,
 \quad
 G_\tau(A,K,m)=\frac1N\sum_w
 K_{q,\tau}(\theta_q(w))\mathbf1_{\{0<x(w)\le A\}}.
 \tag{2}
\]

Thus its summand is `q(1-d_q(w)/tau)_+`. The denominator is the
full word count, including repetitions. Positive tent weight does not
mean closure: `w=11100010` has `A=8,K=4,m=2,D=175,q=9`,
`S=121`, `r_q=1`, and at `tau=1` the value is `1089/175>0`,
although `D` does not divide `S`. This identity control is outside
the narrow density strip below.

Choose the radius explicitly from the whole cell. Set

\[
 t_0=8A\lambda^{m/K}.
 \quad
 \tau(A,K,m)=
 \begin{cases}
 1,&t_0\ge1,\\
 2^{-j},\quad t_0\le2^{-j}<2t_0,&t_0<1.
 \end{cases}                                           \tag{3}
\]

The dyadic value is unique and can be computed using only integers:
when uncapped, take the largest `j>=0` for which
`(8A)^K 3^(Km) 2^(jK)<=2^(Am)`.

The scale remains genuinely coarser than individual conductor atoms.
On `2^A>=2*3^K`, `K/A>=kappa_1` and `m^2<=K`, one has
`K>=2` and `m/K<=1/2`. Since `tau>=lambda^(m/K)`,

\[
 \frac{D\tau}{q}\ge D2^{-Am/K}\ge2^{A/2-1}.           \tag{4}
\]

In the conductor phase coordinate, the support radius therefore
covers exponentially many grid spacings. This is not an atom-count
estimate with a changed name.

The compact tent has an infinite, absolutely convergent Fourier series:

\[
 K_{q,\tau}(t)=\sum_{h\in\mathbb Z}c_h e^{2\pi iht},
 \qquad c_h=\tau\operatorname{sinc}^2(\pi h\tau/q)\ge0,
 \qquad\sum_hc_h=q,                                   \tag{5}
\]

where `sinc(s)=sin(s)/s` for `s!=0` and `sinc(0)=1`. On the
conductor grid the exact coefficient at
`ell mod D` is `sum_(h=ell mod D)c_h`. All aliases must be
included. Formula (5) makes the restricted actual-phase sum a signed
Fourier quantity; taking absolute values supplies only the trivial
bound `q`. Compact real support removes tails at the cost of infinite
Fourier bandwidth, not at the cost of discarding the conductor.

For comparison, pointwise

\[
 K_{q,\tau}(t)\le\frac{\pi^8}{64}J_q(t).               \tag{6}
\]

For `q>=9`, on the tent support `||t||<=1/q` and
`(floor(q/4)+1)||t||<=1/3`. The elementary sine bounds used by
the coarse consumer give `J_q(t)>=64q/pi^8`. For `q=3`,
`J_3=1` and the same domination follows from `pi^8>192`.
Thus the earlier (L-BULK) estimate would imply a compact estimate.
No converse or strictness of this implication is asserted.

## The full cycle consumer, with its finite remainder

Keep the exact finite descent input and constants of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_cycle_consumer|coarse
cycle consumer]]:

\[
 \kappa_1=\frac{\ln2}{\ln3+1/600000},\qquad
 \alpha(p)=1+\frac{p\ln p+(1-p)\ln(1-p)}{p\ln3},
 \qquad \alpha_* =\alpha(\kappa_1)>1/20.
 \tag{7}
\]

The proposed compact estimate is

\[
 G_{\tau(A,K,m)}(A,K,m)\le C A^d q^\epsilon,
 \quad C\ge1,\quad d\ge0,\quad0\le\epsilon<\alpha_* ,
 \tag{T-BULK}
\]

uniformly for `2^A>=2*3^K`, `K/A>=kappa_1` and
`1<=m<=sqrt(K)`, with explicit constants. This estimate is open.

Suppose a nontrivial positive cycle has length `A0`, odd count `K0`,
point `x0`, density `p0` and slope `rho=2^(-d0)<1`. The finite
descent certificate through `200000` gives `p0>=kappa_1`. Use
exactly the decorated words of the consumer:

\[
 R=r^2A_0,\quad(A,K)=(RA_0,RK_0),\quad
 (L,k)=((R-r)A_0,(R-r)K_0),\quad m=rK_0,
 \qquad w=uw_0^r.                                     \tag{8}
\]

At least `binom(L,k)/L` prefixes have `0<x(u)<A`. The exact
composition and residue identities give

\[
 x(w)-x_0=\frac{\rho^r(1-\lambda_u)}{1-\lambda}
                 (x(u)-x_0),\qquad r_q(w)=x_0\pmod q.
 \tag{9}
\]

Once `x0<=A-1` and the full cell is deep,
`|x(w)-x0|<=2A rho^r`. Moreover `lambda^(m/K)=rho^r`.
If (3) is uncapped, (9) therefore gives `d_q(w)<=tau/4`.
If it is capped, the original explicit repetition bound already gives
`|x(w)-x0|<=1/4=tau/4`. The real cut survives too. Each selected
word contributes at least `3q/4`; the unchanged binomial ratio gives

\[
 G_\tau(A,K,m)\ge\frac3{16A}q^{\alpha(p_0)}.            \tag{10}
\]

For clarity, no threshold or original finite cell remains unspecified.
Given the proposed constants, put `v=d+1`,
`g=(alpha_star-epsilon)K0 log2(3)>0`, choose integers `h,j>=1`
with `2^h>=8(x0+A0^2)` and
`2^j>=(pi^8 C/16)A0^(2v)`, and take any integer

\[
 r\ge\max\left\{
 16,\left\lceil16/d_0^2\right\rceil,
 \left\lceil2h/d_0\right\rceil,
 \left\lceil64v^2/g^2\right\rceil,
 \left\lceil4j/g\right\rceil,
 \left\lceil\sqrt{x_0+1}\right\rceil\right\}.           \tag{11}
\]

The consumer proves the required depth and distance bounds with this
choice. Since `3/16>16/pi^8`, (10) is stronger than its lower
bound, and its final logarithmic contradiction applies unchanged.
Thus (T-BULK) would close every nontrivial positive cycle. The finite
minimum check and conditional implication are held at author standing;
they do not prove (T-BULK).

Uniformity in the density is sufficient but not necessary for this
consumer. It also suffices that, for every rational
`p in [kappa_1,pc)`, the same bound holds on cells `K/A=p`
with explicit finite `C(p),d(p)` and `epsilon(p)<alpha(p)`.
In (11) use these constants and
`g=(alpha(p0)-epsilon(p0))K0 log2(3)`. Each hypothetical cycle
has one fixed rational density, and its decorated cells keep that
density. This is only a weaker sufficient interface, not an upper
estimate. In particular a supplier need not lose its possible
density-dependent gain by taking a supremum over all densities first.

## An exact positive joint operator and its proved bound

At the unique cut before the last `m` ones, let the suffix have
length `b`, the prefix length `a=A-b` and weight `k=K-m`. Keep
the original cut weight

\[
 \pi_b=\frac{\binom ak\binom{b-1}{m-1}}N,
 \quad\lambda_v=q/2^b,\quad
 z_v(y)=\frac{2^by-S(v)}q,\quad H_b=\delta\tau/\lambda_v.
 \tag{12}
\]

Every endpoint with nonzero tent weight is a positive integer
`1<=y<=A`, not divisible by three. Its predecessor is an actual
positive odd integer with `T^b(z_v(y))=y`. The signed identity

\[
 x(uv)-y=\frac{\lambda_v}{\delta}\bigl(F_u(y)-z_v(y)\bigr)
 \tag{13}
\]

preserves both dilations and the additive offset. The prefix law is
that of the formal value `F_u(y)`, not the actual trajectory `T^a(y)`.

Let `mu_(a,k)^y` be its uniform law. It has the exact recursion

\[
 \mu_{a,k}^y=\frac{a-k}{a}(F_0)_*\mu_{a-1,k}^y
             +\frac ka(F_1)_*\mu_{a-1,k-1}^y,
 \qquad \mu_{0,0}^y=\delta_y,                          \tag{14}
\]

with impossible fibers omitted. Let `Z_(b,m)(y)` consist of
positive odd integers whose literal length-`b` trajectory ends at
`y` and has exactly `m` odd steps. For `phi_H(e)=(1-|e|/H)_+`,
the entire compact average is

\[
 \begin{aligned}
 G_\tau={}&q\sum_b\frac{\binom ak}N
 \sum_{\substack{1\le y\le A\\3\nmid y}}
 \int\sum_{z\in Z_{b,m}(y)}
 \phi_{H_b}(t-z)
 \mathbf1_{\{y+(\lambda_v/\delta)(t-z)\le A\}}
 \,d\mu_{a,k}^y(t).
 \end{aligned}                                         \tag{15}
\]

On nonzero tent support the lower real bound is automatic. For
`1<=y<A` the upper real bound is automatic too; for `y=A`
it is just `t<=z`. There are no unaccounted wider real windows.
All residues and suffix address restrictions are still in `Z_(b,m)(y)`.

The held result
[[theory/g0_cycles/L906_compact_positive_phase_lattice_bound/_index|L906]]
bounds (15) unconditionally. With `p=K/A`,
`sigma=-log2(1-p)` and
`beta(p)=1+log3(p)+(log2(3)-1)log3(1-p)`, it proves

\[
 \begin{aligned}
 G_\tau&\le(A+1)q^{\beta(p)}
 \left(\frac1p\sum_{y=1}^Ay^\sigma+
       \frac{\delta\tau}{2p-1}\sum_{y=1}^Ay^{\sigma-1}\right)\\
       &\le14A^4q^{\beta(p)},\qquad
 \beta(p)-\alpha(p)=\frac{\sigma\eta}{\ln3}>0,
 \quad\eta=\ln2/p-\ln3.                               \tag{16}
 \end{aligned}
\]

The proof keeps the joint prefix integral until enlarging each actual
predecessor set to positive odd integers. Its exponent is exactly
`log3(Lambda(p))` from
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|the
critical inverse Green bound]]. That algebraic agreement alone does
not transfer estimates between the laws. The fixed-endpoint argument
below supplies a one-way transfer while retaining literal paths.

Even granting the hypothetical linear prefix estimate

\[
 \int\sum_{z\ge1\ {\rm odd}}\phi_{H_b}(t-z)\,
 d\mu_{a,k}^y(t)\le L A^e H_b                         \tag{17}
\]

would only delete the first term of (16), up to a polynomial factor.
Since `tau<=16A exp(-eta*m)`, the resulting exponent would be

\[
 \beta(p)-\eta/\ln3
     =\alpha(p)+(\sigma-1)\eta/\ln3>\alpha(p).
 \tag{18}
\]

Thus ordinary linear prefix regularity followed by this particular
odd-lattice envelope still misses the consumer. This is a limitation
of that composition, not a refutation of all smoothing arguments.

## A decisive failure of the scalar relaxation

One might keep the full exact prefix law and real cutoff but replace
`Z_(b,m)(y)` by all positive odd `z` with
`beta_hat=y-lambda_v*z>=0`. This is false as a sufficient supplier:
[[theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/_index|L907]]
constructs, for every integer `t>=64`,

\[
 b=1000000t,\quad m=630929t,\quad A=b^2,\quad K=bm,
 \qquad p_0=630929/1000000,
\]

in the target domain. In the relaxed sum the single fake return
`z=y=1`, with integer carry `2^b-3^m`, contributes at least

\[
                   \frac3{16A}q^{\alpha(p_0)}.          \tag{19}
\]

The original binomial coefficient, uniform prefix law and real cut all
remain. Since `kappa_1<p0<pc`, (19) defeats every exponent below
`alpha_star`, with an explicit parameter for any proposed constants.
The suffix is unrealizable: the actual orbit of one returns with
`b=2m`, whereas this construction has `b<2m`. It supplies no
counterexample to the genuine (T-BULK).

The failed attempt therefore has a specific cause. An odd-lattice
majorant loses the restriction that excludes this fake return; keeping
integer affine numerators and the complete prefix distribution does
not recover it. Retrying this same relaxation with better constants or
ordinary linear prefix regularity cannot reach the target.

## A further obligation from actual finite paths

Compact support still detects some transients. Suppose an actual
positive path runs from `z` to `y`, with length `b`, odd count `m`,
`p=m/b>=kappa_1` and slope `rho=3^m/2^b`. Choose an integer

\[
 R\ge\max\{b,\lceil(\max(z,y)+1)/b\rceil\},
 \qquad A=Rb,\quad K=Rm,
 \qquad \rho\le1/(8A).                                \tag{20}
\]

Decorate this fixed suffix with length `(R-1)b`, weight `(R-1)m`
prefixes. Rotation supplies at least the original `1/((R-1)b)`
fraction with fixed point below `A`. Their formal values `F_u(y)`
lie in `(0,A)`, while `z,y<=A-1`, and

\[
 x(uv)-y=\frac\rho{1-\rho^R}(F_u(y)-z),\qquad
 r_q(uv)=y\pmod q.
\]

Their distance is at most `2A rho<=tau/4`, their real cut
survives, and their original suffix probability is at least
`p^m(1-p)^(b-m)/4`. Thus the actual phase, not its relaxation,
satisfies `G_tau>=3q^alpha(p)/(16A)` under (20).
Consequently (T-BULK) would force

\[
 m\le\frac{\ln(16C/3)+(d+1)\ln A}
              {(\alpha_*-\epsilon)\ln3}.              \tag{21}
\]

No infinite actual path family violating (21) is constructed here.
Arbitrary prescribed parity words at exponentially large positive
starts do not suffice: the endpoint cost can make `ln A` linear
in `m`. This is an additional honest obligation of the proposed
upper bound, not a newly commissioned transient-classification target.

## A fixed-endpoint transfer that reaches the cycle consumer

The cycle consumer requires less than a bound on the entire sum in
(2). At a fixed positive integer `y`, define its slice

\[
 E_{\tau,y}=\frac qN\sum_w
 \left(1-\frac{|x(w)-y|}{\tau}\right)_+
 \mathbf1_{\{r_q(w)=y\bmod q\}}
 \mathbf1_{\{0<x(w)\le A\}}.
 \qquad G_\tau=\sum_{y=1}^A E_{\tau,y}.               \tag{22}
\]

All decorated words used in (10) belong to the one slice `y=x0`.
This permits a finite constant depending on that endpoint.

For positive odd `n`, set

\[
 (P_pf)(n)=\sum_{a\ge1:\,3\mid2^a n-1}
  3p(1-p)^{a-1}f((2^a n-1)/3),\qquad f_{p,m}=P_p^m1.
 \tag{23}
\]

The proved
[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_index|L908
transfer]] retains the actual suffix set in (15), bounds each prefix
integral by one, and uses
`binom(A-b,K-m)/N<=(A+1)p^m(1-p)^(b-m)` at `p=K/A`.
If `y=2^e n`, appending `e` even steps turns every such suffix
into a literal `m`-step inverse path to `n`. Its last exponent
in forward order is greater than `e`; its weight differs by exactly
`(1-p)^e`. Consequently, for every `0<tau<=1`,

\[
 \begin{aligned}
 E_{\tau,y}&\le(A+1)(1-p)^{-e}f_{p,m}(n),\\
 f_{p,m}(n)&\le n^{\sigma(p)-\sigma(p_*)}
   \left(\frac{\Lambda(p)}{\Lambda(p_*)}\right)^m
                  f_{p_*,m}(n)\qquad(1/2<p_*\le p<p_c).
 \end{aligned}                                         \tag{24}
\]

Here `sigma(p)=-log2(1-p)` and `Lambda(p)=3p(2/3)^sigma(p)`.
The second inequality compares weights on the same literal path
set. A path of total exponent `B` starts at an integer at least
one, so `2^B n>=3^m`. This lower bound on `B`, and
`(1-p)/(1-p_*)<=1`, give the comparison term by term.

The author-recorded result L902 gives
`f_(p,m)(n)<=Z_sigma n^sigma Lambda(p)^m`, with
`Z_sigma=sum_(z positive odd) z^(-sigma)`.
Thus the first inequality of (24) actually composes with that bound:
`(1-p)^(-e)n^sigma=y^sigma`, and hence
`G_tau<=(A+1)Z_sigma q^beta(p) sum_(y=1)^A y^sigma`.
For `p>=3/5`, one has `5/4<sigma<3/2`, so `Z_sigma<3`
and this is at most `6A^(7/2)q^beta(p)`. The exponent remains
critical. This is a proved transfer of the available bound, not the
strict improvement needed below.

Suppose, still as an unproved input, that a single
`0<=epsilon<alpha_star` and finite constants `C(n)>0` satisfy
`f_(kappa_1,m)(n)<=C(n)3^(epsilon*m)` at every positive odd
root. Put `delta_*=alpha_star-epsilon>0`. Since
`beta(p)-alpha(p)` decreases in `p`, (24) gives

\[
 E_{\tau,y}\le(A+1)C_yq^{\alpha(p)-\delta_*},\qquad
 C_y=(1-\kappa_1)^{-e}
       y^{\sigma(p_c)-\sigma(\kappa_1)}C(n).
 \tag{25}
\]

No growth bound on `C(n)` is required for this slice estimate.
For a hypothetical cycle use the fixed `y=x0`,
`C_phase=max(1,2C_(x0))`, `d=1`, and
`epsilon_phase=alpha(p0)-delta_*`. Then (25) is bounded by
`C_phase A^d q^epsilon_phase`, whereas its single slice has
the full lower bound (10). Formula (11), with `v=2` and
`g=delta_* K0 log2(3)`, gives the explicit contradiction.
The same finite descent input and full finite remainder apply.

Thus a strict geometric inverse estimate at the existing density
fence composes with the actual compact phase consumer. The original
prefix conditioning costs only the polynomial factor in (24); no
further prefix interval estimate is assumed for this implication.
This does not prove (T-BULK), since arbitrary growth of `C_y`
need not permit summing (25) uniformly up to `A`.

The nonlinear inverse criterion uses a free power parameter and has
its own direct cycle consumer. It is not automatically a strict
bound for the particular `P_(kappa_1)` in (23); identifying those
parameters or interpolating without a quantified loss would be an
additional unproved step. Its separate consumer remains available.

## Live sketch and the next discriminating construction

The finite minimum input, adaptive compact consumer, exact joint
formula (15), upper bound (16), scoped failure (19), and fixed-endpoint
transfer (24) are held at author standing. A strict geometric inverse
estimate at `kappa_1` now has a proved composition into the actual
phase consumer. It is sufficient to improve its critical exponent
`beta(kappa_1)` below `alpha_star` at every fixed positive odd root
above 200000, with finite root constants: a hypothetical nontrivial
cycle has such an endpoint. The all-roots formulation in (25) is
stronger than this consumer needs. That strict estimate remains open.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/minimum_floor_excursions|minimum-floor
alternative]] retains only literal suffix paths staying above their
odd endpoint `y`, keeping all selected words in (10). Put
`d_y=ln(1+1/(3y))` and `p_y=ln2/(ln3+d_y)`. A nontrivial
cycle at minimum `y` has density strictly greater than `p_y`.
Consequently a non-strict inverse bound at the root-calibrated exponent
`alpha(p_y)` would give a strict phase bound at that cycle's density,
with the same explicit repetition remainder. The linked proof retains
the original prefix weights and both affine coordinates.

That boundary estimate is unproved. Its attempted closure by a
nondecreasing potential on the finite band
`y<=n<(3y+1)/2` fails on two literal first-return paths for an
unbounded congruence family of roots. The unrestricted return matrix
does retain all addresses, but its required spectral condition is
exactly cycle exclusion on that band. The complete nonmonotone Green
function is finite at the critical rate; its tilted return and
terminal estimates are not established. This attempt supplies a
conditional consumer and a precise failed closure, not a strict gain.

An alternative is a direct gain for the realizable sets
`Z_(b,m)(y)` inside the prefix-selected windows, with the original
coefficients. The critical lengths include
`b` near `m/p`; there `H_b` is of order `A`, so a very narrow
interval approximation alone does not supply the saving.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/proportional_prefix_phase|proportional-prefix
test]] makes this central-scale issue quantitative. A half-density
prefix has a bounded fractional moment, so an actual predecessor in
`[y,A]` contributes a polynomial lower bound when `H_b` is comparable
to `A`. The same holds in central balanced fibers with their original
weights and dilations. Literal strict first entrances have an exponential
upper bound in the marked fixed-length slice, but a possible earlier
visit to `y` leaves an exact return term. The linked consumer uses a
suffix-based radius different from (3); its finite threshold is proved
there. Neither that consumer nor the first-entrance bound supplies the
remaining cycle-excluding estimate.

A construction that retains addresses can evolve them exactly. If
`Q_(b,m)(y)` allows either starting parity, then

\[
 Q_{b,m}(y)=Q_{b-1,m}(2y)\mathbin{\dot\cup}
 Q_{b-1,m-1}((2y-1)/3),                               \tag{26}
\]

where the second term is present only for `y=2 mod 3`, and
`Q_(0,0)(y)={y}` with impossible indices empty. Intersecting with
positive odd integers gives `Z`. The two terms are disjoint because
their penultimate values differ. This address recursion can be paired with
the formal prefix recursion (14); the resulting block estimate must
retain the actual integer addresses across the cut. As a first
necessary test, it must reject the fake `(z,y)=(1,1)` returns of
(19) while retaining the literal `1,2` repetitions. A scalar lattice
closure of that recursion has already failed.

No adequate block or occupation estimate is proved. A strict literal
inverse-address gain at the fixed fence, the root-calibrated floor
estimate, or a joint bound exploiting information lost by (24) would
still require a new arithmetic construction. At the
fence the required saving from the critical factor is greater than
`sigma(kappa_1)*(ln2/kappa_1-ln3)` per odd step in natural logarithms.
For a direct joint bound at density `p`, it is greater than
`sigma(p)*(ln2/p-ln3)`. Mere strictness at finitely many addresses
does not supply either quantified gain. The nonlinear construction's
separate finite-exception consumer remains conditional on its full
branch or occupation bound. L526 and both full phase upper estimates
remain open.
