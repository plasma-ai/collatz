---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/fixed_endpoint_defect_transfer/source_reserve
desc: |
  Completion-normalized inverse mass on nested actual ancestor sets
  has one finite original-source bound. Its surviving source atom,
  exact branch telescope and defect conditioning isolate the missing
  strict renewal charge.
tags: []
sources: []
created: 2026-10-21T16:42:28Z
updated: 2026-10-21T16:42:28Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/fixed_endpoint_defect_transfer/source_reserve

This is the common-tree repair of the
[finite-window transfer](finite_window.md), proved at author standing.
It replaces arbitrary moving-endpoint constants by a finite explicit
source bound. It does not provide the positive defect charge needed by
the [whole-residual sketch](_index.md).

## Completion on a common tail

Start with one positive odd integer `n` satisfying Div and `(F)`.
Passing from an even original seed to its first odd value costs only a
fixed initial power of two. Write

\[
 u_0=n,\qquad
 U(u_j)=\frac{3u_j+1}{2^{a_j}}=u_{j+1},\qquad
 E_j=\sum_{i<j}a_i,\qquad A_j=\frac{3^j}{2^{E_j}}.
 \tag{1}
\]

The actual recurrence gives

\[
 \frac{u_j}{A_j}
 =n\prod_{i<j}\left(1+\frac1{3u_i}\right)\uparrow L<\infty.
 \tag{2}
\]

The product is bounded by `n exp((1/3)sum_i 1/u_i)`.
Every positive odd ancestor `b` that joins this tail also satisfies
Div and `(F)`. Its own completion is finite and strictly exceeds `b`.
If a literal path of `k` odd blocks, total ordinary length `B`, sends
`b` to `u_j`, then taking the normalized limit on the common future gives

\[
 L(u_j)=A_jL=\frac{3^k}{2^B}L(b),\qquad
 \theta(b,j)=\frac{3^k/2^B}{A_j}=\frac L{L(b)}<\frac Lb.
 \tag{3}
\]

No randomness or assumption about other orbits enters this identity.
Div ensures there is at most one path from a specified `b` to `u_j`:
two visits would make the deterministic orbit eventually periodic.

## Fixed-count inverse mass

Let

\[
 \mathcal S_j=\{b\ge1:\ b\text{ odd},\ U^j(b)=u_j\}.
 \tag{4}
\]

These sets are nested and contain `n`; the path from any member is
unique. For `1/2<p<1`, put `r=1-p`, `s=-log_2 r>1`. With `P_p`
as in the finite-window calculation, the actual source path has weight

\[
 W_j=(3p)^j r^{E_j-j}=\Lambda(p)^j A_j^s.
 \tag{5}
\]

If the path from `b` has total length `B`, its weight divided by
`W_j` is exactly `r^(B-E_j)=theta(b,j)^s`. By (3), therefore,

\[
 H_j(s):=\frac{P_p^j\mathbf1(u_j)}{W_j}
 =\sum_{b\in\mathcal S_j}\left(\frac L{L(b)}\right)^s,
 \qquad
 1\le H_j(s)\le H_{j+1}(s)\le L^s Z_s,
 \tag{6}
\]

where `Z_s=sum_(b positive odd)b^(-s)` is finite. For example the
elementary integral bound `Z_s<=1+1/(s-1)` is sufficient. Equation
(6) is a **single original-source bound**, uniform in `j`.
The mass of the actual source is exactly one; it is not a newly
initialized constant at each endpoint.

This proof works in particular for any fixed auxiliary
`1/2<p<log_3(2)`. It does not require the source word to have density
`p`. The exact inverse weights are being used, not the mode comparison
for a fixed-count word slice. It also works for other `p` in `(1/2,1)`, without
extending the supplied subcritical cycle theorem to that range.

The factor `W_j` in (6) cannot be removed. For a minimum-completion
representative every actual inverse join has `theta<=1`, but its actual
path still contributes `W_j`. Along a Div+F source, `A_j->infinity`.
If the supplied strict fixed-endpoint estimate were assumed, it would
only force its moving constants to obey

\[
 C(u_j)\ge W_j3^{-\epsilon j}
 =A_j^s\bigl(\Lambda(p)3^{-\epsilon}\bigr)^j.
 \tag{7}
\]

It does not bound those constants from the original source. In its
subcritical range, writing `beta=log_3 Lambda`, one has
`beta-alpha=s(ln2/p-ln3)/ln3>0`. Thus its strict
`epsilon<alpha(p)` makes the last exponential factor grow.
This is compatible with unrestricted endpoint constants.

## All counts and all times on the same tree

To allow count-changing joins, define

\[
 (Q_s f)(y)=\sum_{a\ge1:\ 3\mid2^a y-1}
       (3/2^a)^s f((2^a y-1)/3),\qquad
 V_s(y)=\sum_{k\ge0}Q_s^k\mathbf1(y).
 \tag{8}
\]

For an endpoint on this divergent tail, every actual ancestor contributes
once. Its path multiplier is at most `y/b`, since every forward odd
step has multiplier `(3/2^a)(1+1/(3b))`. Thus
`V_s(y)<=y^s Z_s<infinity`. This is a positive-integer argument;
no Haar average or proposed strict Green drift is used.

Let `mathcal B_j` be the positive odd integers reaching `u_j` after
any number of odd blocks, including zero. These sets are nested.
The completion-normalized full mass is

\[
 R_j(s):=A_j^{-s}V_s(u_j)
 =\sum_{b\in\mathcal B_j}\left(\frac L{L(b)}\right)^s,
 \qquad
 1\le R_j(s)\le R_{j+1}(s)\le L^s Z_s.
 \tag{9}
\]

In particular, it includes all inefficient joining paths as well as the
actual source. A large mass by itself does not imply that one term has
`theta>1`: arbitrarily many inefficient paths may contribute. The
minimum-completion choice exists because the positive seeds with
completion at most `L` form a nonempty finite set. Its joining seeds
all have `L(b)>=L`, hence `theta<=1`. Reaching a smaller completion
would preserve the entire future H2 condition, because the two orbits
have the identical future after their finite join. Existence of that
join is the missing assertion, not a consequence of (9).

## The exact renewal equation

Before using the all-count mass, its change of weights must be explicit.
One has `P_p=Lambda(p) Q_s`. For a candidate path with `k` odd
blocks, relative to the source's `j` blocks, the original geometric
weight ratio is

\[
 \frac{W_p(\text{candidate})}{W_j}
 =\Lambda(p)^{k-j}\left(\frac L{L(b)}\right)^s.
 \tag{9a}
\]

Thus (9) does **not** bound the undiscounted sum over every geometric
path count. More generally, set
`V_(p,lambda)(y)=sum_(k>=0)lambda^(-k)P_p^k 1(y)`, whenever
finite. For an ancestor define its odd-count offset `delta(b)=k-j`.
It stays the same after extending both paths along their common tail.
The exact normalized identity is

\[
 \frac{V_{p,\lambda}(u_j)}{\lambda^{-j}W_j}
 =\sum_{b\in\mathcal B_j}
     \left(\frac{\Lambda(p)}\lambda\right)^{\delta(b)}
     \left(\frac L{L(b)}\right)^s.
 \tag{9b}
\]

The original-source zeta bound follows at `lambda=Lambda(p)`, where
the count-offset factor is exactly one. If the conditional strict
supplier has exponent `epsilon<alpha(p)`, choose
`epsilon<epsilon'<alpha(p)` and `lambda=3^(epsilon')`.
It then supplies a finite discounted Green sum at every **fixed**
endpoint. But `lambda<Lambda(p)`, by `alpha(p)<beta(p)`, and
(9b) retains the factor `(Lambda(p)/lambda)^delta(b)`.
The estimate `L(b)>b` does not control that factor. A source-uniform
bound for this weighted count-offset sum is a new obligation; it is
not the zeta comparison (9).

This was the count-changing repair of the original comparison. Paying
the offsets by choosing `lambda=Lambda(p)` produces the honest finite
reserve, but spends the strict exponent being sought. Keeping a strict
discount retains a source-conditioned occupation problem for the new
incoming branches. The full H2 cone constrains the source's future
depths; it supplies no estimate here for the preceding odd-count offsets
of those branches. Neither an unconditioned average nor the arbitrary
fixed-root constants pays them.

The renewal calculation below deliberately uses `Q_s` and the finite
reserve (9), not an unpaid strict-discount replacement.

At `y=u_(j+1)`, isolate the actual preceding branch `u_j` in (8).
Put `h_j=(3/2^(a_j))^s` and let `B_j` denote the sum of all the
other incoming branch masses. Then

\[
 V_s(u_{j+1})=h_jV_s(u_j)+1+B_j,
 \qquad
 R_{j+1}-R_j=A_{j+1}^{-s}(1+B_j)>0.
 \tag{10}
\]

The new terms are exactly the new ancestors
`mathcal B_(j+1) minus mathcal B_j`. Determinism and the absence of
cycles ensure that two different incoming branches cannot count the same
ancestor. Equation (9) pays the complete infinite sums in (10).

The normalized reverse probability of choosing the actual branch is

\[
 \kappa_j=\frac{h_jV_s(u_j)}{V_s(u_{j+1})}
          =\frac{R_j}{R_{j+1}}.
 \tag{11}
\]

Consequently

\[
 \prod_{j<J}\kappa_j=\frac{R_0}{R_J}
       \ge\frac{R_0}{L^sZ_s}>0,\qquad
 \sum_{j\ge0}-\log\kappa_j=\log\frac{R_\infty}{R_0}<\infty.
 \tag{12}
\]

This is a pathwise identity, with no independence assumption. It also
shows `kappa_j->1`. Grouping into selected certificate intervals and
the idle intervals between them leaves the same finite logarithmic
telescope. Mapping ordinary-time cuts to the count of completed odd
steps does not change this conclusion; repeated odd indices add zero.

There is a concrete candidate storage, `E_j=L^s Z_s-R_j>=0`.
The requested renewal inequality on this storage would require
`R_(j_next)-R_j >= epsilon-C sum_(interval, odd t)1/x_t`, with the
same source constants throughout. The intervals include idle gaps.
Their reciprocal masses tend to zero under `(F)`, so this would force
an increase at least `epsilon/2` on every sufficiently late interval.
Using `log(L^s Z_s/R_j)` as storage gives the corresponding necessary
positive logarithmic increment. Thus a summable reciprocal allowance
does not repair the strictness gap for either constructed storage.

The attempted strict renewal law would assert, for the selected cuts,
`log(R_(j_next)/R_j)>=epsilon>0`, or a fixed positive increase of
`R`. That would contradict (9)--(12), so it would exclude the
hypothetical source. Nothing in the transfer proves this inequality.
The always-available empty-path term costs `A_(j+1)^(-s)`, which
is summable under `(F)`: by (2), `A_j^(-s)<=L^s/u_j^s`.
An integer event count is not a lower bound for that mass.

## A genuine new-ancestor construction, with its price

One can supply a new synchronized ancestor at every odd step, but the
guaranteed price illustrates the missing uniformity. Take the actual
ordinary prefix to `u_j`, of length `E_j`, count `j` and carry
`C_j`. Append `h` zero symbols while keeping the endpoint `u_j`.
The predecessor is

\[
 b_{j,h}=\frac{2^{E_j+h}u_j-C_j}{3^j}.
 \tag{13}
\]

For `j>=1`, `3` does not divide `u_j`. Subtracting the original
endpoint equation shows that (13) is integral exactly when
`2^h=1 mod 3^j`. The least positive such `h` is
`h_j=2*3^(j-1)`: induction in `(1+3)^k-1`, or the elementary
valuation `v_3(4^k-1)=1+v_3(k)`, proves the order.

At that `h`, (13) is positive and literal. Its first `j-1` odd
values cannot already have met the corresponding source value, since
its last exponent is `a_(j-1)+h`, not `a_(j-1)`. Thus it lies in
`mathcal S_j minus mathcal S_(j-1)`. Its normalized mass is exactly

\[
 \left(\frac L{L(b_{j,h})}\right)^s=2^{-sh}=r^{2\cdot3^{j-1}},
 \qquad
 \sum_{j\ge1}r^{2\cdot3^{j-1}}
 \le\frac{r^2}{1-r^2}<\infty.
 \tag{14}
\]

This is a fully guarded supply of distinct synchronized ancestors with a
summable charge, independent of H2 or defects. It gives new terms in
`H_j`; it need not give new terms in `R_j`, since an earlier join with
a different odd count has not been excluded. It is not an efficient
join and is not claimed optimal. Improving it requires information
beyond residue-preserving trailing padding. Conversely, adding two even
steps near the original source supplies ancestors already present in
`mathcal S_1`; charging the same ones at every later defect is repeated
use of the initial mass. No census of inverse words changes either fact.

## Defect-conditioned kernels

At an actual endpoint, the real remainder is a function of its **future**
parity word:
`e_t=sum_(i>=0)2^(k_i)/3^(i+1)`, where `k_i` are its future odd
positions. Every ancestor joining that endpoint has this same future.
Hence a defect mark on or after the endpoint is common to every incoming
path; conditioning on it does not split the inverse measure at all.

A mark on a past window is different. One may propagate a specified
terminal remainder backward along each literal path using
`e_i=(2e_(i+1)+w_i)/3^w_i`, then round and test the path's defects.
This defines an honest path-dependent mark `M(b)` when the remainder
is known. Its normalized mass is

\[
 R_j^M=\sum_{b\in\mathcal B_j}
       (L/L(b))^s M(b),\qquad 0\le M(b)\le1.
 \tag{15}
\]

If the imposed marks are exactly the actual source's observed successful
defect windows, then `M(n)=1`. Any intersection of such marks still
has mass at least one. Equivalently the source's conditional probability
is at least `1/(L^sZ_s)`. For a sequence of marks, use the single finite
measure on `mathcal B_infinity=union_j mathcal B_j` with these same atom
weights. Define each path event on that space, assigning zero when the
path does not have the required marked window. Every imposed event still
contains `n`. The chain rule for their successive conditional retention
probabilities therefore has product at least `1/(L^s Z_s)`, with no
endpoint renormalization or independence assumption. A fixed loss per
retained event is the unproved exclusion statement, not an effect of
conditioning.

Removing the old source atom by restricting (15) to first-coalescence
ancestors creates a legitimate disjoint account. It then needs an actual
map from each forced defect to new ancestors, and a lower bound for their
total `(L/L(b))^s`. A bound `L(b)<=D L` with fixed `D` on one new
ancestor at each selected event would suffice: each contributes at least
`D^(-s)`, and in fact all such integer sources lie below `D L`.
Neither the rounding recurrence nor the H2 future cone constructs those
ancestors. The generic construction (13) has `D=2^(h_j)` and fails
this quantitative requirement.

## Post-mortem and exact remaining scope

Reanchoring succeeds at the requested constant problem: (6) and (9) use
one original completion, with all endpoints and all intervening time
included. It fails to give strictness because that normalization retains
the actual path weight and a persistent source atom. The attempted
defect-conditioned repair preserves that atom; using the rounded endpoint
instead fails the literal support condition on the finite-window page.
New-ancestor injection is the remaining substantive requirement. Its
uniform form would exclude the full residual and is not supplied by the
fixed-endpoint strict premise.

Thus the tested mechanism provides neither an unsummable charge nor a
strictly more efficient actual positive word. This conclusion is about
the attempted inference, not a refutation of the desired supplier on
positive residual sources. The formal controls cannot refute that
supplier. A fresh attack needs a source-sensitive construction that
creates the new mass, or a different mechanism for the no-slack forcing
link; simply changing the weights or conditioning on the same observed
events does not supply it.
