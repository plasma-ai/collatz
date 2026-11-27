---
name: theory/g0_cycles/L2880_fixed_block_cut_compression/_proof
desc: |
  Elementary derivation of the cut congruence, fixed-block reciprocity,
  compressed gcd evaluation, and two exact residue-family classifications.
tags: []
sources: []
created: 2026-10-27T15:08:20Z
updated: 2026-10-27T15:08:20Z
---

# theory/g0_cycles/L2880_fixed_block_cut_compression/_proof

***

## Answer and scope

There are closure-independent, parameter-defined contradictory cuts on
unbounded one-defect circuit families. Two explicit families below have
`A=2K-3`, contain exponent 1, and have unbounded circuit count. One lies
entirely in the even-K, odd-A corner; the other contains the genuine native
3x-1 17-cycle as its first, negative-cell member. Their cut formulas
follow from the argument below; the finite searches are supplementary
checks.

This constructs a cut whose evaluation uses fixed moduli. The families
are already contained in L717's stated exclusion, so this does not enlarge
the set of ordinary words excluded by the existing corpus. It does not
settle L526 or supply a covering cut on all L576 or L717 words. The L576
result here is the exact finite search through level 8, without a uniform
level formula. The argument and computations are author-recorded, with
no independent verification or Lean warrant. The exact finite domains
are retained in [the supporting calculations](comparisons.md).

For a positive exponent word w, write K(w) for its length, A(w) for its
sum, and

    rho(w) = sum_{i=0}^{K(w)-1} 3^{K(w)-1-i} 2^{E_i},
    E_i = sum_{j<i} e_j,
    Delta(w) = 2^{A(w)} - 3^{K(w)}.

An ordinary positive 3x+1 cycle requires Delta(w)>0 and
Delta(w) dividing rho(w), for one original integer source. Nothing in a
symbol passing verdict establishes this integrality.

## The exact cut and its qualifications

Composition of prescribed branches gives

    rho(uv) = 3^{K(v)} rho(u) + 2^{A(u)} rho(v).

If Delta(w) divides rho(w), the two summands cancel modulo Delta(w).
Both coefficients are units, so

    gcd(rho(u), |Delta(w)|) = gcd(rho(v), |Delta(w)|).

If these gcds are 1, multiplying the congruence by rho(v) and applying
the Jacobi symbol gives

    (rho(u)rho(v) | |Delta(w)|)
      = (-3^{K(v)} 2^{A(u)} | |Delta(w)|).

At a nonunit cut the original test compares both gcds. Equality is a
necessary condition, not a sufficiency claim. At a unit cut a mismatched
symbol is also only a sufficient obstruction to closure.

Reversing the two arcs gives the same test: the ratio of the two
right-side arguments is a square times 3^K 2^A, and
`3^K 2^A == 3^{2K} (mod |Delta|)`. Hence unordered pairs of
distinct vertices cover all oriented cuts. This identity also explains
the elementary cancellation of that global product of right-side bits.

At a prime p dividing Delta but not rho(w), put
`P=3^{K(v)}rho(u)`, `Q=2^{A(u)}rho(v)` and
`t=P/(P+Q)` modulo p. At a unit cut the ratio of the two Legendre
bits is `(t(t-1)|p)`, since

    t(t-1)=-P Q/rho(w)^2.

This is an algebraic identity, not an independence or randomness claim.
If every prime of odd exponent in Delta divides rho(w), each such
prime satisfies the closing congruence, while every even prime exponent
contributes +1 at a unit cut. This proves the unit-cut saturation
statement. It says nothing about the degenerate gcd comparisons.

For native dynamics `(b x+c)/2^e`, replace 3 by b in the word data.
Composition and rotation give

    det(u,v) = rho(v)Delta(u) - rho(u)Delta(v)
             = rho(uv) - rho(vu),
    c det(u,v) = Delta(uv) (x_0-x_{K(u)}).

The second equality uses the actual native x values. For the native
3x-1 17-cycle, w=(1,1,1,2,1,1,4), x_0=17, x_3=55, Delta=-139,
det=-5282; the factor c=-1 is essential. Equivalently one may use the
signed 3x+1 points -17 and -55, with c=1. For general c, the two-term
congruence is forced modulo `|Delta|/gcd(c,Delta)`. The full modulus is
forced when c is coprime to Delta, in particular at c=+1 and c=-1.

There is a separate missing nonunit qualification in the conductor-product
identity. Exact algebra modulo N=|Delta(uv)| gives

    Delta(u)Delta(v)
      == -3^{K(v)} 2^{-A(u)} Delta(u)^2 (mod N).

Consequently its Jacobi symbol equals the right-hand cut bit multiplied
by `(Delta(u)^2|N)`. Equality with the bit itself requires
gcd(Delta(u),N)=1, which does not follow from unit segment numerators.
The native 5x+1 word (1,1,5), cut after its first letter, has N=3,
rho(u)=1, rho(v)=7, Delta(u)=-3, Delta(v)=39. Its cut bit is +1,
but `(Delta(u)Delta(v)|3)=0`.

Also, Delta dividing det is not in general equivalent to closure:
u=v=(1,3) gives w=(1,3,1,3), det=0, Delta=175 and rho(w)=125.
Exact closure has not followed. In fact

    2^{A(u)} det(u,v) == Delta(u) rho(uv) (mod Delta(uv)).

Thus the determinant congruence is equivalent to closure only when
Delta(u) is a unit modulo the full conductor.

For Delta>0 and A>=3, direct residues give

    (-1|Delta) = -1 iff K is even,
    (3|Delta)  = -1 iff A and K have equal parity,
    (-2|Delta) = -1.

When K is even and A is odd, `(3|Delta)=1`, `(2|Delta)=1`, and
`(-1|Delta)=-1`: every unit-cut right side is -1. For Delta<0 in
the same parity class all three symbols against |Delta| are +1, so
every right side is +1. The general parity identity
`(-2||Delta|)=-sgn(Delta)` follows from |Delta| modulo 8.

## A fixed-block reciprocity lemma

Let B and C be fixed nonempty positive exponent words with
A(B), A(C)>=2. Define

    U=2^{A(C)}, V=3^{K(C)}, r=rho(C),
    U0=2^{A(B)}, V0=3^{K(B)}, s=rho(B), d0=U0-V0,
    T_n=(U^n-V^n)/(U-V) = sum_{i=0}^{n-1} U^i V^{n-1-i},
    Delta_n=U0 U^n - V0 V^n.

For n>=1 with Delta_n>0, the following identities hold, including the
zero-symbol cases:

    rho(C^n)=r T_n,
    gcd(T_n,Delta_n)=gcd(T_n,d0),
    (T_n|Delta_n) = (T_n||d0|).                         (1)

In particular, the left side of the cut B|C^n is

    (s r|Delta_n) (T_n||d0|).                          (2)

Its first factor reduces by quadratic reciprocity to Delta_n modulo
the fixed odd integer sr, with the known mod-4 sign. Its second
factor is T_n modulo the fixed odd integer |d0|. No closure is assumed
anywhere in these evaluations. The modulus 1 has Jacobi symbol 1.

**Proof.** The geometric sum is positive and odd. Since T_n is
coprime to 3,

    Delta_n = U0(U-V) T_n + d0 V^n

proves the gcd identity. Reducing Delta_n modulo T_n gives

    (Delta_n|T_n) = (d0|T_n) (V^n|T_n).

The second factor is 1. If n K(C) is even this is a square. Otherwise
n and K(C) are odd; then T_n is 1 modulo both 4 and 3, so
`(3|T_n)=1`.

To account for signs, put `epsilon(m)=(m-1)/2 mod 2` for positive
odd m. Because U is divisible by 4,

    T_n == V^{n-1} (mod 4).

If T_n is 1 modulo 4, all relevant reciprocity signs and the sign
of d0 contribute +1. If T_n is 3 modulo 4, K(C) is odd and n is
even; hence V^n is 1 modulo 4 and Delta_n is congruent to d0 modulo
4. When d0>0, the two reciprocity signs cancel. When d0<0,
epsilon(Delta_n)+epsilon(|d0|)=1 modulo 2, which cancels the
additional `(-1|T_n)=-1`. This proves (1). If the gcd is nontrivial,
both sides are zero by the gcd identity, so no coprimality is hidden.

The degenerate gcd comparison also compresses. Set M=|r d0|. Every
common divisor of r T_n and Delta_n divides M: multiply the displayed
Delta identity by r and use coprimality to 3. Therefore

    gcd(r T_n,Delta_n)=gcd(r T_n,Delta_n,M),
    gcd(s,Delta_n)=gcd(s,Delta_n mod s).

All quantities on the right can be evaluated at fixed moduli. A
division-free geometric-sum recursion computes T_n modulo any modulus:
start with `(U^0,V^0,T_0)=(1,1,0)`. If
`(x,y,t)=(U^m,V^m,T_m)`, then

    T_{2m}=t(x+y),
    T_{2m+1}=V t(x+y)+x^2.

Thus the cut can be evaluated in O(log n) modular steps, with moduli
depending on B and C but not on n. This compression is for powers of
a fixed block. It does not supply small moduli when B and C themselves
grow through the standard-word levels.

## An unbounded corner family

Take B=(1,1,1,2), C=(1,3), and w_n=B C^n for n>=2. Then

    s=65, r=5, U0=32, V0=81, d0=-49, U=16, V=9,
    K=2n+4, A=4n+5=2K-3,
    Delta_n=32*16^n-81*9^n>0,
    T_n=(16^n-9^n)/7.

Positivity holds at n=2 (Delta_2=1631) and persists because 16/9>1.
Both K even and A odd are fixed throughout this family. The cut is
always after the four letters of B.

There is no common factor of Delta_n and 65. Modulo 5, Delta_n is
`2-(-1)^n`, either 1 or 3. Modulo 13 it is

    3^{n+1}(2-3^n),

and 3 has order 3 modulo 13, so the second factor is never zero.
The other segment gcd equals gcd(T_n,49). Since 16 and 9 are both
2 modulo 7, `T_n == n*2^{n-1} (mod 7)`. If 7 divides n the two
segment gcds differ, and the cut rejects.

If 7 does not divide n, both segment gcds are 1 and (1) gives
`(T_n|Delta_n)=(T_n|49)=1`. Hence the cut's left side is

    (325|Delta_n) = (13|Delta_n)
      = (3^{n+1}(2-3^n)|13)
      = (2-3^n|13),

since `(3|13)=1`. The residues n modulo 3 give respectively
`2-3^n = 1,-1,-7 (mod 13)`, whose symbols are +1,+1,-1.
The right side is always -1 by the corner law.

**Exact cut classification:** for n>=2, the specified cut rejects
if and only if

    n == 0 or 1 (mod 3), or 7 divides n.                (3)

In particular n>=2 with n=0 or 1 modulo 3 and 7 not dividing n
is an unbounded family of unit-cut contradictions, evaluated without
closure. The complementary n=2 modulo 3 with 7 not dividing n passes
this particular cut; no closure conclusion follows.

## A family containing the native 17-cycle

Keep B=(1,1,1,2), but let C=(1,1,4). Then r=19, U=64, V=27,
and for w_n=B C^n,

    K=3n+4, A=6n+5=2K-3,
    Delta_n=32*64^n-81*27^n,
    T_n=(64^n-27^n)/37.

At n=1, Delta=-139 and the native c=-1 orbit is
17,25,37,55,41,61,91. It passes every native chord. At n=2,
Delta=72023>0, and positivity persists for every n>=2.

For n even, T_n is divisible by 7 because 64=1 and 27=-1 modulo
7, whereas 37 is a unit modulo 7. Delta_n is also divisible by 7.
The first segment numerator 65 is not, so the gcd comparison rejects.

For n odd and n=3 modulo 4, Delta_n is divisible by 5 but 19 T_n
is not: modulo 5 the numerator of T_n is `-1-2^n=1`, and 37=2.
The first segment numerator is divisible by 5, so the gcds differ.

It remains to take n=1 modulo 4. Delta_n is coprime to 65.
For n odd, T_n=1 modulo 7. Also Delta_n is never divisible by 19:

    Delta_n == 7^n(13-5*12^n) (mod 19),

and the six powers of 12 are 1,12,11,18,7,8, none equal to 14,
the value required for zero. Thus the segment gcds are both 1.
Equation (1) makes the cut left side `(1235|Delta_n)`. Here K is
odd, Delta_n=1 modulo 4, and 1235=5*13*19. The factors at 5 and
13 are +1: Delta_n=1 modulo 5 and 4 modulo 13. At 19,
`(7|19)=1`; n modulo 6 equal to 1,3,5 gives respectively the
residues 10,18,11 of `13-5*12^n`, and hence symbols -1,-1,+1.
The cut right side is +1 for these positive cells: A(B)=5 is odd,
K(C^n)=3n is odd, and `(3|Delta_n)=-1`.

**Exact cut classification:** for n>=2, the cut B|C^n rejects
if and only if

    n != 5 (mod 12).                                  (4)

The genuinely symbol-based part is n=1 or 9 modulo 12, excluding
n=1 itself because it is a negative cell. The native n=1 control
has left and right bits both -1, whereas positive n=1 modulo 12
has left bit -1 and right bit +1. Positivity enters at this exact
right-side sign; the exclusion does not transport to the 17-cycle.

The exceptional progression n=5 modulo 12 passes this cut uniformly.
For n=5, moving the cut to after B C also passes, and common-gcd
cancellation at the original cut does nothing because both gcds are
1. An internal singleton cut still rejects this word. Thus (4) is
an exact boundary of this chosen cut, not a claim that the words
pass every possible cut.

For the simpler calibration w=(3,2^n), n=1 modulo 4, apply (1)
with B=(3), C=(2), so d0=5 and T_n=4^n-3^n. Since T_n=1
modulo 5, its left bit is +1; the parity law requires -1. It has A=2K+1, outside
the nontrivial ordinary bound A<2K; it is not progress on the remaining
ordinary source class. The two mixed families above have A=2K-3.
Their corner assertions concern the parity class K even/A odd, not
the particular near-critical cell of L619. Neither family adds new
coverage beyond the stated L717 exclusion.
