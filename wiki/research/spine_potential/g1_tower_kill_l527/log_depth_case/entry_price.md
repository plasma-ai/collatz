---
name: research/spine_potential/g1_tower_kill_l527/log_depth_case/entry_price
title: The entry inequality of a plateau in the log-depth family
desc: |
  A route to the log-depth family of L527 through the entry inequality
  of a plateau: the head that enters exceeds the plateau's own
  multiplier by a surplus. Reports: Theorem A follows from a surplus of
  order M/d^2 at all large depths; at most one cut of a circular
  plateau word is cheap; where that cut sits and the open test it must
  pass; exact and certified data. Why it stops: nothing excludes the
  one cheap cut.
tags: []
sources: []
created: 2026-12-04T01:59:07Z
updated: 2026-12-04T06:52:07Z
---

# The entry inequality of a plateau in the log-depth family

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|..]]

***

**This route compares the head that enters a plateau with the plateau's
own multiplier. Theorem A would follow from a surplus of order
`M_d/d^2` over that multiplier at every large depth. The route stops at
one cut of each circular plateau word, which nothing on file
excludes.**
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The page of the log-depth family has the target, the hop bound, the notation, and what "proved obstruction" and "report" mean here]].

Every statement on this page is a report in that sense, and each one
says what stands behind it. The arguments are restated here so that a
reader can check them. The corpus has not verified them.

## The entry inequality

Fix a depth `d >= 7` and keep `h = alpha d`, `a = floor(h) - 2`,
`D = 3^d` and `A = 2^a` from the family page. Put `C = D - 2^d` and
`M = M_d = 2^(d-6)`. The **depth** of an integer x is the 2-adic
valuation of `x + 1`.

A **plateau word** is `b_0 ... b_(M-1)` with letters 0 and 1. Put
`B_i = b_0 + ... + b_(i-1)`, `S_i = a i + B_i` and `S = S_M`. Block i
is the parity word `1^d 0^(a-d+b_i)`. Put

    Lambda = h M - S = (2 + {h}) M - B_M,        M < Lambda < 3M.

The number `2^Lambda = D^M / 2^S` is the plateau's own multiplier: by
the growth bound (2) below, a head y before the plateau and the head y'
after it satisfy `2^Lambda (y + 1) < y' + 1 < 2^Lambda (y + 2)`.

A positive integer y **enters** the plateau word when its parity word
begins with the M blocks and its head after the last block has depth
exactly `d + 1`. In the word w of the family the head after the plateau
of depth d begins a block of depth `d + 1`. So a head of a positive
integer with the word w, taken at the start of a plateau, enters that
plateau's word. The **entry height** of y is `H = log2(y + 1)`, and its
**entry surplus** is `H - Lambda`. The **entry inequality** with
surplus `sigma` is the statement

    H >= Lambda + sigma.

`H_*` is the entry height of the least positive integer that enters the
word; Lemma 1 below shows that there is one. For a positive integer n
with the word w, `H_d` is the entry height of its head that enters the
plateau of depth d, and `Lambda_d` is the `Lambda` of that plateau's
word.

The hop bound of the family page asks for 3 bits a letter at
infinitely many depths. The entry inequality asks, at every large
depth, for `Lambda`, which is below 3 bits a letter, and a surplus of
smaller order.

## Four facts on one word

**The block law.** Lemma 2.1 of
[[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|the proof of L13507]]
gives `A 2^(b_i) y_(i+1) = D y_i + C` for consecutive heads. With
`Y_i = y_i + 1` it reads

    Y_(i+1) = gamma_i Y_i + tau_i,
    gamma_i = D / (A 2^(b_i)),      tau_i = 1 - 2^(-(a-d+b_i)).

Here `2 < gamma_i < 8` and `0 < tau_i < 1`, because `4A < D < 8A` and
`a - d + b_i >= 1`. Read backwards, the block law is

    D (y_i + 1) = 2^d (1 + 2^(a-d+b_i) y_(i+1)).                      (1)

**Growth.** Take any run of consecutive blocks, of one depth or of
several depths, and let `Gamma` be the product of their multipliers
`gamma`. Then

    Gamma Y_in < Y_out < Gamma (Y_in + 1).                            (2)

Indeed `Y_out / Gamma` is `Y_in` plus the sum, over the blocks, of
`tau` divided by the product of the multipliers up to and including
that block. Each multiplier exceeds 2 and each `tau` is between 0 and
1, so the sum is positive and below `1/2 + 1/4 + ...`.

**Composition.** For a run u of n blocks of depth d, with letters
`b_0 ... b_(n-1)`, put `S(u) = a n + B_n` and

    F(u) = C sum_(j<n) D^(n-1-j) 2^(S_j).

Then `2^(S(u)) y_n = D^n y_0 + F(u)`, by induction on the block law.
The integer `F(u)` depends on u and d only.

**Lemma 1 (the integers that enter a word).** The integers that enter a
plateau word are the positive members of one residue class,

    y = D^(-M) (2^S (2^(d+1) - 1) - F)      modulo 2^(S+d+2),

where F is the `F` of the word. The least nonnegative member `y_*` of
the class is positive. So `d <= H_* < S + d + 2`, and every other
integer that enters the word has entry height above `S + d + 2`.

*Proof.* If y enters the word, composition gives
`2^S y_M = D^M y + F`, and depth exactly `d + 1` means that `y_M` is
`2^(d+1) - 1` modulo `2^(d+2)`. That is the congruence. Conversely let y
be an integer of the class, and define `y_0 = y` and `y_(i+1)` from
`y_i` by the block law, as rational numbers. Then
`y_M = (D^M y + F)/2^S` is an integer, equal to `2^(d+1) - 1` modulo
`2^(d+2)`. Computed forwards from y, each `y_i` has a power of 2 as
denominator. Computed backwards from `y_M` by (1), each `y_i` has a
power of 3 as denominator. So every `y_i` is an integer. In (1) the
factor `1 + 2^(a-d+b_i) y_(i+1)` is odd, so `y_i + 1` has valuation
exactly d for `i < M`. After j odd steps from `y_i` the value plus 1 is
`(3/2)^j (y_i + 1)`. For `j < d` this is even, so the value is odd and
the next step is an odd step. For `j = d` the value is
`D (y_i + 1)/2^d - 1 = 2^(a-d+b_i) y_(i+1)`. The integer `y_(i+1)` is
odd, so exactly `a - d + b_i` even steps follow. So the parity word of y
begins with the M blocks, and `y_M` has depth `d + 1`. If y is
positive, every value is positive. Finally `y_*` is odd, because
`y_* + 1` has valuation d, so it is at least 1. ∎

*Report, not derived here.* The three facts and Lemma 1 are common to
the write-ups behind this page. The second reader of the reduction,
below, read the block law and the growth bound and judged them
correct, also at depth 6. The second reader of the statement on cuts
read all four and judged them correct.

## Theorem A from a surplus of order M/d^2

> **Reduction.** Let a positive integer have the word w, for some choice
> of the letters `b_j`. Then for every depth `d_1 >= 6` there is a depth
> `d >= d_1` with `H_d < Lambda_d + 32 M_d / (d (d + 1))`.

So each of the following three statements would prove Theorem A.

- For each positive integer with a word w of the family, the
  inequality `H_d >= Lambda_d + 32 M_d / (d (d + 1))` holds at every
  large depth. How large may depend on the integer and on the word.
- For every K there is a depth `d(K)` such that, for every
  `d >= d(K)`, the same inequality holds for every positive integer up
  to K whose parity word begins with the blocks of a word w through the
  plateau of depth d, with the head after that plateau of depth
  exactly `d + 1`.
- For every large depth d and every plateau word of depth d, the
  inequality `H_* >= Lambda + 32 M / (d (d + 1))` holds. This gives the
  first statement because `H_* <= H_d`, by Lemma 1.

*Report, not derived here.* A second reader judged that this stands:
Lemma 2 below holds with the constant 16, and the reduction holds with
the surplus `32 M_d / (d (d + 1))`. The statement of the reduction, the
three sufficient statements and Lemma 2 are written here as that
reader's report writes them. It is a report on this page: the corpus
has no claim for it.

Several write-ups derive the reduction from the same recurrence and
the same lemma. The proof below is the one with 16, which three of
them carry. The same reader checked the other derivations. Their
lemmas give `n z_n <= c` for infinitely many n with `c = 24`, 32 and
256, and so `H_d < Lambda_d + 2c M_d / d^2` at infinitely many depths,
with `2c = 48`, 64 and 512. The surplus `32 M_d / (d (d + 1))` is the
least of these. Nothing shows that 16 or 32 is the best constant. The
reader also reported exact checks of the recurrence on an orbit
followed step by step through the plateaus up to depth 20, and checks
of the lemma and of its three steps on six irrational numbers. That
program is not in the repository.

**The normalized height.** Let n be a positive integer with the word w.
Number the blocks of w from 0. Block j has a depth `d_j` and a letter
`b_j`. Let `gamma_j` and `tau_j` be its multiplier and its constant in
the block law at the depth `d_j`, and let `Y_j = y_j + 1`, with `y_j`
the heads of n. The block law and its bounds hold at depth 6 as well,
where the family has its first block. Put

    eta_j = sum_(i>=j) tau_i / (gamma_j gamma_(j+1) ... gamma_i).

Then `0 < eta_j < 1` and `gamma_j eta_j = tau_j + eta_(j+1)`, so

    Y_(j+1) + eta_(j+1) = gamma_j (Y_j + eta_j).

At the block j that begins the plateau of depth d put

    W_d = log2(Y_j + eta_j) / M_d,    mu_d = Lambda_d / M_d,    theta_d = {alpha d}.

The plateau of depth d multiplies `Y + eta` by `2^(Lambda_d)`, and the
next plateau has `2 M_d` blocks. So

    W_(d+1) = (W_d + mu_d) / 2,       1 + theta_d <= mu_d <= 2 + theta_d.    (3)

The bounds on `mu_d` are `0 <= B_M <= M` in the formula for `Lambda`.
Also `log2(Y_j + eta_j) = H_d + log2(1 + eta_j / Y_j)`, and the last
term is positive. With (3) this gives

    2 (W_d - W_(d+1)) = W_d - mu_d > (H_d - Lambda_d) / M_d.                 (4)

**Lemma 2 (rotations).** Let alpha be an irrational real number, and
let `z_n`, for `n >= 1`, be a real sequence that tends to 0. Suppose
that there is an N such that, for every `n >= N`, both
`z_(n+1) <= z_n` and `2 z_(n+1) <= z_n + {n alpha}`. Then for every N'
there is an `n >= N'` with `n z_n < 16`.

Here `{t}` is `t - floor(t)`. Such a sequence is nonnegative from the
index N on, because it is nonincreasing there and tends to 0.

**Proof of the reduction from Lemma 2.** Suppose, against the
reduction, that
`H_d >= Lambda_d + 32 M_d / (d (d + 1))` for every `d >= d_0`. By (4),
`W_d - W_(d+1) > 16 / (d (d + 1))` for those d. So `W_d` decreases. It
is positive, so it has a limit, and `mu_d = 2 W_(d+1) - W_d` has the
same limit. The number alpha is irrational, because no power of 2 is a
power of 3. So `theta_d` comes arbitrarily close to 0 and to 1 at
arbitrarily large d: see (5) below, at the denominators l and r. By the
bounds in (3) the limit is at most 2 and at least 2. Put
`z_d = W_d - 2`. For `d >= d_0`:

- the numbers `z_d` decrease to 0;
- the inequality `2 z_(d+1) <= z_d + theta_d` holds, by (3);
- the bound `z_d > 16/d` holds, because `z_d` is the sum of
  `W_f - W_(f+1)` over `f >= d`, and the sum of `16 / (f (f + 1))` over
  `f >= d` is `16/d`.

The first two are the hypotheses of Lemma 2 with `n = d`. The third
contradicts its conclusion. ∎

**Proof of Lemma 2.** The letters l, r, q, c, k, L, x and v have the
meanings given here in this proof only.

*Continued fractions.* Let `l < q` be the denominators of two
consecutive convergents of alpha that lie below alpha, and let r be
the denominator of the convergent between them, which lies above
alpha. Let `p_l`, `p_r` and `p_q` be the numerators. Then

    q = c r + l   with an integer c >= 1,
    0 < l alpha - p_l < 1/r,    0 < p_r - r alpha < 1/q,    0 < q alpha - p_q < 1/q.    (5)

These are standard facts. The first is the recurrence of the
convergents. The others hold because consecutive convergents lie on
opposite sides of alpha and have determinant 1 or -1, so that each
error `|Q alpha - P|` is below the reciprocal of the next denominator.
There are infinitely many such triples, and `p_q` is prime to q.

*Halving.* Call the use of `2 z_(n+1) <= z_n + {n alpha}` at an index n
a halving at n. Take indices `m <= n_1 < n_2 < ... < n_k` in the range
where the hypotheses hold. Halving at each `n_i`, with z nonincreasing
between them, gives

    z_(n_k + 1) <= 2^(-k) z_m + sum_(i=1..k) 2^(-(k+1-i)) {n_i alpha}.        (6)

If every phase `{n_i alpha}` is at most `phi`, the sum is below `phi`.

*The claim.* Suppose that `n z_n >= 16` for every large n. Take a
triple with l so large that `l >= 8`, that the hypotheses and this
inequality hold from the index l on, and that `z_n <= 1` there. Put
`x = l z_(2l+1)`. Then `x >= 16 l / (2l + 1) >= 15/2`. The three steps
below show

    q z_(2q+1) <= x - log2(16/15).                                          (7)

So passing from each such denominator to the next one lowers
`l z_(2l+1)` by a fixed amount, for ever, while it stays at least
15/2. That is impossible, so the supposition is false.

*Step 1: r is below x l.* Put `k = ceil(2 log2 x)`. At the k indices
`j l` with `3 <= j <= k + 2`, the phase `{j l alpha}` is at most
`j (l alpha - p_l)`, which is below `(k + 2)/r` by (5). Halving at these
indices, from `m = 2l + 1`, gives by (6)

    z_((k+2) l + 1) < 2^(-k) x / l + (k + 2)/r.

The index `(k + 2) l + 1` is at most `(k + 3) l`, so the supposition
gives

    16 <= (k + 3) 2^(-k) x + (k + 3)(k + 2) l / r.

Here `2^(-k) <= x^(-2)` and `k + 3 <= 2 log2 x + 4`. For `x >= 15/2`
the ratio `(2 log2 x + 4)/x` is below 2 and the ratio
`(2 log2 x + 4)^2 / x` is below 14: both decrease on that range, and at
`x = 15/2` the number `2 log2 x + 4` is below 10. So the first term is
below 2 and the second is below `14 x l / r`. Hence `r/l < x`.

*Step 2: from 2l + 1 to q + 1.* At the c indices `q - j r` with
`0 <= j < c`, the phase is at most
`(q alpha - p_q) + j (p_r - r alpha)`, which is below `(j + 1)/q` by
(5). The least of these indices is `l + r`, which is at least `2l + 1`.
Halving at them in increasing order gives by (6), where the index
`q - j r` has the weight `2^(-j-1)`,

    v := q z_(q+1) <= 2^(-c) (q/l) x + sum_(j=0..c-1) 2^(-j-1) (j + 1)
                   <  (1 + r/l) x / 2 + 2  <=  3 x^2 / 4.

The second line uses `q/l = 1 + c r/l`, `2^(-c) <= 1/2`,
`c 2^(-c) <= 1/2` and `sum_(j>=0) (j + 1) 2^(-j-1) = 2`, and then
`r/l < x` and `x >= 4`.

*Step 3: the q indices after q.* Put `L = floor(log2 v)`. The
supposition gives `v >= 16 q / (q + 1) >= 8`, and `z_(q+1) <= 1` gives
`v <= q`. So `3 <= L <= q - 2`. The q numbers
`{(q + 1) alpha + j p_q / q}`, for `0 <= j < q`, are q points of the
circle at spacing `1/q`, so exactly L of them lie in `[0, L/q)`.
Replacing `j p_q / q` by `j alpha` moves a point to the right by
`j (q alpha - p_q) / q`, which is below `1/q`. So at L of the indices n
from `q + 1` to `2q` the phase `{n alpha}` is below `(L + 1)/q`.
Halving at those indices, from `m = q + 1`, gives by (6)

    q z_(2q+1) <= 2^(-L) v + L + 1 <= log2 v + 2 <= log2(3 x^2).

For the middle step, `2^(-L) v = 2^t` with `t = log2 v - L` in
`[0, 1)`, and `2^t <= 1 + t` there. Finally
`log2(3 x^2) <= x - log2(16/15)` is the inequality
`2^(x-2) >= (4/5) x^2`. It holds at `x = 15/2`, where it reads
`32 sqrt 2 > 45`, and for larger x because `2^x / x^2` increases from
`x = 3` on. This proves (7). ∎

### Variants

**A divergent sum.** *Report, not derived here.* A second reader judged
this write-up correct as written, and the second reader of the
reduction read it too. The same write-up is the first report of
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_inequality/_index|the page on the clearance inequality, which has its results on chains of present-dominated anchors and leaves this statement to the pages of the log-depth family]].
Let `eps_d >= 0` with `sum_d eps_d`
divergent. If `H_* >= Lambda + M_d eps_d` for every plateau word of
every large depth d, then no positive integer has the word w. It is
again enough to have the inequality at the heads of each positive
integer whose parity word begins with the blocks of w.

*Argument.* For a positive integer with the word w, `H_d >= H_*` by
Lemma 1, so `Lambda_d <= H_d - M_d eps_d` at large d. The growth bound
(2) over the plateau gives `H_(d+1) < H_d + Lambda_d + 1`. Put
`U_d = H_d / M_d`. Then

    U_(d+1) < (H_d + Lambda_d + 1) / (2 M_d) <= U_d - eps_d / 2 + 1 / (2 M_d).

The numbers `1 / (2 M_d)` have a finite sum and `U_d` is positive, so
`sum_d eps_d` converges. ∎

This form does not use the phases `{alpha d}`. With `eps_d = 1/d` it is
the entry inequality with surplus `M_d / d`. The reduction replaces the
divergent sum by `eps_d = 32 / (d (d + 1))`, whose sum converges.

**Windows of depths.** *Reports, not derived here.* The second reader
of the reduction read these two arguments and restated them, and
reported no fault; that reader's verdict is on the reduction and on
Lemma 2. Both use the recurrence (3) and the bound
`H_d < 3 (M_d - 1) + log2(n + 2)` from (2). Put `z_d = W_d - 2` at
every depth. Both arguments use that a depth at which the entry
inequality with surplus `beta M_d / d` holds has
`z_(d+1) < z_d - beta / (2d)` and `z_d > theta_d - 1`, by (4).

- For every large denominator q of a convergent below alpha, a
  positive integer with the word w fails `H_d >= Lambda_d + M_d / d` at
  some depth d from `q^2` to `q^2 + (ceil(log2 q) + 41) q`. The
  argument finds in each stretch of q depths a phase below `3/q` and a
  phase above `1 - 3/q`, by the points of Step 3.
- For fixed `rho > 1` and `beta > 0` and every large L, a positive
  integer with the word w fails `H_d >= Lambda_d + beta M_d / d` at some
  depth d from L to `rho L`. The argument uses that every long enough
  stretch of depths has a phase near 0 and a phase near 1.

So the entry inequality with surplus `M_d / d` would give Theorem A if
it held only on such windows of depths, for arbitrarily large q or L.
The same with the surplus `32 M_d / (d (d + 1))` on such windows is not
proved.

**Words of half weight.** *Report, not derived here.* The second reader
of the reduction read this argument too and reported no fault. Suppose
that the plateau words of n have `B_M / M_d` tending to 1/2. A binary
de Bruijn word of order `d - 6` has `B_M = M/2` exactly. Then

    liminf (H_d - Lambda_d) / M_d = -kappa,      kappa = sum_(j>=1) 2^(-j) {j alpha},

and `0.4925 < kappa < 0.4926`; that reader's own bounds put kappa
between 0.492513524030 and 0.492513524031. So for such words an
inequality `H_* >= Lambda - (kappa - eps) M` at every large depth,
with one fixed `eps > 0`, would exclude them. The argument: by (2),
`H_d` is the sum of `Lambda_f` over `f < d` up to a bounded error, so

    (H_d - Lambda_d) / M_d = sum_(j>=1) 2^(-j) {(d - j) alpha} - theta_d + o(1).

The number `{(d - j) alpha} - theta_d` is `-{j alpha}`, plus 1 when
`theta_d < {j alpha}`. The added terms are nonnegative, and their sum
tends to 0 along depths where `theta_d` tends to 1. The value `-kappa`
cannot be improved from the recurrence alone: with weights exactly
`M_d / 2` the real numbers
`M_d (3/2 + sum_(j>=1) 2^(-j) {(d - j) alpha})` satisfy the recurrence,
and their surplus is at least `-kappa M_d` at every depth.

### Two limits

*Report, not derived here.* The second reader of the reduction checked
these two examples. Both are short and can be checked from the text.

**The recurrence alone allows any fixed surplus.** Put
`Sigma_d = sum_(f=6..d-1) M_f theta_f`, and give the plateau of depth d
the weight `floor(Sigma_(d+1)) - floor(Sigma_d)`, an integer from 0 to
`M_d`. Then `Lambda_d = 2 M_d + {Sigma_(d+1)} - {Sigma_d}`. For any
constant `c_0 > 1` the real numbers `H'_d = 2 M_d + c_0 + {Sigma_d}`
satisfy `H'_(d+1) = H'_d + Lambda_d`, and
`c_0 - 1 < H'_d - Lambda_d < c_0 + 2`. So the recurrence (3) and the
bounds on the weights are consistent with any fixed surplus at every
depth. These real numbers need not be heights of integers. So no
argument from (3) and the weights alone lowers the surplus of the
reduction to a constant, and (3) excludes nothing by itself: a proof
of an entry inequality must use that the heads are integers.

**The order M/d^2 is the limit of an argument from irrationality.**
Replace alpha by `sqrt 2` in (3), so that `theta_d = {d sqrt 2}`. Then
`theta_d > 1/(3d)`, because `2 d^2 - p^2` is a positive integer for
`p = floor(d sqrt 2)`. Put `u_d = (d - 1) / (4 d (d + 1))` and
`Sigma_d = sum_(f=6..d-1) M_f (theta_f - u_f)`, and take the weights
`floor(Sigma_(d+1)) - floor(Sigma_d)` as before; they are integers from
0 to `M_d` because `0 < theta_d - u_d < 1`. The real numbers
`H'_d = 2 M_d + M_d / (4d) + {Sigma_d}` satisfy
`H'_(d+1) = H'_d + Lambda_d` exactly, because
`2/(d + 1) - 1/d = 4 u_d`. Their surplus is
`M_d / (2 d (d + 1)) + 2 {Sigma_d} - {Sigma_(d+1)}`, which is above
`M_d / (3 d^2)` at every depth from 18 on. So an argument that uses
only the irrationality of alpha and the integer weights cannot give the
reduction with a surplus of smaller order than `M_d / d^2`. The example
has no orbit of T in it. A smaller order for `alpha = log2 3` itself
would need a separate argument.

## At most one cheap cut on a circular word

Fix `d >= 9`. Read a plateau word cyclically: its letters are `b_i`
with i modulo M. Its **cut** at i is the plateau word
`b_i b_(i+1) ... b_(i+M-1)`. All cuts have the same `S` and the same
`Lambda`. Let `H_i` be the entry height of the least positive integer
that enters the cut at i, and let `E_1 <= E_2 <= ... <= E_M` be the
numbers `H_i` in increasing order, with multiplicity. Put
`delta_d = log2(1 + 2^(-d))`. A cut is **cheap** when
`H_i <= 3M + M/d`.

The ceiling `3M + M/d` is chosen for (f) below: by the growth bound,
the head of a positive integer n that enters depth d on the word w has
entry height below `3 (M - 1) + log2(n + 2)`.

For every circular word:

**(a) Two cuts.** Let `1 <= t < M`, let y enter the cut at i and y'
enter the cut at `i + t`, and let V be the last `M - t` letters of the
cut at i. Then the head of y after t blocks and the integer y' differ
by an integer whose 2-adic valuation is exactly `S(V) + d`. Hence

    D^t (max(y, y') + 2) > 2^(S+d),        max(H_i, H_(i+t)) > S + d - h t - delta_d.

**(b) Ranks.** For `2 <= k <= M`,

    D^(floor(M/k)) (2^(E_k) + 1) > 2^(S+d),        E_k > S + d - h floor(M/k) - delta_d.

**(c) One cut.** At most one cut is cheap, and there may be none. For
every `k >= 2`, `E_k > 3M + M/d` and `E_k - Lambda > (h/2 - 6) M`. In
particular `E_2 > (h/2) M - Lambda + d - delta_d`.

**(d) Proper powers.** If the circular word is a word of length `M/c`
repeated `c >= 2` times, no cut is cheap and every cut has
`H_i - Lambda > (h/2 - 6) M`. So every cut satisfies the entry
inequality with surplus `M/d`.

**(e) Longer circular words.** Fix an integer `e >= 0` and put
`q = 2^e`. Let `d >= 9` with `h >= 7 (q + 1)`, and take a circular word
of length `q M`. Read each of its `q M` windows of M consecutive
letters as a plateau word. Then at most q windows have a least entering
integer of entry height at most `3M + M/d`. In particular at most q
windows fail the entry inequality with surplus `M/d`, each with the
`Lambda` of its own window. The condition on the depth is sufficient.
The argument does not give the count without a condition of this kind.

**(f) Orbits that follow the family from depth 6.** Let n be a positive
integer whose parity word begins with the blocks of w through the
plateau of depth d, with the head after that plateau of depth exactly
`d + 1`. If `M/d >= log2(n + 2) - 3`, then the head of n that enters
depth d is the least positive integer that enters its plateau word, and
in that word, read cyclically, the cut at 0 is cheap and no other cut
is. So for a positive integer with the word w this holds at every large
depth.

*Report, not derived here.* A second reader judged this write-up, and
(a) to (f) are the statements as that reader repaired them. The
reader's verdict: (a) and (b) stand for every depth `d >= 9` and every
circular word, and the two independent derivations agree; the one
given below has the loss `delta_d`, the other has 1 in its place.
Three statements needed their conditions written out.

- In (c), "at most one" allows none. At depth 9 the word `0^8` has the
  same least entering integer 122558480203344853438756387350015 at
  every cut. Its entry height is above 106, and the ceiling is below
  25.
- In (e), the count is for windows of length M, at a fixed q, and at
  depths large enough for that q. The spacing that the argument proves
  does not give it otherwise: on a circular word of length `M^2`, a set
  of `M + 1` positions with M gaps of `M - 1` and one gap of M has that
  spacing.
- In (f), the hypothesis is one fixed positive integer that follows
  the family from depth 6. A plateau that an orbit only meets late
  gives no such bound.

The same reader reported an exact check of (a), (b) and (c) on every
circular word at depths 9 and 10, where no cut is cheap. That program
is not in the repository.

*Proof of (a).* Write the cut at i as U V, with U its first t letters.
The cut at `i + t` begins with V. Let `y_j` be the heads of y and
`y'_j` the heads of y'. Composition along V gives

    2^(S(V)) y_M = D^(M-t) y_t + F(V),        2^(S(V)) y'_(M-t) = D^(M-t) y' + F(V).

Subtract: `2^(S(V)) (y_M - y'_(M-t)) = D^(M-t) (y_t - y')`. The integer
`y_M + 1` has valuation exactly `d + 1`. The integer `y'_(M-t)` is a
head of y' inside its plateau, because `1 <= M - t <= M - 1`, so
`y'_(M-t) + 1` has valuation exactly d. So `y_M - y'_(M-t)` has
valuation exactly d. Since D is odd, `y_t - y'` has valuation exactly
`S(V) + d`. It is therefore not 0, and its absolute value is at least
`2^(S(V)+d)`.

Both `y_t + 1` and `y' + 1` are positive and below
`(D^t / 2^(S(U))) (max(y, y') + 2)`: the first by the growth bound (2)
along U, the second because `D^t / 2^(S(U)) > 1`. Two positive numbers
below one bound differ by less than that bound. So
`2^(S(V)+d) < D^t 2^(-S(U)) (max(y, y') + 2)`, and `S(U) + S(V) = S`.
This is the first inequality. For the second, take y and y' least. An
entering integer plus 1 is a multiple of `2^d`, so
`max(y, y') + 2 <= 2^(max(H_i, H_(i+t))) (1 + 2^(-d))`; take
logarithms and use `D = 2^h`. ∎

*Proof of (b).* Take k cuts whose least entering integers have entry
heights at most `E_k`. Their k forward distances along the circle add
up to M, so two of the cuts are at a forward distance
`t <= floor(M/k)`, and `1 <= t <= M - 1`. Apply (a) to their least
entering integers. ∎

*Proof of (c).* M is even, so (b) at `k = 2`, with `S = h M - Lambda`,
gives `E_2 > (h/2) M - Lambda + d - delta_d`. Now `Lambda < 3M` and
`d > delta_d`, so `E_2 > (h/2 - 3) M` and
`E_2 - Lambda > (h/2 - 6) M`. For `d >= 9`, `h/2 > 27/4`, so
`h/2 - 6 > 1/d` and `E_2 > 3M + M/d`. For `k >= 2`, `E_k >= E_2`. ∎

*Proof of (d).* The cuts at i and at `i + M/c` are the same plateau
word, so they have the same least entering integer. The least height
is therefore taken at two cuts, and `E_1 = E_2`. ∎

*Proof of (e).* For a window that begins at i let `S(i)` be its `S`.
Take two windows, at i and at `i + t` with `1 <= t < M`, whose least
entering integers have entry heights at most `3M + M/d`. The proof of
(a) applies, with U the first t letters of the window at i and V its
last `M - t` letters, which are the first `M - t` letters of the window
at `i + t`. It gives `max(H_i, H_(i+t)) > S(i) + d - h t - delta_d`.
Now `S(i) > (h - 3) M`, because `a > h - 3`, and the heights are below
`4M`. So `t > M (1 - 7/h)`. Two windows at a forward distance of M or
more satisfy this too. If `q + 1` windows had such heights, their
forward distances along the circle would each exceed
`M (1 - 7/h)`, which is at least `M q / (q + 1)`, and would add up to
more than `q M`. A window that fails the entry inequality with surplus
`M/d` has `H_i < Lambda + M/d < 3M + M/d`. ∎

*Proof of (f).* The plateaus of depths 6 to `d - 1` have
`1 + 2 + ... + 2^(d-7) = M - 1` blocks, each with a multiplier below 8.
The growth bound (2) along them gives
`H_d < 3 (M - 1) + log2(n + 2)`, which is at most `3M + M/d` under the
condition. By Lemma 1 every integer that enters the plateau word,
other than the least one, has entry height above `S + d + 2`, and
`S >= 12 M` for `d >= 9`. So the head of n is the least entering
integer and the cut at 0 is cheap. By (c) no other cut is. ∎

**What the argument uses and what it leaves.** The depth exactly
`d + 1` at the end is used in (a). If the two heads at the end of V are
only required to have depth at least d, the two integers at the start
of V can be equal, as they are for one orbit read from two of its
heads. The inequalities (b) allow `E_1 = d` with every other `E_k`
near `S + d`. So they give no bound for the least entry height of a
circular word that is not a proper power, and that is the cut a
positive integer with the word w uses. The statement is false for
rational numbers with odd denominators, read with the parity of the
numerator: the second reader's report gives, for every circular word,
one odd denominator with which every cut is entered by a positive
rational number of height below `d + 1`. For a rational number of
denominator Q the difference in (a) is only bounded below by
`2^(S(V)+d) / Q`.

## Where the cheap cut sits

By (f), a positive integer with the word w enters every late plateau
at the one cheap cut of its circular word. The reports of this section
describe that cut. *Reports, not derived here.* No second reader has
read these arguments. The second readers of the reduction and of the
statements on cuts did not read them. The arguments are given in
outline, and each outline says which steps it leaves out.

### A test on runs of r letters

Let `r = 1 + ceil((6M + M/d + 2)/a)`, at depths large enough that
`2r <= M`. For j modulo M let `u_j` be the run of the r letters
`b_j ... b_(j+r-1)` of the circular word. Let `zeta_j` be the least
positive integer whose parity word begins with the r blocks of `u_j`
and whose head after them has depth at least d. As in Lemma 1,

    zeta_j = D^(-r) (-2^(S(u_j)) - F(u_j))      modulo 2^(S(u_j)+d).

Put

    k_j = (A 2^(b_j) zeta_(j+1) - D zeta_j - C) / 2^(S(u_j)+d).

Reported: every `k_j` is an integer, and the cut at i is cheap exactly
when three conditions hold:

1. the integer `zeta_i + 1` is at most `2^(3M + M/d)`;
2. the number `k_j` is 0 for the `M - r` indices j from i to
   `i + M - r - 1` along the circle;
3. the head of `zeta_(i-r)` after its r blocks has depth
   exactly `d + 1`.

In that case `zeta_i` is the least integer that enters the cut at i,
the number `k_(i-r)` is positive and odd, and `k_j` is negative for
some j among the `r - 1` indices after `i - r`. So if the indices j
with `k_j` not 0 do not lie in one stretch of r consecutive positions
of the circle, no cut is cheap. Also, the cut at an index where
`zeta_j` is largest is not cheap.

*Outline.* If the cut at i is cheap, (2) puts every head of its least
entering integer below `2^(6M + M/d + 1)`. A run `u_j` inside the
reading from i ends at a head that is `-1` modulo `2^d`, also when it
ends at the change of depth. So by composition the head at its start is
`zeta_j` modulo `2^(S(u_j)+d)`. That modulus is at least
`2^(a r + d)`, which exceeds the bound on the heads, so the head is
`zeta_j`. Consecutive heads satisfy the block law, which is `k_j = 0`.
This gives conditions 1 and 2, and condition 3 holds for the last run.
Conversely condition 2 takes `zeta_i` through `M - r` blocks to
`zeta_(i-r)`, which follows its r blocks by definition, and condition 3
gives the depth at the end. By condition 1 and Lemma 1 this integer is
the least one.

For the integrality of `k_j`: the head of `zeta_j` after its first
block and the integer `zeta_(j+1)` both follow the `r - 1` letters
after `b_j`, and both end at heads that are `-1` modulo `2^d`. By
composition they agree modulo `2^(S(u_j)-a-b_j+d)`. At `j = i - r` the
first ends at depth `d + 1` and the second at depth d, so that
valuation is exact and `k_j` is odd. The first is below
`2^(6M + M/d + 1)`, so the second is the larger one and `k_j` is
positive. If every `k_j` were nonnegative, `zeta_(j+1) > 2 zeta_j`
would hold all along the circle. For the last statement: in a cheap
reading the numbers `zeta_j` of the runs inside it are consecutive
heads, which increase, and the reading from an index of largest
`zeta_j` contains the run at the next index. The outline leaves out
the proof that `zeta_j` follows its blocks, which is the proof of
Lemma 1, and the comparisons of sizes that use the choice of r.

### The past locates the cut

For a cut put `G = D^M`, `P = 2^S` and `R = G - P`. These are the same
for all cuts of a circular word, and R is odd and prime to 3. With F
the `F` of the cut, let `Delta` be the least nonnegative residue of
`F/P` modulo R. Reported: `F/R` lies strictly between 1 and 2, so
`Delta` is not 0. With `I = floor(P Delta / R) - 1` and
`I' = I + Delta`, the pair `(I, I')` is the pair of positive integers
with `P I' = G I + F` and `I < P`. For the cuts at i and at `i + p`,
with u the run of p letters between them,

    2^(S(u)) Delta_(i+p) = D^p Delta_i      modulo R.                       (8)

Call `Delta_i` the **increment** of the cut at i.

Let n be a positive integer with the word w and d a large depth. Let x
be the head of n that enters depth d and z its head after the plateau.
Then `P z = G x + F` and `x < P`, so `(x, z)` is the pair of the true
cut, and `Delta = z - x` there. The integer `x + 1` has valuation d and
`z + 1` has valuation `d + 1`, so

    v_2(Delta) = d,        Delta < 2^(6M + M/d + 1) < R / D^(M/2).

**Statement.** On every late plateau of a positive integer with the
word w, the true cut is the unique cut whose increment is least among
the M cuts, or it is the cut just after that one. It is the cut just
after exactly when D divides the increment of the true cut. That
happens exactly when the last block of the plateau of depth `d - 1` and
the last block of the plateau of depth d have the same number of even
steps, and the block before the last of the plateau of depth `d - 1`
has an even number of even steps. Among any four consecutive changes
of depth there is one at which the number of even steps of the last
block grows, and there the true cut has the least increment.

*Outline.* Let i be the true cut, and let another cut have an increment
at most `R / D^(M/2)`. Let u be the shorter of the two runs of letters
between the two cuts; it has `p <= M/2` letters. Both sides of (8) are
then positive and at most R. The left side is below R because
`2^(S(u)) < D^p`, and the right side is not R because 3 does not
divide R. So (8) is an equality of integers. If u runs from i to the
other cut, `2^(S(u))` divides `Delta_i`. That is impossible, because
`v_2(Delta_i) = d < a`. If u runs from the other cut to i, `D^p`
divides `Delta_i`. The valuation of `Delta_i` at 3 is below `2d`, by
the next paragraph. So `p = 1`: the other cut is the one just before
i, and D divides `Delta_i`. Conversely, if D divides `Delta_i`, then
(8) gives `Delta_(i-1) = A 2^(b_(i-1)) Delta_i / D`, which is smaller
than `Delta_i`.

For the valuation at 3, let g be the number of even steps of the last
block before z, and g' that of the last block before x. By the block
law the head after a block of depth f with g even steps is `-2^(-g)`
modulo `3^f`. So `2^g Delta = 2^(g-g') - 1` modulo `3^(d-1)`. If g and
g' differ, they differ by at most 2 and `v_3(Delta) <= 1`. If
`g = g'`, then `2^g Delta = 3^(d-1) (3m - m')`, with `2^d m - 1` and
`2^(d-1) m' - 1` the heads that begin the two last blocks. The blocks
before them give `3m - m'` modulo `3^(d-1)`, up to a power of 2, as an
explicit integer between 0 and `3^(d-1)`. So `v_3(Delta) < 2d`. Also 3
divides `3m - m'` exactly when 3 divides m', which is the condition
that the block before the last block of depth `d - 1` has an even
number of even steps. The least
number of even steps of a block of depth d is `a - d`, which grows by
at least 2 over four depths. So over four consecutive changes of depth
the number of even steps of the last block grows at least once. The
outline leaves out the properties of the pair `(I, I')`, the derivation
of (8) from the block law, and the explicit integer in the case
`g = g'`. The write-up reports exact checks of these valuations on
2,304 pairs of consecutive plateaus followed step by step; in 192 of
them D divides the increment. That program is not in the repository.

### Two blocks of the lower depth

Fix `d >= 8`. For each cut of a circular word take the least entry
height among the positive integers that follow the cut, with the head
at the end of depth at least d, and that are reached through two
blocks of depth `d - 1`. Let `E'_1 <= ... <= E'_M` be these heights in
increasing order. Reported: for `2 <= k <= M`,

    D^(floor(M/k)) (2^(E'_k) + 1) > 2^(S+d),

so at most one cut has such an integer of height at most `3M + M/d`.

*Outline.* Take two such cuts at a forward distance
`q <= floor(M/k)`, and write the circular word as V U from the first
cut, with V of q letters. The first integer reaches the start of U
through a block of depth d, the second through a block of depth
`d - 1`. The valuations at 3 of the last subsection show that the two
heads at the start of U differ. Their difference at the end of U is
divisible by `D^(M-q)` and by `2^d`, and it is below
`2^Lambda (2^(E'_k) + 1)` by (2). The write-up reports an exact check
on all 4,158 circular words at depths 8 to 10; that program is not in
the repository. It also reports that if one cut passes this test with
a height at most `3M + M/d` and another cut is cheap, the two integers
lie, at large depth, on one orbit that follows `M + q` blocks of depth
d, where q is the forward distance from the first cut to the second.
On the word w, `q = 0`.

### The jump across a plateau

Let a positive integer follow M blocks of depth d from a head x, then
`2M` blocks of depth `d + 1` from the head z, and then reach a head of
depth `d + 2`. Call `J = z - x` the **jump**. On a positive integer
with the word w it is the increment of the true cut.

**The jump determines the two words.** Reported: J determines the M
letters and the `2M` letters, and then x and z. The comparison is made
in the 2-adic integers. It uses the change to depth `d + 2`, and it
needs neither the blocks before x nor a bound on J. Without that last
change of depth it is false: at arbitrarily large depths there are two
positive integers with different words of depth d and the same jump.

*Outline.* Take two such orbits with the same jump, so that
`x - x' = z - z'`. If the words of depth d first differ after j common
letters, the block law gives `x - x'` the exact valuation `S_j + a`.
The words of depth `d + 1` must then differ too, after some k common
letters, and `z - z'` has the exact valuation `S'_k + a'`, with `S'_k`
and `a'` the same quantities at depth `d + 1`. The two valuations are
equal. Reducing the odd parts modulo `2^d`, where 3 has order
`2^(d-2)`, gives `d (j + 1) = (d + 1)(k + 1)`. If the first difference
of depth d is not at the last letter, the odd parts then disagree
modulo `2^(d+1)`. Two words that differ only in the last letter are
excluded by a comparison of the possible valuations of one more
difference along the `2M` blocks; that is where the head of depth
`d + 2` is used. The last two steps are stated here as the write-up
states them, without their computations.

**The digits of the jump at 3 read the past.** Suppose also that x is
reached by the blocks of the family of depths `d_0 = ceil(3d/4)` to
`d - 1`, after four blocks of depth `d_0 - 1`. Let `N_0` be the number
of odd steps of the blocks of depths `d_0` to `d - 1`, which is the
sum of `f M_f` over those depths. Put `n_V = ceil(N_0 / d)` and
`n_W = M - n_V`. Reported: the residue of J modulo
`3^(N_0 + 4 (d_0 - 1))` determines every letter of the plateaus of
depths `d_0` to `d - 1` and the last `n_V` letters of the plateau of
depth d. The first `n_W` letters are not determined in this way, and
`n_W` is `2M/d + O(2^(3d/4))`.

*Outline.* Read backwards from x and from z. Take two candidates that
share a run of blocks with `N_1` odd steps and differ at the block
before it. Their endpoints differ by an integer whose valuation at 3
is exactly `N_1`. So for a given J the first differences on the two
sides fall at the same power of 3. At such a tie the blocks before the
differing ones bound the further cancellation: the difference of the
two jumps has valuation below `N_1 + 2f` at 3, with f the smaller of
the two depths. This comes from an explicit numerator that is positive
and below `3^(f-1)`, and it uses that 2 has order `2 * 3^(f-1)` modulo
`3^f`. The explicit numerator is not reproduced here.

**The test on the remaining letters.** Write U for the blocks from the
head u that enters depth `d_0` to the head x, W for the first `n_W`
letters of the plateau of depth d, the **bridge**, and V for its last
`n_V` letters. Let v be the head between W and V. For a run X of
blocks, of one depth or of consecutive depths of the family, write its
composition as `Q_X y_out = P_X y_in + F_X`, with `P_X` a power of 3
and `Q_X` a power of 2. Let `xi_X` be the least nonnegative residue of
`-F_X / P_X` modulo `Q_X`, and put `nu_X = (P_X xi_X + F_X) / Q_X`. So
`xi_X` is the least nonnegative integer that the composition of X
takes to an integer, and `nu_X` is that integer.

Let n have the word w, and let d be a large depth with
`H_d < Lambda_d + 32 M_d / (d (d + 1))`; the reduction gives infinitely
many. At such a depth each of u, x and v is below the modulus of the
run that begins there: `u < Q_U`, `x < Q_W` and `v < Q_V`. For x this
is because `log2 Q_W` is at least `a n_W`, which is `(2 alpha - o(1)) M`
and exceeds `3M`. For u and v the moduli have of the order of `d M`
binary digits and the heads have `O(M)`. So

    u = xi_U,      x = nu_U = xi_W,      v = nu_W = xi_V,      z = nu_V.       (9)

By the two reports above, the runs U, W and V, and so every number in
(9), are functions of the one integer J: U and V are read from its
residue at 3, and the plateau word W V from its binary digits.

### The bridge test

> **The bridge test (open).** For every bound K there is a depth `d_1`
> such that, for `d >= d_1`, no runs U, W and V as above, with W V a
> plateau word of depth d, have the four properties:
> `log2(xi_U + 1) < 3 M_(d_0) + log2(K + 2)`; `nu_U = xi_W` and
> `nu_W = xi_V`; the integer `nu_V` has depth exactly `d + 1` and
> follows `2M` blocks of depth `d + 1` to a head of depth `d + 2`; and
> `log2(nu_U + 1) < Lambda + 32 M / (d (d + 1))`, with `Lambda` that of
> the word W V.

Theorem A follows from the bridge test. A positive integer `n <= K`
with the word w gives runs with the four properties at each large
depth where the entry inequality with surplus
`32 M_d / (d (d + 1))` fails. The first property is the growth bound
(2) at the blocks before depth `d_0`. The second and the third are (9)
and the family's word. The fourth is the choice of the depth. The
reduction gives infinitely many such depths.

The corpus has no proof of the bridge test:
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 is open]], and
so is Theorem A on the family page. The test is the finite form of the
target that the write-up poses, which is a failure of one of the two
equalities `nu_U = xi_W` and `nu_W = xi_V`, or an earlier failure, at
the depths where the entry inequality fails. The write-up adds to the
hypotheses that the two readings of J agree on V, which a true orbit
also satisfies.

The write-up says why the test is hard. Every condition is one that a
true orbit passes, so the statements of uniqueness above exclude
nothing by themselves. When the jump fixed by the blocks on the two
sides passes the reading from its binary digits and the four heads
involved have `O(M)` bits, the two equalities hold exactly. And there
are positive integers that pass the reading at every letter, in its
form with real numbers, and still do not return to the required head.
What is missing is an argument that a fixed positive starting integer
forces a larger head at the located cut, or a failure of one equality.

## Reported data

*Report, not derived here.* The figures of this section were computed
by programs that are not in the repository, and the programs were not
rerun. Each row says what was computed and what is required after the
last block. M is `2^(d-6)`.

| Row | What was computed | Required after the last block | Depths | Figures |
| --- | --- | --- | --- | --- |
| a | least value over all words of `floor(H_* - Lambda - M/d)` | a head of depth exactly `d + 1` | 6 to 11 | 11, 21, 37, 84, 167, 398 |
| b | bounds for the floor of the least value over all words of `H_* - Lambda` | the same | 12, 13, 14 | 733 to 951; 582 to 1963; 460 to 4551 |
| c | cheap cuts, over all words | the same | 7 to 14 | none |
| d | circular words of length 512 with two fixed runs of 151 letters and 210 free letters | the same | 15 | no cheap cut |
| e | positive integers that follow the plateaus of depths 12 to 15, and those of depths 12 to 16 | the depths of the family | 15, 16 | `H_d >= Lambda_d + 32 M_d / (d (d + 1))` at depth 15, and at depth 16 |
| f | least positive integer whose parity word begins with the M blocks, over all words | nothing | 7 to 10 | 150399; 444610174207; 14897675099791665001889326591; 727527558566682256120427034437954764554888281288325218911231 |
| g | positive integers y with `y + 2 <= 2^(3M)` whose parity word begins with the M blocks, over all words | nothing | 11, 12, 13 | none |
| h | least number of binary digits of a positive integer whose parity word begins with the first j blocks of w, over all letters | a head of its depth in the family | j = 15, 31, 35 | 162, 362, 420 |
| i | lower bound for `H_* - Lambda - M/d` on one word at each depth | a head of depth exactly `d + 1` | 12, 14 to 19 | 985; 4,623; 9,424; 21,338; 43,592; 96,974; 213,645 |

Notes on the rows.

- Row a. The words that give the least value are `0`, `00`, `0010`,
  `10000000`, `0001010011011010` and
  `01010111000100000000010100000010`. The last two have least periods
  15 and 29. Two computations agree on all six depths. A second
  reader's own enumeration at depths 6 to 10 gave the same five words,
  with figures that agree with these.
- Row b. Each lower end comes from every word of a first run of 52
  letters, and each upper end from one full word. So the least value
  of `H_* - Lambda - M/d` is at least 727, 572 and 442 at these depths.
- Row c. At depth 14 the search joins two halves of 21 letters and
  covers all `2^42` first runs of 42 letters, with the head after them
  of depth 14. It gives a lower bound with 818 binary digits for the
  least integer, against the ceiling `3M + M/d`, which is 786.28...
  there.
- Row d. This is the test on runs of r letters with `r = 150`. The
  numbers `k_0 = -887636` and `k_256 = -12139227` are not 0, each
  depends on its own 151 letters only, and the two positions are 256
  apart. So none of the `2^210` circular words that keep the two runs
  has a cheap cut.
- Row e. There is one certificate for each of the two depths, and each
  was repeated by a second exact program that uses another method. The
  starting integer is not bounded.
- Row h. The counts 15 and 31 end the plateaus of depths 9 and 10, and
  35 is four blocks into depth 11. The letters that give the least
  integers are `010100101001101` for 15 blocks,
  `1000000000100000011111100011111` for 31 blocks, and
  `01000010000011000110001101001000001` for 35 blocks.
- Row i. Each word is built letter by letter: the next letter is the
  one that keeps the least integer, times 2 to the number of ones,
  smaller.

By rows a and b the entry inequality with surplus `M/d` holds, as
reported, for every word at every depth from 6 to 14. So does the one
with surplus `32 M / (d (d + 1))`: at each of these depths that
surplus is below the figure of row a or b for the depth. By row e the
latter inequality holds at depths 15 and 16 at the heads of every
positive integer that follows the plateaus from depth 12 on.

Two more reports come from the computation of rows a and b. The least
surplus found is of order `d M`, far above `M/d`. The write-up states
as a conjecture, from an exact average over translations of the
residue classes, that the least value over all words of
`log2(m 2^(B_M))`, with `2^d m - 1` the least entering integer, is
`(a - log2(5/4)) M + o(M)`, and that the words near that value have a
fifth of their letters equal to 1. It also gives an argument, which no
second reader has read, that a word within a bounded number of bits of
the least value and with a letter 1 has least period at least
`(sqrt(2/alpha) - o(1)) sqrt(M/d)`.

## The same objects on earlier pages

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/_index|An earlier page on the separation of parity cylinders treats the same family with a fixed odd denominator B and numerators of either sign]].
Four comparisons with it.

**The residue class.** Its display (4) at `B = 1` is the class of
Lemma 1: its `F T_b` is the `F` of this page, and its `N_b` is `2^S`.

**The sufficient statements.** Its proposed theorem (3) asks that the
least absolute value in the class of the M blocks exceed
`2^((3 + epsilon) M)` at arbitrarily large depths, for all words. That
is the hop bound with a margin, with nothing required after the last
block. Its weaker alternative divides that least value by `2^(E_k)`,
where `E_k` is the logarithm of the product of the multipliers before
the plateau. By (2), `E_k` is `H_d` up to a bounded error on a true
orbit. The entry inequality compares with the plateau's own multiplier
instead. In that page's notation the reduction says that
`2 E_k - E_(k+M)` is below `32 M / (d (d + 1))` at infinitely many
depths. That page has neither the reduction, nor the recurrence (3),
nor Lemma 2.

**The minima.**
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/finite_results|Its table of exact minima at M = 2, 4, 8 and 16]]
gives the least absolute value, over all words, of a numerator of
either sign whose parity word begins with the M blocks, for each of
`B = 1, 3, 5, 7`. Nothing is required after the last block, and that
page notes that none of its minimizers has depth `d + 1` there. Row a
differs in three ways. It takes positive integers only. It requires a
head of depth exactly `d + 1` after the last block, the condition that
the earlier page calls the next-depth refinement and keeps in its data
file. And it minimizes the surplus over `Lambda`, not the integer. Row
f has the condition of that table, for positive integers: the floors
of the logarithms of its four integers are 17, 38, 93 and 198, against
16, 37, 90 and 198 in the rows `B = 1` of that table.

**The search below a height.**
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/height_search|Its search below a height, whose evidence is in the repository]],
finds no integer of absolute value at most `2^(floor(25M/8))` whose
parity word begins with the M blocks of any word, for M from 2 to 128.
From depth 9 on, `3M + M/d` is below `floor(25M/8)`. So that search
already gives row c at depths 9 to 13. It does not give the other
rows.

A search of the pages of that folder for the words circular, cyclic,
rotation, cut and jump found no comparison of the rotations of one
plateau word, and no statement on the difference of the two heads at
the ends of a plateau. The statements on cuts and the descriptions of
the cheap cut are not there in another notation.

## Where the route stops

The reduction lowers the surplus that is needed, and it proves no
entry inequality. The plateau's own multiplier `Lambda`, of order M,
still has to be matched for every word.
[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|L13514 (a) bounds the entry height of every word from below by about a^2 bits]],
which is far below `Lambda` at large depths. The statement on cuts
leaves one cut of each circular word, and by (f) that cut is the one a
positive integer with the word w uses. The descriptions of that cut
are conditions that a true orbit satisfies. **Why it stops:** nothing
shows that a fixed positive starting integer forces a larger head, or
a failure of the bridge test, at the one cheap cut.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/boundary_sequence_control|A control shows what a proof may not rest on: one sequence of positive boundary integers that starts on a true orbit, has true blocks on both sides of every change of depth and passes the tests at the ends, with entry height below `Lambda + 32 M/(d (d + 1))` at every large depth; a second reader judged that it stands]].

What would reopen it: a proof of the bridge test, or a proof of the
entry inequality with surplus `32 M / (d (d + 1))` at the cheap cut of
every circular word of every large depth.
