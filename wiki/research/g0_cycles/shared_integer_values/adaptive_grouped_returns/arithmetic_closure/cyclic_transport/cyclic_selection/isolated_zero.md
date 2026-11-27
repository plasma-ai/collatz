---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/isolated_zero
desc: "A complete finite carry reduction excludes one unit chart with all large-letter loops and unbounded isolated-zero returns."
created: 2026-10-29T17:40:00Z
updated: 2026-10-29T17:40:00Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/isolated_zero

## Statement and exact scope

**Author-recorded computer-assisted result, without independent review.** There is
no nonconstant chart H with coefficients in Z[1/3] that satisfies both

    tau_a(H)=H for every sufficiently large a,
    tau_g(tau_0(H))=H for an unbounded set of g.

Here tau is the aligned parity-forced canonical transport in
[[theory/g0_cycles/L11801_absorbed_chart_height/_index|L11801]].
In particular one universal large-letter lock cannot absorb an
isolated zero followed by every sufficiently large letter.

This is not a theorem about a single finite g, a finite interval of letters,
a multiple-state component, or a source-dependent reset. Entering the basin of -1 is necessary only for an unbounded set of g. It is invalid
if read as a necessary condition for returning at one particular g.

## Reduction to two bounded-zero inverse basins

Put u=H(-1). The source cylinder for a has X=-1 modulo 2^(a+1), so the
first a+1 target bits agree with the actual T-itinerary of u. A self-loop
has a+4 ones in a+8 bits, hence exactly four zero bits. For arbitrarily
large a the trajectory of u therefore has at most four zero bits in all.
It eventually has only ones, hence reaches -1: if a 2-adic value has only
ones forever, multiplication of x+1 by 3/2 at each step forces x+1=0.

Let z<=4 be the number of zero bits before u reaches -1. After the first
a+1 bits there are exactly seven bits S left, containing4-z zeros. Write

    s=C_S-3^(ones(S)),  so T_S(-1)=s/128.

Evaluate the loop identity at X=-1, using P_a(-1)=1/128. Since
H(1/128)=u+129 alpha/128, it gives

    alpha=(s-128u)/129,  beta=alpha+u.                  (1)

There are sum_(z=0)^4 binom(7,4-z)=99 suffix cases, with no bound on the
length of the prefix leading u to -1.

The preimage of -1 under P_0 is -113/27. Put

    t=H(-113/27)=u-(86/27)alpha=(337u-2s)/81.          (2)

For a 0g return, the source cylinder agrees with -113/27 through g+9
binary digits. The complete target word has g+8 ones in g+16 bits,
thus eight zero bits. Returns for unbounded g force t to reach -1 with
at most eight zeros.

The preimages of -1 have a useful exact parametrization. For x=-1-Z,
an inverse odd step sends Z to(2/3)Z, and an inverse even step sends
Z to2Z+1. Thus the values reaching -1 with exactly j zeros are

    -1-sum_(h=0)^(j-1) 2^h (2/3)^(n_h),
    0<=n_0<=...<=n_(j-1).

Every such weakly ordered sequence is realized by inverse steps; leading
inverse odd steps at -1 are irrelevant. Therefore write u=-1-A and
t=-1-B, with A using exactly z<=4 summands and B at most eight. Equation (2)
becomes

    81 B - 337 A = 256+2s.                            (3)

The coefficient condition in (1) is exact: u has a power-of-three
denominator, so alpha,beta lie in Z[1/3] iff

    A = s-1 modulo 43.                                (4)

This is where the unit-coefficient condition enters; discarding it admits
the missing-43 chart itself.

## Why the search is finite without bounding the exponents

Set r=2/3 and collect the summands at each exponent n. After i of the
at-most-eight B summands and j of the z A summands have been used, a new
event using di,dj contributes

    c_n=81*2^i(2^di-1)-337*2^j(2^dj-1).

At exponent zero include the additional constant -(256+2s). The polynomial
in r vanishes iff it is divisible by 3r-2. If q is the quotient carry after
one exponent, the next carry obeys

    q'=(3q-c_next)/2.                                 (5)

All carries are integers. The remaining coefficients give the rigorous
bound

    -337(2^z-2^j) <= 3q <= 81(256-2^i).               (6)

Indeed q is one third of the next coefficient plus2/9 times the next,
and so on, and all remaining positive and negative summands have the
indicated total masses. This bounds every state independently of the
unknown exponent lengths.

Between nonzero events, q is multiplied by 3/2. For q nonzero, there can be
at most v2(q) such empty exponents before integrality fails. For q=0,
arbitrary empty exponents only shift the remaining summands. To retain(4)
it suffices to keep their length modulo 21, since2/3=15 modulo 43 has
order21. A multiple of 21 changes no equation or residue. Every genuine
event consumes at least one of the at most twelve summands. Thus a finite
memoized search over(i,j,q,exponent modulo 21,A residue modulo 43) is complete.
The terminal condition is q=0, j=z and (4); unused B slots are allowed.

[The carry checker](evidence/util/basin.py) implements precisely (3)-(6).
All 99 cases finish without the state cap. They return no solution:
293357 memo states in total, with 186901 in the largest case. This proves
the stated incompatibility, conditional only on the executable exhaustive
check whose mathematical domain was just bounded. It is an author-recorded
computer-assisted result, not independent verification.

## Adversarial checks before using the result

[The exact replay](evidence/main.py) performs the following exact checks.

- Removing only (4) from z=0,S=1110000 recovers
  H43=(40X-3)/43 and t=-107/27. Its prefix has four zeros before -1;
  its one-letter and 0g returns pass for every tested g=2..80. The
  affine identity for H43 already holds for all g. The obstruction
  therefore does not silently discard the known solution whose coefficient denominator contains 43.
- Independent direct enumeration of weakly ordered exponents<=5 uses
  fractions, no quotient-carry recurrence. It checks 1204 source sums,
  finds 162 solutions before (4), and none after (4).
- H59=(59X+20)/27 still crosses 11g. Its tested preimage chart value
  is -8429377/531441; it reaches -1 in 21 steps with nine zeros,
  within the appropriate twelve-zero budget. Actual transport returns
  for g=2..80.
- The [finite-letter repair](finite_letters.md) returns at 05,06,07 and
  fails the 8 self-loop. The new theorem does not exclude it.

The isolated-zero universal-lock subroute meets an arithmetic incompatibility
that is independent of a finite coefficient bound. It does
not decide arbitrary cyclic switching. Retaining finite-letter components
and genuine source information is necessary for any repair.

## Grouped junctions remain a different problem

For a fixed padding prefix v, let
B_v=(D_v+C_v)/(129*3^K_v)=p/3^h in lowest terms. The empty prefix gives
B_v=0. For a nonempty prefix, composition of Y -> sY+129/128 makes
C_v+D_v an integer multiple of 129: each constant term has the form
129*3^(K_suffix)*2^(E_prefix-7), with E_prefix>=8. Thus B_v lies in
Z[1/3]. The same calculation gives

    H(P_v^(-1)(-1))=(1+128B_v)u-B_v s.

If the chart returns through vg for unbounded g, this value must enter
the inverse basin with at most 4(|v|+1) zero bits. Writing it as -1-B and
u=-1-A gives

    3^h B-(3^h+128p)A=p(128+s).

This is another finite carry problem once the prefix is fixed. The v=0
case is exhausted above. The v=11 control has the actual H59 witness
already checked above. A uniform choice of compatible grouped junctions
on every actual remaining source is still missing; enumerating successful
prefixes alone would not supply it.
