---
name: research/spine_potential/late_source_green/maximum_envelope
desc: "A source-paid maximum envelope, exact finite correction boundaries, and the unresolved packing of sparse corrections."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/late_source_green/maximum_envelope

***

The [[theory/spine_potential/L8936_nonstrict_exterior_comparison/_index|depth-16 row comparison is false]].
The replacement below does not require that comparison, or any constant
multiple of the initial profile to be invariant. Its missing estimate is
still sufficient for L529 and is not a keystone classification.

Use s=1/4, alpha=5/4, a(m)=2^v_3(m+1), v(m)=a(m)/(m+1)^alpha,
and the [[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|exact size renewal]].
For a fixed N>=1 put S=R^N, q=L_N and ell_j=L_(Nj). Define

```text
H_N(y)=sup_(m>=1,j>=0:S^j(m)=y) v(m)ell_j(m).
```

The [[theory/spine_potential/L8942_maximum_envelope_source_consumer/_index|maximum-envelope theorem]]
proves H_N(y)<infinity for each y, and proves that sum_y H_N(y)<infinity
would pay the entire sampled Green series of every original source.
The final L529 implication keeps L6001's provisional L6000 premise.

This construction permits source contributions to share the same payment
when they meet at one endpoint: only their largest contribution is needed
for the individual-source consumer. A linear row comparison adds all of
them. This is a different operator and a concrete relaxation, not a proof
of the new norm. In particular, finite experiments on incoming rows do
not upper-bound H_N, which includes arbitrarily long paths.

For comparison, the least linear excessive majorant of v for Q=P^N is
the monotone limit u_0=v, u_(j+1)=max(v,Qu_j). It is pointwise bounded
by U_N=sum_j Q^j v, a subseries of the ordinary pointwise Green closure
in the [[research/spine_potential/late_source_green/background|boundary argument]].
Positivity and monotone convergence show Qu_*<=u_*, and induction bounds
the iteration by every linear excessive majorant. Thus that linear class
contains a summable majorant exactly when u_* is summable, and H_N<=u_*.
This observation does not assert that either norm is finite.

## A finite source correction with its boundary retained

Suppose u>=v is a positive profile, with some edges already paid. An edge
x->S(x) is paid when q(x)u(x)<=u(S(x)). Start at an unpaid source m and
follow its actual forward orbit. Whenever the current edge is unpaid,
raise its target to q(x)u(x), then continue from that target. Stop when
the outgoing contribution is already paid. Call this a source pulse.

For an initial segment with distinct vertices y_i=S^i(m), which has not
yet stopped, the raised values are u(m)ell_i(m). At finite horizon J,
the exact added mass is

```text
sum_(i=1)^J [u(m)ell_i(m)-u(y_i)],                     (P1)
```

where the u on the right is the profile before this pulse. Each bracket
is positive. Every internal edge of the segment is paid. The outgoing
edge at y_J is the one remaining boundary obligation; it is not removed
when the calculation is truncated.

If the pulse stops at y_(J+1), its boundary is paid by
u(y_(J+1))>=u(m)ell_(J+1)(m). No new unpaid edge is created: raised
vertices have their outgoing edges paid, and any other edge has an
unchanged source value and an unchanged or increased target value.
If a vertex repeats, the positive cycle coefficient is below one, so the
second arrival is smaller than its first raised value and the pulse
stops there. No repeated cycle cost is inferred to be zero; the edge
inequalities and the actual contracting coefficient pay its whole future.

Starting with u=v, after any collection of completed pulses every vertex
whose value has increased has its outgoing edge paid. Thus an unpaid
source still has u(m)=v(m): every new pulse begins with one original
source and its fixed price. Completed pulses create no new unpaid sources.
These facts hold by induction and are not a termination theorem.

The exact telescoping budget is

```text
||u_r||_1 = ||v||_1 + sum_(i=1)^r ||u_i-u_(i-1)||_1.    (P2)
```

To use (P2) globally, one must bound all the increments and every open
pulse uniformly in its finite horizon. An infinite pulse cannot be
declared complete. Fair finite relaxations converge pointwise to H_N,
but their total mass is not known uniformly bounded.

## Window payment and its limitation

Put sigma_N(m)=min{j>=1:v(S^j(m))>=v(m)ell_j(m)}, with infinity allowed,
and

```text
Gamma_N=sum_m v(m) sum_(0<=j<sigma_N(m)) ell_j(m).
```

The maximum-envelope theorem proves ||H_N||_1<=Gamma_N without assuming
that the windows close. Its finite-path proof splits only windows that
fit before the actual endpoint and keeps the final, possibly open window.
A summable linear supersolution majorizing v also majorizes H_N. No
converse between these sufficient conditions is used.

The qualitative condition that every sigma_N(m) is finite is equivalent
to L529 under the recorded L6001 bridge. For the forward implication,
concatenate finite windows. At their successive endpoints z_i,
v(m)ell_(J_i)(m)<=v(z_i). On a nonrepeating positive orbit the z_i are
distinct and tend to infinity, whereas v(z)<= (z+1)^(-7/12) tends to
zero. This gives coefficient stopping. Repeated endpoints have their
positive contracting cycle. Conversely, under L529 every orbit is
eventually periodic, its coefficient tends to zero, and its sampled
values of v have a positive lower bound, so each window closes.

Counting first-window violators is therefore insufficient. For the
complete original band B_k=[2^k,2^(k+1)), define its still-open mass

```text
C_(k,j)=sum_(m in B_k, sigma_N(m)>j) v(m)ell_j(m).
```

The excess is sum_(j>=1) C_(k,j), not the number of sources in C_(k,1).
Even the convenient one-step contraction C_(k,j+1)<=q*C_(k,j), q<1,
is false at N=1: for B_4=[16,32), the only open source at j=5 and j=6
is 27, and the mass increases. Exact fourth-root enclosures give the
strict lower ratio

```text
C_(4,6)/C_(4,5)
  > 4111674093443777319125171068/2405007744049490439185138971 > 1.
```

At N=2, the same complete band also grows from j=1 to j=2, with both
27 and 31 still present. These failures do not refute all longer-block
contractions or Gamma_N itself. They identify the missing input as
control of the actual surviving weighted cohorts, rather than an
unconditioned first-block parity mean.

## Two direct repairs that fail

Adding any nonnegative nonincreasing correction d to v cannot repair the
depth-16 witness. There m<y, q(m)>1 and q(m)v(m)>v(y). Consequently

```text
q(m)[v(m)+d(m)]-[v(y)+d(y)]
 = [q(m)v(m)-v(y)]+[q(m)d(m)-d(y)] > 0.                 (P3)
```

This includes all nonnegative mixtures of decreasing powers. It is a
failure of those proposed supersolutions, not of an arbitrary nonlocal
upper bound for H_N.

At N=1, even a smooth power bound on the correction H_1-v is false.
The exact moving family

```text
m_J=3*2^(J-1)-1, y_J=(3^J-1)/2, R(m_J)=y_J,
L_1(m_J)=(3^(J-1)/2^J)^(1/4), a(m_J)=2, a(y_J)=1
```

has

```text
H_1(y_J) >= [2^(9/4)/3^(3/2)] [3^(1/4)/2^(3/2)]^J.
```

The v(y_J) term is of smaller order. Hence
(H_1(y_J)-v(y_J))*y_J^beta is unbounded for
beta>(3/2)log_3(2)-1/4, a threshold below one. A summable smooth power
cannot pay these correction spikes. Also, a pulse begun at u=v has a
first increment exceeding v(m_J)L_1(m_J)/2 for J>=3, so a uniform
constant times the source price cannot bound every such pulse. A charge
that uses the source band, previous payments, or sparse endpoint locations
is not refuted by these statements.

## The packing estimate still needed

One sufficient replacement is a uniform bound on the masses of the
finite maximum envelopes

```text
h_(N,J)(y)=max_(0<=j<=J) sup_(m:S^j(m)=y) v(m)ell_j(m),
sup_J sum_y h_(N,J)(y) < infinity.                     (PACK_N, OPEN)
```

This is equivalent to summability of H_N by monotone convergence. The
new tool it exposes is exact max relaxation with coalescence and the
source-paid telescoping budget (P1)--(P2). Neither the bound nor a
uniform summable budget for its sparse corrections is proved here.

A stronger sufficient target is a uniform ell^p bound, p=31/32. Its
first two genuine renewals can be paid analytically. Let d=log_2(3),
b0=(3/2)^(1/4), D0=b0^d, q0=3^(1/4)b0^d, and
Cp=4/(3-2^(3/2)), as in
[[theory/spine_potential/L8934_two_renewal_source_bound/_index|the two-renewal bound]].
For m in B_k with o odd inputs in its first k steps,
L_2(m)<=D0*2^(-k/4)*q0^o. Since a^(3p/2)<=a^(3/2), Holder and the
complete first binary period give

```text
sum_(m in B_k) [v(m)L_2(m)]^p
 <= D0^p*Cp^(2/3)*r_p^k,
r_p^3 = 4(1+q0^(3p))/2^((9/2)p)
      < 20/2^(279/64) < 1.                            (P4)
```

The last inequality has the integer certificate 2^279>20^64; q0^3<4
is supplied by the cited proof. The same majorant pays L_1. Also v^p is
summable because a^p<=a and alpha*p=155/128>1. Taking a maximum at an
endpoint can only decrease the sum of these nonnegative p-th powers,
so h_(1,2) is in ell^p. No renewal beyond the first complete binary
period is averaged afresh in this argument.

Iterating (P4) requires control of the weighted endpoint population after
coalescence, which is not a new complete parity period. Cardinalities
alone do not supply that control: a bound which lets its sole remaining
atom occupy the all-odd word of each successive band admits a growing
atom, even though every band's all-odd multiplicity is only one. Exact
endpoint identity and the next word's guards are the missing information.
This diagnoses the attempted counting closure, not native divergence.

## Finite construction and scope

The [[research/spine_potential/late_source_green/evidence/_index|exact replay]]
constructs the entire S-forward closure of sources 1 through 4096, the
retained structured panel and 66 counterexample pairs, the x13/x20
families, and moving all-odd sources. It uses all 4249 distinct seeds
and v at every vertex of their resulting finite graph. Every sampled
cycle in these graphs is retained and checked to have multiplier below
one. This is a finite lower enclosure of the global envelope.

At N=16, the graph has 4259 vertices. Twenty initially unpaid source
edges are repaired by eight completed pulses, changing only three
endpoint values. The added mass lies strictly between 8*10^(-25) and
9*10^(-25), by rational fourth-root enclosures. At N=1, the graph has
5263 vertices and 761 raised endpoints; 480 completed pulses repair its
868 initial unpaid edges. These tests verify coalescence, the exact
outgoing boundary accounting, and agreement with a separate computation
of the least envelope. They do not bound omitted sources or endpoints.

Extending this finite graph's envelope by v outside it introduces no new
unpaid edge from a graph vertex, since the graph is forward invariant.
Any remaining unpaid edge must start outside it and was already unpaid
for v. Thus the finite correction is a genuine globally defined partial
repair, while its remaining infinite set of possible defects stays open.

For native minus, the same construction detects the expanding R-fixed
state 10 and refuses a finite closure. Native five retains positive carry
but loses the quarter-moment and large-source tail contractions; no
global estimate is inferred for it. No finite orbit census is used as
proof of PACK_N or L529. All arguments and tests here are author-recorded.
