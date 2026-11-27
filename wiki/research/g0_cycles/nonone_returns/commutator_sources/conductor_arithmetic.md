---
name: research/g0_cycles/nonone_returns/commutator_sources/conductor_arithmetic
desc: "Actual antipodal chains read only the plus conductor; weighted proper shifts read a determinant factor, with an exact height obstruction."
tags: []
sources: []
created: 2026-10-30T03:35:48Z
updated: 2026-10-30T03:35:48Z
---

# research/g0_cycles/nonone_returns/commutator_sources/conductor_arithmetic

***

## Native source and two gaps

Use rho(we)=3rho(w)+2^A(w). The
[[research/g0_cycles/nonone_returns/crossing_seeds|retained two-gap identity]]
for an actual positive-debt reversing excursion x,y is

```text
G=rho(x)-rho(y)
 =sum_(j<ell) 3^(ell-1-j) 2^A(y_<j) (2^d_j-1)>0,
3^ell L0+2^E N=G,
d_j=A(x_<j)-A(y_<j),  L0=Y_start-X_start,  N=X_end-Y_end.
```

Both ordinary endpoint gaps are positive even integers. In particular,
the first row forces L0=2 mod 4 and the last forces N=4 mod 6.
The final debt-one value has 3M+1=4N and hence M=5 mod 8.
The exact input cylinders are

```text
r_x=(2^E-rho(x))*3^(-ell) mod 2^(E+1),
r_y=(2^E-rho(y))*3^(-ell) mod 2^(E+1).
```

For a positive integer solution of the two-gap equation,
r_y-r_x=L0 mod 2^(E+1) holds exactly when N is even. When it holds,
choose a sufficiently large positive lift X of r_x and Y=X+L0;
every prescribed division is native and both endpoints are positive.
Thus the raw positive lattice statement and its native even-terminal
form are different. A finite inverse tree using native valuations
does not establish the raw statement without this extra parity argument.

The [[theory/g0_cycles/L8622_paired_fragment_return_order/_index|uniform paired return-order problem]]
remains open. Its retained finite inverse/suffix work excludes native
reversing excursions shorter than 210. This page adds no finite ordinary
coverage beyond that record. Excluding all native open reversing pairs
would be a sufficient strengthening, not a known equivalent reformulation
of the source-restricted target.

## The two source conductors

At a balanced actual half cut let u=2^a,v=3^k, delta=u-v and
sigma=u+v, with half numerators r_alpha,r_beta. Then

```text
Z=X+Y=(r_alpha+r_beta)/delta,
L=Y-X=(r_alpha-r_beta)/sigma.
```

Both conductors are positive odd and coprime. The reduced denominator
of the dyadically normalized antipodal carry is phase-independent and
divides sigma. The normalized sum's denominator is phase-independent
and divides delta. Their product is the source's reduced denominator.
Indeed the native recurrence changes their numerators by unit powers
of two and three plus multiples of the corresponding denominator;
normalizing a negative debt only changes a unit power of two. At a
balanced cut, reconstructing X,Y from Z,L proves the product statement,
as the odd denominator factors are coprime.

Partition a complete half-turn at every zero-debt cut, including all
zero-debt runs. A segment gives

```text
2^E_j L_(j+1)=3^ell_j L_j-G_j.
```

Composition and L_end=-L_start give exactly
sigma L_start=r_alpha-r_beta. All repetitions, ternary residues and
balanced-cut integrality conditions in this same antipodal chain are
consequences of one plus-conductor admission. They do not recover delta.

The [[theory/g0_cycles/L8621_binary_sigma_exclusion/_index|nonpaired sigma-admitted counterexample]]
has primitive period 232, half counts (116,184) and balanced gap 70,
yet its denominator is

```text
2334616309231614197768369354039452620227287343359226095.
```

Every antipodal carry is integral and every chain condition holds,
while the symmetric coordinate retains this minus factor. Its grammar
is not paired, so it refutes the claimed extra information from the
chain algebra, not the ordinary paired-source target. The exact replay
checks 140 full sources and 115296 phases, including both retained
nonpaired controls.

## Retained forcing and its integral residue

At a debt-one cut write M=2X-Y, and keep a proper positive term F
of the next actual half numerator. The desired comparison is

```text
M < 2X(u-v)/u - 2F/u.
```

Put N_sigma=sigma*M, an integer, and let R_m be the least positive
representative of N_sigma/sigma modulo 2^m. The exact source relation is

```text
N_sigma - sigma*R_m = 2^m J,       J an integer.
```

This N_sigma is distinct from the positive terminal gap N above.
For ordinary positive M, one has M=R_m+2^m t with t>=0 an integer,
so M>=R_m and J=sigma*t. The lower bound is unavailable for a native
rational M. Every exchange comparison must update N_sigma and its
actual source weights coherently with this identity. Selecting residues
from different tails or raising m alone does not supply a paid estimate.

## Proper shifts and the selection gap

For c>=0, 0<s<K define d_i=c-A(e_i...e_(i+s-1)) and
C_i=X_(i+s)-2^d_i X_i, normalized dyadically when d_i<0.
If q is the source's reduced odd denominator, then at every phase

```text
denominator(C_i)=q/gcd(q,2^c-3^s).
```

Modulo q the actual arc equation makes its numerator a unit times
(3^s-2^c) times a numerator coprime to q. This proves the identity
without treating the source's prime factors independently.

When K=hs and A=hc, h>=2, primitivity forces both signs. Along
each shift orbit the debts sum to zero and the product of normalized
phase ratios is one. If all ratios were one, odd 2-adic valuations
would force every debt zero and repeated actual phases, contradicting
primitivity. Thus at least one orbit contains both signs. The native
sign-transport equation places a reversal in a positive-debt excursion.

The exact six-source test examines all proper shifts, every integer
level giving both signs, and every phase. It finds 3046 levels,
2996 nonproportional, with 1040222 phase-denominator checks. For the
232-period nonpaired source, (s,c)=(41,65) reads its full remaining
denominator and reverses from cut 73 over 58 rows. This demonstrates
a real information gain in an example, not a uniform selector.

The [[theory/g0_cycles/L8652_guarded_extra_shift_selection/_index|guarded high-minimum counterexample]]
proves why real source size and crossing guards do not give that
selector. A nonproportional sign-changing shift requires
min X < Ks/(3 log 2); above K(K-1)/2 only count-proportional shifts
remain. For gcd(K,A)=2 that leaves only the half-turn, which omits
the minus factor. No ordinary-only escape from this regime is proved.
