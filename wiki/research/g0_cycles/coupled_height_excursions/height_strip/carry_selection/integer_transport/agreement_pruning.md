---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/agreement_pruning
desc: "Signed agreement-arc bounds restrict contiguous surgery, while height-changing interpolation resets retain an uncontrolled target term."
tags: []
sources: []
created: 2026-10-27T12:20:09Z
updated: 2026-10-27T12:20:09Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/agreement_pruning

***

[[theory/g0_cycles/L2685_signed_integer_agreement_arcs/_index|L2685 supplies a necessary integer arc restriction]]:
on an ell-agreement arc of L edges,
R_(s+j)-P_(s+j)=C_j*z with one nonzero integer z,
C_j=3^j*2^(sum_(k=j)^(L-1)alpha_(s+k)) and
-P_(s+j)<C_j*z<Q_(s+j). Thus either every C_j<Q_(s+j), or every
C_j<P_(s+j). For r-agreement exchange the endpoints. The allowed sign
cannot vary from one vertex to another.

A finite-state counter stores the preceding target height and the lengths
of both current boundary-agreement runs. It prunes by the signed arc law
and exchanges the two run labels at the half-period seam. The retained
implementation requires every full-half agreement arc to be excluded; it
reports an unmet precondition otherwise. Independent direct legal-word
enumeration verifies the count on all smaller controls.

The following are **unit-size diagnostics on rational references**, not
applications of the ordinary-source theorem to nonordinary data.

| Reference | Legal words | Endpoint-only arc survivors | Signed all-vertex survivors |
|---|---:|---:|---:|
| denominator 11 | 4 | 0 | 0 |
| denominator 24917 | 50 | 0 | 0 |
| denominator 1753 | 79 | 45 | 33 |
| forcing 47 | 312 | 36 | 0 |
| forcing 103427 | 24 | 4 | 1 |
| forcing 2617 | 132 | 8 | 0 |
| forcing 5063 | 48 | 1 | 0 |
| forcing 59 | 7 | 3 | 3 |
| forcing 2741 | 2430 | 159 | 129 |
| (10,16) | 504 | 287 | 222 |
| (23,37) | 5317412 | 789443 | 492225 |
| L1077 | 5864 | 4100 | 3547 |
| forcing 62167915 | 292 | 155 | 121 |

For example the forcing-47 reference word q=(0,1,0,1,0,1,1,0) passes
the endpoint-only test but fails the signed test on the arc starting at 3,
length two, with coefficients (16,12,9). Its actual forcing-47 targets
all satisfy the actual-forcing bounds. The signed checks replay 6,426
accepted targets; only one is sampled in the large strip. The nonordinary-U
denominator-1753 reference still has survivors, so a size screen cannot
replace its missing integer membership premise.

## Limits on contiguous and single-switch repairs

A unit target changed from one boundary on a contiguous block of m positions
has an agreement arc of length t-m. Hence m>t-log_3(max S). The elementary
source estimate derived in
[[theory/g0_cycles/L2684_bounded_joint_path_rigidity/_index|L2684's proof]] is

```text
S_i <= (1+2^H_i)*2^(a-t)*(3^t-2^t)/D, H_i<=a-t.
```

For a nontrivial ordinary source let X=min x_i>=3. The exact product of its
physical recurrences gives (a/t)*log(2)<=log(3+1/X).
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective logarithmic separation]]
D>3^t*log(2)/(360*t^(133/10)). These bounds imply

```text
m > [1-2*log((3+1/X)/2)/log(3)]*t
    -[(133/10)*log(t)+log(720/log(2))]/log(3).
```

The linear coefficient is positive already at X=3 and approaches
1-2*log(3/2)/log(3). This restricts contiguous repairs, not distributed
carry selection. The explicit logarithmic consequence is conditional on
the cited L328 input; the underlying arc law is elementary.

There is also an exact single-splice identity at unit forcing:

```text
N(r before s, ell after s)=D*Q_0-3^(t-s)*2^A_s*U_s.
```

This follows by summing the difference recurrence up to the cut and then
the ell recurrence. A single splice therefore needs D|U_s, in addition
to all legal edges and the periodic target seam. From the source estimate,
H<=a-t and 2^t<=3^t one obtains

```text
abs(U_s)/D < S_s/M
            < (3/4)^t*(1+3^t/D)
            < (3/4)^t*(1+360*t^(133/10)/log(2)).
```

The first inequality can be replaced by <= without affecting the strict
final estimate. For t>=300 the last bound is below one: log(2)>2/3,
t^(133/10)<=t^14, and
3^300*(1+540*300^14)<4^300; the majorant decreases thereafter because
14/t<log(4/3) for t>=300. Thus a nonzero U_s cannot supply a single
splice in that range. This is a restriction on that supplier, not target
existence or a cycle count.

At an oriented minimal crossing h=H>0,U=u>0, a zero-wrap one-letter edit
would require 2^m=1+3u. It forces m=v_2(3u+1)=alpha and the first literal
target exponent zero, which is illegal. Equality cannot be inferred from
a congruence without a bound excluding nonzero multiples of D. The argument
is not claimed in the opposite orientation without exchanging the source.

## Interpolation through interior heights

Use actual source coordinates at the given forcing and put

```text
a_i=2^ell_i, b_i=2^r_i, c_i=2^q_i,
W_i=(a_i-b_i)*(R_i-Q_i)-(c_i-b_i)*U_i.
```

For an accepted ordinary target W is integral and W_(i+t)=-W_i. Subtracting
source and target recurrences gives the exact reset equation, with Delta
denoting the change of a coefficient:

```text
2^alpha_i*W_(i+1)=3W_i
 +2^alpha_i*[Delta(a-b)*(R_(i+1)-Q_(i+1))
             -Delta(c-b)*U_(i+1)].
```

At constant oriented height the reset becomes
-2^alpha_i*(2^q_(i+1)-2^q_i)*U_(i+1); it vanishes when q is constant too.
The full equation is checked on 99 choices across the controls and rational
return witnesses. Rational choices check algebra only.

At H>0, orient the endpoints by their forcing heights, so P_low carries
forcing one and P_high carries forcing 2^H. The defect becomes

```text
J=(2^H-1)R-(2^H-2^q)P_low-(2^q-1)P_high.
```

It satisfies abs(J)<(2^H-1)S. An interior zero requires
(2^H-1)|(2^q-1)*(P_high-P_low). At H=3 and abs(U)=1 this fails for
q=1,2; at q=0,3 nonzero follows from target/source distinctness.
Other zero cases need their own analysis.

**Open reset input.** A height or orientation change leaves the unknown term
R_(i+1)-Q_(i+1). Dropping it is invalid, and no cyclic estimate pays all
such terms. The identity retains the exact missing quantity for the
[endpoint selection problem](endpoint_selection.md); it is not a target
construction or a decreasing scalar potential.
