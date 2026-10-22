---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/global_inverse_mass
desc: |
  Global ancestor mass gives an exact finite certificate for an
  original smaller join. Positive Green weights exist without H1,
  and their upper comparison does not supply the needed lower mass.
  Uniform inverse-tail control retains an unpaid orbit exclusion.
tags: []
sources: []
created: 2026-10-21T20:00:00Z
updated: 2026-10-21T20:21:14Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/global_inverse_mass

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/global_inverse_mass/evidence/_index|evidence/]]: Exact finite checks of guarded Green and ancestor recurrences,
inverse stopping probabilities, a strict original-height mass
certificate, and the nonunique bounded-potential control.

***

The attempted theorem is that a least positive natural H1 seed has a
future state whose complete guarded ancestor mass exceeds the budget
available above that original seed. This would close step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K sketch]].
The deciding mathematical question is whether the whole H1 future
forces this excess, through full sibling subtrees or uniform control
of inverse tails. Neither comparison is established here. The exact
mass operation is retained; existence of a positive potential is
shown to leave the finite-hit obligation unpaid.

## Target and original-height certificate

Use the literal shortcut map `T(x)=(3x+1)/2` on odd positive integers
and `T(x)=x/2` on even ones. Put `x_t=T^t(n)` and `d_t=v2(x_t+1)`.
Here `pd(t)` means `3d_(t+j)<=3d_t+2j` for every `j>=0`, and H1
means that for every `V`, all sufficiently late pd positions have
depth greater than `V`. By the natural-realizer argument in
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601, at tier 0]],
an H1 orbit has distinct states and tends to infinity.

Call a point nonperiodic when it lies on no cycle; it may still
reach a cycle later. For such a point `z` let

```text
A(z)={m>=1: T^t(m)=z for some t>=0},
D_p(z)=sum_(m in A(z)) m^(-p),                         p>1.
```

Each ancestor has one hitting time, and the two inverse subtrees are
disjoint. Counting integers, not representations by words, gives

```text
D_p(z)=z^(-p)+D_p(2z)
       +1_(z=2 mod3) D_p((2z-1)/3).                      (1)
```

Every predecessor is nonperiodic, so the domain is inverse closed.
All sums are finite, bounded by `zeta(p)=sum_(m>=1)m^(-p)`.
The odd inverse guard and the subtraction of one in (1) retain the
literal positive carrier. At a cycle, (1) with positive forcing
would double-count, and is not asserted.

For `n>=2` put

```text
B_p(n)=n^(-p)+n^(1-p)/(p-1).
```

If `A(z)` contains no integer below `n`, comparison with the decreasing
integral gives `D_p(z)<=sum_(m>=n)m^(-p)<=B_p(n)`. Therefore

```text
D_p(z)>B_p(n)  =>  some actual 0<m<n reaches z.             (2)
```

The strict comparison has a finite ancestor-subset certificate by
convergence of the positive sum. Conversely, if an actual `m<n`
reaches `z`, then `m^(-p)>B_p(n)` for all sufficiently large integer
`p`, because `(n/m)^p>1+n/(p-1)` eventually. Allowing `p` makes (2)
an exact smaller-join test, not a weaker substitute for one.

The unpaid whole-H1 comparison is

```text
n least positive natural H1 seed
  => some t>=0 and integer p>=2 satisfy D_p(x_t)>B_p(n).    (WH)
```

An actual smaller seed meeting the same future has the same eventual
H1 tail, contradicting leastness. The seed 1 is periodic, and an even
least seed already has a smaller successor. Thus a least positive
H1 seed would be odd and at least 3. The threshold
in (WH) still uses `n`, not a much larger late state. This route has
no slack relative to the H1 exclusion; the L601/L687 bridges to L527
remain tier 0. No use of the open L714 iff is made.

## Why positive weights alone do not provide the comparison

For the operator of
[[theory/g1_tower/L833_inverse_weight_height_obstruction/_index|L833's fixed-power obstruction]],
positive strict superharmonic weights do exist when uniform lower
power comparison is dropped. Write
`a_t(m)=3^(O_t(m))/2^t`. The exact affine iterate is
`T^t(m)=a_t(m)m+b_t(m)`, with `b_t(m)>=0` the complete positive
carrier. Choose `eta_m>=0`, `s>0`, and
`C_eta=sum_m eta_m/m^s<infinity`. Then

```text
G_s(z)=sum_(m>=1) eta_m sum_(t:T^t(m)=z) a_t(m)^s           (3)
```

is finite at every positive integer. At a nonperiodic target each
seed contributes at most once, and `a_t(m)<=z/m`, giving
`G_s(z)<=C_eta z^s`. At a periodic target, the slope `q` around
its least cycle satisfies `0<q<1`: the cycle has an odd step and
`z=qz+b` with `b>0`. Repeated visits form a geometric series, so
`G_s(z)<=C_eta z^s/(1-q^s)`. No uniform cycle-slope bound is claimed.

Splitting the nonnegative sum by its final step proves

```text
G_s(z)=eta_z+2^(-s)G_s(2z)
       +1_(z=2 mod3)(3/2)^s G_s((2z-1)/3).               (4)
```

For example, `s=2`, `eta_m=3` gives `C_eta=3 zeta(2)<6`.
The integer-valued function `F(z)=ceil(G_2(z))` satisfies
`L_2 F<=G_2-3+5/2<=F` and, on nonperiodic points,
`3<=F(z)<=6z^2+1`. This construction assumes neither H1 exclusion
nor Collatz. It gives no effective formula for orbit membership.
It is consistent with L833 because no two-sided fixed-power
comparison is supplied.

Even for the unweighted operator in (1), the direction matters.
Every finite nonnegative `F` satisfying
`F(z)>=z^(-p)+sum_(T(u)=z)F(u)` is an **upper** bound for `D_p`:
iterate the inequality and discard its nonnegative boundary term.
Consequently `F(z)>B_p(n)` need not imply the lower bound in (2).
Boundedness does not characterize the minimal solution. On the
nonperiodic domain the bounded function

```text
h(z)=1 if z=2^k with k>=2, and h(z)=0 otherwise
```

satisfies `h(z)=sum_(T(u)=z)h(u)`. The even parent is the only
parent in its support. Thus `D_p+c h`, for `c>0`, satisfies the same
inhomogeneous recurrence and stays bounded, while changing the mass.
The two periodic points 1 and 2 are outside this recurrence's domain.

An actual arithmetic control is the transient stem
`3,5,8,4` before entry into `2,1`. No positive integer smaller than
3 reaches a point of that stem. The Green construction and (1) hold
there, but their existence supplies no original smaller join. This
refutes the inference from those properties alone, not the H1
implication (WH); the control is not H1.

Centering does not remove the distinction. For
`Phi_p(z)=(z+1)^p D_p(z)`, the even inverse coefficient becomes
`((z+1)/(2z+1))^p`, while the odd coefficient is `(3/2)^p`.
Replacing the first by `2^(-p)` would change the literal operator.

## Full sibling mass and the retained seed atom

On a nonrepeating orbit the actual sets in (1) give

```text
D_p(x_(t+1))-D_p(x_t)
 =x_(t+1)^(-p)
  +sum_(T(u)=x_(t+1), u!=x_t) D_p(u).                    (5)
```

The total influx is at most `zeta(p)`. A proof that H1 forces
nonsummable influx would exclude H1, but no such lower bound is
known here. Long odd spines alone do not supply it. If
`x_j=(3/2)^j(y+1)-1` for `1<=j<=D`, the always-available even
chains at the sibling roots have, together with `x_j`, total mass

```text
sum_(j=1..D) x_j^(-p)/(1-2^(-p))
 <= y^(-p)(2/3)^p / ((1-2^(-p))(1-(2/3)^p)).              (6)
```

These explicit sets are disjoint on a nonrepeating spine. The upper
bound concerns only this certified subset, not the complete sibling
subtrees. H1 makes long runs available but gives no lower estimate
for the omitted subtrees. Nor can a single source mass be counted as
new at each anchor: the nested ancestor sets already contain it.

There is an exact stopped inverse law: at `z`, stop with probability
`z^(-p)/D_p(z)`, and move to each guarded parent `u` with probability
`D_p(u)/D_p(z)`. Equation (1) normalizes it. The probability of
following the unique path to an ancestor `m` and then stopping is

```text
m^(-p)/D_p(z).                                          (7)
```

These probabilities sum to one. In particular the process stops
almost surely for every fixed target, by the definition of `D_p`.
This says nothing about stopping below the original `n`.
At `z=x_t` on a nonrepeating orbit, stopping at `n` has probability
at least `n^(-p)/zeta(p)`, although its inverse path has length `t`.
The probability is obtained by telescoping the ratios, not by
treating branch choices as independent fair bits.

Define `D_(p,L)(z)` by retaining only ancestors with hitting time at
most `L`. Then for every `L<t` on that orbit,

```text
D_p(x_t)-D_(p,L)(x_t)>=n^(-p).                           (8)
```

Pointwise inverse-tail convergence is automatic. Uniform convergence
over all nonperiodic targets is equivalent to every positive orbit
being eventually periodic. Indeed a nonrepeating orbit violates it
by (8). Conversely, if every orbit is eventually periodic, the
finitely many starts `m<=M` have a finite maximum hitting time to
nonperiodic targets; beyond it the remainder is at most
`sum_(m>M)m^(-p)`, which tends to zero. This argument retains all
inverse depths and guards. A global uniform-tail theorem is thus
another orbit-exclusion theorem, not a consequence of summable
forcing or pointwise convergence. Restricted to the whole H1
future, its required uniformity remains unpaid. Equation (8) is
conditional on a nonrepeating source; it is not a counterexample
to H1 exclusion.

## Outcome and next discrimination

The mass-to-finite-hit implication is exact, but its whole-H1 lower
bound remains as hard as the original exclusion. Neither a positive
superharmonic function, almost-sure stopping at each fixed target,
nor the bounded explicit odd-spine influx proves it. The missing
estimate must address the complete actual sibling ancestry and the
original seed simultaneously. No such estimate is supplied here.
The attack therefore moves no link of positive-natural H1 exclusion.

A retry of this mechanism requires a proved source-sensitive lower
bound on `D_p` or a new arithmetic control of its boundary terms.
Increasing a finite inverse cutoff, using an upper potential as a
lower mass, or asserting uniformity from pointwise convergence does
not meet that condition. The separate
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_decoder_qdifference/_index|decoder source test]]
examines whether a finite linear functional equation supplies a
different route; its failure has a different, coefficient-level cause.

All arguments are author-recorded by Plasma AI. The local
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/global_inverse_mass/evidence/_index|evidence checks finite Green sums, ancestor recurrences, stopping ratios and a smaller-join certificate]].
It tests no infinite H1 hypothesis and supplies no verification tier.
