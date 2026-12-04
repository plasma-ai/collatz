---
name: theory/models_computation/L9732_coupled_exponent_transfers/_proof
title: "Proof of L9732"
desc: "Exact rational flattening, the integral mask criterion, and a residue-based ordinary descent supplier."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:45:00Z
---

# Proof of L9732

***

All indices are cyclic. Write F_a(x)=(3x+1)/2^a, E=sum a_i,
D=2^E-3^n, and X=max x_i. The complete maximum is 3X+1.
For positive exponents and D>0 the unique positive rational cycle is
x_i=c_i/D, where c_i is the rotation of

$$c(a)=\sum_{j=0}^{n-1}3^{n-1-j}2^{S_j},\qquad
S_j=\sum_{i<j}a_i.$$

Every c_i and D is odd. These rational cycles have exact native valuations:
the next label has odd numerator and odd denominator. A single positive
integer closed cut implies every cut is an integer, since forward
denominators divide powers of two and backward denominators powers of
three. Positive integer cyclic labels are odd, with exact native exponents.

## Rational minimax

Let theta=E/n and d_k=S_k-k theta, periodically extended. Rotate a word
after a minimum of d_k. Every prefix of this rotation v is at least
ceil(jE/n), so

$$c(v)\ge C_+=\sum_{j=0}^{n-1}3^{n-1-j}2^{\lceil jE/n\rceil}.$$

The upper mechanical word u_j=ceil((j+1)E/n)-ceil(jE/n) has every
rotated j-prefix at most ceil(jE/n), by the ceiling addition inequality.
Its maximum numerator is therefore exactly C_+, attained at u itself.
Equality for any competing word forces equality in every positive term
at the selected rotation, hence every prefix equals ceil(jE/n); that
rotation is u. This proves uniqueness up to rotation, including powers
of a shorter word. The upper and lower mechanical words are rotations:
after reducing E/n=p/q, choose an integer k with kp=-1 modulo q and
compare their prefix differences. No computational extremum is assumed.

## Range and a specified decreasing transfer

If a positive rational cycle has X<2m, m=min x_i, its word is mechanical.
Reduce to its primitive orbit; its labels are distinct. Put
t_i=log_2(x_i/m) in [0,L], L<1. The increasing lift
f(t)=log_2(3*2^t+1/m) has f(L)-f(0)<1 and
f(t_i)=t_(i+1)+a_i. Reduction modulo one preserves the circular order
of these finitely many points. Thus the successor on sorted ranks is a
rotation j to j+k modulo n. Its integer part is b before the single wrap
and b+1 after it, giving E=bn+k and the mechanical exponent sequence

$$a_i=b+\left\lfloor\frac{j_0+(i+1)k}{n}\right\rfloor
        -\left\lfloor\frac{j_0+ik}{n}\right\rfloor.$$

Repetitions reduce to the primitive statement. Equality X=2m is impossible
because both numerators over the odd denominator D are odd. Consequently
every nonmechanical word satisfies X>2m.

Choose x_j=m and put i=j-1. Its incoming exponent a_i is at least two,
since exponent one increases every positive label. Change (a_i,a_j) to
(a_i-1,a_j+1). The target is still a positive word of the same type. At
the two-step window its numerator decreases by 2^(a_i-1), and composition
with the other n-2 steps gives

$$c'_i-c_i=-3^{n-2}2^{a_i-1},\qquad
y_j=2m-\frac{3^{n-1}}{D}.$$

Every other target label is strictly below its source label, by propagation
of the negative difference through the unchanged positive-slope steps.
The exceptional label is positive by the positive-word fixed-point formula
and is less than 2m<X. Thus the complete maximum decreases. Repetition
terminates at the mechanical word because the set of words of a fixed
type is finite. If the source is ordinary, D divides c_i, while the
displayed change is a unit modulo D. Therefore gcd(c'_i,D)=1, and the
target cut has reduced denominator exactly D. For D>1 this move cannot
be an ordinary supplier.

## Coupled binary transfers

For h_i in {0,1}, define

$$S_h=\sum_{i=0}^{n-1}3^{n-1-i}2^{S_i}h_i,\qquad
u_0=S_h/D,\qquad 2^{a_i}u_{i+1}=3u_i+h_i.$$

The periodic Green formula has strictly positive weights. For a nonempty
proper mask, 0<u_i<x_i at every cut. Put

$$b_i=a_i+h_i-h_{i+1},\qquad
y_i=2^{h_i-1}(2x_i-u_i).$$

Direct substitution gives 2^(b_i)y_(i+1)=3y_i+1: the constant
difference is 2^(h_i-1)(2-h_i)=1 for either binary value. The counts
are unchanged, and the target is positive. Assume all b_i>=1.
For an ordinary source, D|S_h implies every u_i is integer, by forward
dyadic and backward triadic denominator recovery. Modulo two, u_i=h_i,
so every y_i is integer. Conversely integral y_i gives integral u_i,
and periodicity gives D|S_h. The cyclic target equations give oddness
and exact valuations.

At h_i=0, y_i=x_i-u_i/2<x_i<=X. At h_i=1 the exact necessary and
sufficient height condition is u_i>2x_i-X. This checks every target
label and hence every unhalved production, not only an endpoint.
A sufficient support is {i:2x_i<X and a_(i-1)>=2}; it is not necessary.
A singleton support cannot be integral when D>1, since its weight is a
unit modulo D. Existence of a suitable coupled mask is not proved in
general.

## An ordinary residue language

Consider a cyclic concatenation of A=12 and C_k=3(15)^k2, k>=0, under
the source hypotheses in the claim. Use the actual residues r_i=x_i mod9.
The blocks have the following closed residue paths:

$$A:\quad 4\xrightarrow{1}2\xrightarrow{2}4,$$
$$C_k:\quad 4\xrightarrow{3}5
 (\xrightarrow{1}8\xrightarrow{5}5)^k\xrightarrow{2}4.$$

Each arrow satisfies r'=(3r+1)/2^a modulo9. This assignment is unique
because D is invertible modulo9, so it is the actual source assignment.
Define the integer

$$U_i=x_i-\frac{x_i-1}{2}+\frac{x_i-r_i}{9}
     =\frac{11x_i+9-2r_i}{18}.$$

Its recurrence digit is

$$h_i=\frac{3r_i-8+2^{a_i-1}(9-2r_{i+1})}{9},\qquad
2^{a_i}U_{i+1}=3U_i+h_i.$$

On A the mask is (1,0); on C_k it is (0,(0,0)^k,1).
It is nonempty and proper, and every 0-to-1 transition has incoming
exponent 2,3 or5, so all b_i>=1. The binary construction therefore
gives positive ordinary closure with exact native valuations.

If h_i=0, then y_i=(25x_i-9+2r_i)/36<x_i, using x_i>=1 and r_i<=8.
A selected cut is of one of the following two kinds.

- At the first cut of A, r_i=4 and a_i=1. Its target
  y_i=(25x_i-1)/18 is less than x_(i+1)=(3x_i+1)/2 by
  (2x_i+10)/18.
- At the last cut of C_k, r_i=5 and the incoming exponent d is3 or5.
  Its target y_i=(25x_i+1)/18 is less than
  x_(i-1)=(2^d x_i-1)/3 by at least (23x_i-7)/18>0.

Every target label is thus less than X. Both counts are unchanged and
E<2n excludes the terminal target, which would have every exponent2.
This proves strict whole-height ordinary nonterminal descent on the
entire stated language. The integer lower bound is essential to this
proof: the rational cycle for32 has labels11/23,7/23 and its transformed
word23 preserves the maximum. The all-A multiplier is (9/8)^m>1, so
that isolated subcase has no positive fixed point; it is not an argument
against arbitrary ordinary words.

## A broader exact transfer interface

For q=2^alpha 3^beta use the actual residue r_i^(q)=x_i mod q and put
U_i^(q)=(x_i-r_i^(q))/q and
g_i^(q)=(3r_i^(q)+1-2^(a_i)r_(i+1)^(q))/q.
Both are integers on an ordinary source and satisfy the same recurrence.
Suppose an integer combination U,g has g_i=-2^(d_i), with integers d_i>=0.
Set y_i=-U_i/2^(d_i) and b_i=a_i-d_i+d_(i+1). Then
2^(b_i)y_(i+1)=3y_i+1. Positivity follows from the negative Green sum
for U. If all b_i>=1, the target's possible denominators are dyadic
from its definition and divide the odd D from its cyclic word, so all
labels are integers. Counts are unchanged, and E<2n excludes terminality.
The remaining obligations are the digit pattern and max y_i<X. Their
universal availability is open; the formula itself is not a selector.

The elementary proofs use no external analytic premise. All results here
remain author-recorded; the executable evidence checks specified finite
instances and controls, without independent or formal certification.
