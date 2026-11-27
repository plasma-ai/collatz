---
name: research/g0_cycles/trace_integrality/cofactor_slices/slices
desc: "Complete plane decoding and source support cuts retain exact cofactor, literal and original-rank conditions."
tags: []
sources: []
created: 2026-10-28T01:11:11Z
updated: 2026-10-28T01:17:48Z
---

# research/g0_cycles/trace_integrality/cofactor_slices/slices

***

Use the full source algebra, actual cofactor and rational-support convention
of the [[research/g0_cycles/trace_integrality/cofactor_slices/algebra|safe-image argument]].
The following arguments are author-recorded. The uniform positive ordinary
source supplier remains open. The affine calculation extends the
[[theory/g0_cycles/L2659_source_row_binomial_law/_index|direct-binomial power-pair argument]]
to supplied rational directions; it does not assert a literature novelty.

## Complete decoding on any supplied rational plane: proved

Retain forcing/cofactor directions `(u,H_u)` and `(v,H_v)` from the source
rational module, with `H=b*pi^(-1)F`. Every literal point has a positive
power-of-two zeroth coordinate. Normalize it to one and choose an independent
coordinate as `x=2^z`. The plane then has exact rational coordinates

```text
F_i(x)=a_i+b_i*x,       H_i(x)=c_i+d_i*x,
F_0=1,                 F_j=x.
```

If some coordinate is mixed (`a_i*b_i != 0`), it gives at most two possible
positive power pairs. This is a direct extension of the retained affine
three-point obstruction to arbitrary supplied rational directions, not a
literature novelty claim. For `r=v_2(a_i)`, `s=v_2(b_i)`:

* `z=r-s` gives the sole equal-valuation candidate;
* `z>r-s` forces `a_i+b_i*2^z=2^r`, hence `2^z=(2^r-a_i)/b_i`;
* `z<r-s` forces `a_i+b_i*2^z=2^(s+z)`, hence
  `2^z=a_i/(2^s-b_i)` when the denominator is nonzero.

Keep only positive powers satisfying the indicated inequalities and the
original equation. There cannot be three solutions: if the affine slope is
positive, three increasing power pairs force, by the valuations of their
pairwise differences, equal first exponent increments. The slope is then
a power of two and the intercept is zero. If the slope is negative, the
valuations of differences from the first point to the second and third
would require the second and third output exponents to be equal. Both
contradict the mixed hypothesis. Thus testing these branches and every
remaining coordinate is complete for a mixed plane, with no height cutoff.

If no coordinate is mixed, each nonzero coefficient must itself be a
positive power. Write its exponent as `c_i+delta_i*z`, with delta zero or
one. Inverting the full coordinate permutation gives every word letter as
an affine integer function of z with slope in `{-1,0,1}`. Positivity of all
letters is therefore one exact finite integer interval. This retains the
original total exponent and the closing letter. No coprime-count assumption
is used.

For each surviving point require **every coordinate of H to be dyadic**.
The two scalar coefficients in the chosen `(u,v)` basis need not be dyadic.
This is the stronger repair: coefficient integrality was a sufficient
restriction, not the actual integrality requirement. A dyadic literal F and
dyadic H give dyadic states H_i/F_i; the same rational cycle has odd
denominator dividing `D=2^A-m^K`, so its states are integers. Closure forces
them to be odd. The rational source-support condition remains in force,
including when W is singular.

For an integral target and source sign sigma, a smaller absolute maximum M
is exactly the intersection of the linear inequalities

```text
F_i(x)>0,   sigma*H_i(x)>=F_i(x),
sigma*H_i(x)<=(M-2)*F_i(x)                 for every i.
```

The M-2 is valid because all states are odd. Their intersection is a rational
interval in x; taking exact logarithm bounds gives the allowed integer z
interval. A smaller primitive period is checked separately and may increase
the maximum, as in the retained singular b=-85 output. Therefore this test does
not assume the unproved general signed-rank lemma [N].

## Anchoring gives an exact full-cofactor order: proved

Suppose a disjoint-support plane contains an actual source rotation at
`x_0=2^z0`. Then

```text
H(x)=H(x_0)+(x-x_0)*H_b,
n=lcm_i odd_denominator((H_b)_i).
```

The actual source makes `H(x_0)` dyadic. Consequently every H coordinate is
dyadic **if and only if** `x=x_0 mod n`, with dyadic units interpreted modulo
the odd n. For powers, this is exactly

```text
z=z0 mod ord_n(2),                       ord_1(2):=1.
```

All prime powers survive in n. Since the forcing axis is dyadic, n divides
`E=|D|/gcd(|D|,|b|)`. The test does not divide by K, separate modes, or assume
target integrality. On an arbitrary mixed plane the normalized axes may
have odd denominators; the general simultaneous noncoprime CRT on all H
coordinates still works, but its modulus need not divide E.

For a primitive source of length K, each proper divisor t of K gives affine
equalities `e_i(z)=e_(i+t)(z)`. These either have no solution or determine
one integer z. They cannot hold identically on a source-anchored family,
because the source at z0 has primitive period K. Thus the complete rank
test consists of the congruence in the maximum-reducing interval and the
finitely many smaller-period heights. Fixed points are excluded explicitly.

The algebraic branch tests here are author checks, not an
independent verification tier: 1,764 rational mixed coefficient pairs were
compared with their bounded direct power lists, and a shared-denominator
example with modulus 135 checked the full 3-cubed and 5 conditions against
`ord_135(2)=36`. Conflicting shared-prime conditions are rejected. On the
retained source-derived directions, 256 anchored planes and 585 literal
heights agree exactly with the interval/order selector. Forty-five planes
have a compatible maximum-reducing height. Other planes can have a nonempty
rank interval and no admissible height.

## Exact failures and their tested repair

**Real rank interval implies a literal lower target: false.** In the 3x-1
control with e=(1,1,1,2,1,1,4), maximum 91, a source-derived plane has

```text
F=(1,x,(2+6x)/7,2x,1,(1+3x)/7,x).
```

Its maximum-reducing interval is `[50/193,257/132]`. The mixed coordinate
permits only `x=1/4` and `x=2`, both outside the interval. Both meet the
full cofactor congruence `x=2 mod 7`. Neither real feasibility nor full
admission alone selects the desired word. This counterexample is to the
unconditional inference, not to the positive ordinary supplier.

**Dyadic scalar coefficients are necessary: false.** On the retained
5x+1 source (13,33,83), the raw directions

```text
u=(1,2,4),       H_u=(83,66,52),
v=(1,1/8,1/4),   H_v=(13,83/8,33/4)
```

have the normalized plane

```text
F=(1,x,2x),
H=((112x+25)/3,(89x+20)/3,(70x+16)/3).
```

The literal heights are `-3<=z<=1`. Full admission is `z=1 mod 2`, and
the maximum-reducing heights are `-2<=z<=0`. Thus z=-1 selects the
literal target (17,43,27), word (1,3,3), from scalar coefficients (1/5,4/5).
Every cofactor coordinate is dyadic despite those coefficient denominators.
The b=-493 target of maximum 5011 likewise has a retained representation
with coefficients (2,-1/3). This repair uses complete cofactor cancellation.

**The chosen raw/reduced directions exhaust useful anchored planes: false.**
Their anchored disjoint-support planes supply no descent for the retained
positive source

```text
m=3, b=2617, e=(1,1,1,1,2,3,1,2,3),
(K,A)=(9,15), gcd(K,A)=3, rank=(9,41609), E=5.
```

Their mixed planes do supply the mixed-plane target of maximum 31241. That
particular target has at least three relative source heights over every
rotation, so no single source-height move produces it. This does **not**
mean that every other one-height target is absent. The full support-cut
construction below supplies nine others, including maximum 25529. Thus
replacing a missing direction by a no-correlation assertion would lose
actual constructions.

## Complete support cuts: proved construction, positive first test

Let W have normalized dyadic power coefficients and actual cofactor X.
Choose a proper coefficient subset S omitting coordinate zero, and put
`U=sum_(i in S) W_i T^i`. Test the **full rational support** condition
`U in W B`. In the singular case this is checked against every left-kernel
row of multiplication by W. Define

```text
F(x)=W+(x-1)U,
H(x)=X+(x-1)b*pi^(-1)U,                 x=2^z.
```

The source at x=1 anchors the family. All literal heights and ranks are
computed by the preceding sections. For each accepted point there is an amplitude
Gamma with `Gamma W=F` and `Gamma X=H`: U is in W B, and `bW=pi X` with
pi invertible. No desired target enters the construction.

The complete cofactor residual also has the exact scalar expression

```text
n_S=E/gcd(E,U(m)),
z=0 mod ord_(n_S)(2).
```

Here evaluation uses the full dyadic quotient: in the T basis,
`T=m^j*2^(-h) mod E`. Indeed `R/pi R` is cyclic of odd order |D|, and
the least positive integer killing the class of bU is exactly the displayed
n_S. This is equivalent to the lcm of **all** odd cofactor denominators;
the equality is checked on every retained supported cut. The expression
does not remove the separate rational-support test when W is singular.
In particular a height of absolute value one requires n_S=1; in general
`n_S divides 2^|z|-1`. No statistical zero-sum inference is made.

Complementing S replaces x by its inverse and applies a dyadic global
scale. Hence omitting coordinate zero loses no one-height family. Testing
all `2^(K-1)-1` subsets is complete for this source-conditioned class. The
first test considers 2,305 cuts on the same thirteen sources; 2,067 retain
the source's rational support. The two singular sources admit only 5 and
11 of their respective 127 cuts, so dropping zero modes would materially
change the construction. Of the supported cuts, 314 have a nonempty
maximum-reducing height interval and 31 meet the full cofactor order there.
Proper-period heights are retained separately. A direct replay of all
2,850 literal heights agrees with the analytic selector.

| source | old rank | distinct constructed lower targets |
| --- | --- | ---: |
| 3x-485 retained source | (11,11771) | 1 |
| 3x-493 retained source | (8,6163) | 4 |
| 3x+499 retained source | (10,41459) | 6 |
| 3x-85 singular source | (8,811) | 2 |
| 3x-145 singular source | (8,1231) | 1 |
| 5x+1 through 13 | (3,83) | 1 |
| 3x+2617 odd-gcd source | (9,41609) | 9 |
| remaining six retained controls | their original primitive ranks | 0 |

For an explicit odd-gcd witness, the normalized source forcing is

```text
W=(1,1,1/4,1/2,1,1/4,1/8,1/8,1/4).
```

Take S={2,5,6,7} (zero-based), x=2. Its residual is n_S=1, its literal
height interval is [0,1], and its rank-reducing height interval is {1}.
The resulting word, after rotation, is `(1,1,2,1,2,2,2,1,3)`, with states

```text
(7727,12899,20657,16147,25529,19801,15505,12283,19733).
```

The source states are
`(6119,10487,17039,26867,41609,31861,12275,19721,15445)`.
Thus original rank decreases from (9,41609) to (9,25529). Its signed
source multiplier has denominator 161964, which contains the full square
of the period prime three. The complete signed checker verifies every mass
equation, actual source trace row, literal closing equation and primitive
shift-orbit return. This is still a changed-forcing source, different from
the separate mass-one denominator-2617 source.


## Scope and the remaining ordinary supplier

The complete-plane class produces fourteen distinct source--target pairs on
the fixed thirteen sources. Complete support cuts produce twenty-four,
fourteen outside that plane output set; their union has twenty-eight pairs.
Every output passes all mass, actual-source trace, literal closure, original
rank and primitive shift-orbit rows in the
[[research/g0_cycles/trace_integrality/cofactor_slices/evidence/_index|replayable evidence]].
The singular b=-145 period-two target is a recovery by the decoder, not a
new cycle existence result.

The generic slice lemmas apply to the controls. The positive 3x-1 source
of maximum 91 has twelve maximum-reducing support-cut intervals but no
admitted height; its nontrivial residual order is 138 modulo 139. The
5x+1 maximum-43 source has two such intervals and no compatible height.
Its genuine cross-density descent to determinant seven remains available
outside the unchanged-density construction. Negative ordinary controls
retain their sign and use absolute maxima.

The missing theorem must use one actual positive ordinary source to force
a supported cut whose order meets the rank or period heights, a successful
mixed plane, or another specified fully admitted literal construction.
Both tested constructions remain relevant: complete cuts avoid an arbitrary
reduced-basis choice, while mixed planes retain four outputs outside the
one-height class, including a smaller-period target whose maximum rises.
Neither an ideal identity nor a finite admission percentage forces that
ordinary event or proves that it cannot occur.
