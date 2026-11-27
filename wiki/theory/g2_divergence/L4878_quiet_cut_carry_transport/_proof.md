---
name: theory/g2_divergence/L4878_quiet_cut_carry_transport/_proof
title: "Quiet-cut carry transport — proof"
desc: "Uniform delay to a lock, positive-center conjugations for both carry signs, and a strict ternary discount bound for the entire future."
tags: []
sources: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-28T03:46:07Z
---

# Quiet-cut carry transport — proof

***

## Scope of the imported phase estimate

The only non-elementary input is the first fixed-phase conclusion of
[[theory/g2_divergence/L4864_fixed_expanding_phase_budget/_index|L4864]],
at its stated rational Subspace Theorem premise. For a fixed finite
list of positive rational centers c_i and fixed denominator Q, positive
states in (1/Q)Z starting at an ordinary positive integer z_0 and
satisfying

    z_i+c_i=(3^p_i/2^r_i)(z_(i-1)+c_i),
    0<=p_i<=r_i,    3^p_i>2^r_i,

obey sum r_i<=(1+epsilon)log2(z_0+1)+a fixed constant.
Its constant is not made effective here. Its number of phases and its
centers must remain fixed. Below both are fixed within one companion
odd run. The number of such runs on the full orbit may be unbounded.

## Integer scaled carry

Set C=3^K, J=2K and

    V_s=C c_s/q_s=C[(X_s+1)-3^a_s(Y_s+1)].

This is an ordinary integer because q_s divides C. With actual parities
f=X_s mod 2 and e=Y_s mod 2, substitution gives

    V_(s+1)=(3^f/2)V_s
       +(C/2)[(1-f)-3^a_(s+1)(1-e)].                 (1)

During a Y-odd run, a decreases by one at each input-even step and
is otherwise constant. There are at most J such interruptions. Since
C3^a_s is an odd integer, V_s has parity 1-f on that run. Thus its
native maps are exactly

    V -> 3V/2       when V is even,
    V -> (V+C)/2    when V is odd.                  (2)

V=0 locks the rest of the Y-run to common odd steps. Before any lock,
a common odd phase starting at nonzero V has length at most v2(V).
A Y-run has at most J+1 common odd phases separated by at most J
interruptions, including phases of length zero.

## Uniform delay to a lock

Reverse (2) from the first zero reached. A reversed common odd step
multiplies by 2/3. A reversed interruption maps w to 2w-C. Starting
from zero, at most J reversed interruptions therefore give

    -C(2^J-1) <= V_start < 0                         (3)

when the starting value is nonzero. Common odd reverse steps only
decrease its absolute value.

The interval in (3) contains finitely many integers. For each such
integer the native evolution is determined until the first lock or
until a further interruption would exceed J. Each nonzero common odd
phase is finite, and there are at most J+1 of them. Enumerate these
finite paths. Their locking times, together with time zero for an
already locked path, have a finite maximum L_K. This proves a uniform
effective delay bound whenever a lock occurs inside the Y-run. It
does not assume that the full actual carry path lies in a finite set.

## Nonlocking runs: positive starting carry

Fix epsilon>0. We prove that every Y-run of remaining length R
which never reaches zero during its R steps satisfies

    R <= (1+epsilon)log2(|V_start|+1)+A_(K,epsilon).  (4)

Suppose first V_start>=2. Write A_j(V)=(3/2)^j V for a common
odd phase and F_+(V)=(V+C)/2 for an interruption. Then

    F_+^k(V)=[V+C(2^k-1)]/2^k,
    F_+^(-k) A_j F_+^k(y)
      =(3/2)^j[y+C(2^k-1)]-C(2^k-1).              (5)

Pull each of the at most J interruptions outside the variable-phase
composition. After the translation z=y-1, the centers in (5) are

    c_k=1+C(2^k-1)>0,    0<=k<=J.

The original transformed state is z_0=V_start-1>=1. After k
interruptions each transformed endpoint is the integer
2^k V-C(2^k-1)-1. Across an interruption this expression is unchanged
when k is incremented; across a nonempty common odd phase it expands
around the indicated positive center. Hence all transformed states
remain positive.

Omit empty phases. If none remains, the run has length at most J.
Otherwise there are finitely many possible lists of remaining centers,
all depending only on K. L4864 applies with Q=1 and
p_i=r_i=j_i. It bounds the sum of common phase lengths by
(1+epsilon)log2(V_start) plus a constant uniform over these lists.
Add at most J interruptions to obtain (4).

## Nonlocking runs: negative and central starting carry

Put B_0=C(2^J-1)+1. If V_start<-B_0, let d=-V and
F_-(d)=(d-C)/2. Throughout at most J interruptions, d stays positive:
after k interruptions it is at least

    [d_start-C(2^k-1)]/2^k > 0.

Common odd steps increase positive d. The conjugation is now

    F_-^(-k) A_j F_-^k(y)
      =(3/2)^j[y-C(2^k-1)]+C(2^k-1).              (6)

Translate by z=y-B_0. The centers are

    c_k=B_0-C(2^k-1)>=1.

The starting point d_start-B_0 is a positive integer, and the
transformed endpoints are integers 2^k d+C(2^k-1)-B_0. As in
(5), interruptions disappear from the transformed path, and the
nonempty phases preserve positivity and expand. L4864 with Q=1
therefore proves (4) also in this range. In particular the proof does
not treat a positive affine fixed point as a negative one.

The remaining integers -B_0<=V_start<=1 form a fixed finite set.
For a nonzero starting value, follow (2) up to a lock or up to the end
of the last common phase permitted by J interruptions. Each nonzero
phase has finite length. These finitely many paths give a finite
maximum possible nonlocking length. A path starting at zero is already
locked. Absorb this maximum, the interruptions and the finitely many
phase-list constants into a nonnegative A_(K,epsilon). This completes
(4). Only the central-set part of that constant is effective here.

## The whole future is discounted

Equation (1) gives |V_(s+1)|<=(3/2)|V_s|+G_K, where
G_K=(3^(2K)+3^K)/2. Thus for every u>=0,

    |V_(t+u)|+1 <= (3/2)^u (|V_t|+2G_K+1).          (7)

Take epsilon=1/10 and write A_K=A_(K,1/10). If the remaining
Y-run at t+u has length d and never locks, (4) and (7) give

    3d-2u <= 3A_K+(33/10)log2(|V_t|+2G_K+1)
       +[(33/10)log2(3/2)-2]u.                     (8)

The last coefficient is strictly negative, since 3^33<2^53.
If that run locks after delta<=L_K steps and delta<d, its final
d-delta letters are common odd. Therefore

    D_n(t+1) >= 3(d-delta)-2(u+delta),
    3d-2u <= D_n(t+1)+5delta.                      (9)

If the first zero occurs exactly at the end of the run, delta=d
and 3d-2u<=3L_K. An already locked run has delta=0. Even Y
states contribute at most zero. Equations (8) and (9), for every
future u, prove

    D_h(t) <= max{D_n(t+1)+5L_K,
       3A_K+(33/10)log2(|V_t|+2G_K+1)}.             (10)

This includes infinite values of D_n in the extended-real sense. No
truncation of the future and no uniform bound on future carries enters
the proof.

## The sourcewise input still needed

If cofinal actual cuts t_i have D_n(t_i+1)<=W and |c_(t_i)|<=B,
then |V_(t_i)|<=3^K B. Equation (10) bounds D_h at all these
same cuts. The
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|complete-envelope criterion]]
makes h H2. Under bounded lag, divergence of n implies divergence
of h by the separate positive-cycle argument of
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|L4873]].
Since h<n, these hypotheses contradict a least positive divergent H2
source.

The still open supplier is, for some finite W with cofinally many
input quiet cuts,

    liminf_(t->infinity, D_n(t+1)<=W) |c_t| < infinity. (11)

It is an assertion about one fixed ordinary pair. Under bounded lag
it is equivalent to a bounded subsequence of
R_t=|q_t X_t-p_t Y_t|/3^|a_t| at those same quiet cuts, since
|c_t-(q_t X_t-p_t Y_t)|<=3^K-1. The bound need not be less
than n: h is already a smaller positive ordinary source. The open
all-clock price of L4874 would suffice but is not necessary for this
consumer. No selection, signed-tail rate or escaping-lag conclusion
has been inferred from (10).

The [[theory/g2_divergence/L4884_returning_carry_h2_transport/_index|last-departure selection]]
derives (11) from cofinal bounded carry visits at arbitrary clocks,
under the same phase premise, by applying the local estimates to the
swapped tracks. This is a weaker sufficient supplier; its ordinary
recurrence hypothesis remains open.

## Integrality and controls

Ordinary integer V and a fixed ordinary lattice after conjugation are
essential in the lock enumeration and the phase estimate. The final
application also needs fixed ordinary n,h and positive determinism in
the divergence transfer. The local consumer can apply to formal tapes
which happen to carry these integers; it supplies no ordinary-source
occurrence for such tapes. That issue remains in (11).

For C=1 the exact signed native cycle is -9,-4,-6. Its images under
V->1-V are 10,5,7, the positive 3x-1 cycle. Every circuit uses an
interruption, so it cannot repeat indefinitely within a run with fixed
J. The final contradiction requires a divergent positive source;
the argument excludes no positive control cycle.

For multiplier five the analogous carry growth is 5/2. The decisive
discount inequality fails: 5^33>2^53. Even an analogous phase
estimate would not yield (10) by this argument. A rigidity or projection
statement alone still has no quinary convergence consequence.

Actual floor-preserving controls include n=2815 at pair clock 17,
with (X,Y,a,c)=(5710,17131,-1,1), and n=111 at clock 29,
with (122,377,-1,-9). Their entire input prefix minima are respectively
2815 and 111. Zero initial carry therefore does not supply a global
sign; both signs were required above.
