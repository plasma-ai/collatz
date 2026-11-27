---
name: theory/g1_tower/L3331_adaptive_depth_source/_proof
desc: A finite root-avoidance choice preserves the complete-prefix margin, H1, and bounded real-source mass.
tags: []
sources: []
created: 2026-10-29T01:20:07Z
updated: 2026-10-29T01:20:07Z
---

# theory/g1_tower/L3331_adaptive_depth_source/_proof

***

This is an author-recorded proof. Write L=log2(3). A contact pair
has grade max(deg Q,deg R+1), and its length means the Euclidean
length of the Q coefficient vector. All prefixes are retained.

## Choosing a word without circularity

For k>=3, n<T and the hypotheses of L10758 and L10759 hold.
The complete integer contact kernel K_k depends on G_k alone.
Its rank is kappa and its jth successive minimum is attained.
Choose j independent pairs at that length. These choices can be
canonical: among ordered independent tuples minimizing the maximum
squared length, take the lexicographically first coefficient tuple.
There are finitely many tuples below any fixed length bound.

L10759 proves that their polynomial module has rank two and that
the common residual F_k is a nonzero polynomial of degree at most20.
The twenty-one positive rational numbers

    w_delta=2^(2(k+8+delta)+9)/3^(2(k+8+delta)+2),
    0<=delta<=20,

are distinct, since w_(delta+1)/w_delta=4/9. A polynomial of degree
at most20 cannot vanish at all of them. Thus the least allowed
delta_k exists. It depends on G_k and the fixed short-space choice,
not on any earlier prefix or on the bank to be excluded. For k=1,2
we set delta_k=0; no contact space with n<T is asserted there.

At w=w_(delta_k), some two selected pairs have nonzero cross.
Indeed a common root of all crosses would divide their polynomial
gcd over Q. This argument retains the entire gcd, not a proposed
support or a particular coefficient divisor.

## The exact depth price

Let m_k,s_k,A_k be the odd count, shortcut length and integral
intercept before stage k. Set T_j=4^j-1. Then

    m_k=27+sum_(j<k)2(j+9+delta_j)T_j,
    s_k=m_k+11+7 sum_(j<k)T_j,
    2^s_k Y_(s_k)=3^m_k Y_0+A_k.                       (1)

The initial counts are27,38. These identities follow by counting
both blocks in each gap pair, independently of its sign. Write
m_k^0,s_k^0 for delta identically zero and
D_k=sum_(j<k)delta_j T_j. Then both counts increase by2D_k.

For either eta, the normalized multiplier and absolute intercept
of B(d,g), d>=8 and g in {2,3}, are

    R=2^(d+g+2)/3^(d+1)<1/2,
    I=2^d[3+4(2^g-1)]/3^(d+1)<1/2.                    (2)

Consequently 2^s_k<=3^m_k and |A_k|<=3^m_k, including the
initial prefix. With d=d_k, set

    u=3^(d+1), z=2^(d+4)/u, w=2z^2,
    Sigma=46+61z, Xi=z-16.

For a selected pair the exact original-bank form is

    L_QR(Y)=(3^m_k Y+A_k)Q(w)(1-w)
        +eta 2^s_k z[ Sigma Q(w)+Xi(1-w)R(w)]/32.     (3)

The derivation of L10760 uses only this stage's contact and the
complete prefix identity, so applies with these variable depths.
Multiplication by32u^(2n+2) gives integral coefficients. Contact
and the complete subsequent source give the safe guaranteed valuation

    E_k=s_k+T(2d+9)+d+4-20.

The stage endpoint and contact residual have valuation at least
s_k+T(2d+9)+d+4 after clearing. The future source begins with
a deep run of depth d_next>=k+9; the factor32 in the clearing
makes its guaranteed valuation at least s_k+T(2d+9)+d_next+5.
The smaller of these bounds is obtained by subtracting
max(0,d-d_next-1)<=18 from the former. Subtracting20 is a safe
uniform allowance. A downward depth jump cannot be ignored when
using the stronger fixed-depth precision of L10760.

The coefficient norm is at most

    128*3^m_k*u^(2n+2)*(n+1)^(3/2)*lambda_j.          (4)

Here z<1/4, w<1/8, |Sigma|<67 and |Xi|<17, and Xi is nonzero.
The contact matrix and lambda_j do not change with d. L10760 gives

    log2 lambda_j <=
      [((T-n)/2)log2(n+1)+(kappa/2)log2(kappa)]/21.   (5)

Subtracting the log of (4) from E_k, and using the same conservative
twenty-bit allowance for delta=0, the change is exactly

    2(1-L)D_k+delta_k[2T+1-(2n+2)L].                 (6)

Since 0<=D_k<20T/3, delta_k<=20 and n=(T+1)/2+2k+21,
this is O(T), uniformly over all allowed choices. The zero-depth
perturbation formula gives the leading lower bound

    [(8-5L)/3-1/42] kT+O(T).                         (7)

For example this follows directly from
m_k^0=(2k/3+46/9)T+O(k^2),
s_k^0=m_k^0+7T/3+O(k), and
the right side of (5) equal to kT/42+O(T).
Thus (7) holds uniformly for the adaptive word. The exact integer
inequality 3^200<2^317 implies (8-5L)/3>1/40, so its coefficient
gamma exceeds1/840. In particular the lower bound tends to infinity.
No finite threshold or finite decimal margin is needed.

Dividing a nonzero form by its complete coefficient gcd g changes
guaranteed valuation minus log norm by log2(g)-v2(g), which is
nonnegative. This is coefficient content, not content of its value.

## Nonzero values and irrationality

The linear map from (Q(w),R(w)) to the two coefficients of (3)
has nonzero determinant, with factors3^m_k, eta, 2^s_k, z, Xi
and (1-w)^2. The two selected pairs with nonzero cross therefore
give independent coefficient forms. They cannot both vanish at
any one bank, and neither is the zero coefficient form.

If the compatible bank were a fixed rational c/e in Z_2, take it
in lowest terms with e odd. For each stage choose one of the two
primitive forms P with P(c/e)!=0. Then eP(c/e) is a nonzero
integer. Its real absolute value is at most
max(|c|,|e|)||P||_1, while its two-valuation is at least the
guaranteed primitive valuation. Formula (7) contradicts these
two bounds as k tends to infinity. Hence theta is irrational.
This step uses one fixed rational bank at all precisions.

## H1 and the real source

In the compatible parity word, a point in O^d with h odd steps
remaining has depth exactly h; an even position has depth0 and
the isolated odd position has depth1. The next long run begins
h+g+2 steps after the former point. If that point is pd, comparison
with this next start gives

    3h>=3d_next-2(h+g+2),
    5h>=3d_next-2g-4>=3(k+8)-10                      (8)

for a point in stage k. A shallow odd or even position reaches
the next deep start within five steps, which beats its score at
every sufficiently late stage. Thus every late pd time has depth
at least (3k+14)/5, whether or not it is near a stage boundary.

Depths are O(log(t+2)) in shortcut time t: stage k has depth at
most k+28 and earlier stages have total length at least a constant
times4^(k-1). Hence 3 depth(t)-2t tends to negative infinity.
Every future score maximum is attained; taking such a maximizer
gives a pd time beyond every index. This proves recurrent pd
times and H1. It does not claim that every block start is pd;
bounded upward jumps in depth can defeat that stronger claim.

Each complete block contributes I times the product of preceding
R's to the absolute real source, with R,I as in (2). Partial
blocks only decrease that positive sum. Therefore S_H<=
sum_(j>=1)2^(-j)=1 for every odd-index cutoff H. The compatible
2-adic source retains every prefix term, and converges there
because shortcut time tends to infinity.

## Controls and scope

Changing eta changes source and intercept signs; all absolute
estimates, root tests and the proof of irrationality remain valid.
The words have unbounded depths and are aperiodic, so the argument
does not exclude the periodic signed-three cycles.

For a=5 the same algebra and bounded-depth price hold, with chart
Y=3x+eta. The leading coefficient before the lattice cost is
(8-5log2(5))/3<0, since 5^5>2^8. Thus this proof gives no
five-map contradiction. The original admissible root remains
Delta(s)=9(s-7)/4096 at s=7,M=1,Y=8.

Depth freedom belongs to the definition of this formal word. An
actual H1 orbit supplies its own ordered source and clocks; it
cannot be changed by choosing delta. The all-H1 primitive-size
supplier, L527 and the separate nonlinear L1467 remain open.
