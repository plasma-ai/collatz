---
name: research/g0_cycles/trace_integrality/joint_run_shifts/period_projection
desc: "Signed period projection has exact fifth absorption and full-source repairs, while ordinary selection and coprime coverage remain open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/joint_run_shifts/period_projection

***

These author-recorded constructions retain the original primitive source,
all cyclic rows, all source modes and the full determinant. They do not
supply an ordinary target for every source. The
[[research/g0_cycles/trace_integrality/joint_run_shifts/_index|selection sketch]]
keeps that existence obligation open. The construction consumes
[[theory/g0_cycles/L2668_virtual_filter_descent/_index|the virtual-source full-admission consumer]],
[[theory/g0_cycles/L2672_signed_prefix_filter_repair/_index|the retained full-filter criterion]]
and [[theory/g0_cycles/L2674_positive_inverse_run_descent/_index|the source-peak rank criterion]].
The evidence owner and command are given below; these checks confer no
independent verification standing.

## Nearest and wider pair displacements

Take the retained source formed by tails (2,3,4,5,6), rotated three places:

    e = (2,1,1,2,2,2,1,1,2,2,2,2,1,1,2,2,2,2,2,1,1,2,2,2,2,2,2,1,1,2).
    K=30, A=50, D=920008774747975,
    b=D/25=36800350989919, M=474609512712287.

Its five one-pairs start at zero-based positions (1,6,12,19,27).
There are 243 profiles moving each whole pair left, not at all, or right.
The full-filter criterion is the retained L2672 criterion

    R_v(8)=0 modulo 25,  R_v'(3)=0 modulo 5.

The re-evaluated counts are:

| Target runs in the 30-letter word | Full-safe targets | Strict original-rank targets |
| --- | ---: | ---: |
| 4 | 6 | 0 |
| 5 | 43 | 12 |

All six admitted four-run targets have primitive period 30 and maximum above
M; their smallest maximum is 529325630785631. Every one of the twelve strict
descents keeps five runs. The 32 left-only profiles all keep five runs, with
six full-safe and two strict. Thus nearest-run supply of **both** decreases
fails on this fixed changed-forcing source. This is not an ordinary
counterexample and does not refute wider certificates.

There is a structural reason for the left-only failure: on a binary word
whose one-runs are separated by at least two twos, a selected run moves one
place left without meeting its predecessor. Its length and the number of runs
stay unchanged. Simultaneous selections do not erase a two-letter separating
gap. This observation applies to exactly that operation and separation domain.

### Wider shifts

Move each original pair by an independent integer in [-2,2], discard overlaps,
and take the resulting literal binary word. Of 3125 displacement profiles,
2625 are disjoint and yield distinct anchored words. Exactly 524 satisfy the
full-filter criterion and 66 strictly lower original rank. Among the 524,
147 have fewer runs in their **primitive** word; exactly two also lower
original rank. They are rotations of one target cycle.

The first is obtained with pair displacements (0,1,1,0,-2):

    v = (2,1,1,2,2,2)^5.

Its primitive period is six, not thirty. Its six odd states at the same b are

    (171527059698775, 137845382521561, 225168249277301,
     356152549410911, 276314499805663, 216435962601727).

Every state is a positive odd integer, every 3y_i+b=2^v_i y_(i+1) holds,
and its original rank (6,356152549410911) is below
(30,474609512712287). This is a descent from the primitive source; repeating
the target to express it in the source algebra does not change its true rank.

Here is the full signed filter, relative to the same L2668 virtual source f
obtained by raising the second-one prefixes of e:

    P(Y) = sum_(j=0)^4 (Y^6/1024)^j,
    B(Y) = 1/6 + Y/24 - Y^4/768,
    F(Y) = B(Y) P(Y),              in Y^30=2^50.

Direct polynomial reduction gives F R_f=R_v in that algebra. A shorter way to
check the identity is to reduce first modulo Y^6-1024:

    2^(-40) R_f = 5Y^5+20Y^4+56Y^3+128Y^2+512Y+1280,
    B * (2^(-40) R_f) = Y^5+4Y^4+8Y^3+16Y^2+64Y+256
                        modulo Y^6-1024.

The right side is R_(2,1,1,2,2,2). Multiplication by P lifts the identity
back to Y^30=2^50, since (Y^6-1024)P vanishes there. The checker also verifies
the full 30-degree identity directly, with no mode omitted.

F has five negative coefficients, with total coefficient/evaluation
denominator 844424930131968, coprime to D. Moreover

    F(-2)/5 = 13981/1048576.

Thus it passes the full L2668 consumer, including the fifth even though five
divides the period. The exact cyclic application verifies V=F U and H=F J,
where U,J come from the original source's virtual forcing and cofactor;
V is exactly the target power-of-two forcing and H_i=V_i y_i at every phase.
Target integrality is not used to manufacture the filter or its source
cofactor. There is no prime-power cutoff or rational-support replacement.

At unit forcing the primitive target has D'=2^10-3^6=295 and exact reduced
denominator 59. It is **not** an ordinary target. The present forcing supplies
the factor 59. Consequently this success gives no ordinary existence theorem.
It does show that the nearest-profile m/rank failure is repaired inside the
same full-source signed method, with a small explicit polynomial filter.

The projection exploits gcd(K,A)=10 and a proper count divisor five. It does
not handle the required coprime sources. Cross-density targets at coprime
counts still require their own full admission argument.

## Unnormalized period projection

Let K=nt and A=na, with n>=2, Q=2^a, and retain the whole original determinant
D=2^A-3^K. Work over R, the rational numbers with denominators prime to D.
Set

    G=Y^(nt)-Q^n,       q=Y^t-Q,
    P=sum_(j=0)^(n-1) Y^(jt)/Q^j.

For the actual source's virtual forcing polynomial R_f and a proposed literal
target u of length t and exponent sum a, set

    S = Q^(1-n) * (R_f modulo q).

For every B of degree below t, the following statements are equivalent:

    (P B) R_f = R_(u^n) modulo G;
    B S = R_u modulo q.

Proof: G=Q^(n-1) q P and
R_(u^n)=Q^(n-1) P R_u. In the polynomial ring over R, cancellation of the
nonzero polynomial P shows that divisibility by G is exactly the displayed
divisibility by q. Q is a unit in R. This proof does not diagonalize the
algebra, assume simple roots, or divide by n.

The coefficients of P B are precisely B_i/Q^j at disjoint degrees i+jt.
Therefore P B has coefficients in R if and only if B does. In particular,
period primes do not disappear into a normalization: P^2=nP modulo G, but
replacing P by P/n would introduce a denominator that need not be a unit.

For paired sources, L2668's full admission consumer now reads exactly

    B in R[Y],      B(-2) P(-2)/5 in R,
    B S = R_u modulo q.

These conditions produce the same complete source-derived forcing and cofactor
as before, with all original modes and prime powers retained. The zero on the
other factors is imposed by P, not discarded in a local calculation.
Literal u and the reduced algebra identity produce the full repeated literal
target. If the original source has primitive period K and u is nonfixed, the
target's primitive period is at most t<K, so no maximum estimate is needed.

This is an exact criterion for the family F=P B, not a supplier of B or u.
If R_f is a unit over the rational source algebra, every full filter to u^n
must belong to this family, since q F R_f=0 implies qF=0, whose annihilator is
generated by P. If R_f is singular, one cannot cancel it: extra kernel
components may be needed to obtain integral coefficients. The displayed family
remains a sufficient construction but is not asserted to exhaust those
singular-source solutions. This qualification keeps the construction's multiple-mode
and singular-support obligations.

### Exact fifth absorption

Put z=(-2)^t/2^a, a five-adic unit. Then P(-2)=sum_(j=0)^(n-1) z^j. Let h
be the multiplicative order of z modulo five, so h is one, two, or four.
For a>t, z is not a rational root of unity, and the exact valuation is

    v_5(P(-2)) = v_5(n)                         if h=1;
                0                              if h>1 and h does not divide n;
                v_5(z^h-1)+v_5(n/h)             if h>1 and h divides n.

For h=1, factor (z^n-1)/(z-1). A binomial expansion of (1+w)^5-1 for
v_5(w)>=1 gives v_5((1+w)^5-1)=v_5(w)+1; an exponent prime to five keeps
v_5(w). Repeatedly separating the five-part of n proves the formula. For
h>1 the denominator z-1 is a unit, and the same argument applies to z^h.
If h does not divide n, the numerator is also a unit.

When five divides D, z^n=1 modulo five, hence h divides n. Thus the only case
where P alone fails to absorb the virtual fifth is h=1 with five not dividing
n. A factor in B(-2) can still repair that case. This does not bound valuations
by one: for the retained t=6,a=10, n=25 gives valuation two. Higher powers in D
are still handled by the original cofactor consumer, not replaced by this
single fifth calculation.

The exact first tests include n=5 and 25 at (t,a)=(6,10), giving valuations
one and two; n=2 and 4 at (3,5), giving zero; h=2 cases (2,7,11) and (10,7,11),
giving one and two; and h=4 cases (4,6,9) and (20,6,9), giving one and two.
The test (5,7,11) has h=2 not dividing n and gives zero. All were checked by
exact rational arithmetic, with no valuation truncation.

### Remaining source conditioning

This reduction makes a proper-period search lower-dimensional, but it does
not turn the folded S into a unit. If an ordinary paired source is assumed,
(Y+2)R_f=6R_e modulo G gives, on evaluating modulo D'=2^a-3^t,

    5 S(3)=0 modulo D'.

Hence S(3) is divisible by D'/gcd(D',5). The designated ordinary obstruction is
still present in the small algebra. One cannot invert S(3) modulo D' and
choose R_u arbitrarily. At other modes the full equation B S=R_u remains,
and singular compatibility is still required.

In the retained example S(3)=8315, which is nonzero modulo 59; its primitive
target has denominator 59. The changed forcing pays that factor. This is why
the example is not a construction conditioned on b=1. No implication from
ordinary source rows to the existence of an appropriate u,B has been proved.

## Coprime counts and literal closure

The finite polynomial

    F=(1/6+Y/24-Y^4/768) * sum_(j=0)^4 (Y^6/1024)^j

has coefficient denominators prime to every 3x+1 determinant and
F(-2)/5=13981/1048576. Its L2668 cofactor-admission property therefore does not
require K=30. This permits a genuine first test of transplanting the operator
to coprime counts, rather than simply declaring projection unavailable.

Change only the final tail of the retained source. Tails (2,3,4,5,7) give
(K,A)=(31,52); tails (2,3,4,5,9) give (33,56). Both pairs are coprime.
Use the same rotation by three places and the actual integer cycle at the
source's least forcing. On both sources, F J satisfies every transformed row,
including the wrap, with denominators prime to D. The forcing F U is positive
at K=31; at K=33 it is nonnegative with exactly one zero, at position three.
In both cases its first forcing ratio is exactly 3, not a power of two. Thus the
transplanted operator fails literal closure even though the full cofactor
identity and localization survive. A common rescaling does not change this
ratio.

This refutes the fixed-filter transplant law on these two genuine sources.
It does not refute source-dependent filters or an ordinary-only selection.

### Dense refitting with trivial scalar residual

At (31,52), repair the desired target's counts by taking

    v=(2,1,1,2,2,2)^5 followed by one 2.

Solve the full 31-dimensional rational algebra equation Q R_f=R_v, using the
actual virtual source, then check all coefficient denominators and Q(-2)/5.
The exact unique Q has 31 nonzero coefficients, fifteen negative. Its combined
denominator is 579811118050887483072184320, coprime to
D=3885926231086549. Its evaluation is

    Q(-2)/5=3859881554192271/179997061084610560.

Applying Q to the actual U,J gives exactly the literal target forcing and
cofactor, in all 31 phases. Both primitive periods are 31, and the maximum
falls from 45589690034353109 to 35821146073185749 at the same forcing.
This is a genuine coprime original-rank descent with a full-source signed
filter, not a proper-period descent in disguise.

The limitation matters: this source has E=gcd(D,R_e(3))=1 and least forcing
b=D. Its scalar admission modulus is one, so every positive same-cell word
already has integral states at that forcing. The full-mode coefficient check
is substantive, but the example cannot test ordinary scalar divisibility.
The analogous (33,56) transplant control also has E=1. Neither may stand in for
an ordinary source, or for the nontrivial residual in the next test.

### The nontrivial residual

To test the missing assertion that actual integer rows and a rational rank
target suffice to make dense refitting safe, return to the known globally
least b=14303 control. Starting at 1152985 reconstructs its actual period-17
cycle; rotate to the following source word:

    e=(2,2,1,1,3,1,1,2,1,2,1,2,2,1,3,1,1),
    K=17, A=27, D=5077565, E=355, M=3618751.

The run at zero-based positions 15,16 satisfies L2674's sufficient low-peak
condition. Its left shift gives

    v=(2,2,1,1,3,1,1,2,1,2,1,2,2,1,2,1,2).

The complete literal rational target has maximum 234256505/71, strictly
below M, but every target state has denominator 71. Its numerator charge is
290 modulo 355 at this anchor. Solve the entire actual-source equation
Q R_e=R_v modulo Y^17-2^27. Its unique rational solution has coefficient
denominator 15559223672832, whose gcd with D is exactly 71.

Thus literal closure and rational original-rank decrease coexist with the
precise missing full-prime-power admission component. No alternative
coefficient vector repairs this target in the regular source algebra. This is
the intended negative control: a supplier that automatically admitted it would
contradict the source's leastness. It is not a counterexample to an ordinary-only
theorem. It shows why the E=1 refit success does not establish that theorem.

## Verification and unresolved selection

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/joint_run_shifts/evidence/projection.py
```

This deterministic entry point requires SymPy and the prepared Python
environment; allow five seconds and four GiB. It regenerates the seven
control subset tests, all 243 nearest and 3125 wider displacement choices,
the exact projection filter, the fifth valuations, the two coprime
transplants, the period-31 refit and the period-17 nonintegral refit.
Explicit Checker obligations remain active under optimized Python.
All output is disposable; the source words and formulas are in the checker.

The projection criterion reduces the dimension when a proper count divisor
exists. It does not force a literal member of the folded source ideal.
At coprime counts, dense refitting exposes the full quotient obstruction
without removing it. Ordinary source rows must still select a literal
target in a strict original-rank region and cancel every required prime
power. The changed-forcing successes and the denominator-71 control do
not resolve that ordinary-only statement.
