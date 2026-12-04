---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/phase_windows
title: "Phase windows and integer spacing"
desc: "A phase profile with J nonzero jumps has at most2Jl factors of length l; distinct bounded integer labels impose a period bound."
tags: []
sources: []
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# Phase windows and integer spacing

***

Let a be a positive exponent word of length n and sum E, with
gcd(n,E)=1 and n<E<2n. Put r_t=tE mod n and
f(r_t)=A_t-floor(tE/n), where A_t is the sum of the first t exponents.
Extend f by f(r+n)=f(r)+1. Let J count the nonzero jumps
f(r)-f(r-1) on one period, and put r0=E-n.

The exponent leaving rank r is

    a(r)=1+f(r+r0)-f(r).

It is constant between the at most2J boundaries p and p-r0 supplied
by the nonzero jumps. A length-l factor starting at rank r depends on
the l translated positions r+iE. Their boundary union has size at
most2Jl, so there are at most2Jl distinct cyclic factors. This argument
also allows exponents outside {1,2}.

If y is odd and d is odd, the first k exact native exponents under
(3y+d)/2^v, of sum S, determine y modulo2^(S+1). Indeed the endpoint
is odd, so 3^k y+dN=2^S modulo2^(S+1), and3^k is invertible. Consider
a positive odd integer cycle with all labels below2^K, K>=2, and the
coprime type above. Its labels are distinct: a smaller period would
divide both n and E. The K-1 exponents at each phase determine its
label modulo2^K, hence determine that label uniquely. Therefore all n
such factors are distinct, and

    n <= 2J(K-1).

For a rational source one must first clear its odd denominator and use
the bits of the scaled labels. The denominator cannot be omitted. The
same integer-spacing argument is compatible with signed-offset cycles
and, after changing the multiplier in the modular inverse,5x+1. It
does not exclude those controls.

For adjacent phase ranks, length-l windows with l<=n differ in at
most2J positions: each translated unit interval can hit a particular
boundary at most once, since E is invertible modulo n. The changed
positions vary with the starting rank. This gives no O(J)+O(hl)
factor-count theorem. The retained checker tests20766 factor cases and
3378 adjacent-rank cases, including equality, separately from this proof.

For the literal+1 source an optional size estimate uses Rhin’s bound.
If h=max f-min f on0,...,n-1, each rotated prefix discrepancy is at
most h+1. Thus each cycle numerator is less than
2^(h+1)n2^E/3. Write Delta=E ln2-n ln3. Since
Delta>(2n)^(-13.3), one has

    max x < 2^(h+1)(n/3)(1+(2n)^13.3),
    n < 2J(h+1+log2 n+13.3 log2(2n)).

The first inequality follows from2^E/(2^E-3^n)=1+1/(exp(Delta)-1)
and exp(Delta)-1>Delta; the second uses K-1<=log2(max x).
The published Rhin input is imported, not proved by the finite checks.
This restricts jointly bounded J,h. It neither bounds J for arbitrary
ordinary cycles nor rules out refined norm arguments at larger complexity.

The chosen source types also have an elementary Farey interpretation.
P and Q are the lower Christoffel exponent words of8/5 and11/7;
8*7-11*5=1. A=P²Q and B=PQ are rotations of the lower Christoffel
words of27/17 and19/12, and27*12-19*17=1. The next AB² type is
(41,65). These finite word identities explain the nesting of the source
alphabets, but do not prove that an arbitrary ordinary source admits
one of these parses. Short expanding runs remain compatible with the
rational controls; their integrality is a separate issue.
