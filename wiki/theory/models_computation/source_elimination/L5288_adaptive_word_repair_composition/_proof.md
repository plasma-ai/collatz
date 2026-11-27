---
name: theory/models_computation/source_elimination/L5288_adaptive_word_repair_composition/_proof
title: "Proof: Composing variable-run source repairs"
desc: "Exact input offsets compose through disjoint gadgets, including a native repair of two nonintegral candidates whose guarded family is already forward-paid."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: Composing variable-run source repairs

Verification record: author-recorded. Finite native witnesses are replayed by
the shared arithmetic-repair evidence; they confer no independent tier.

## Coordinates and one replacement

For the shortcut Collatz map put a=n+1. The native letters are
E(a)=(a+1)/2 for odd a and O(a)=3a/2 for even a. Every word W of length
L with o odd letters has W(a)=(3^o a+B_W)/2^L. A canonical source
R=2^i w, i>=1, gcd(w,6)=1, has first-even endpoint shift U=3^i w.
Its positive odd head is R-1. A positive odd endpoint shift A divisible
by 3 has canonical rank kappa(A)=2^v3(A) A/3^v3(A).

For even a>=2 and r>=0 let

    W(a,r)=O E^a O^r EE,
    V(a,r)=EO E^(a-1) O^r EO,
    c_a=(2^(a+2)-1)/3.

Affine composition gives

    B_W-B_V=-3^(r+1)c_a,
    W(a,r)(x)=V(a,r)((x-c_a)/3).                    (1)

Suppose a common actual prefix P has length j>=1, odd count p and
constant C. Replacing the following W by V changes the original input to

    D=2C+2^j c_a, K=i+p,
    U'=(3^K w-D)/3^(p+1).                          (2)

Indeed P(U')=(P(U)-c_a)/3. The following run length r drops out of
(2). Increasing it supplies no further divisibility at the original input.

If the actual O E^a is a complete E run, write 3x-2=2^(a+1)z with
z positive odd. Then

    x-c_a=[2^(a+1)(z-2)+3]/3.

This is positive for z>=3. The case z=1 already reaches physical 1.
Local positivity does not by itself prove positivity at the original input.

For tau=v3(D)<K, h=K-tau and d=D/3^tau, (2) is a positive canonical
endpoint exactly when tau>=p+2 and 3^h w>d. Its normalized rank satisfies

    Q/R=(3^h-d/w)/2^(h+1).                         (3)

The numerator after removing 3^tau is prime to 3, and D is even while
3^K w is odd, which proves both the valuation and parity assertions.
If tau>=K, i>=2 and b=w-D/3^K>0, extra cancellation instead gives

    Q/R=(1/2)(2/3)^v3(b) b/w<1/2.                 (4)

Any positive integral candidate whose affine endpoint equals the actual
integer endpoint has every native parity guard. Otherwise its first
nonintegral division by 2 would leave a power of 2 in the denominator
through the remaining odd-multiplier affine operations. Starting above 1
also preserves the positive integer domain. This is where a formal edit
becomes a literal positive integer merger.

The available parameters cover ternary residues: for k!=l,

    c_(2k)=(4^(k+1)-1)/3,
    v3(c_(2k)-c_(2l))=v3(k-l).                    (5)

For h prime to 3, (1+3)^h-1 has valuation 1. Cubing a number congruent
to 1 modulo 3 increases the valuation of its difference from 1 by exactly
one, since x^2+x+1 has valuation 1. Factoring h into its power of 3
and remaining factor proves (5). Hence k over a full residue interval
modulo 3^m permutes the residues c_(2k) modulo 3^m. The run a on a
prescribed original is fixed, however; (5) does not choose that run.

## Composition and native repair of nonintegrality

Choose n disjoint actual occurrences. Before occurrence l let the actual
prefix parameters be j_l,p_l,C_l, and set D_l=2C_l+2^j_l c_(a_l).
Replacing all occurrences, keeping the intervening letters, gives

    D_total=sum_(l=1)^n 3^(p_n-p_l+n-l) D_l,
    U'=(3^p_n U-D_total)/3^(p_n+n).               (6)

To check this, let E_l be alternative minus actual prefix constant just
before occurrence l. Initially E_1=0. Composition of the edit and the
common intervening word gives

    E_(l+1)=3^(p_(l+1)-p_l)(D_l+3E_l).

At the last edit the original-input offset is D_n+3E_n; expanding the
recurrence proves (6). No provisional input is required to be integral.

For K=i+p_n, tau=v3(D_total)<K, h=K-tau, d=D_total/3^tau,
the positive canonical endpoint conditions and rank are

    tau>=p_n+n+1, 3^h w>d,
    Q/R=(3^h-d/w)/2^(h+n).                       (7)

For tau>=K, i>=n+1 and b=w-D_total/3^K>0, they instead give
Q/R=2^(-n)(2/3)^v3(b) b/w<2^(-n). These cases retain the complete
binary rank factor.

There are explicit native two-edit witnesses. Take initial P=EO and first
gadget a=2,r=1. Its D_1=26. The next actual prefix is EOOEEOEE,
with j_2=8,p_2=3,C_2=291. Consequently

    D_total=1284+256 c_(a_2).

Set a_2=1264,r_2=1. For i=3 and i=4 choose the least positive unit w
modulo 2^L satisfying

    w=-B_W*3^(-i-o_W) mod2^L,
    3^(i+3)w>D_total,

adding copies of 2^L and omitting multiples of 3 as needed. Here W is
the resulting actual word of length L=1276. This recipe is finite and
unambiguous. The retained exact integers and words are replayed in the
evidence. Each single edit is nonintegral, whereas the combined edit is
a positive native endpoint and pays Q<R/4. Thus provisional
nonintegrality is not by itself a sound whole-continuation pruning rule.

## Cost of this all-reserve construction

For the same first gadget and second prefix, suppose i>=3 and choose an
even a>=2 satisfying 3^(i+3) | D_total. If the word is native, its shift
just after the second O E^a is

    y=1+(3^(i+4)w+361)/2^(a+9),
    2^(a+9)=(3D_total-3596)/2.

D_total is positive even, so D_total>=2*3^(i+3). For w>=1,

    y<=1+(3^(i+4)w+361)/(3^(i+4)-1798)
      <=1+(2187w+361)/389<8w<=R.

The middle ratio decreases as 3^(i+4) increases; the strict inequality
is equivalent to 925w>750. The next actual letter is O, so y is even.
Its positive odd head y-1 belongs to a canonical fiber of rank
kappa(y)<=y<R. This family therefore already has ordinary forward
rank payment. The composition repairs integrality but does not cover
the remaining unpaid originals.

There is a useful exact limitation of adding remote positive edits. If
v3(D_n) is strictly smaller than every
p_n-p_l+n-l+v3(D_l), l<n, it equals v3(D_total). Earlier edits cannot
repair these low digits. The successful example uses tied valuations.

## Controls and scope

For 3x-1 use a=n-1. The identity changes (x-c_a)/3 to (x+c_a)/3;
the positive offset and rank conclusions cannot be transported unchanged.
The cycles through 5 and 17 survive. For 5x+1 use a=3n+1 with native
a=1 mod3. The same words have constant difference

    5^r(-4*2^(a+1)-7)-2^(a+r+2),

which is not (1). The native cycles through 13 and 17 survive as well.
These are exact checks of scope, not universal incoming-source exclusions.
All rank conclusions concern a single positive integer's actual word.
Neither a congruence family nor a rational provisional input supplies the
unproved occurrence rule for every such integer.
