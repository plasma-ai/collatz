---
name: research/g0_cycles/primitive_parity_bridge/norm_selection
desc: "Exact norm consumers, the corrected context divisor, bounded failures and their scoped repairs."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# research/g0_cycles/primitive_parity_bridge/norm_selection

***

## The full-integrality consumer

Let S_j be the coordinates of [[theory/g0_cycles/L2380_quadratic_half_clock/_index|L2380]], d in {2,3,6}, and
O=Z[sqrt(d)][1/6]. If the source is ordinary then S_j lies in O. Thus for

```text
Gamma=sum_i c_i*S_i+eta, c_i in Z[1/6], eta in O,
```

nonzero Gamma has J_6(N(Gamma))>=1. An explicit nonzero expression with
strictly smaller value is a contradiction certificate. For the multiplier-five
analogue remove powers of two and five instead. The norm computation retains
all bad-prime valuations; it does not replace the full conductor.
With B_j=theta*S_j, the exact forcing relation is

```text
theta*Gamma=sum_i c_i*B_i+eta*theta.
```

On an ordinary source the right side lies in (theta). Asking for an unrestricted
smaller ideal norm merely restates the missing strictness. Also, clearing a
rational denominator q prime to six scales a homogeneous norm by q^2; a
rational certificate need not survive as a certificate on the integer 3x+q
cycle. This is the required use of ordinary integrality rather than scale.

## Correct context divisor

For two strands sharing one literal tick context, with M multiplication ticks
and D division ticks, carry cancellation gives

```text
2^D*(z_after-z_after')=m^M*(z_before-z_before').
```

For integral strands, 2^D divides the initial difference and m^M divides
the final difference. D is the number of divisions, not the total context
length. Both strands must retain their actual forcing and counts.

On the genuine 3x-1 cycle through 17, the fine-clock paired states at
phases 0,9 are (17,41), and those at phases 2,11 are (25,61). All four
future contexts are M,D,M,D: length four, but only two divisions.
Differences -8 and -20 are not multiples of sixteen. The corresponding
coordinates S_0=41+17*sqrt(6), S_2=61+25*sqrt(6) give norm 16 for their
difference. The naive norm divisor 4^4=256 is false on this ordinary control.

For the repair, orient equal-absolute-height pairs as
S_j=X_j+c*sqrt(d)*Y_j, c=d^t, t>=0. Matching contexts for the two oriented
strands with division counts D1,D2 yield

```text
N(S_j-S_k)=delta_X^2-d*c^2*delta_Y^2,
2^E divides N(S_j-S_k),
E=min(2*D1,v_2(d*c^2)+2*D2).
```

The divisor is guaranteed, not necessarily exact. Retain matching-past powers
of m similarly. Nonzero Gamma with |N(Gamma)|<2^E is then impossible on an
ordinary source. Short context equality does not imply equal half heights;
that additional tag must be checked. No complexity bound supplying a deep
enough tagged match is proved.

## The bounded suppliers and their repairs

[[theory/g0_cycles/L2386_bounded_pair_norm_supplier/_index|L2386 refutes every pair with smooth weights in the stated box]]
on the fixed (41,65) word. Its entire pair minimum is one, despite source
minimum greater than 388. On exactly that source, with
q=420491770248316829 and zero-based fine-clock phases, both repairs work:

```text
Gamma_3=S_34-S_41+S_50
 =(24413738696621466988+9966676504304589042*sqrt(6))/q,
N(Gamma_3)=2853037647615560/22131145802542991,
J_6(N(Gamma_3))=356629705951945/22131145802542991<1;

Gamma_+=S_6/2-S_43+1
 =(-129766273917453844480-52977558090576227824*sqrt(6))/q,
N(Gamma_+)=-1056194327770545664/q,
J_6(N(Gamma_+))=2062879546426847/q<1.
```

Neither statement is uniform. [[theory/g0_cycles/L2387_three_phase_norm_supplier/_index|L2387 refutes the unweighted distinct three-phase supplier]]
on (1,1,1,1,4); the exact offset S_0-S_1-1 repairs that source. Allowing
arbitrary integral offsets is [[theory/g0_cycles/L2382_offset_norm_detection/_index|equivalent to knowing nonintegrality]]
and supplies no contradiction on an ordinary source without an additional
forcing argument.

For the long diagnostic (1^12,2,3,7), the A-clock expression

```text
S_0-S_1=(-1095299901-683790336*sqrt(3))/2428309,
N(S_0-S_1)=-3^13*52441/2428309
```

gives J_6=52441/2428309<1. This uses the three-adic factor missed by a
future-only dyadic test. It excludes this rational word as an ordinary word;
it is not a universal theorem about omitted parity.

The surviving question is to derive nonvanishing and strictness from the
full ordinary source or use the literal reconstruction alternative. A larger
finite search alone cannot discharge it.
