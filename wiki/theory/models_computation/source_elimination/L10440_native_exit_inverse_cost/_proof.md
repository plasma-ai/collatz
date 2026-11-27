---
name: theory/models_computation/source_elimination/L10440_native_exit_inverse_cost/_proof
title: "A native exit with a complete finite power exclusion and inverse cost bound \u2014 proof"
desc: "One prescribed positive original has no power-endpoint merger in the full 2687-clock square and no incoming-word payment within an explicit large even budget at those cuts."
tags: []
sources: []
created: 2026-10-28T14:30:00Z
updated: 2026-10-28T14:30:00Z
---

# A native exit with a complete finite power exclusion and inverse cost bound — proof

***

Author-recorded proof. Define

```text
j_E=30747191900041354511818395074525467649780737545621262976285282190502992553008773896779695414858489018865830865104158794820378315639234830945321790898224254853990846645396789623701987025995280908812908923520430723909367866419282904
N=181549864782+188286357654*j_E,
A=2N/3+2,
K=(2^(N+6)+17)/3^23,
n=2^30*K-5, R=n+1,
x0=3^A-10, z0=3^(A+3)-1.
```

The [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|original progression
supplies the positive integral canonical head and its endpoint clock N+36]].
The original R and its actual future are fixed throughout. The strict
bounds2^(N-2)<R<2^N follow from the elementary constants displayed in
[[theory/models_computation/source_elimination/L10439_native_waiting_payment/_proof|the companion pricing calibration]];
this link is a comparison, and those constant inequalities are also
recomputed directly by the present evidence. Canonical head2^(A+3)-1
reaches z0 after A+3 odd steps, with2^(A+3)<R.

The exact j_E is retained in `assets/native_inputs.json`; the source
word through2687 is recomputed from it by modular exponentiation.
At endpoint clock770 the native state is z=27x+92. The positive-return
calculation below proves the later stated departure. It supplies no
new original or convenient replacement lift.


## A positive-center return and its actual departure

The scan finds the following return at clock 1192:

    (e,c)=(-4,1),        81*z=x+1.
    source: E^6 OO,      x -> (9*x+320)/256;
    donor:  OEOEEEEE,    z -> (9*z+7)/256.

The relation returns exactly. Its rational fixed points are respectively
320/247 and 7/247; both follow their stated native eight-letter words.
They are distinct positive rational cycles, not integer counterexamples.

The source word is native exactly when x=192 mod 256, equivalently
256 divides 247*x-320. A return multiplies 247*x-320 by 9/256.
For an integer x this nonzero quantity has finite binary valuation.
Consequently the number of consecutive returns is exactly

    floor(v2(247*x-320)/8).

An actual positive integer pair has x>=80 because z>=1, so the
rational fixed point is unavailable. This is the integrality step in
the local finite-exit proof. If a covered donor reaches 1 earlier, the
terminal obligation must be handled there; the loop is not permission
to continue an exhausted waiting clock.

Every first departure is explicit:

| Source first-exit word | New compact state |
| --- | --- |
| O | (-5,1) |
| EO | (-3,34) |
| EEO | (-4,10) |
| EEEO | (-2,16) |
| EEEEO | (-2,10) |
| EEEEEO | (-2,7) |
| E^7 | (-1,2) |
| E^6 OE | (-2,5) |

Each binary cylinder is compatible with x=-1 mod 81; explicit positive
integer pairs verify all eight exits. These selected witnesses verify
the transition table only. They do not replace the prescribed original.

For that unchanged original, v2(247*x_1192-320)=10. It returns once,
then takes EEO and reaches clock 1203 with

    81*z=x+10,           x=81*z-10.

Both original trajectories are still preterminal: A>2687+4 and
T^t(y)>=y/2^t give a uniform positive lower bound greater than 1
through the whole replay. Thus this is a genuine native return to a
negative-ten chart, not a post-terminal artefact. The return contracts
the actual source but supplies no bound below the unchanged R.

## A complete actual two-clock power-donor query

Put L=2687. For a native length-t word with o odd letters,
write its map as (3^o*y+C)/2^t. Its nonnegative affine carry satisfies

    0 <= C <= 3^t-2^t.

The upper bound follows by induction, or by choosing O at every step
of the affine recursion. The actual source and an arbitrary power
donor endpoint therefore have the forms

    X_t=(3^(A+o)+B)/2^t,    B=C_x-10*3^o;
    Z_s=(3^(m+p)+E)/2^s,    E=C_z-3^p, m>=1.

For t,s<=L, abs(B)<=10*3^L and abs(E)<=3^L. If X_t=Z_s, then

    2^s*3^(A+o)-2^t*3^(m+p)=2^t*E-2^s*B,
    abs(right side)<=11*6^L.

Assume A>=3L+3, as the fixed original satisfies. Put J_3=A+o and
K_3=m+p. If K_3<A-L, the left side is at least
3^A-2^L*3^(A-L-1) >= 2*3^(A-1) > 11*6^L, impossible.
Otherwise any nonzero left side is divisible by 3^(A-L), which is
at least 27*9^L>11*6^L, again impossible. Hence the left side is
zero. Unique factorization forces

    t=s,        m+p=A+o.

An actual two-clock merger in this finite square is therefore a formal
equal-clock merger. This deduction uses the exact integer equation;
it does not assume that pointwise equality always implies a formal
identity, nor does it apply to unbounded clocks.

Writing d=m-A, a meeting at t must have d=o_t-p_t in
[o_t-t,o_t]. These intervals are nested. At L the source has 1386
odd letters, so the complete candidate range is

    -1301 <= d <= 1386.

The exact compact-relation replay checks every one of these 2688
donors and every source clock through L, and finds no merger. Every
candidate m is positive and every candidate canonical rank 2^m<R;
the price is verified using A+1386<=N-2 and R>2^(N-2).
The general count/carry argument excludes all other positive m.

**Finite conclusion:** for this unchanged original, no endpoint
3^m-1, m>=1, meets x_0=3^A-10 with both post-endpoint clocks in
[0,2687]. This includes unequal clocks. It says nothing about a
longer clock on either path, a meeting during the donor's initial
O^m segment from 2^m-1, or a non-power donor. It is not a failure
of the unrestricted supplier.

## Complete incoming words: an original-dependent lower bound

The power-donor exclusion also decides whether merely extending the
complete inverse-E query at the retained cuts can pay. It yields an
explicit bound for *all* native incoming words, not just power donors.

Let L=2687, h=2L+4=5378, and define ordinary integers

    E_* = floor(sqrt(floor(N/100)))-h,
    J_* = (E_*+1)*(E_*+h).

For the prescribed original E_* is positive and has 120 decimal
digits. Exact integer checks give

    E_*+h <= N,       J_* <= floor(N/100) < A,
    19*floor((A-J_*)/12) >= N+L+2.

**For every source cut t in [0,L], no native incoming word with at
most E_* inverse-E letters has endpoint head index below R.**
There is no imposed bound on its inverse-O letters. The result does
not exclude words with more E letters or cuts after L.

Proof. At cut t the shifted whole value has the form

    H=(3^(A+o_t)+D_t)/2^t,
    D_t=C_t-10*3^o_t+2^t.

D_t is odd and abs(D_t)+2^t<2^h. Along an inverse word, after ell
letters including j odd inverses, keep

    H_out=(2^ell*3^(A+o_t-j)+B)/2^t.

As long as A+o_t-j>0, the whole O-divisibility condition is exactly
3|B. The two shadow updates are

    inverse E: B -> 2*B-2^t;
    inverse O: B -> 2*B/3, only if 3|B.

A zero B could first occur only at ell=t. Before that clock the
shadow has exact dyadic denominator 2^(t-ell); after t letters a
nonzero integer shadow stays nonzero under both allowed inverses.
At ell=t a zero gives H_out=3^m, m=A+o_t-j>0. Reversing this
native incoming word would make the endpoint 3^m-1 meet the actual
source at equal clocks t<=L. The complete two-clock query above excludes it. Thus no
such zero is available while the leading ternary exponent is positive.

After at most E_* even inverses, both update rules give

    abs(B)+2^t <= 2^E_* (abs(D_t)+2^t) < 2^(E_*+h).

Each inverse-O run therefore has length at most E_*+h, since B is
a nonzero integer and 3^v3(B)<=abs(B). There are at most E_*+1
such runs, so j<=J_*. This also proves that the leading ternary
exponent cannot be exhausted: at a first alleged exhaustion, all
preceding runs obey this bound and J_*<A<=A+o_t. Hence the preceding
nonzero-shadow and divisibility arguments apply throughout the word.

Using 3^12>2^19 and the checked inequalities,

    2^t*H_out
      >= 3^(A-J_*)-abs(B)
       > 2^(N+L+2)-2^N
       > 2^(N+t).

Therefore H_out>2^N>R, even before asking whether H_out is canonical.
This proves the claimed exclusion of every native incoming word in
the stated even-budget class. It is not a sampled inverse tree.

The numerical premise is the complete finite no-power-merger query
above, together with the original's exact parameters.
The symbolic height/price inequalities are recomputed directly. As
a separate literal calibration, N=3000, A=2002, the native OO cut
and an inverse-E budget 5 give a negative shifted shadow -81/4.
All 128 native inverse prefixes are enumerated, with at most 14 odd
inverses, and every head stays above 2^3000; the proved coarse odd
bound there is 72. This calibration tests the argument's whole-value
and shadow correspondence, and never replaces the fixed EOE original.

This closes the tempting repair by a larger constant inverse budget
at any retained cut. The N-dependent bound is compatible with the
original's long inverse path back to its own rank R, whose even cost
is not covered by the small-budget hypothesis. It is also compatible
with the paid original of L10439: that original has a power merger, so
the indispensable no-zero premise fails there.

## Verification and controls

The exit evidence group reconstructs the fixed positive original, all
native state changes, the full2688-offset query, and the symbolic price
inequalities. The last step is a mathematical all-word reduction, not
a finite incoming-word census. The rational centers320/247 and7/247
show why the integer hypothesis is essential to local finite exit.
The four native control cycles are retained in the calibration group;
none is discarded by a universal decoding or finite-exit assertion.
Standing is author-recorded, without independent verification.
