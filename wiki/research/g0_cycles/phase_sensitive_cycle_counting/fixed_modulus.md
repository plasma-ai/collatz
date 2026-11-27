---
name: research/g0_cycles/phase_sensitive_cycle_counting/fixed_modulus
desc: "An explicit rounding rule completes the fixed-modulus certificate criterion under its source qualification; nonseparation, positivity, and residue repairs still lack uniform strictness."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# research/g0_cycles/phase_sensitive_cycle_counting/fixed_modulus

***

The [phase-pair split](phase_pairs.md) asks for a short nonhomogeneous
auxiliary on the class with no separating pair. The following explicit
rule removes the unrestricted-modulus limit from the signed auxiliary
criterion. It does not prove that every nontrivial positive cyclic word
is nonintegral. That is still the missing input to
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].

## An explicit coefficient rule and its exact limitation

Write the cyclic phases as \(x_i=\rho_i/D=n_i/q\) in common lowest
terms, \(A=\max_i|n_i|\), and \(X=A/q\). Here \(q>0\) is odd,
each \(n_i\) is prime to q, and \(\gcd_i n_i=1\). For an odd
multiplier m and forcing \(f\in\{-1,1\}\), the cyclic matrix

\[
(Lz)_i=2z_{i+1}-m^{w_i}z_i
\]

satisfies \(Ln=fqw\). The even rows and successive differences of
odd rows form N-1 independent integral vectors spanning the real
kernel perpendicular to n. They need not generate the saturated
integer kernel: their index is \(\gcd(|D|,|\rho_0|)\). This
distinction matters for a lattice basis argument but not for rounding
real coefficients in their span.

[[theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness/_index|L1118]]
constructs an integer vector c at every dyadic modulus M with

\[
c\mathbin{\cdot}n=M,\qquad
\frac{\|c\|_1X}{M}
\le\frac1q+\frac{\Sigma X}{2M},\qquad
\Sigma\le3(N-K)+2(m+2)(K-1).                         \tag{R}
\]

Choose a maximal coordinate, use Bezout with q to enter the affine
fiber \(c\mathbin{\cdot}n=M\), and round the homogeneous
coefficients toward the real point of norm M/A in that fiber. The
proof gives a cyclic recurrence for those coefficients. The dot
product \(c\mathbin{\cdot}\rho=\operatorname{sign}(D)gM\),
where \(g=|D|/q\), is nonzero without an oracle or a lattice search.

Conversely every c with nonzero dot product divisible by M satisfies
\(\|c\|_1X/M\ge1/q\). For positive 3x+1 cells with
\(N\ge3\), \(N<2K\), \(D>0\), and a primitive word, take the
transfer modulus

\[
M=2^{N+J},\qquad J=\left\lceil\log_2\lfloor(3/2)^K\rfloor\right\rceil.
\]

The word-independent estimate in L1118 proves strictness in (R) when
q>1, except in two finite cells handled by the same rule on every
indexed primitive word. Thus a strict auxiliary at this fixed M
exists **if and only if q>1**: unconditionally for N<400 or D>=30N,
and throughout the remaining domain using
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's qualified
effective measure]]. Its derivation warrant does not verify Rhin's
published proof; that proposition remains claims checked, proof
unverified. The finite computation covers 10,348 cells, with exceptions
(5,3) and (8,5), containing 10 and 56 indexed primitive words.

The coefficient rule applies to the two required nonseparated words
without assuming q>1 in its construction. Their computed denominator
is 13, which supplies its strictness. No simultaneous nonseparation
inequality contributes a height saving in this argument. A uniform
construction that proves the saving on the entire remaining class
would still prove the missing cycle-exclusion step. Completeness of
the certificate system does not rule out such a proof.

## The decorated family and literal controls

For the primitive family of
[[theory/g0_cycles/L1114_global_height_auxiliary_obstruction/_index|L1114]],
\(N=10r(r+1)\), \(K=6r(r+1)\), r>=7, q>1, and X<22.
Since \(3^K/2^N=(27/32)^{2r(r+1)}<1/2\),
\(D>2^{N-1}>30N\). Therefore (R) gives strict word-height
certificates for the entire family at the fixed transfer modulus.
The exact r=7 and r=8 vectors also fail the global-height budget, as
L1114 requires. This repairs the word-height test only.

The general construction allows both unit forcing signs and every
odd multiplier m>=3. All literal integer controls have q=1, so the
lower bound prevents a false strict certificate: positive 3x-1
through 5 and 17, positive 5x+1 through 13 and 17, negative 3x+1
through -17, and the positive trivial cycle. The fixed-cell estimate
uses m=3 and positive +1 phases; it is not asserted for other maps.

## Simultaneous nonseparation does not imply two odd runs

A proposed structural repair was to reduce the nonseparated class to
the one/two-block calibration. It is false. The literal primitive word
111101111010111011010100100 has eight cyclic odd runs, (N,K)=(27,17),
D=5077565, and reduced denominator 1015513. Every pair is
nonseparating, with exact minimum

\[
\min_{i<j}\frac{|\rho_i-\rho_j|}{D2^{\ell_{ij}}}
=\frac{1021973}{1015513}>1.
\]

[[theory/g0_cycles/L1119_nonseparation_run_obstruction/_index|L1119]]
retains the word and all-pairs verification. This refutes the
two-run supplier, not every structural use of the inequalities.

The controls delimit any replacement. Positivity, odd multiplier,
unit forcing and nonseparation alone also hold on positive 5x+1
cycles. For either exceptional (8,5) word, scaling its phases by 13
gives a positive integer 3x+13 cycle, preserving the homogeneous
relations and making its minimum pair ratio 15 or 17. Consequently a
scale-independent use of those relations and lower inequalities is
insufficient. This scaling does not preserve the +1 global height
window; it does not refute a construction that essentially uses that
window and literal unit forcing.

## Positive coefficients: a successful first test with an open size bound

For positive phases, a nonzero vector with nonnegative coefficients
automatically has nonzero dot product. The two required words have
the following exact certificates at M=2048, q=13:

| Word | Nonnegative coefficient vector | c.n/M | norm_1(c)X/M |
| --- | --- | ---: | ---: |
| 11110100 | (0,0,0,2,0,0,0,1) | 1 | 1803/13312 |
| 10111100 | (1,2,0,1,2,2,1,0) | 3 | 3069/6656 |

There is an elementary eventual bound. For positive integers n_i of
gcd one, the directed graph modulo A=max n_i with edges adding a
generator reaches every residue. A shortest path uses at most A-1
edges and represents some \(v\le A(A-1)\). If \(M\ge A(A-1)\),
choose the path to M modulo A and add (M-v)/A copies of A. Then

\[
c\ge0,\quad c\mathbin{\cdot}n=M,\quad
\frac{\|c\|_1X}{M}\le\frac1q+\frac{(A-1)X}{M}.
\]

This proves eventual completeness as the dyadic modulus grows. It
does not prove completeness at the specified transfer modulus: both
displayed examples have M<A(A-1). The missing input is a bound on
positive modular representation length at that M, from literal cyclic
word structure. Positivity supplies nonvanishing but not the bound.

## Two-sided residues: the same zero set, with a height restriction

Set H=2^N, \(r_i=[x_i]_H\), \(t_i=[x_i]_3\), and
\(e_i=r_i-t_i\pmod3\). For positive unit forcing define carries by

\[
r_{i+1}=\frac{3^{w_i}r_i+w_i}{2}+\frac H2 k_i.
\]

Then

\[
2e_{i+1}=3^{w_i}e_i+Hk_i\pmod3.
\]

At an even site k_i is 0 or 1; at an odd site it belongs to
{-2,-1,0,1}. If e is identically zero, every k_i is zero modulo 3,
hence zero in its alphabet. Conversely an odd step sets the next e
to zero when k=0, and the cyclic recurrence propagates it. Since L
is invertible,

\[
e=0\ \Longleftrightarrow\ k=0
\ \Longleftrightarrow\ x_i=r_i\text{ for every }i
\ \Longleftrightarrow\ x_i\in\mathbb Z\cap[0,H)\text{ for every }i.
\]

This is a linear residue image with the same zero set as the carries,
not a recovery of every carry value: 1 and -2 coincide modulo 3.
The retained 603 primitive necklaces at (8,5), (13,8), and (16,10)
all have nonzero image; the pair-nonseparated counts are 2, 0, and 0.

The height restriction is essential. The integer 3x-1 cycle (5,7,10)
has H=8 and a nonzero image; the positive 5x+1 cycle through 13 has
maximum 208>128 and a nonzero mod-5 image. The negative 3x+1 cycle
through -17 also has nonzero image. None is thereby shown nonintegral.
For a positive 3x+1 integer cycle,
[[theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/_index|L1141's
qualified height bound]] supplies the needed height condition. Even
with that input, forcing a nonzero image for every nontrivial literal
word is the existing carry-extinction gap; no new estimate is obtained.

## Denominator and run-count diagnostics

For reduced denominator q, the literal +1 word corresponds to an
integer 3x+q cycle in its reduced numerators. The two retained 3x+5
cycles through 187 and 347 have (N,K)=(27,17), with q exactly 5.
Modulo 5 their phases obey the dependent recurrence

\[
n_{i+1}=3^{w_i}2^{-1}n_i\pmod5.
\]

Their occupation counts at residues 1,2,3,4 are (5,10,7,5) and
(4,9,9,5). For the ordered pair list
(1,3),(1,4),(2,1),(2,3),(3,2),(3,4),(4,1),(4,2), their adjacent
counts are (1,4,4,6,6,1,1,4) and (2,2,2,7,6,3,2,3).
The odd-run compositions are (6,3,2,1,1,4) and (5,5,1,1,2,2,1).
The proposed heuristic \(5\binom{27}{17}/(27D)=312455/1015513<1\)
is not an upper bound: these two distinct necklaces already exist.
No assertion that there are only two is needed or established. The
exact recurrence supplies dependence but gives no exclusion at q=1,
where the residue group degenerates.

For b odd runs, with lengths a_j, initial minima u_j, and K=sum a_j,
the run map \(u\mapsto(3/2)^a(u+1)-1\) gives

\[
\frac{2^N}{3^K}
=\prod_{j=1}^b\left(1+\frac{1-(2/3)^{a_j}}{u_j}\right).
\]

Put s=min u_j and \(\epsilon=N-K\log_2 3\). Taking logarithms
and using log(1+t)<t gives

\[
s<\frac{\sum_j(1-(2/3)^{a_j})}{\epsilon\ln2}
 <\frac b{\epsilon\ln2}.
\]

Under the same qualified L328 input this is
\(s<360bK^{133/10}/\ln2\). It is not a growing lower bound on b.
The [height and shared-prefix calibration](calibration.md) gives the
necessary comparison

\[
(\lceil K/b\rceil-1)\ln3
 <K\ln(3/2)+\ln(720/\ln2)+(133/10)\ln K.
\]

Already for b=3 its leading left coefficient is smaller than the
right coefficient, since \(\ln3/3<\ln(3/2)\). It is compatible
with arbitrarily large K at three runs. A uniform distribution bound
or a stronger structural inequality remains missing.

## Standing and reproducibility

The signed rounding result and the eight-run counterexample are filed
as L1118 and L1119 at author-recorded tier 0. Their entry points
reconstruct the literal evidence. The additional repair checks run as

    uv run --no-sync python wiki/research/g0_cycles/phase_sensitive_cycle_counting/evidence/main.py --section auxiliary_repairs

The uniform auxiliary or zero-class estimate remains **unknown**.
The positive fixed-modulus representation bound and residue extinction
estimate are **unproved here**. The two-run supplier is **false**, with
its exact counterexample retained. These results do not prove an
impossibility theorem for phase-sensitive constructions or solve L526.
