---
name: theory/models_computation/source_elimination/L5505_linear_negative_preludes/_proof
desc: "A digit-by-digit construction with a separated finisher and an exact native inverse word."
tags: []
sources: []
created: 2026-10-27T20:30:00Z
updated: 2026-10-27T20:30:00Z
---

# theory/models_computation/source_elimination/L5505_linear_negative_preludes/_proof

***

For a word of length P with O positions s_1<...<s_q, numbered from zero,
its affine map and the preimage of -1 are

    W(x)=(3^q*x+c_W)/2^P,
    c_W=sum_{i=1}^q 3^(q-i)*2^s_i,
    N_W=-(2^P+c_W).

Every inverse letter preserves an odd rational denominator. Inverse E
gives an even input; inverse O, (2x-1)/3, gives an odd input. Thus the
preimage has exactly the prescribed native word. No assertion about an
infinite rational orbit is used.

Put d_i=P-s_(q+1-i). We require d_q=P and increasing distances, and use

    Phi=1+sum_{i=1}^q 3^(i-1)*2^(-d_i),
    N_W=-2^P*Phi.

All digit calculations take place modulo 3^(q+1). The targets are
phi=-2^(-P)*U and f=-2^(-P)*F. In particular phi=2 modulo3.
Let S_j be the sum through i=j.

Adding 3^(j-1)*2^(-d) changes no digit below j-1. Its contribution to
digit j-1 is1 for even d and2 for odd d. Within a fixed parity, the
three classes of d modulo6 make 2^(-d) run over the three unit lifts
of that residue modulo9. They therefore give all three possibilities
for the next digit, with the same lower-digit carry. Within one class
modulo6, the three classes modulo18 similarly control one further
digit, since 2^(-6)=19=1+2*9 modulo27.

For q>=3, select d_1 in {4,6,8}. Digit0 of S_1 is then correct;
choose its digit1 different from digit1 of phi. For j=2,...,q-2 choose
d_j-d_(j-1) in {2,...,7}. The previous nonzero discrepancy fixes a
parity making digit j-1 correct. The three choices of that parity give
all next digits, so two retain a nonzero discrepancy at digit j. This
proves the induction and the bound d_(q-2)<=7q-13.

The last term 3^(q-1)*2^(-P) is fixed. Choose d_(q-1) in the interval
[P-19,P-2], which contains every class modulo18 once. The discrepancy
at digit q-2 fixes its parity. The class modulo6 can then make digit
q-1 correct after the last term is added. Of the three lifts of that
class modulo18, exactly one has final digit q equal to f; avoid it.
The resulting S_q equals phi modulo3^q and differs from f modulo
3^(q+1). Since P>=7q+9, the window begins at least four past
d_(q-2). All O positions therefore stay separated by at least one E.

For q=2 the same window chooses d_1 directly. Its required parity is
even, it is at least4, and the modulo6 and modulo18 choices make digit1
correct and avoid the forbidden digit2. This covers the boundary case.

In both cases d_q=P gives first letter O. The distance d_1 is even
and at least4, so the final E-run has odd length d_1-1>=3. The
residue conditions follow from N_W=-2^P*Phi. This proves the statement.

For use in the application, W(0)<1/4: the last odd contribution is at
most1/16, and each preceding contribution is at most3/4 times the
next one. Also 3^q/2^P<1/4. The least admissible P is at most7q+10;
this is a word-length bound before any additional original-size guard.
