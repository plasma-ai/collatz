---
name: theory/g0_cycles/literal_compensation/L10634_coprime_buffered_descent/_proof
desc: "Seven exact interfaces, complete integer admission, strict maximum descent and coprime rational families for L10634."
tags: []
sources: []
created: 2026-10-29T13:59:38Z
updated: 2026-10-29T13:59:38Z
---

# theory/g0_cycles/literal_compensation/L10634_coprime_buffered_descent/_proof

***

## Statement and exact buffers

For odd b>0 write L_w for composition, in the listed order, of the maps
x -> (3x+b)/2^e. Define

    P  = (1,3,4,1,1,1)        P' = (2,1,1,1,1,2,2,2)
    U  = (2,1)                V  = (1,2)
    R  = (1,1,1)              R' = (2)
    C  = (3,1)
    E_n = P U^n R             F_n = P' V^n R'       (n>=0)
    T_b(x) = (2x+11b)/9       S_b(x) = x+2b.

There is a second compatible interior chart and packet family:

    J_b(x) = (x+2b)/3,
    G_n = (4,2^n,1,1),       H_n = (3,2^(n+1),1)   (n>=0),

where 2^n inside a word denotes n successive letters 2.

A positive odd integer 3x+b cycle whose FULL PRIMITIVE exponent word is a
cyclic concatenation of C, E_n and G_n blocks, with at least one E_n or G_n,
has a positive odd integer target obtained by replacing E_n with F_n and
G_n with H_n, and leaving C.
The target has the same presented counts and strictly smaller maximum. Its
primitive period is at most the source's original primitive period, so its
lexicographic rank falls. At b=1 the target is nontrivial. No repetition of a
source is used to meet the grammar hypothesis.

All four interfaces are polynomial identities in x and b:

    S_b L_P = L_P' T_b,
    S_b L_U = L_V S_b,
    T_b L_R = L_R' S_b,
    T_b L_C = L_C T_b.

The maps that check them are

    L_P(x)  = (729x+5701b)/2048,
    L_P'(x) = (6561x+11575b)/4096,
    L_U(x)  = (9x+7b)/8,
    L_V(x)  = (9x+5b)/8,
    L_R(x)  = (27x+19b)/8,
    L_R'(x) = (3x+b)/4,
    L_C(x)  = (9x+11b)/16.

Thus T_b L_E_n = L_F_n T_b for every n. The entry and exit have different
lengths (6 versus 8, and 3 versus 1); their counts balance. Both E_n and F_n
have counts (9+2n,14+3n). The interior identity uses 3^2-2^3=1.
It is a literal repair by different contexts U and V, not persistence under
appending the same context to both words.

The second interior has exact entry, loop and exit identities

    J_b L_(4) = L_(3,2) T_b,
    J_b L_(2) = L_(2) J_b,
    T_b L_(1,1) = L_(1) J_b.

Both sides of the entry are (x+11b)/16, and both sides of the exit are
(x+3b)/2. The middle identity holds because J_b and L_(2) both fix b.
Consequently T_b L_G_n = L_H_n T_b for every n. Both words have counts
(n+3,2n+6). These interfaces allow arbitrary exponent-two runs inside a
packet, without an unpaid transition to or from the earlier chart.

## Closure, positivity and ordinary admission

Put z=11b/7, the fixed point of C. Every E_n has multiplier
(19683/16384)(9/8)^n>1 and a positive affine constant. In coordinates r=x-z,
C acts as r -> (9/16)r and E_n as r -> lambda_n r+delta_n with delta_n>0.
A G_n block has multiplier (27/64)(3/4)^n and displacement at z

    L_G_n(z)-z = (27b/56)(4-3(3/4)^n) > 0.

A closed positive word has total multiplier less than one. Its r-return has
positive constant, since the word contains an E_n or G_n, so its unique fixed
r is positive. Every packet boundary therefore has x>z. A closed word must
contain C or G_n, since all E_n expand.

The target boundary is T_b(x)=z+(2/9)(x-z), strictly between z and x. All target
prefixes are positive, being compositions of positive affine maps. The seven
identities concatenate, including the source's last packet and its first one,
so they prove the full target seam, not only a local path.

At an actual integer source boundary, T_b(x) has denominator dividing 9.
The target is also the periodic rational point of its complete word, whose
reduced denominator divides D=2^A-3^K, coprime to six. Its seed is therefore
an integer. Each rotated target phase has denominator dividing a power of two
by forward iteration, and dividing the odd D by its rotated cyclic formula;
it too is an integer. The cyclic carries, D and b are odd, so each phase is
odd and every specified exponent is exact. This is where ONE ordinary source
and its closure pay ordinary admission when b=1. A rational source, native
forcing, or an ordinary open path does not supply that hypothesis.

## Strict maximum bound

It suffices to divide coordinates by b and prove the inequalities at b=1.
At a C block each target prefix is strictly below the corresponding source
prefix: its input T(x) is smaller than x and every prefix has positive slope.

For E_n, let Z=L_P(x), where x>11/7. Then
Z>(5701/2048)>3/5. Write Z_j=L_U^j(Z). These values increase with j. The final
source phase of E_n is

    X_end = L_R(Z_n) = (27Z_n+19)/8.

The maximum during the target entry P', including its initial phase, is
(27x+319)/32. It is strictly below the source E_0 endpoint, because

    L_E_0(x) - (27x+319)/32 = (5859x+29511)/16384 > 0.

The source E_n endpoint is at least that of E_0. During a target interior V
loop, the phases are Z_j+2 and (3Z_j+7)/2. They are at most the corresponding
expressions with Z_n, and

    X_end-(Z_n+2)       = (19Z_n+3)/8 > 0,
    X_end-(3Z_n+7)/2    = (15Z_n-9)/8 > 0.

The final target phase is T(X_end)<X_end, since the next source boundary is
above z. Thus EVERY target phase in E_n is below an actual source endpoint.

For G_n, write X for its input, X>11/7, and Z=(3X+1)/16. The target entry
phases, including its initial phase, are

    T(X), (X+7)/12, (X+11)/16 = J(Z).

Each is strictly less than X. The next n target exponent-two steps move
monotonically between J(Z) and the fixed point 1, both strictly less than X.
The final target phase is T(L_G_n(X)), strictly below the actual source
endpoint because L_G_n(X)>z. Thus every G_n target phase is below an actual
source phase. Together with the E_n and C comparisons this proves strict
global maximum descent for arbitrary concatenations, without approximation.

If the target's primitive period is smaller, its first rank coordinate falls;
if it equals the source's, the maximum falls. At b=1 it cannot be the fixed
odd cycle 1, whose word has only exponent 2: the constructed word contains
exponents 1 and 3. This proves the stated conditional descent.

These maxima are over the odd phases. If the rank instead uses all
shortcut phases, its maximum at fixed positive forcing b is (3M+b)/2,
where M is the odd maximum. It is attained immediately after an odd
maximum; every remaining even step decreases. Thus the same strict
comparison also lowers the shortcut maximum.

## Four actual source phases

Every E_n starts with (1,3,4), so its first four source phases are

    X0=X, X1=(3X+b)/2, X2=(9X+5b)/16, X3=(27X+31b)/256.

They give the source relation

    T_b(X)=(-388X0+199X1+189X2+144X3)/144.

All four coefficients are nonzero, their sum is one, and their denominators
are supported at two and three. The adjacent equations and closure above are
part of the certificate; this relation alone would not supply a return.
Every nontrivial ordinary source in the stated grammar must contain an E_n:
C and G_n alone have A=2K, whereas multiplying actual ordinary rows with
all odd phases at least 3 gives A<2K. Thus the four actual phases remain
available on every hypothetical ordinary source to which the descent applies.

## Coprime counts and the large-minimum regime

For the word E_0^m C^n the counts are K=9m+2n and A=14m+4n. If m is odd and
m,n are coprime, then K,A are coprime: a common odd prime would divide both m
and n, and K is odd. Thus the grammar addresses original coprime counts.

This is not a class whose rational minima have a fixed upper bound. Let
lambda=19683/16384>1, mu=9/16<1, and
r=log(lambda)/(-log(mu)), which is irrational by unique factorization of powers
of two and three. The fractional parts of r times the positive odd integers
are dense. This elementary irrational-rotation fact follows by
pigeonholing multiples to obtain arbitrarily small nonzero rotations:
their multiples give arbitrarily fine nets of the circle. The positive
orbit has the same closure as the integer orbit, using positive
approximations to zero, and the odd orbit is a translate of the positive
orbit for the irrational rotation 2r.
Choose odd m and integer n with 0<n-rm tending to zero, then divide m,n by
their common (odd) factor. The reduced pair remains coprime with odd m, and
lambda^m mu^n tends to one from below. Both entries tend to infinity:
a bounded subsequence of either would force a bounded subsequence of both,
whose positive errors could not tend to zero. Coprime counts also force
the entire exponent word to be primitive, since a proper repetition
would divide both counts.

Let c=192839/16384 and h=c/(lambda-1)>0. The E_0-entry fixed point is

    x = [h(q-mu^n)+(11/7)(1-mu^n)]/(1-q),   q=lambda^m mu^n.

Its numerator tends to h+11/7>0, so x tends to infinity. All block boundaries
are at least x; the smallest prefix slope in E_0 or C is 27/256. Every phase
is therefore at least (27/256)x and the rational cycle minimum tends to
infinity. The same-count target has smaller maximum throughout. This is an
existence statement about rational fixtures, not about ordinary cycles.

An exact finite example uses m=461,n=147, counts (4443,7042), and has unit-forcing
rational source minimum strictly between 783 and 784. Both primitive periods
are 4443. Its inputs are the displayed words and exponents, so no cached large
integer is required to reconstruct it.

The enlarged grammar reaches the same regime while using its second buffer.
Replace C^2 by G_1: their counts and multipliers agree, while G_1 has a larger
constant. The source E_0^461 G_1 C^145 and target F_0^461 H_1 C^145 have the
same coprime counts (4443,7042), and the source minimum is again strictly
between 783 and 784. More generally, for any fixed n, G_n G_n has the same
counts and multiplier as C^(n+3), and larger constant. Make this replacement
in the near-critical E_0^m C^r family. The fixed source input increases; the
finitely many prefixes of the inserted G_n G_n have positive slopes. The
minimum still tends to infinity, the original counts remain coprime, and
the arbitrary exponent-two buffer is present. This is a rational-family
argument, not an existence statement about nontrivial ordinary cycles.

## Exact small fixture and controls

E_0 C has counts (11,18), native conductor 84997, source phases

    1915775,2916161,1104185,212347,361019,584027,
    918539,1420307,2172959,3301937,1248851

and target phases

    529613,418459,670187,1047779,1614167,2463749,
    1869061,1423045,1088533,837649,324743.

Each list uses forcing 84997 and closes with its displayed word. The primitive
period stays 11 and the maximum falls from 3301937 to 2463749. This is a native
fixture, not a nontrivial ordinary cycle.

The second-buffer fixture E_0 G_1 has coprime counts (13,22), conductor
2599981, source minimum 2810707/2599981>1 and target minimum
4757695/2599981>1. At that native forcing its source starts at 23664503,
the target starts at 8436533, and their maxima are respectively 59031137
and 45885485. Both original primitive periods are 13. The displayed source
and target words determine every phase exactly by the cyclic carry formula.

The same numerical T does not intertwine the 5x+1 maps: the constant defects
T L_C-L_C T and T L_E_0-L_F_0 T are respectively -95/72 and
-12675163/73728. The positive 3x-1 cycles through 5 and 17, their negative
3x+1 conjugates, the 5x+1 cycles through 13 and 17, and the offset-59 sources
through 181 and 217 do not have a primitive word in the stated grammar.
The negative multiplier control 1,-1 for -3x+1 has word (1,2), outside it.
No even-even total restriction is used as a control pass.
For the second entry, at multiplier five the affine defect
J L_(4)-L_(3,2) T has slope -5/72 and constant -97/144 at b=1.
Thus this new interface also uses multiplier three explicitly.

## Conductor and verification scope

For a unit-forcing rational source boundary write x=N/D with the
unreduced full-word determinant D=2^A-3^K. The target carry is
N'=(2N+11D)/9, an integer by the literal target word. Since D is coprime
to six, multiplication by 2/9 is a unit modulo D. Therefore

gcd(D,N')=gcd(D,N),

and the source and target reduced conductors agree. This argument does
not assert removal of a nonordinary source conductor. It proves that
ordinary admission is inherited when the given source is ordinary.

Author-recorded full proof, without independent review. The exact checks
in `wiki/research/g0_cycles/higher_support_literal_descent/coprime_packets/evidence/main.py`
recompute all seven identities, bounded parameter instances, mixed words,
complete native fixtures and two rational high-minimum fixtures. The
all-length and unbounded-family conclusions rest on the arguments above,
not on those finite checks. Source coverage is not a clause of this claim.
