---
name: theory/g1_tower/L696_doubling_ladder_mahler_class/_proof
desc: |
  Proof of L696: doubled-pair schedule membership, exact one-value
  collapse, the retained [4/4] core irrationality route, and the
  widening to every constant gap through L697.
tags: []
sources: []
created: 2026-07-31T23:25:09Z
updated: 2026-07-31T23:25:09Z
---

# theory/g1_tower/L696_doubling_ladder_mahler_class/_proof

[[theory/g1_tower/L696_doubling_ladder_mahler_class/_index|..]]

***

Use the shortcut map `T(x)=(3x+1)/2` at odd `x` and `T(x)=x/2` at
even `x`, with parity recorded before each step.  The proof first treats the
core `W_D=W_{D,1}`, retaining its independently valid `[4/4]` auxiliary
route, and then widens the schedule algebra and membership to `W_{D,g}`.
The general irrationality step is exactly
[[theory/g1_tower/L697_degree_one_mahler_pinch/_index|L697]].  The imported corpus
rows are [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] at tier 1
for the anchor/H1 dictionary and
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] at tier 0 for the seed and
DIV* vocabulary.

## 1. Schedule formulas and membership

Put `d_m=D*2^m`.  The first and second run of pair `m` start at

\[
 p_m=2D(2^m-1)+2m,\qquad p'_m=p_m+d_m+1,
\]

and the next first run starts at `p_(m+1)=p_m+2d_m+2`.  The numbers of ones
strictly before the two starts are

\[
 K_m=2D(2^m-1),\qquad K'_m=K_m+d_m=D(3\cdot2^m-2).
\]

### H1

The L577 anchor score `3a_r-2r` at the two starts is

\[
 s_m=4D-d_m-4m,\qquad t_m=4D-3d_m-4m-2.
\]

Moreover

\[
 s_m-s_{m+1}=d_m+4,\qquad s_{m+1}-t_m=d_m-2.
\]

Thus, once `d_m>2`, the first anchor is a suffix-record anchor, the second is
not, and the largest score after the first anchor is exactly `s_(m+1)`: the
sequence `s` is strictly decreasing (`s_m-s_{m+1}=d_m+4>0`), and
`t_{m'}<s_{m'+1}` for every `m'>=m` once `d_{m'}>2`, so the maximum over all
later anchors is `s_{m+1}`.  At offset `j` in the first run the score is
`s_m-5j`, so L577(B) gives the exact eventual inventory

\[
 p_m+j\text{ is pd}\quad\Longleftrightarrow\quad
 0\le j<d_m\text{ and }5j\le d_m+4.                 \tag{1}
\]

No point in the second run is pd.  Neither intervening zero is pd: at the
first exit the next-first-anchor score exceeds the zero score by `4d_m-4`, and
at the second exit it exceeds it by `6d_m-2`.  Consequently every eventual pd
depth is at least

\[
 d_m-\left\lfloor\frac{d_m+4}{5}\right\rfloor
 \ge \frac{4d_m-4}{5}\longrightarrow\infty .       \tag{2}
\]

This is H1 in the required eventually-always TENDING form, not merely an
unbounded subsequence.  Equivalently, L577(E)'s clearance at the first anchor
is exactly `Q_(p_m)=4d_m-4`, which tends to infinity along all pd anchors.

### Sub-criticality

Write `lambda=log_2(3)`.  The bridge deficit lower proxy on a maximal run is

\[
 \widehat\delta(t,d)=\lfloor O_t\lambda\rfloor-t-d,
 \qquad \delta(t,d)\ge\widehat\delta(t,d).
\]

The exact certificate `3^12>2^19` gives `lambda>19/12`.  At the first and
second starts, respectively,

\[
\begin{aligned}
 \widehat\delta(p_m,d_m)
 &\ge {D2^m\over6}-{7D\over6}-2m-1,\\
 \widehat\delta(p'_m,d_m)
 &\ge {3D2^m\over4}-{7D\over6}-2m-2.
\end{aligned}                                             \tag{3}
\]

Indeed `floor(O lambda)>=floor(19O/12)`, followed by `floor(x)>=x-1`, gives
these displays directly from `K_m` and `K'_m`.  Both lower bounds tend to
`+infinity`.  If an all-one window starts `j` places into one of these runs and
has length `L<=d_m-j`, then `lambda>1` gives

\[
 \lfloor(O+j)\lambda\rfloor-(t+j)-L
 \ge \lfloor O\lambda\rfloor-t-d_m+j.                \tag{4}
\]

Thus (3) applies to every cofinal all-one subwindow, not only the maximal
ones.  Since `delta>=delta_hat`, one has `delta->+infinity`, hence
`limsup(-delta)<infinity` (in fact the limsup is `-infinity`).  This is outside
the super-critical R2 wedge, and N1(3)'s Archimedean floor is eventually
vacuous here.

### DIV* and aperiodicity

The number `Z_N` of zeros before position `N` is `O(log N)`: completing `2m`
zeros already requires at least `2D(2^m-1)` one-positions.  Hence
`O_N=N-Z_N=N-O(log N)` and

\[
 \log_2(3^{O_N}/2^N)=N(\lambda-1)-\lambda Z_N\longrightarrow+\infty.
\]

Therefore `P_N->infinity`, and a fortiori `P_N(1+S_N)->infinity`, which is
`DIV*` in L601's notation.  Finally, the word has infinitely many zeros and
unbounded maximal one-runs.  An eventually periodic binary word with
infinitely many zeros has bounded one-runs, so `W_D` is aperiodic.

The class is not a regrouped fixed-`q` theta ladder.  If `E_i` denotes the
zero term after run `i`, then
`E_(i+1)/E_i=2(2/3)^(d_(i+1))`.  The first relevant exponent pattern is
`D,2D,2D,4D`: two consecutive quotients are equal and the next is different.
Were these quotients `rho*sigma^i`, the equality would force `sigma=1` and
hence the next equality, a contradiction.  Thus the plan's theta-reachability
kill does not fire.  The corpus's own boundary reading concurs:
the `theta_reach_boundary` lead on L527's ladder states (candidate) that the named theta moves
reach exactly the eventually quasi-affine block schedules at one modulus, and
the doubling schedule is not quasi-affine.  Nor is `W_D`'s run sequence an
arithmetic progression, so it is not in
the `tschakaloff_ramp_seed_irrationality` lead's family; and `mahler_sparse_decoupling`
is a different "Mahler" (Z-numbers / Flatto–Lagarias–Pollington) with no
perimeter overlap.

## 2. Exact collapse to one Mahler value

Let `r=2/3`.  For a run starting at `p_i`, with `K_i` earlier ones and length
`d_i`, its contribution to L601's seed series is

\[
 \sum_{h=0}^{d_i-1}2^{p_i+h}3^{-(K_i+h+1)}
 =2^{p_i}3^{-K_i}\bigl(1-r^{d_i}\bigr).              \tag{5}
\]

Because every gap has length one, telescoping (5) over the runs gives

\[
 \nu(W_D)=-1-\sum_{i\ge1}{2^{z_i}\over3^{S_i}},       \tag{6}
\]

where `S_i=sum_(h<=i)d_h` and `z_i=S_i+i-1` is the zero after run `i`.
For the two runs of pair `m`,

\[
 S_{2m+1}=D(3\cdot2^m-2),\qquad
 S_{2m+2}=D(4\cdot2^m-2).                              \tag{7}
\]

Define

\[
 F(x)=\sum_{m\ge0}4^m x^{2^m},\qquad q=r^D.
\]

Substitution of (7) into (6) yields the first exact collapse

\[
 \nu(W_D)=-1-q^{-2}\{F(q^3)+2F(q^4)\}.                \tag{8}
\]

Since `F(x)=x+4F(x^2)`, put

\[
 H(x)=F(x^2)+2F(x^3)
     =\sum_{m\ge0}4^m\bigl(x^{2^{m+1}}+2x^{3\cdot2^m}\bigr).
\]

Then

\[
 H(x)=x^2+2x^3+4H(x^2),                               \tag{9}
\]

and `2F(q^4)=(F(q^2)-q^2)/2`.  Therefore (8) becomes the one-value identity

\[
 \boxed{\displaystyle \nu(W_D)=-\frac12-\frac{H(q)}{2q^2}}. \tag{10}
\]

The apparent two-point problem is thus a single one-variable Mahler value;
the multiplicative relation between the plan's two points is spent exactly.

*Caution on reading (10) termwise.*  `v_2(H(q)) = 2D` exactly, so each of
`-1/2` and `H(q)/(2q^2)` has valuation `-1` and only their sum lies in `Z_2`;
the integral form is `nu = -(q^2 + H(q))·3^{2D}/2^{2D+1}`, with
`v_2(q^2+H(q)) = 2D+1`.  An implementer who divides (10) termwise hits a
spurious divisibility failure; `evidence/main.py` uses the integral form.

## 3. Specialized 2-adic irrationality lemma

> **Lemma.** For every integer `D>=1`, with `q=(2/3)^D`, the 2-adic value
> `H(q)` defined above is irrational.

Set

\[
\begin{aligned}
 B(x)&=5+4x-6x^2-4x^3-8x^4,\\
 A(x)&=5x^2+14x^3+22x^4.
\end{aligned}
\]

Direct formal multiplication gives

\[
 R(x):=B(x)H(x)-A(x)=32x^9+O(x^{10}).                 \tag{11}
\]

This is the explicit `[4/4]` Pade remainder: its coefficients at degrees
`0,...,8` vanish and the degree-9 coefficient is `32`.

Iterating (9), for `q_n=q^{2^n}` and

\[
 U_n=\sum_{j=0}^{n-1}4^j(q^{2\cdot2^j}+2q^{3\cdot2^j}),
\]

gives

\[
 H(q)=U_n+4^nH(q_n)                                    \tag{12}
\]

and hence

\[
 4^nR(q_n)=B(q_n)H(q)-\{B(q_n)U_n+4^nA(q_n)\}.        \tag{13}
\]

Suppose, for contradiction, that the 2-adic value `H(q)=a/b` for integers
`a,b` with `b>0` (only `b != 0` is used: the nonvanishing of `N_n` below
follows from `b != 0` and `R(q_n) != 0` alone).  For `n>=1`, put
`E_n=11*2^(n-1)` and

\[
 N_n=3^{DE_n}\{aB(q_n)-bB(q_n)U_n-b4^nA(q_n)\}.       \tag{14}
\]

This is an integer.  Indeed `B(q_n)` has largest `q`-exponent `4*2^n`,
`U_n` has largest exponent `3*2^(n-1)`, and their product has largest exponent

\[
 4\cdot2^n+3\cdot2^{n-1}=11\cdot2^{n-1}=E_n;
\]

the other two terms require no larger denominator.  This denominator count is
the schedule-decidable height side of the pinch.

Equation (13) says in `Q_2` that

\[
 N_n=b\,3^{DE_n}4^nR(q_n).                             \tag{15}
\]

All coefficients of `R` are integers.  Once `D*2^n>5`, the leading term in
(11) is uniquely of least 2-adic valuation, so `N_n` is nonzero and

\[
 v_2(N_n)=v_2(b)+2n+5+9D2^n.                          \tag{16}
\]

At the ordinary real place, `0<q_n<1`, whence `|B(q_n)|<=27` and
`|A(q_n)|<=41`.  The positive partial sums `U_n` are bounded by the convergent
real series `H_R(q)`.  Thus a constant `C=C(a,b,D)>0`, independent of `n`,
satisfies

\[
 |N_n|\le C\,4^n3^{11D2^{n-1}}.                       \tag{17}
\]

Every nonzero integer obeys `v_2(N)<=log_2|N|`.  Combining (16)--(17) and
cancelling `2n` would bound

\[
 D2^{n-1}\bigl(18-11\log_2 3\bigr)
 \le \log_2 C-v_2(b)-5.                               \tag{18}
\]

But `18-11log_2(3)>0`, with the exact integer certificate

\[
 3^{11}=177147<262144=2^{18}.                          \tag{19}
\]

The left side of (18) tends to infinity, a contradiction.  This proves the
lemma.  Notice that no published Mahler-value theorem is consumed.

By (10), rationality of `nu(W_D)` would imply rationality of `H(q)`.  The lemma
therefore proves `nu(W_D)` irrational.  L601's digit dictionary now gives
infinite binary support and `beta(N)->infinity`.

## 4. Sign-site and wall audit

The `+1` is spent, not merely named.  It creates the inhomogeneous carry terms
whose two pair streams are `x^2` and `2x^3` in (9).  If the odd branch is
mutated to its homogeneous `3x/2` form, the carry recurrence rebuilds as
`C_n=0`, the seed is `0`, and (9) rebuilds as `H(x)=4H(x^2)`; by elementary
descent its only formal solution is zero: `h_k=4h_{k/2}` for even `k` and
`h_k=0` for odd `k`, so every `h_k=0` by induction on `v_2(k)`.  Then the
degree-9 remainder predicate in (11) fails.  This is the exact mutation
control.

The proof does not use N1's empty Archimedean prefix floor: (3)--(4) explicitly
place the class where that floor is vacuous.  Its new input is the exact
nonstationary functional equation (9), which produces a ninth-order 2-adic
remainder at denominator degree `11/2`; the product-formula comparison is the
strict schedule certificate `18>11log_2(3)`.  No class-wide re-anchor size
estimate, measure-to-pointwise upgrade, or residual seed-supply count occurs.

## 5. Remaining audit risks

1. L577's word-level use must be checked against its exact positional
   definition, especially the two zero positions and the finite `d_m<=2`
   prefix.  The proof treats the prefix as finite and gives the eventual exact
   inventory (1).
2. Equation (6)'s terminal telescoping term must tend to zero 2-adically.  Its
   valuation is the next run start, hence tends to infinity.
3. Rational equality is assumed only in `Q_2`; the real bound (17) therefore
   bounds the rational coefficients in (14), not a falsely identified real
   value of the p-adic tail.  This distinction is load-bearing.
4. The denominator exponent in (14) is exactly `11*2^(n-1)`, not the naive
   two-point exponent.  The executable battery independently enumerates every
   exponent contributing to it.


## 6. THEOREM W: the widened class (every constant gap)

> For all integers `D, g >= 1` let
> `W_{D,g} = prod_{m>=0}(1^{D2^m}0^g)(1^{D2^m}0^g)`. Then `W_{D,g}` is
> aperiodic, satisfies positional H1 in L577's TENDING form and L601's DIV*,
> lies strictly in the sub-critical region, and
>
>     nu(W_{D,g}) = -2^{-g} - (1 - 2^{-g})·H_g(q)/q^2 ,   q = (2/3)^D ,
>
> so by [[theory/g1_tower/L697_degree_one_mahler_pinch/_index|L697 (LEMMA P1)]] its seed is irrational and `beta(N) -> infinity`.

**The general-gap seed identity** (the reason the widening exists). For any
`w = 1^{d_1}0^{g_1}1^{d_2}0^{g_2}...` with `p_1 = 0`, telescoping L601's series
with `a_i := 2^{p_i}3^{-K_i}` and `p_{i+1} = z_i + g_i` gives

    nu(w) = -1 - sum_{i>=1}(2^{g_i} - 1)·2^{z_i}·3^{-S_i} .

At `g_i = 1` the factor is `1`, which is why the `g=1` display (6) carries no
gap coefficient. Substituting `S_{2m+1} = D(3·2^m-2)`, `S_{2m+2} = D(4·2^m-2)`,
`z_{2m+1} = S_{2m+1}+2mg`, `z_{2m+2} = S_{2m+2}+(2m+1)g` gives
`nu = -1 - (2^g-1)q^{-2}{F_g(q^3) + 2^g F_g(q^4)}` with
`F_g(x) = sum_m 4^{gm}x^{2^m}`, `F_g(x) = x + 4^g F_g(x^2)`; then
`H_g(x) := F_g(x^2) + 2^g F_g(x^3)` satisfies
`H_g = x^2 + 2^g x^3 + 4^g H_g(x^2)` and the bracket is
`2^{-g}(H_g(q) - q^2)`. `nu in Z_2` because
`1 + (2^g-1)H_g(q)/q^2` has valuation exactly `g`.

**Membership.** The gap passes through the anchor arithmetic verbatim:
`p_{m+1} = p_m + 2d_m + 2g`, so `s_m - s_{m+1} = d_m + 4g` and
`s_{m+1} - t_m = d_m - 2g`. Once `d_m > 2g`:

- eventual pd inventory: `p_m + j` with `5j <= d_m + 4g`;
- clearance at the first anchor: exactly `Q = 4d_m - 4g`;
- minimum pd depth `>= (4d_m - 4g)/5 -> infinity` — H1 in TENDING form;
- from `3^{12} > 2^{19}`,
  `delta_hat(p_m,d_m) >= d_m/6 - 7D/6 - 2mg - 1` and
  `delta_hat(p'_m,d_m) >= 3d_m/4 - 7D/6 - (2m+1)g - 1`, both `-> +infinity`
  because `d_m` is exponential in `m` while `mg` is linear: **sub-critical for
  every fixed `g`**; sub-windows are no worse, by the same
  `floor(a+b) >= floor(a)+floor(b)` step as the `g=1` case;
- zeros number `2mg = O(log N)`, so `P_N -> infinity` and DIV* holds;
- unbounded runs with infinitely many zeros: aperiodic.



## Companion minimality row

The pair-multiplicity classification has been extracted as
[[theory/g1_tower/L698_pair_multiplicity_threshold/_index|L698]].  It is not needed
to prove THEOREM W: it explains why the doubled family is the first geometric
multiplicity on the door's required sub-critical side.  The bridge lead's
THEOREM R2 is relevance context for that companion row, not support consumed
by this proof.
