---
name: research/g0_cycles/cyclic_lag_minors/affine_row_norms/construction
desc: "Closing-cofactor scope, full norm counterexamples, paid local lattices and the exact preserved-row ceiling."
tags: []
sources: []
created: 2026-10-29T13:16:33Z
updated: 2026-10-29T14:51:49Z
---

# research/g0_cycles/cyclic_lag_minors/affine_row_norms/construction

All results have author standing. The corrected algebra interface is filed as
[[theory/g0_cycles/L12281_closed_cofactor_scope/_index|L12281]];
[[theory/g0_cycles/L12282_preserved_affine_row_norm/_index|L12282]]
proves the preserved-row existence and nonvanishing construction.
The finite tests below do not prove a uniform ordinary-source height supplier.
The native magnitude of a nonzero rational number z means
abs(z)/(2^v_2(z) mu^v_mu(z)).

## 1. Closing cofactor: proved with corrected scope

Let mu be 3 or 5, c a nonzero odd integer, a_j>=1, K the length,
A=sum a_j, B_j=sum_(i<j) a_i, and D=2^A-mu^K nonzero. All sources here are
the exact closed rational sources, not independently chosen residues. Put

    S(X) = c sum_(j<K) 2^B_j X^(K-1-j),
    x_0 = S(mu)/D,  x_(j+1) = (mu x_j+c)/2^a_j,
    t_j = 2^B_j x_j,  T(X) = sum_(j<K) t_j X^(K-1-j).

Then

    (X-mu)T(X) = S(X) + x_0(X^K-2^A).

The coefficient recurrence is t_(j+1)=mu t_j+c2^B_j; the constant
coefficient uses the actual closing row. This proves the identity including
both seams. The coefficients are weighted labels, not the labels themselves.

For odd mu every label has denominator dividing the odd number D. If T is
integral, x_0 is integral; the forward row formula also makes every label's
denominator a power of two. These two facts make every label integral.
The converse is immediate. More generally this integrality equivalence
allows any integer c when mu is odd.

**False without the odd-multiplier qualification:** mu=2,c=1,w=(1,2)
has labels (1,3/2), but T=X+3 is integral. The native 3 and 5 applications retain the odd-multiplier hypothesis.

Use the free rank-K ring

    R = Z[X]/(X^K-2^A),  alpha = [X].

It always satisfies R/(alpha-mu) = Z/DZ, so the closing condition is ideal
membership there. This ideal is **not generally prime**: K=2,A=7,mu=3
gives D=119=7*17. When D=+/-1 the quotient is the zero ring.

**False at noncoprime totals if R is replaced by the ring of the positive
real root:** w=(1,3) has theta=4, Z[theta]=Z and theta-3=1. Thus every
element belongs to that ideal, although D=7 does not divide S(3)=5. Here
T=(5X+22)/7, T(4)=6, while the rank-two algebra norm of T is 12/7.
These are different objects. At gcd(A,K)=1, theta has degree K and the
free ring does identify with Z[theta]. One proof uses integers u,v with
uA+vK=1: pi=theta^u 2^v satisfies pi^K=2 and theta=pi^A; Eisenstein gives
the degree K. No coprime claim covers all primitive cycles.

## 2. Full circulant, selected minors, and the norm-only counterexample

**Proved for one full specified circulant.** Let theta=2^(A/K),
zeta=exp(2 pi i/K), y_j=x_j 2^(B_j-jA/K), and
C_(r,s)=y_((s-r) mod K). Its eigenvalues are

    lambda_k = sum_j y_j zeta^(-kj),
    T(theta zeta^k) = (theta zeta^k)^(K-1) lambda_k.

Writing N for the rank-K algebra norm (the field norm at coprime totals),

    N(T(alpha)) = (-1)^(K-1) 2^(A(K-1)) det C,
    N(alpha-mu) = (-1)^(K+1)D,
    det C = N(S(alpha)) / (D 2^(A(K-1))).

The sign is necessary. On (1,3),
det C=-3/28, whereas N(T)/2^(A(K-1))=+3/28.

**False:** every selected minor is this full determinant or this norm.
For 19/5 on (1,1,3),

    y=(19/5, 62/(5 theta), 196/(5 theta^2)), theta^3=32.

The principal two-by-two minor is y_0^2-y_1*y_2=-3/4, whereas det C=9/80
and N(T)=576/5. Their native norms already differ: 1 versus 1/5. Other
minors can be algebraic, and need their own clearing and integrality proof.
There is no implication from this full determinant to the entire raw
integer-monomial minor class. Existing positive quadratic and
complete affine-image certificates are not retired by this calculation.

**False:** the norm-divisibility condition agrees with closing point
divisibility at all coprime totals. An exact primitive positive rational
example is

    w=(1,1,1,1,2,2,1,4), K=8, A=13,
    D=1631=7*233, S(3)=7553, x_0=1079/233,
    S(X)=X^7+2X^6+4X^5+8X^4+16X^3+64X^2+256X+512.

Here S(3)=7*1079 and S(-3)=-5*233. The polynomial X^8-8192 vanishes at
3 and -3 modulo both factors of D. Thus the resultant is divisible by 7
through X-3 and by 233 through X+3, while S(3)=97 modulo 233. Explicitly

    N(S(alpha)) = -897303938959785591522197504.

It is divisible by D. The unshifted cofactor has integer norm and native
norm 233 despite the source denominator 233. The finite evidence examines at most the first 27 words
at the single declared total (8,13). Its displayed
factor argument independently proves the counterexample. It refutes the
point/norm equivalence and the unshifted full-norm selector on this word,
not the ordinary-source supplier or all selected minors.

Noncoprime nonvanishing also needs its own proof. The primitive word
(1,2,3,2) has four distinct labels (19,41,37,17)/25, nonzero T, but
T(-4)=0 and rank-four norm zero. Preserving one coefficient functional does
not make such a reducible algebra norm nonzero.

## 3. The proposed digit-position separation

**Proved identity; proposed separation remains open.** For coprime A,K,
pi=theta^u 2^v as above has two-adic valuation 1/K. The K terms of T have
distinct fractional valuations. Since each x_j is a two-adic unit,

    v_2 N(T) = min_j [K B_j+(K-1-j)A].

The same minimum applies to S when c is odd. For even c, add K*v_2(c).
For a changed coefficient replace its summand by the actual coefficient
valuation; a deleted zero coefficient is omitted. Distinct fractional
valuations justify this formula without a cancellation assumption.

At the closing ideal, 2 and mu are units, and the reduction of pi is

    r = mu^u 2^v mod |D|,  r^K=2,  r^A=mu.

Reducing S(pi^A) therefore returns exactly S(mu) modulo D. No new
separation follows merely by using this uniformizer. The computation was
run on the rational sources and the positive 3x-1, positive 5x+1 and
negative 3x+1 controls. Both native divisibility and ordered digit positions
coexist on the ordinary controls. Any stronger digit-position invariant
must still use target-specific full-source information. There is no
single prime valuation attached to the composite ideal (alpha-mu).

A zero-cost nearest-integer certificate assertion is **false**:
X-n has coefficient l1 cost 1+|n|. The degree-one certificate X-4 on
19/5 costs 5. Pointwise existential nonintegrality does not supply a
prescribed bounded-cost minor selector.

## 4. Real scalar shift: a charged construction and its exact failure

For integer n, set U=T-nX^(K-1). All K conjugates are included:

    |N(U)| = 2^(A(K-1)) |lambda_0-n|
              product_(k=1)^(K-1) |lambda_k-n|.

Put E=sum_j y_j^2. Parseval gives the other-conjugate energy

    R_n = K[(y_0-n)^2+sum_(j>0)y_j^2] - (lambda_0-n)^2.

Consequently, for K>1,

    |N(U)|^2 <= 2^(2A(K-1)) (lambda_0-n)^2 [R_n/(K-1)]^(K-1).       (H)

**Proved.** This is AM-GM applied to the K-1 other squared magnitudes,
after exact Parseval. Rational enclosing intervals for theta give outward
rational bounds for every quantity. The implementation uses 100 bisections
and no floating decision. It separately checks the bound against the exact
resultant. There is no dropped complex place or Vandermonde factor.

**False:** rounding the real conjugate necessarily improves the native
norm. On 19/5, n=0 has native norm 1/5, while the certified nearest
integer to lambda_0 is 12 and gives 527/5. On 1805/1319 the corresponding
values are 1/1319 and 180176929/1319, with n=8. On the K=8 example,
n=38 gives 10135356625665886097/233 versus the unshifted 233. The other
conjugates pay for the small real factor.

The unshifted bound (H) succeeds on 19/5, 5/7 and 1805/1319. Every tested
nonzero ordinary control and literal clearing respects the floor. For
literal clearing, both source and selected shift must be scaled:

    (c,T,n) -> (q c,q T,q n),  N(q U)=q^K N(U).

Reselecting an integer after clearing is a different certificate. These
are degree-K norms, not the degree-two mixed triangles.
They are charged integer-polynomial certificates in actual source labels;
no equivalence to every raw monomial minor or membership in every
prescribed bounded minor class is asserted.

## 5. Lowest two-adic phase and paid native preservation

Let E_j=K B_j+(K-1-j)A, choose its unique minimum j, and replace
T by T-n 2^B_j X^(K-1-j), with n odd. Then

    v_2 N(U) = min(E_j+K v_2(x_j-n), min_(i!=j)E_i) > min_i E_i.

**Proved** from the distinct valuation formula. The gained power of two
alone does not control the other native prime. On 19/5, n=1 gains two
powers of two but loses both powers of three, changing native norm 1/5
to 31/5.

A paid repair sets h=v_mu N(T)+1 and n=+/-mu^h. Since T and the selected
monomial are mu-integral, their resultant polynomial in n is mu-integral,
so v_mu N(U)=v_mu N(T). This is **proved**; n and its coefficient cost
are charged. It still fails the height test on the declared rational
examples: 19/5 requires n=+/-27, with best native norm 223/5. None of
the 48 tested phase moves has subunit native norm. Several ordinary
clearings contract to a smaller positive integer norm, which is not
exclusion.

This move is also **not a valid-source descent**. Changing x_j by -n
alters the preceding row's forcing by -2^a_(j-1)n and the following
row's forcing by +mu n. This identity, including the cyclic boundary,
was checked for every test. A lower integer norm cannot silently replace
the source by a new unit-forcing cycle.

## 6. Coupled native constraints: construction proved, first height rule fails

This repair avoids protecting the second prime by one large scalar.
Let M be multiplication by gamma=T(theta) in the power basis. Its entries
are mu-integral and its determinant is N(gamma). For an integer coefficient
vector p representing P, first impose

    M^(-1)p in mu Z_mu^K.                                      (L+)

It ensures N(gamma-P) has exactly the old mu-valuation and is nonzero.
If a clears the mu-denominators of M^(-1), q clears T's rational
denominators, and W=qM, an exact integer basis is

    HNF[mu W, mu^(a+1) I].

Its index is mu^(K+v_mu N(gamma)). All nonnative factors of q are retained;
q is a mu-unit, not discarded from the source or its coefficients.

In ascending coefficient coordinates r_d=[X^d]T, a desired two-adic
norm exponent e is enforced by

    p_d = r_d mod 2^s_d,   s_d=max(0,ceil((e-dA)/K)).              (2)

The residues are well-defined because every r_d has odd denominator.
The intersection of (L+) and (2) is a complete affine lattice. The code
constructs it by exact dual-lattice HNF and checks its full index. It then
uses integer LLL and exact nearest-plane with certified weights proportional
to theta^d to propose P. Recomputed norms, valuations and (H), not LLL,
decide whether a certificate succeeds.

**Finite failure of this rule, not of the whole class:** at e=e_0+1 and
e=e_0+K all 24 selected remainders fail strict height on the twelve fixed
sources/controls. The rule can terminate at native norm 1 on ordinary
clearings. The index includes a potentially costly extra factor mu^K
because (L+) asks for every local component to be unchanged. That factor
motivates the next repair; it is not hidden in the height calculation.

## 7. Preserve one actual affine row: proved nonvanishing and exact ceiling

For a nonclosing row j<K-1 put d=K-1-j. Its cofactor identity is

    r_(d-1)-mu r_d = c 2^B_j.

Require p_(d-1)=mu p_d. The remainder U=T-P then preserves this same
nonzero affine forcing. At coprime totals U is a nonzero polynomial of
degree below K in a degree-K field, so N(U) is nonzero. We can therefore
weaken (L+) to

    M^(-1)p in Z_mu^K.                                        (L0)

It gives v_mu N(U)>=v_mu N(T) by norm multiplicativity; the affine row,
not the stronger congruence, supplies nonvanishing. This avoids the extra
mu^K index. The forcing is c, and literal clearing changes it to q c.

**Exact two-adic ceiling.** Every such remainder satisfies

    v_2 N(U) <= E_j = K B_j+d A.                               (C)

If its norm valuation exceeded E_j, the distinct-valuation formula would
force both r_d-p_d and r_(d-1)-p_(d-1) to be divisible by 2^(B_j+1).
Their affine combination could not equal c2^B_j with c odd. This proves
(C), including the native degree and the coefficient powers.

Conversely, the constraints (2), the preserved row and (L0) have an integer
solution for every integer e<=E_j. To see this, parametrize the full integer
row kernel by P=Vz, with one column e_d+mu e_(d-1) and the other unpaired
coordinate columns. The two-adic requirement on z_d is the stronger
condition mu z_d=r_(d-1) modulo 2^s_(d-1). It agrees with the condition
at d precisely because s_d<=B_j. The other coordinates are independent.
The local mu-kernel is homogeneous and contains mu^a Z^(K-1) for some
explicit a. CRT therefore supplies a particular z and the exact affine
lattice. Thus **existence, both native lower divisors, and nonvanishing
are proved together**. There is still no useful uniform height bound.

The implementation retains the full V, including its coefficient mu,
when forming the weighted lattice. It computes its local kernel by HNF,
intersects the two coprime-index lattices, and retains the index product.
A particular representative has free-coordinate magnitudes at most
mu^a 2^(s_i-1) (zero for a modulus-one coordinate); the paired coordinate
also pays its factor mu. A chosen P records every integer coefficient
and its l1 cost. The norm polynomial is homogeneous of degree K in source labels and
chosen coefficients together, and has degree at most K in the labels alone. A coarse raw l1 bound is

    [2^A (sum_j 2^B_j + ||P||_1)]^K.

It follows by bounding each row's coefficient l1 sum in the multiplication
matrix and expanding the determinant. No claim of optimality is attached
to this deliberately loose bound. Literal (T,P)->(qT,qP) has norm factor
q^K, unchanged word and changed forcing. The proof never divides that
factor away.

## 8. First test of the preserved-row repair

The fixed rule chooses the nonclosing row with largest E_j and tests
e=min(e_0+1,E_j) and e=E_j. These coincide in two controls, leaving
22 selections. Every listed input chooses row j=0. The true norm and
the paid bound are checked separately. Ordinary sources all retain
native norm at least one.

| Source | Native norm at lower target | Native norm at row ceiling |
| --- | --- | --- |
| 19/5 | 11/5 | 11/5 |
| 1805/1319 | 3791/1319 | 121/1319 |
| Coprime norm-only word | 39737/233 | 2209/233 |
| 3x-1 through 17 | 1 | 1 |
| 5x+1 through 13 | 53 | 1 |
| 5x+1 through 17 | 3 | 59 |

The exact successful polynomial on w=(1,2,2,2,2,2) is

    P(X)=512+128X+32X^2+24X^3+6X^4+2X^5,
    ||P||_1=704,  [X^4]P=3[X^5]P,
    N(T-P)=121*2^55/1319.

The native norm is 121/1319. The outward squared height/divisor bound is

    12397514453443771467 / 18446744073709551616 < 673/1000 < 1.

The preserved row has value 1, the two-adic norm exponent 55 is exactly
its ceiling, and the norm has no factor of three. The corresponding
ordinary c=1319 clearing respects the floor and pays c=1319 in the
anchor. It does not inherit a unit anchor or a free homogeneous scaling.
For the literal scaling of this exact P, the cleared native norm is
121*1319^5=483069199836174479, and its anchor is 1319.

This is finite success and a tested live construction. The coprime
word still fails both selected bounds; its norm at the ceiling is already
2209/233>1, and the squared upper height ratio exceeds 1296. These
outputs refute the universal success of the two declared nearest-plane
policies on rational words. They do not refute the full preserved-row
affine lattice, other phase/height selections, or the ordinary-source
conditional supplier. A closest-vector or norm-optimality theorem is not
claimed.


[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/component_selection|The
component construction]] supplies an exact1/233 certificate for the same
stress word beyond these two failed policies, and a complete component-row
repair of the primitive zero-full-norm example. Neither changes the failure
of the stated finite policies or supplies the uniform source-height theorem.
