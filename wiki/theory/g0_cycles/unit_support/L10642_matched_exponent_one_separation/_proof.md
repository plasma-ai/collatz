---
name: theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/_proof
desc: |
  Three integer Hermite divided-difference forms exclude all large matched cores at incoming exponent one; exact logarithmic certificates close the finite remainder.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:08:39Z
---

# theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/_proof

Standing: author-proved, using [[../library/matveev_2000_linear_forms/_index|Matveev (2000), Corollary 2.3]] only for the
explicit finite remainder. No independent review or higher tier is claimed.
The large-parameter argument is elementary and uses no outside approximation
theorem. It does not assert separation for unequal cores or arbitrary a, and
does not force a hypothetical cycle into this domain.

## Statement

Let g>1 be odd, 3 not divide g, and 3 divide 2g-1. Let j,J be positive odd
integers prime to 3. Set U_-1(X)=0, U_0(X)=1 and
U_(h+1)(X)=2X U_h(X)-U_(h-1)(X). Define
W_(2h+1)=U_h+U_(h-1) and V_(2h+1)=U_h-U_(h-1). Then

    W_j(6g+1) = V_J(4g-1)                         (1)

implies j=J=1. Equivalently the prescribed matched junction parametrization
with r=s=1 and a=1 has no proper point. This assertion includes, and is
stronger than, its restriction to actual full fundamental indices. It does
not replace those guards in a source argument.

The proof splits at g=100000. The finite part is a classification by a proved
global index bound and exact reduction, not a bounded search.

## An explicit three-form construction

First work with any integer c>=2 and real g>=5. Put d=c+3 and

    u_0=0, u_1=1/3, u_2=-1/c, q_i=g+u_i,
    f_0=1, f_1=sqrt(g/(g+1/3)), f_2=sqrt(g/(g-1/c)).

For each integer m>=0 and ell=0,1,2 let C_(ell,i)(g) be the polynomial

    sum over k+h+v=m of
      binom(m+ell-1/2,k) (-1)^(h+v)
      binom(m+h,h) binom(m+v,v)
      (g+u_i)^(m+ell-k)
      / [(u_i-u_j)^(m+1+h) (u_i-u_l)^(m+1+v)],    (2)

where j,l are the other two node labels. Thus C_(ell,i)/sqrt(q_i) is the
residue at q_i of

    z^(m+ell-1/2) / product_i (z-q_i)^(m+1).

There is no ambiguity from the dummy label l versus the shift ell in (2).
Define

    Delta_m = 4^m d^(2m+1)/(3c)^(m-1),
    P_(ell,i) = Delta_m C_(ell,i),
    Q = 20 d^3 (g+1),
    E = 3c (g-1/c)^2/(4d^2).

The three statements needed below hold for every m, not just the computed
test degrees.

### Integer coefficients

Each P_(ell,i) belongs to Z[g]. For 0<=k<=m, the denominator of the
half-integral binomial in (2) divides 4^k, hence 4^m. This follows, for
example, from the generating identity (1+z)^(m+ell-1/2): the coefficients
of (1+z)^(-1/2) are integers divided by 4^k, and multiplication by the
integer polynomial (1+z)^(m+ell) preserves that property.

At node 0, the two inverse differences are -3,c, so their product in a term
contains 3^(m+1+h)c^(m+1+v). After division by (3c)^(m-1), both exponents
remain nonnegative. At node 1 the inverse differences are 3,3c/d.
The expansion of (g+1/3)^(m+ell-k) costs at most 3^(m+ell-k).
After applying Delta_m the remaining exponent of 3 is at least
m+3-ell>=0, the remaining exponent of c is at least 2, and the remaining
power of d is m-v>=0. Node 2 is the same calculation with c and 3
interchanged. This also covers m=0, where the denominator (3c)^(m-1)
means multiplication by 3c. Thus every summand clears integrally.

### Uniform size and remainder bounds

For each i let alpha,beta be the absolute inverse node differences.
Direct inspection gives alpha+beta<=d and alpha*beta<=3c.
All q_i lie between g-1/c and g+1, and g-1/c>=9/2. Since
binom(m+ell-1/2,k)<=binom(m+2,k) for k<=m, the absolute coefficient sum
in (2), after factoring (alpha*beta)^(m+1) q_i^(m+ell), is bounded by
the coefficient of z^m in

    (1+z/q_i)^(m+2) (1-alpha*z)^(-m-1)
                            (1-beta*z)^(-m-1).

Evaluate this nonnegative generating series at rho=1/(2d). The product
(1-alpha*rho)(1-beta*rho)>=1/2, and rho/q_i<=1/45. Since
(46/45)^2<3/2 and 46/45<5/4, the coefficient is at most 3(5d)^m.
It follows that

    |P_(ell,i)(g)| <= 27 c^2 d (g+1)^2 Q^m.        (3)

The sum of the three residues is the Hermite divided difference of
F(z)=z^(m+ell-1/2) at the three nodes, each repeated m+1 times. The
repeated-node mean-value theorem follows by applying Rolle's theorem
3m+2 times to the interpolation remainder. Consequently

    sum_i C_(ell,i)/sqrt(q_i)
      = binom(m+ell-1/2,3m+2) xi^(-2m+ell-5/2)

for some xi between the smallest and largest q_i. The binomial has
absolute value at most 1: at index m+ell its value is
binom(2(m+ell),m+ell)/4^(m+ell)<=1, and the absolute ratios of successive
coefficients are below 1 thereafter. Also 3m+2>=m+ell.
Multiplication by Delta_m sqrt(g), and ell<=2, gives

    |sum_i P_(ell,i) f_i| < 6 c d E^(-m).          (4)

### The three coefficient rows are independent

For fixed m,c,g with all q_i positive and distinct, the 3-by-3 matrix
(C_(ell,i)) is nonsingular. Here is a direct proof, which avoids assuming
an unproved all-degree Padé normality statement.

If it were singular, choose a nonzero polynomial h(z) of degree at most 2
whose corresponding linear combination of the three rows is zero.
All residues at q_i of z^(m-1/2)h(z)/product(z-q_i)^(m+1) vanish.
After z=w^2, the rational function

    2 w^(2m) h(w^2) / product_i (w^2-q_i)^(m+1)   (5)

has zero residues at all six distinct poles, positive and negative square
roots included. (It is even, so opposite residues have opposite signs.)
It therefore has a rational primitive H(w), chosen to vanish at infinity.
Since (5) is even, that primitive is odd. Its poles have order at most m,
so

    H(w)=w P(w^2)/product_i(w^2-q_i)^m

for a polynomial P. At zero, (5) vanishes to order at least 2m. Oddness
then implies H(w)=O(w^(2m+1)), and t^m divides P(t). At infinity, (5)
is O(w^(-4m-2)), so H(w)=O(w^(-4m-1)), forcing deg P<=m-1.
Thus P=0, contradicting the nonzero derivative (5). This proves
nonsingularity. Scaling by Delta_m does not change it.

## Integer junctions and the large-g exclusion

The recurrence gives the polynomial identity
(z+1)V_j(z)^2-(z-1)W_j(z)^2=2 for odd j. It follows by substituting
U_h,U_(h-1) and using U_h^2-2zU_hU_(h-1)+U_(h-1)^2=1, an induction
from the defining recurrence. Thus (1) supplies positive integer coordinates
t=W_j(6g+1)=V_J(4g-1), R=V_j(6g+1), S=W_J(4g-1) in (6).
The recurrence also makes these coordinates odd. No inverse classification
of arbitrary Pell solutions is needed for this direction.

Now take g to be an integer. Suppose a matched positive integral point satisfies

    (3g+1)R^2-3g t^2=1,
    cg t^2-(cg-1)S^2=1.                           (6)

The literal offsets and positive integer coordinates matter here. They give

    |R-t f_1| < 1/(g t),
    |S-t f_2| < 1/(g t).

For example the first difference equals 1/((3g+1)(R+t f_1));
the second has absolute value 1/((cg-1)(S+t f_2)). Form the three integers

    L_ell=P_(ell,0)t+P_(ell,1)R+P_(ell,2)S.

Equations (3),(4) show

    |L_ell| < 6cd t E^(-m)
       + [54 c^2 d (g+1)^2/g] Q^m/t.              (7)

They cannot all be zero, by the nonsingularity just proved.

Now specialize to c=2. Then d=5,

    Q=2500(g+1), E=3(g-1/2)^2/50,
    54 c^2 d (g+1)^2/g =1080(g+1)^2/g < Q

for g>=5. Hence

    |L_ell| < 60 t E^(-m)+Q^(m+1)/t.              (8)

In a nonbase solution of (1), both indices exceed 1, and j<J:
W_J(6g+1)>V_J(4g-1) for J>1. Evaluation at 1 and -1 modulo 2g gives
j=(-1)^((J-1)/2)J modulo 2g; its difference is nonzero, so J>=g.
With beta=4g-1+sqrt((4g-1)^2-1)>6g, the incoming parametrization gives

    t^2=(beta^J+beta^(-J)+2)/(8g),
    t > g^((g-1)/2).                              (9)

For g>=100000, direct quadratic inequalities give E>2Q and Q<g^2.
Choose m>=0 maximal with 4Q^(m+1)<=t. It exists by (9), and

    t<4Q^(m+2)<g^(2m+5), so m>(g-11)/4.

For every g>=100000 one has
2^((g-11)/4)>g^5>960Q^2. The first inequality holds at 100000
(already 2^100>10^30), and the logarithmic difference has positive
derivative log(2)/4-5/g there and thereafter. Consequently (8) yields

    |L_ell| < 240 Q^2/2^m + 1/4 < 1/2

for all three ell. All three integers vanish, contradicting nonsingularity.
Thus no nonbase solution of (1) exists for g>=100000.

## Complete finite remainder

The remaining admissible parameters are exactly g=5 mod 6, 5<=g<100000,
16666 values. The [executable evidence](evidence/_index.md) checks every one.

For these g, log alpha,log beta<16 and log beta>3. Matveev's real n=3,
degree<=4 corollary applies to the nonzero form

    0<L=j log alpha-J log beta+log(2/3)
         < (10/3) beta^(-J).

To obtain this strict, nonzero form, write delta_1=sqrt(3g+1)+sqrt(3g)
and delta_2=sqrt(2g)+sqrt(2g-1). Their squares are alpha,beta. The
recurrence gives t=(delta_1^j-delta_1^(-j))/(2sqrt(3g))
and t=(delta_2^J+delta_2^(-J))/(2sqrt(2g)). Put
x=delta_1^j/sqrt(3g), y=delta_2^J/sqrt(2g). Then
x-1/(3g*x)=y+1/(2g*y), so x>y and
0<log(x/y)<(1/(3g)+1/(2g))/y^2.
Multiplying by two gives the displayed bound on L. Each unit has absolute
logarithmic height half its positive logarithm; the rational number 2/3
has height log 3.

Choose heights 32,32,8 and C_1<=2^38. The lower-bound constant
C0=2^38*16*32*32*8*3 is below 10^18. In a nonbase solution N=J, so
3N<2+C0(1+log N). This is impossible for N>=10^22: check the reverse
inequality at 10^22 using log(10^22)<66, and then use its positive
derivative. Thus N<10^22 for every untested point in the finite range.

All logarithms used in reduction are enclosed by directed integer arithmetic
at scale 2^256. After reduction to [1,2], the atanh expansion has 100 terms;
its remaining tail is at most 9/[4*201*3^201]. Each multiplication and
division is rounded outward. Quadratic square roots are enclosed by isqrt.
An exact continued fraction of an interval midpoint proposes an integer q;
acceptance uses only the rigorous intervals to prove

    epsilon=||q log(2/3)/log beta||
              -10^22 ||q log alpha/log beta|| > 0.

The distance-to-integers inequality then gives epsilon<4q beta^(-J).
Using the integer lower bound beta>8g-3 supplies a strict finite cutoff
for J. Both odd-index recurrences are enumerated exactly below it, using
j<J for nonbase points. All 16666 curves return only
(j,J,t,R,S)=(1,1,1,1,1). The largest strict cutoff is J<16; the
candidate finder needed at most six convergent trials after q>6*10^22.

The evidence writes the range, count, extremal certificates and sample
witnesses to ignored output. That summary is not an acceptance input;
rerunning evidence/main.py constructs and verifies every certificate from
its exact inputs. The external premise is the additive real version of
Matveev's Corollary 2.3, printed page 1219, with B* in place of B.
The source's theorem statement and its proof structure in Section 21 were
read; the full machinery in Sections 3--20 is not independently verified
here. No new verification standing for that source is asserted.

## A uniform large-core region for dyadic c

The same construction also gives the following partial extension: if c=2^a
with a>=1 and the matched factor equality has a nonbase pair of positive
odd indices, then necessarily

    g < 1000(c+3)^5/c.                            (10)

Here g>1 is an odd integer prime to 3, and 3 divides cg-1 as before.
To prove (10), first note that j!=J for a nonbase equality. For c=2 this
was shown above. For c>=4, put h=(j-1)/2 and use the recurrence bounds

    W_j(6g+1) <= (12g+3)^h,
    V_j(2cg-1) >= (4cg-3)^h > (12g+3)^h

when j>1. The bounds follow by induction from the recurrence; the ratio
of successive W terms is at most 2x+1 and that of successive V terms
is at least 2x-1 for x>1. The same congruence modulo 2g therefore gives
N=max(j,J)>=g. If N=j, the outgoing unit formula gives
t^2>alpha^j/(24g)>g^(j-1); if N=J, the incoming formula gives
t^2>beta^J/(4cg)>g^(J-1), since alpha>12g and beta>3cg.
Thus (9) still holds.

Suppose instead that g>=1000d^5/c. Then g>100000, Q<g^2, E>2Q,
54c^2d(g+1)^2/g<3Q, and 288cd<g. These inequalities require no
asymptotic convention. For E/Q use g-1/c>=g/2 and g+1<=2g to get
E/Q>=3cg/(640d^5)>=3000/640>2. The other inequalities follow from
d=c+3, d^2/c>1 and g>10.

Take m maximal with 12Q^(m+1)<=t. Again m>(g-11)/4 and 2^m>g^5.
Equation (7) gives

    |L_ell| < 72cd Q^2/2^m + 1/4 < 1/2,

contradicting independence. This proves (10). It leaves the regime
g<1000(c+3)^5/c, rather than excluding arbitrary incoming exponents.

## Scope, controls, and remaining link

This completes one infinite subfamily of the requested integral separation.
It uses multiplier 3, positive offset 1, c=2 at the final exclusion, and
positive ordinary integer coordinates. The all-degree construction (2)--(7)
works for general c and yields (10), but full separation is closed here
only for c=2. It does not settle arbitrary dyadic c, or unequal core powers.

The native 3x-1 and 5x+1 control cycles are not within (6) and all their
full row indices remain 1. The literal rational cycles fail the integer
linear-form premise; clearing their denominators changes the offsets in
(6) and the error term (7). No control is excluded by this theorem.

Every nontrivial positive odd cycle would have an exponent-one row, because
every row with exponent at least two strictly decreases a state >1.
That elementary observation does not force the adjacent cores to be matched
or either full index to be proper. The required cycle-dependent extraction
is still open. The theorem does not settle positive cycle exclusion.
