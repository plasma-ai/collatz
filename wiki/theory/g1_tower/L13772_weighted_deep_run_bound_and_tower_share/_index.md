---
name: theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share
desc: |
  Conditional on Evertse (1984), Theorem 2. On every positive orbit of
  the shortcut map the odd runs of depth d >= D and d >= eta h, h the
  height at the start, carry at most (p + zeta) O_t + B b(n) odd steps,
  p = 1 - log_3 2. So on a tower, the orbit L527 excludes, the pd runs
  with D <= d < eta h carry a share above 1/40 of the time along pd
  exits. A uniform bound t/40 + B b(n) on that mass would give L527,
  and it implies a linear floor: it is not easier. Moves no kill.
tags: []
sources:
  - "Jan-Hendrik Evertse, On sums of S-units and linear recurrences, Compositio Mathematica 53 (1984), no. 2, 225-244, Theorem 2, p. 228 (library/evertse_1984_sums_of_s_units/theorem_2; all three clauses)."
id: L13772
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and (3x + 1)/2 for odd x. For n >= 1 put x_t = T^t(n); O_t(n) and
  E_t(n) are the numbers of odd and of even terms among
  x_0, ..., x_(t-1), and b(n) is the bit length of n. theta = log2 3 and
  p = 1 - 1/theta = 1 - log_3 2, so that 0.36907 < p < 0.36908. A run is
  a maximal block of consecutive times t with x_t odd. It has a start c,
  a depth d = v_2(x_c + 1) >= 1, which is its length, a height
  h = log2(x_c + 1) and an exit e = c + d, and it is completed by t when
  e <= t. The score at time t is s_t = 3 v_2(x_t + 1) - 2t. A time c is
  present-dominated (pd) when s_c >= s_u for every u >= c, and a pd run
  is a run whose start is pd. H1(n) is: for every V there is K such that
  every pd time k >= K has v_2(x_k + 1) > V. L527 is the statement that
  no n whose orbit tends to infinity has H1(n).
  (1) Conditional on Theorem 2 of Evertse (1984), read with a positive
  constant: for every 0 < eta < 1 and zeta > 0 there are D >= 1 and B
  such that, for every n >= 1 and every t >= 0, the sum of d over the
  runs completed by t with d >= D and d >= eta h is at most
  (p + zeta) O_t(n) + B b(n). D and B depend on eta and zeta only, and
  they are not computed.
  (2) Conditional on the same theorem: if H1(n) holds, then the orbit of
  n has infinitely many pd runs, and for every D >= 1 and 0 < eta < 1
  the lower limit, as e' runs through the exits of the pd runs, of
  (1/e') times the sum of d over the pd runs completed by e' with
  D <= d < eta h is at least 1/theta - 3/5, which exceeds 1/40.
  (3) Let tau(n) be the first time at which the orbit of n repeats a
  value, infinite if it never does, and let (U) be: there are D >= 1,
  0 < eta < 1 and B such that, for every n >= 1 and every t <= tau(n),
  the sum of d over the runs completed by t with D <= d < eta h is at
  most t/40 + B b(n). Conditional on the same theorem: (3a) (U) implies
  that no n >= 1 has H1(n), hence L527; (3b) (U) with the constants
  (D, eta, B) implies (LF_c) with c = 1/(3 D_2), where
  D_2 = max(D, D_1), D_1 is a cutoff of clause (1) for eta and
  zeta = 1/100, and (LF_c) is: there is B' with
  E_t(n) >= c t - B' (1 + b(n)) for every n >= 1 and t >= 0. (U) is not
  proved, and (LF_c) is not proved for any c > 0. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-11T00:07:49Z
updated: 2026-12-11T00:07:49Z
---

# theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/_proof|_proof]]: Proof of L13772. Between two selected runs the banks satisfy
2^K m' = 3^S m + A with an odd toll A <= 2^G (3/2)^o. Evertse's
Theorem 2 at the place 2 bounds a group of at most k bridges, at the
price of the bank height where the group starts. Cutting at the
residue class of indices with the least total bank height divides
that price by k, and d >= eta h bounds it by the depths. The share on
a tower follows from the exit inequality of pd runs, and the floor
from counting runs by their even exits.

[[theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/evidence/_index|evidence/]]: Exact checks of the proof steps of L13772 on real orbits: the bridge
identity and its odd toll, groups of bridges and their real size, the
cut by a residue class, the first maximizer of the score after the
exit of a pd run, and the count of runs by even exits. Two controls on
rational starts violate clause (1) and the estimate (U). The theorem in
print and the three clauses themselves are not tested.

***

**A bound, conditional on a theorem in print, on the odd steps that
deep runs of large relative depth can carry, and what it leaves of a
tower. It moves no open kill.**

## Statement

$T$ is the shortcut map on the positive integers, $T(x)=x/2$ for even
$x$ and $(3x+1)/2$ for odd $x$. For $n\ge1$ put $x_t=T^t(n)$;
$O_t(n)$ and $E_t(n)$ are the numbers of odd and of even terms among
$x_0,\dots,x_{t-1}$, and $b(n)$ is the bit length of $n$. Put
$\theta=\log_23$ and $p=1-1/\theta=1-\log_32=0.36907...$.

A **run** is a maximal block of consecutive times $t$ with $x_t$ odd.
It has a **start** $c$, a **depth** $d=v_2(x_c+1)\ge1$, which is its
length, a **height** $h=\log_2(x_c+1)$ and an **exit** $e=c+d$; it is
**completed by** $t$ when $e\le t$. The ratio $d/h$ is the relative
depth of the run. The **score** at time $t$ is
$s_t=3v_2(x_t+1)-2t$. A time $c$ is **present-dominated** (pd) when
$s_c\ge s_u$ for every $u\ge c$, and a **pd run** is a run whose start
is pd. $H1(n)$: for every $V$ there is $K$ such that every pd time
$k\ge K$ has $v_2(x_k+1)>V$.
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 (open) is the statement that no $n$ whose orbit tends to infinity has $H1(n)$, with these definitions]].

**Claim.**

- **(1)** Conditional on
  [[../library/evertse_1984_sums_of_s_units/theorem_2|Theorem 2 of Evertse (1984)]],
  read with a positive constant: for every $0<\eta<1$ and $\zeta>0$
  there are $D\ge1$ and $B$ such that, for every $n\ge1$ and every
  $t\ge0$, the sum of $d$ over the runs completed by $t$ with
  $d\ge D$ and $d\ge\eta h$ is at most $(p+\zeta)\,O_t(n)+B\,b(n)$.
  $D$ and $B$ depend on $\eta$ and $\zeta$ only, and they are not
  computed.
- **(2)** Conditional on the same theorem: if $H1(n)$ holds, then the
  orbit of $n$ has infinitely many pd runs, and for every $D\ge1$ and
  $0<\eta<1$ the lower limit, as $e'$ runs through the exits of the pd
  runs, of $1/e'$ times the sum of $d$ over the pd runs completed by
  $e'$ with $D\le d<\eta h$ is at least $1/\theta-3/5$. This number
  is $0.03092...$ and exceeds $1/40$.
- **(3)** Let $\tau(n)$ be the first time at which the orbit of $n$
  repeats a value, infinite if it never does, and let **(U)** be:
  there are $D\ge1$, $0<\eta<1$ and $B$ such that, for every $n\ge1$
  and every $t\le\tau(n)$, the sum of $d$ over the runs completed by
  $t$ with $D\le d<\eta h$ is at most $t/40+B\,b(n)$. Conditional on
  the same theorem: **(3a)** (U) implies that no $n\ge1$ has $H1(n)$,
  hence L527; **(3b)** (U) with the constants $(D,\eta,B)$ implies
  $(LF_c)$ with $c=1/(3D_2)$, where $D_2=\max(D,D_1)$ and $D_1$ is a
  cutoff of clause (1) for $\eta$ and $\zeta=1/100$. Here $(LF_c)$ is:
  there is $B'$ with $E_t(n)\ge ct-B'(1+b(n))$ for every $n\ge1$ and
  $t\ge0$.

(U) is not proved, and $(LF_c)$ is not proved for any $c>0$. The
complete proof is on [the proof page](_proof.md).

## What it says

**Clause (1).** Write $x_c+1=2^dm$ at the start of a run, with $m$
odd. Between two runs of one orbit the banks satisfy
$2^Km'=3^Sm+A$, where $A$ is odd and at most $2^G(3/2)^o$ for a gap
of $G$ steps with $o$ odd ones. A chain of $k$ such equations is a sum
of $k+1$ positive integers that is divisible by a high power of 2, and
the theorem in print bounds that power: the selected depths in the
chain are at most $\beta=\theta-1$ times the odd steps of the gaps,
plus the bank height $\log_2m$ at the start of the chain, plus a
small multiple of the odd steps of the chain, plus a constant that
depends on $k$.
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 (tier 0) has this bound for a fixed number of selected runs]].
Here the number of runs is not bounded. The runs are cut into chains
of at most $k$ at the indices of one residue class modulo $k$, the
class whose bank heights add up to least, so the price of the starts
is $1/k$ of all the bank heights. For a run with $d\ge\eta h$ the bank
height is at most $(1/\eta-1)d$, and for a run with $d\ge D$ the
constant is paid once in $kD$ odd steps. This leaves
$\theta F\le(\beta+\theta\zeta)O_t$ up to a multiple of $b(n)$, with
$F$ the total depth: the share $p=\beta/\theta$.

**Clause (2).** After the even exit of a late pd run on an orbit with
$H1$, the next pd run starts within $3d'/2$ steps, $d'$ its depth. So
between two successive exits of pd runs the later run occupies more
than $2/5$ of the time.
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 (tier 0) has this exit inequality]].
By clause (1) the pd runs with $d\ge\eta h$ carry at most
$p+\zeta$ of the time, and $2/5-p=1/\theta-3/5$. What is left must be
carried by pd runs that are deep and of small relative depth,
$D\le d<\eta h$, for every $D$ and every $\eta$: on a tower, more than
$1/40$ of the time at the exits lies in runs whose bank outgrows any
fixed multiple of their depth.

**Clause (3) is the limit of the method.** The estimate that would
finish is (U): no orbit, up to its first repeat, spends more than
$t/40$ of its time in such runs, with an allowance in the bit length.
Clause (3a) says that (U) gives L527. Clause (3b) says what (U)
costs: with clause (1) it bounds all runs of depth at least $D_2$ by
$(p+7/200)\,t$, and since every run ends at an even step, the
shallower runs force a fixed share of even steps. So (U) contains a
linear floor for the even steps.
[[research/kills_and_linear_floor/targets|The page on the three kills and the linear floor states $(LF_c)$ and what would follow from it at each constant]];
no floor is proved for any $c>0$. The estimate that the method leaves
is therefore not easier than the floor.

## What it does not give

- **No kill.** L526, L527 and L528 stand as they did. Clause (2) is a
  property of an orbit that is not known to exist, and clause (3) is
  an implication from an unproved estimate.
- **Not (U).** (U) is neither proved nor refuted here, and no converse
  is claimed: neither L527 nor a linear floor below the constant $p$
  is shown to give (U).
- **Nothing on runs of small relative depth.** Clause (1) is silent on
  the runs with $d<\eta h$. Taking $\eta$ smaller covers more runs at
  the price of a larger $D$, and the proof gives no control of $D$ as
  $\eta\to0$: the number of terms $k$ in one use of the theorem grows
  like $1/(\eta\zeta)$, and its constant is not known as a function of
  $k$.
- **No effective constant.** $D$ and $B$ in clause (1) come from a
  constant that the theorem asserts to exist. For $\zeta<1-p$ the
  cutoff cannot be $D=1$: on the orbit of $1$ every run has $d=1=h$.
- **No floor.** The constant $c=1/(3D_2)$ of clause (3b) is as
  ineffective as $D_1$, and it is a consequence of (U), not a result.
- **Nothing for rational starts.** Clause (1) fails on cycles of
  rationals with odd denominator, and (U) with the real size of the
  start in place of the bit length fails in $\mathbb Z[1/5]$; section
  5 of the proof page has both.

## What was on file and what is new

- **On file.** L1452, with the bound of clause (1) for a fixed number
  $k$ of selected runs and a constant that depends on $k$. L1453, with
  the exit inequality and with the remark that a constant linear in
  $k$ would exclude $H1$.
  [[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|Clause (c) of L13725 (tier 0) states that on a divergent orbit with $H1$ the pd runs with $d\ge\xi h$ have upper Banach density zero among the pd runs, for every $\xi>0$]]:
  a count of pd runs by index on such an orbit, not a bound on the
  time that runs carry on every orbit.
  [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 (tier 0) has the run law and the recurrence of pd run starts]].
- **New here.** Clause (1) for any number of runs, on every orbit and
  at every time, weighted by depth; the share of clause (2); and
  clause (3), which places the remaining estimate against the linear
  floor.

**The search behind "new".** Run on 10 December 2026 over the ledger
and over the theory and research pages, by fixed strings:
`relative depth`, `deep run`, `d_i >= xi h_i`, `eta h`,
`weighted bound`, `weighted run`, `occupation estimate`,
`first repeat`, `cheapest class`, `t/40`. The ledger rows and pages
read for the question are L1452, L1453, L13725, L13553 and the page
on the three kills and the linear floor; `relative depth` is on one
ledger row and seven pages, each time in another sense. No
claim or page found states clause (1) for an unbounded number of
runs, the share of clause (2), or the estimate (U). No search of the
literature was run for this claim.

## Standing

Proved, tier 0: author-recorded by Plasma AI, and conditional in every
clause on a theorem in print. No review record is filed, so no
independent examination in the corpus's sense is claimed, and no Lean
declaration covers the claim.

- **The source.** Clauses (1) and (2) and their proofs come from a
  working text, written by a session of a model of the GPT-6 family.
  Clause (3) comes from a second reader's report on that text.
- **The second reader.** A second reader, who did not write the
  working text, went through the proofs of clauses (1) and (2) line
  by line on 2026-12-10, ran exact checks of its own on the bridge
  identities, the cut and the exit accounting, and found no error.
  The same reader proved clause (3), and the sources record no other
  reader of that proof. The second reader is a session of a model of
  the Claude family, which ran in a context of its own. It is of
  another model family than the writer of the working text, and so
  independent of it; it is of one model family with this card's
  author, also a session of a model of the Claude family, and so not
  independent of it. No record of the reading is filed, so it gives
  no tier, and the card stays at tier 0.
- **Derived here.** This card's author derived every step of the proof
  page again from the definitions: the stretch and bridge identities,
  the size of the toll, the specialization of the theorem, the cut,
  the summation and its order of choices, the lemma on the first
  maximizer, the exit inequality, the share, both implications of
  clause (3) and the two controls. The choices (2.1), the constant
  $c=1/(3D_2)$ and the constant $1+B+B_1$ are those of this
  derivation. Every step of the two source texts that the three
  clauses need held when derived. A derivation by one reader is not a
  review.
- **The theorem in print: read, not verified.** The statement of
  Theorem 2 was read on its library page, which records a
  clause-by-clause reading of the page image. Its proof was not read.
- **Checked by program.** The
  [[theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/evidence/_index|evidence]]
  checks the identities and the counting steps of the proof on real
  orbits and runs the two controls. It tests none of the three
  clauses: the constants of clause (1) are not computed, clause (2)
  is about an orbit that is not known to exist, and (U) is not
  proved.

**Dependency roles.**

- [[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2 (read status: claims checked, proof not verified)]]
  supplies the inequality (1.8) of the proof page. It is used once,
  over $\mathbb Q$ with the places $\infty,2,3$ and the subset
  $\{2\}$, at each number of terms from $2$ to $k+1$, and it is read
  with a positive constant, which the print does not state. Clause (1)
  uses it directly; clauses (2) and (3) use it through clause (1).
- No claim of the corpus is consumed. The proof page proves the
  bridge identity, the exit inequality and the recurrence of pd run
  starts from the definitions, so L1452, L1453 and L577 are named
  above for comparison and L13553 for the standing of the floor.
  L527 is the claim that clause (3a) concludes; its definitions are
  restated in the statement.

## How to verify

Read [the proof page](_proof.md), with the library page of Theorem 2
at hand for its section 1.5. Then run the evidence from the repository
root, in both modes:

```sh
uv run --no-sync python -O \
    wiki/theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/evidence/main.py
uv run --no-sync python -O \
    wiki/theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/evidence/main.py --quick
```

The full run takes about five seconds and the quick run under one.

## Roadmap

- [ ] Review under the verification contract.
- [ ] The estimate (U), which would give
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527, the claim this card works towards]].
  By clause (3b) it contains a linear floor for the even steps, so it
  is to be attacked as a floor, with the forms on the page on the
  three kills and the linear floor, and not as a statement about a
  bounded number of runs.
- [ ] The dependence of $D$ on $\eta$ in clause (1): a bound for the
  constant of the theorem that is linear in the number of terms on
  these chains would exclude $H1$, as L1453 records.
