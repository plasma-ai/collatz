---
name: theory/models_computation/L12013_interleaved_source_mergers/_proof
title: "Two all-height interleaved merger domains \u2014 argument"
desc: "Two explicit source guards pay compatible earlier-unit mergers within the quadratic window; a fixed-quarter universal extension is false."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Two all-height interleaved merger domains — argument

***

Let T be the shortcut 3x+1 map halted at 1, and let sigma denote first hitting time when finite. Literal words are read from left to right.

**Standing: author-recorded, tier 0.** Write the actual source as
n=2^J u-1, u positive odd, J>=2, and require 3 not dividing n. Put
a=(3n-1)/4. Then 1<a<n and a=2 mod 3. After the first-turn reduction,
the two relevant states are

    T^J(a)=w=(3^(J-1)u-1)/4,
    T^(J+1)(n)=6w+1.

These states are integral under the guards below; they are not independently
chosen. The incoming prefixes are 1^(J-2)00 and 1^J0, respectively.

First suppose

    3^(J-1)u = 185 mod 256.                                (9.2)

Then w=46 mod 64, and direct affine calculation gives the literal identity

    T^6(w) = T^7(6w+1) = (27w+38)/64,
    lower word 011100, upper word 1000001.

The parity guards hold at w=46 and persist at w+64k; all intermediate
values are positive and above 1 before the last step. In the native unit
domain w=2 mod 3, this is w=110 mod 192. Consequently

    T^(J+8)(n) = T^(J+6)(a) = (3^(J+2)u+125)/256,
    original word 1^J 01000001,
    incoming word 1^(J-2) 00011100.

Second suppose

    3^(J-1)u = 2265 mod 16384.                             (9.3)

Then w=566 mod 4096, and the literal identity is

    T^12(w) = T^13(6w+1) = (6561w+17930)/4096,
    lower word 011011111100, upper word 1000100111101.

Again the base representative and increasing lifts prove parity,
positivity and the halt guards; the native subset is w=566 mod 12288.
It follows that

    T^(J+14)(n) = T^(J+12)(a) = (3^(J+7)u+65159)/16384,
    original word 1^J 01000100111101,
    incoming word 1^(J-2) 00011011111100.

For either guard, n is a unit at least 7, h>=3 and J<=h. Thus the original
clock is at most h+14<=2h^2. Under certification of the smaller units,
these identities certify n within its own window by L12007. They are
all-height sufficient domains for COV_U, not unconditional coverage of
every smaller source or a replacement for the global induction premise.

The first tests used 74 actual unit sources, with J through 255 and
positive lifts through 2^127; all words and affine constants replayed
exactly. The infinite claims use the symbolic arguments above.

## The simplest paired word shape is completely classified

**Standing: author-recorded, tier 0.** A possible generalization of
(9.2) was to vary all run lengths while keeping the paired shapes

    w:      0^b 1^r 0^c,
    6w+1:   1 0^d 1^s 0^e,

where w is even, b,d,r>=1 and c,e,s>=0. Suppose the two affine maps
agree identically on an infinite progression, with both words literal.
Equality of slopes forces r=s+2 and d=b+c+2-e. Equality of constants is

    (9*2^b-2-2^d) 3^s = (4*2^b-2^d) 2^s.                 (9.4)

If s=0, this requires 5*2^b=2, impossible. If b>=2, the literal first
even run of 9w+2 has d=1, and (9.4) requires (3/2)^s<1, impossible.
If b=1, the guard gives d>=2. Values d=2,3,4 fail directly. For d>=5,

    (3/2)^s=(2^d-8)/(2^d-16).

The right side equals 3/2 at d=5 and lies strictly between 1 and 3/2
for d>5. Thus the only choice is b=1,d=5,s=1,r=3,c=e+2. Its base
guard is exactly w=46 mod 64, with any further common final halvings
requiring their own endpoint divisibility. Varying these run lengths
creates no new domain beyond (9.2).

An exact finite falsification test of (9.4), b<=32,d<=128,s<=128 under
the literal initial guards, found only (1,5,1). The argument, rather
than that finite test, excludes every other length. The extra interleaving
in (9.3) escapes this classification and already has a passing native test.
This is not a classification of all two-run heads or of arbitrary paired
words.

## A fixed quarter partner cannot cover every source by affine identities

**Standing: false universal extension, with an exact native counterexample.**
The retained six joint fixtures satisfy sigma(n)-sigma((3n-1)/4)=2.
That observation cannot be used as a premise. Put

    A=44, u=(2^45+1)/27, n=4u-1=5212499568715,
    a=(3n-1)/4=3909374676536.

These are positive units, with n above the retained base. The literal word
1101 0^43 takes n to 1 in 47 steps; complete literal replay takes a to 1
in 115 steps. Thus sigma(n)-sigma(a)=-68, not 2. The analogous tested
A=26 and A=80 sources give differences -87 and -301. Their words are
retained in the evidence assets, including the entire partner paths.

More generally, if fixed words P,Q satisfy

    P(n)=Q((3n-1)/4)

as an affine identity on an infinite progression, their slopes force
#1(P)=#1(Q)+1 and |P|=|Q|+2. At a terminating source where both words
are literal and halted, this forces sigma(n)-sigma(a)=2. The displayed
n is therefore outside every such symbolic quarter-partner domain, at
any incoming length. This rules out a cover consisting exclusively of
these affine identities. It does not rule out pointwise meetings with
different slopes, other smaller heads, or a cover that also uses direct
descent; the displayed n has short direct descent. The research account retains an actual different-head merger at the J=15 fixture, beyond the scope of this obstruction.
