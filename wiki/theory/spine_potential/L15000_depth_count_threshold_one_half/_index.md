---
name: theory/spine_potential/L15000_depth_count_threshold_one_half
desc: |
  If a slope above 16/7 fails, the odd starts of h bits with a long
  core above the floor tau have upper exponent at least 1 - tau. So an
  exponent below 1 - tau at one tau, below 1/2 at the half floor, gives
  L527. L13529 asks for 21/64 there. The gain comes from the explicit
  first-visit count of L13795. No uniform predecessor count with a
  logarithmic clock gives more by this argument. The exponent proved at
  the half floor is 0.96446, so L527 stays open.
tags: []
sources: []
id: L15000
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and (3x + 1)/2 for odd x. O_t(n) is the number of odd terms among the
  first t terms of the orbit of n, N_t(n) the number of maximal odd
  runs started before t, rho(n) the time of the first repeat, and a
  real a >= 0 is admissible when O_t(n) <= a N_t(n) + Lambda log2(n + 1)
  + B for constants Lambda, B, every n >= 1 and every finite
  t <= rho(n). For odd y, y_0 = y, y_1, ... are the odd terms of its
  orbit, e_i = v_2(3 y_i + 1), G_i the number of k < i with e_k > 1,
  and b the bit length. A core of length j at y is the list of the
  first j odd terms of y, when they are consumed before any repeat and
  j - i > (9/4)(G_(j-1) - G_i) for every 0 <= i < j. For 0 < tau < 1 it
  is above the floor tau when each of its terms is at least
  2^(floor(tau b(y))). D_tau(h) is the number of odd y of h bits that
  have a core above the floor tau of some length j >= 16 h with
  16 G_(j-1) <= 7 j, and d_tau = limsup log2(1 + D_tau(h)) / h: the
  count of L13529. For a real alpha and a real beta >= 0 let
  P(alpha, beta) say that there is a constant D >= 2 such that, for
  every odd v >= 1 prime to 3 and every real X >= D v, at least
  X^alpha / (D v^beta) odd x < X have y_p = v for some
  0 <= p <= D log2 X, with y_0 = x.
  (a) Suppose P(alpha, beta) holds and some real a > 16/7 is not
  admissible. Then d_tau >= alpha - beta tau for every 0 < tau < 1.
  (b) P(1, 1) holds, by L13795. So if some real a > 16/7 is not
  admissible, then d_tau >= 1 - tau for every 0 < tau < 1. Hence if
  d_tau < 1 - tau for one tau in (0, 1), in particular if
  d_(1/2) < 1/2, every a > 16/7 is admissible and L527 holds.
  (c) If P(alpha, beta) holds, then alpha - beta tau <= 1 - tau for
  every 0 < tau < 1. So no input of the form P gives more in (a) than
  (b) does. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13523, L13529, L13795]
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/spine_potential/L15000_depth_count_threshold_one_half

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L15000_depth_count_threshold_one_half/_proof|_proof]]: The lists that a failing slope gives at high heads, a side branch that
no small integer reaches, the predecessors of a root and the root moved
down to a least term, the count with a general predecessor input, the
input of L13795, and a double count that bounds every such input.

[[theory/spine_potential/L15000_depth_count_threshold_one_half/evidence/_index|evidence/]]: Exact checks of steps of the proof: the constants, the exponent of the
count at explicit sizes, the side branch, the shortened starts, the
construction on planted lists whose surplus is just enough, and the
number of targets in the double count. The claim is asymptotic and
no instance of it is tested.

***

**A slope above 16/7 that fails gives at least
$2^{(1-\tau-o(1))h}$ odd starts of $h$ bits with a long core above the
floor $\tau$, along a sequence of $h$; so an exponent below one half at
the half floor gives L527.**

## Statement

The setting and the count are those of
[[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529]].
$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$, on the positive
integers. $O_t(n)$ is the number of odd terms among the first $t$ terms
of the orbit of $n$, $N_t(n)$ the number of maximal odd runs started
before $t$, and $\rho(n)$ the time of the first repeat. A real $a\ge0$
is *admissible* when, for some constants $\Lambda,B$,
$$
 O_t(n)\le a\,N_t(n)+\Lambda\log_2(n+1)+B
 \qquad(n\ge1,\ t\le\rho(n)\text{ finite}).
$$
For odd $y$ let $y_0=y,y_1,\ldots$ be the odd terms of its orbit,
$e_i=v_2(3y_i+1)$, $G_i$ the number of $k<i$ with $e_k>1$, and $b(y)$
the bit length.

- A *core* of length $j$ at $y$ is the list of the first $j$ odd terms
  of $y$, when they are consumed before any repeat and
  $j-i>\tfrac94(G_{j-1}-G_i)$ for every $0\le i<j$.
- For $0<\tau<1$ it is *above the floor $\tau$* when each of its terms
  is at least $2^{\lfloor\tau b(y)\rfloor}$.
- $D_\tau(h)$ is the number of odd $y$ of $h$ bits that have a core
  above the floor $\tau$ of some length $j\ge16h$ with
  $16\,G_{j-1}\le7j$, and
  $d_\tau=\limsup_h\log_2(1+D_\tau(h))/h$.

**The input.** For a real $\alpha$ and a real $\beta\ge0$, let
$P(\alpha,\beta)$ say that there is a constant $D\ge2$ such that, for
every odd $v\ge1$ prime to 3 and every real $X\ge Dv$, at least
$X^\alpha/(Dv^\beta)$ odd $x<X$ have $y_p=v$ for some
$0\le p\le D\log_2X$, with $y_0=x$.

**Claim.**

- **(a)** Suppose $P(\alpha,\beta)$ holds and some real $a>16/7$ is not
  admissible. Then $d_\tau\ge\alpha-\beta\tau$ for every $0<\tau<1$.
- **(b)** $P(1,1)$ holds, by
  [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]].
  So if some real $a>16/7$ is not admissible, then
  $d_\tau\ge1-\tau$ for every $0<\tau<1$. Hence if $d_\tau<1-\tau$ for
  one $\tau$ in $(0,1)$, in particular if $d_{1/2}<1/2$, every
  $a>16/7$ is admissible and
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] holds.
- **(c)** If $P(\alpha,\beta)$ holds, then
  $\alpha-\beta\tau\le1-\tau$ for every $0<\tau<1$. So no input of the
  form $P$ gives more in (a) than (b) does.

The proof is on the [proof page](_proof.md).

## What it says

Suppose a slope above $16/7$ fails. Then there are lists of odd
terms whose surplus over the gap penalty is arbitrarily large
compared with the bit length of the head $y$. Each suffix has
positive surplus. Starts that reach $y$ through a side branch
without falling below the required floor inherit the list.
We count predecessors of a single $v$ below $2^H$ with $b(v)$
close to $\tau H$. Shortening some paths and choosing one bit
length cost at most a factor $H^2$. Hence the lower exponent
comes from the predecessor bound at $X=v^{1/\tau}$.

| Input | $(\alpha,\beta)$ | $\alpha-\beta\tau$ | At $\tau=1/2$ |
|---|---|---|---|
| L5432, used in L13529(b) | $(21/32,21/32)$ | $\tfrac{21}{32}(1-\tau)$ | $21/64$ |
| L13522, used in L13529(b) | $(1,25/11)$ | $1-\tfrac{25}{11}\tau$ | $-3/22$ |
| L13795, used here | $(1,1)$ | $1-\tau$ | $1/2$ |

At every $\tau$ the last row is above the other two. At the half floor
the threshold of L13529(b) comes from
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432, whose count has the exponent $21/32$]],
since the term of
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522, whose count loses the power $25/11$ of the target]],
is negative there.

Clause (c) says that no other predecessor count of the form $P$ moves
the threshold: neither better constants nor a shorter clock in L13795
would. For one list the limit does not depend on the form $P$:
[[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528, clause (b)]],
at the single target $y$, says that at most $2^{(1-\tau+o(1))h}$ odd
starts of $h$ bits reach the head $y$ of the list above the floor
$\tau$ within $2^{o(h)}$ odd steps. Starts that reach $y$ later than
that are not covered by it.

## What it does not give

- **L527 is not proved.** The best bound on file at the half floor with
  no hypothesis is $d_{1/2}\le48223/50000=0.96446$. It comes from
  [[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537 (tier 0)]],
  which bounds the number $N(h)$ of odd starts of $h$ bits whose first
  $16h$ odd terms stay at or above $2^{\lfloor h/2\rfloor}$, with a
  constant that is not effective; and $D_{1/2}(h)\le N(h)$. The claim
  asks for less than $0.5$. The distance is $0.46446$; for the threshold
  $21/64$ it is $0.636335$.
- **Smaller exponents on file are conditional, and not small enough.**
  [[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|L13708, clause (b) (tier 0), has $d_{1/2}\le0.958747$ under a local head bound that is not proved]],
  still $0.458747$ above the threshold.
  [[research/g1_tower/mixed_mass_past_bit_length/_index|An unproved estimate at the horizon 3 would give $N(h)$ the exponent $0.94685...$]].
- **The saving is short by a factor of about 14.** L13537 saves
  $0.03554$ of the trivial exponent 1, and $0.5$ is asked for. At a
  general floor, L13529(c) proves $d_\tau\le1-I\tau$ with
  $I=0.0290494...$, against $1-\tau$.
- **No new bound for $D_\tau$.** The claim moves the target and gives
  no estimate of the count.
- **No converse.** An admissible slope says nothing here about
  $D_\tau$.
- **Nothing at the slope $16/7$ itself**, and nothing for
  [[theory/spine_potential/L13530_no_long_core_above_half_floor/_index|L13530, the open statement that $D_{1/2}(h)=0$ for every $h$]].
  By clause (a) of L13529 that statement would give the slope $16/7$
  and L527.
- **Clause (c) is about inputs of the form $P$ only.** It does not say
  that $d_\tau\ge1-\tau$ is the best consequence of a failing slope.

## What was on file and what is new

- **On file.** L13529(b) has the same implication with the lower bound
  $\max(\tfrac{21}{32}(1-\tau),1-\tfrac{25}{11}\tau)$ for $d_\tau$, and
  the construction used here is that of sections 3 to 6 of its proof.
  L13795 has the count of first visits and does not speak of cores.
  L13528(b) and (c) have the exponent $1-\tau$ as the exact exponent of
  the starts that reach one well chosen target above the floor.
- **New here.** The lower bound $1-\tau$ and the threshold $1/2$; the
  form of the argument with a general predecessor input; and the bound
  of clause (c) on every such input.

**The search behind "new".** On 2026-12-24 (UTC) the ledger, the theory
and research pages and the library cards were searched for `d_(1/2)`,
`D_tau`, `1 - tau`, `above the floor tau`, `long core`, `half floor`,
`21/64` and `counted predecessor`, and for every page that cites
L13529, L13795 or L13782. Apart from this claim and the pages that cite
it for the bound, no page gives a larger lower bound for $d_\tau$ from a
failing slope than L13529(b); the L13530 card and
[[research/frontiers|the frontier page, which places this count on the route to L527]]
name $21/64$ as the value of L13529(b) at the half floor. No other page
joins L13795 or L13782 to L13529 except by citing this claim. No
literature search was made.

## Standing

Proved at tier 0. The card's author derived the argument from the cited
claims. No review under
`docs/verification.md` is filed,
and no Lean declaration covers the claim.

**The result rests on an unreviewed count.** Clause (b) is only as good
as L13795, which is at tier 0 with a long proof and no independent
review. If L13795 were withdrawn, clauses (a) and (c) would remain, and
clause (b) would follow from
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782 (tier 0)]],
which gives $P(1,1)$ with a larger constant; the proof page says how.
L13795 takes ideas and comparisons from L13782, so the two do not
stand as independent confirmations.

**Dependency roles.**

- [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795 supplies $P(1,1)$]]:
  the first sentence of its statement, at $e=0$, with the bound on
  Syracuse steps. The prescribed classes, the bound on ordinary steps
  and the count for the target 1 are not used. It enters clause (b)
  only. Tier 0.
- [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523, clause (a), passes from an admissible slope at most $7/3$ to L527]].
  It enters the last sentence of clause (b) only, by its statement.
  Tier 0, with a Lean check of that clause outside the corpus's Lean
  tree.
- [[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529 supplies the count $D_\tau$]]
  in whose terms the claim is stated. The proof page derives the
  construction in full, so no clause of L13529 is a premise. Tier 0.

## How to verify

Read the [proof page](_proof.md). The steps to press are these.

- The heads of the lists can be taken with as many bits as one wants
  (section 2).
- A root that moves down is again a root, and the total clock back to
  $y$ stays below a constant times $b(y)$ that does not depend on the
  number of moves (section 4).
- The constant $K$ depends on $\tau$, $\eta$, $\mu$ and $D$ only. It is
  chosen before the head (section 4).
- The size condition $2^{H-1}\ge Dv$ at every root (section 4).

Then rerun the evidence from the repository root:

    uv run --no-sync python \
      wiki/theory/spine_potential/L15000_depth_count_threshold_one_half/evidence/main.py

It tests steps of the proof and not the claim, which speaks of slopes
that are not known to fail.

## Roadmap

- Towards
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]: prove
  $d_\tau<1-\tau$ at one $\tau$, for instance $d_{1/2}<1/2$. The claim
  concludes L527 from it and does not use L527.
- An independent review of L13795 would remove the main uncertainty.
- L13795 may also serve in place of L13522 in section 2 of the proof of
  [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]],
  whose clauses (b) and (d) rest on L13522. That section takes many
  predecessors, below $2^B$, of a small target $t$, and bounds the odd
  steps that are left once a path has come down to few bits. L13522
  bounds the steps left at every value of a path. L13795 bounds only
  the total, by $\kappa\log_2(x/t)\le\kappa B$ with
  $\kappa=1/(2-\log_23)$. So the bound after the descent would have to
  come from that total minus the typical clock
  $\kappa B+O(\varepsilon B)$ of the descent, display (2) there. The
  substitution is not written out, and nothing here rests on it.
- By clause (c), a better predecessor count of the form $P$ cannot
  raise the threshold above $1-\tau$. Whether starts taken from many
  failing lists can is not settled here.
