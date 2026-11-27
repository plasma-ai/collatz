---
name: theory/models_computation/source_elimination/L5494_variable_terminal_guards/_proof
desc: "Exact neighbor-pair synchronization, two forward exponent adapters, original-rank bounds and a pointwise parameter-to-source-size estimate."
tags: []
sources: []
created: 2026-10-27T07:53:00Z
updated: 2026-10-27T07:53:00Z
---

# theory/models_computation/source_elimination/L5494_variable_terminal_guards/_proof

***

Use T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x. If y is
the odd part of x and y+1=2^k 3^s v with gcd(v,6)=1, its canonical
rank is rho(x)=2^(k+s)v. All integers below are positive.

## Original and two forward adapters

The original family from
[[theory/models_computation/source_elimination/L5493_terminal_companion_switch/_index|L5493]]
has

    B=5147983394940318+18530201888518410*j,  A=2B/3+3,
    K=(2^(B+19)-117065)/3^32,              n=2^36*K-5,
    p=(2^(B+14)-4729)/729,                R=n+1.

At source clock B+55 its value is S=3^A-7, with no earlier rank
payment. The old companion p has terminated; rho(p)>2^B. In particular
B>120 and A>4. The finite description fixes one ordinary positive
integer for each j; an increasing sequence of j is not a single orbit.

The two native forward adapters are as follows. Each pair of words ends
at odd values z,X satisfying X=2z+1.

| Guard | h | c | E | Source word from S | Word from m_E=2*3^(E-1)-1 |
| --- | --- | --- | --- | --- | --- |
| A=11 mod16 | 2 | 5 | A | EEOEE | OEOEE |
| A=19 mod64 | 4 | 37 | A-2 | EEOEEEE | OEOEOEO |

In both rows the words have length h+3 and

    z=(3^(A+1)-17)/2^(h+3),
    z+1=3*(3^A+c)/2^(h+3),   v3(z+1)=1.

Substitution verifies the first row. For the second, the last three
companion values are (3^A+5)/16, (3^A+5)/32 and
(3^(A+1)+47)/64=2z+1. Its residue guard supplies every division
and odd letter. Both companions are eligible against the unchanged original:

    rho(m_E)=2^E <=2^A <2^B <rho(p)<R.

The second row decreases the exponent by two. It uses a different
companion, with its own clock from zero; the original clock is not reset.

## An unbounded neighbor-pair merger

Write z+1=2^ell w with ell>=1 and w odd, so v3(w)=1. The
source's exact odd run has length ell, and the companion's has length
ell+1. Their even exits are respectively

    F=3^ell*w-1,       3F+2=3^(ell+1)*w-1.

The stated guard w=5*3^(-ell-1) mod8 implies F=2 mod4 and
3F+2=4 mod8. Thus the source suffix O^ell EO and the companion
suffix O^(ell+1) EE are native words and end at the same odd integer

    M=(3F+2)/4=(3^(ell+1)*w-1)/4.

The total source clock is B+55+(h+3)+(ell+2)=B+ell+h+60.
The companion clock is (h+3)+(ell+3)=ell+h+6. This is a literal
unequal-time merger. No assumption about either subsequent orbit enters it.

## Exact ranks and early coverage

Before z, the only source ranks after S are

    (3^(A-1)-1)/2,       rho(z)=(3^A+c)/2^(h+2).

Every odd-run value through F has rank rho(z). Since F/2 is odd
and F/2+1 has ternary valuation zero, the rank at F/2 and M is
(3^ell*w+1)/2. It exceeds rho(z)=2^(ell+1)w/3 because
3^(ell+1)/2^(ell+2)>=9/8. The first displayed rank also exceeds
rho(z) for A>4 and c<=37. Hence rho(z) is the minimum throughout
the new source word.

Put C=2^55/3^32. L5493 gives R<C*2^B-4. The exact inequality

    (27/64)*(9/8)^40 > C

and B>120 give 3^A/64>C*2^B. Since h<=4, every new source
rank is greater than R. Together with L5493 this proves the claimed
absence of ordinary rank payment through the merger, including its endpoint.

## Every run length is inhabited

For a fixed ell>=1, choose the odd residue w0=5*3^(-ell-1) mod8.
The entire guard is the single congruence

    3^A = 2^(ell+h+3)*(w0/3)-c mod2^(ell+h+6),

where division by three is modular. Its right side is11 mod16. For
N>=4, exponentiation by three maps the residues A=3 mod4 bijectively
onto the residues11 mod16 modulo2^N, with exponent period2^(N-2).
For completeness, 3^4=1+16*5, and squaring an element1+2^r u
with r>=4 and u odd gives exact valuation r+1. Induction therefore
gives the order2^(N-4) of81 modulo2^N, which proves that coset
bijection. Each lifting step chooses exactly one of two exponents.

Thus the guard is one exponent class modulo2^(ell+h+4). It implies
the adapter's guard and the exact value of ell, as w0 is odd. The
actual original progression has A=A0+12353467925678940*j and its
step has two-adic valuation two. It meets that class in one j class
modulo2^(ell+h+2), with infinitely many nonnegative representatives.
No infinite adic branch is being promoted to an integer.

## Word cost and original-source tail

For A>4 and c<=37 one has 3^A+c<4^A. Since
ell+h+3=v2(3^A+c),

    ell+h+3 <2A,      ell<=2A-6=4B/3.

The source word length is at most7B/3+64, hence O(log R), since
R>2^B. The companion word has the same bound. More importantly,
ell>=H forces B>=ceil(3H/4) and R>2^ceil(3H/4).

Each original has its own atom4/R^2, and distinct originals have
distinct integer R. With Q=2^ceil(3H/4), the total original mass
in either language's union with ell>=H is therefore at most

    sum_{r=Q+1}^infinity 4/r^2 <= integral_Q^infinity 4/x^2 dx=4/Q.

This uses original-source size, not binary cylinder frequency or a
destination's native weight. Reassignment leaves the original atom
unchanged. The bound is a tail in this single macro's parameter; it
places no bound on the number of later unresolved returns.

## Native controls

Every original uses the plus-three OO entry at n=3 mod4. Under the
native 3x-1 and5x+1 maps the first image there is even, so neither
control satisfies that entry. The complete cycles through5,17 and
13,17 respectively retain their positive mass. The merger is a rank
reassignment, not absorption; only a subsequent literal absorber has
signed terminal flux. The proof has author standing only.
