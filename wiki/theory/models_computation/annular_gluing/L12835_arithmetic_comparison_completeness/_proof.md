---
name: theory/models_computation/annular_gluing/L12835_arithmetic_comparison_completeness/_proof
title: "Arithmetic comparison completeness and stable integer roots"
desc: "Exact argument, dependency roles, controls and limits of the stated result."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Arithmetic comparison completeness and stable integer roots

***

## Notation and the integer dividend

Let P>Q>=2 be coprime, let Q be a power of 2, and set R=P-Q and u=Q/P.
For an infinite binary word e, write F_N(X)=sum_(i<N) e_i X^i and

```text
z = -(R/P) sum_(i>=0) e_i (Q/P)^i in Z_2,
r_N = z mod Q^N in {0,...,Q^N-1}.
```

Let S be the admissible source set, a specified subset of the positive
integers. The three applications use

```text
(P,Q,S) = (9,8, positive integers),
          (243,128, positive integers congruent to 106 mod 115),
          (2187,2048, positive integers congruent to 0 mod 139).
```

For an integral comparison (A,B), B!=0, with degrees at most d<N and
BF_N-A divisible by X^N, put

```text
U=P^d B(u), V=P^d A(u),
T=P sum_(j=0)^d |b_j| Q^j P^(d-j),
D_y=PyU+RV.
```

The defining congruence is

```text
P^N r_N + R sum_(i<N) e_i Q^i P^(N-1-i) = 0 mod Q^N.
```

Equivalently r_N+(R/P)F_N(u)=0 modulo Q^N in the integers localized
at P. Multiply by P^(d+1)B(u). Replacing BF_N by A changes the result
by a multiple of Q^N in that ring. The result D_(r_N) is an integer;
coprimality of P,Q therefore gives Q^N | D_(r_N) in Z. No positivity
of r_N is needed.
For any positive integer y following this finite word, it gives

```text
Q^N | D_y,       |D_y| < (y+1)T.                    (1)
```

The strict absolute bound follows directly by bounding the degree-d
truncation A of BF_N at u: |A(u)| < sum |b_j|u^j/(1-u).
If D_y!=0, (1) implies y+1>Q^N/T. Two evaluated independent rows give
the price Q^N/max(T_1,T_2), since they cannot both have zero dividend at
the same y. These statements use exact integer divisibility, not a density
or a real approximation.

When (U,V)!=(0,0), the arithmetic guard is

```text
U=0, or rho=-RV/(PU) is not in S.                    (2)
```

It implies D_y!=0 for every y in S. If U=0, V is necessarily nonzero.
The native coset test is part of (2); a positive integer outside that coset
cannot be the actual native original. A root in S is not automatically a
compatible source of the whole word.

## One affordable row exists at every length

Take d=floor(2N/3), n=d+1, r=N-d-1. The equations defining a comparison
are Mb=0, where M is the binary r by n convolution matrix

```text
M_(k,j)=e_(k-j),  d<k<N, 0<=j<=d.
```

Here n>=2r. Map the (n+1)^n vectors in {0,...,n}^n through M. Each image
coordinate is in {0,...,n^2}, so there are at most (n^2+1)^r images.
Since (n+1)^2>n^2+1 and n>=2r,

```text
(n+1)^n > (n^2+1)^r.
```

Two vectors have the same image. Their nonzero difference b has
||b||_2<=n sqrt(n). Set B=sum b_j X^j and let A be the degree-d truncation
of BF_N. This produces an integral comparison, but it might have U=V=0.

### Removing a common evaluation root without losing the bound

If U=V=0, the primitive polynomial g=PX-Q divides A and B over Z[X].
Indeed u=Q/P is a root and gcd(P,Q)=1, so Gauss's lemma applies to each
polynomial. Write A=g A_1, B=g B_1. The new pair is still a comparison:
ord_X(g)=0, hence ord_X(B_1 F_N-A_1)>=N. Both degrees decrease, and B_1
is nonzero.

For C=sum_(j=0)^ell c_j X^j, direct expansion gives

```text
||(PX-Q)C||_2^2
  = (P-Q)^2 ||C||_2^2
    + PQ [c_0^2+c_ell^2+sum_(j=1)^ell(c_j-c_(j-1))^2].     (3)
```

For nonzero C the bracket is positive, including when ell=0. Since
P-Q>=1, division strictly decreases the coefficient Euclidean norm.
Repeated division terminates with (U,V)!=(0,0) and norm still at most
n sqrt(n). Cauchy-Schwarz, padding to n coefficients, gives

```text
||B||_1 <= n^2.
```

Using either its true degree or the clearing degree d, the resulting cost
obeys

```text
T <= n^2 P^(d+1),
Q^N/T >= f_N := Q^N / [n^2 P^(floor(2N/3)+1)].       (4)
```

All three target ratios satisfy Q^3>P^2, so f_N tends to infinity.
No balance, recurrence-complexity, eventual-periodicity or positive-source
hypothesis was used. This is an affordable evaluated row, not a guarantee
that its dividend is nonzero for the actual source.

The coefficient box supplies existence, not an efficient algorithm. The
finite tests use LLL rows and check the displayed norm bound exactly.
They do not infer shortest-vector optimality from LLL.

### General parameter range used by the controls

The same argument works for every P<Q^2. Choose
1/2<theta<log(Q)/log(P), put d=floor(theta N), n=d+1, r=N-d-1, and
k=n-r>0 for all sufficiently large N. Use the box {0,...,H}^n with

```text
H=(n+1)^(floor(r/k)+2).
```

Then H^k>(n+1)^r, so (H+1)^n>(nH+1)^r. The collision row and (3) give
||B||_1<=nH and T<=nH P^(d+1). The exponent in H is bounded for fixed
theta; therefore Q^N/(nH P^(d+1)) tends to infinity. The control P=3,Q=2
uses theta=9/16. No outside theorem is being imported for this extension.

## Adjacent-root completeness theorem

Choose at every sufficiently large N one row supplied by the short-row construction, using any selection rule. Let f_N denote its applicable lower bound from (4), or the general-theta version. In either case f_N tends to infinity.
Call its root rho_N when U_N!=0. The other case is guarded by (2).

Shift the preceding comparison by X. It belongs to the new module because

```text
X B_(N-1) F_N - X A_(N-1)
  = X(B_(N-1) F_(N-1)-A_(N-1)) + e_(N-1) X^N B_(N-1).
```

Its degree rises by one, its U,V,T all multiply by Q, and its raw price
stays exactly Q^(N-1)/T_(N-1). This is the established no-renewal identity.

If two successive defined roots differ, the new row and shifted old row
are evaluated independent. Their valid pair price is at least
min(f_N,f_(N-1)), which tends to infinity. A current row satisfying (2)
has valid price at least f_N. Consequently, infinitely many such guards
or root changes give an unbounded sequence of valid certificates.

Suppose instead that only finitely many of these events occur. Then for
all sufficiently large N the roots exist, lie in S, and are equal to one
fixed Y in S. In particular U_N!=0 and

```text
P Y U_N + R V_N = 0.
```

Subtract the same comparison's congruence at r_N. It follows that

```text
Q^N | P U_N (Y-r_N).
```

As P is coprime to Q, this implies

```text
Y = r_N mod M_N,
M_N = Q^N/gcd(U_N,Q^N)
    >= Q^N/|U_N| >= P Q^N/T_N >= P f_N.            (5)
```

Every M_N is a power of 2 and tends to infinity. Also z=r_N modulo Q^N,
and M_N divides Q^N. Thus z=Y modulo arbitrarily large powers of 2,
so z=Y in Z_2. This is equality with one fixed ordinary positive integer,
not the limit of independently selected positive CRT originals.

Conversely, if z=Y in S, the source Y follows every finite prefix. The
recurrence Q y_(i+1)=P y_i+R e_i gives positive integer states at every
step. Equation (1) shows that every valid guarded row or independent pair
has price <Y+1. The chosen rows have raw prices tending to infinity, so
(1) forces their dividends at Y to be zero eventually. Their roots then
equal Y, independent of which eligible short rows were chosen.

We have proved, for the strengthened arithmetic-guard/pair scheme:

```text
unbounded valid certificate prices for this word
  if and only if z is not in S.                    (6)
```

More strongly, any sequence of eligible short rows eventually has one
constant admissible integer root if z is in S, and cannot do so otherwise.
If z is not in S, one of the two explicit event types occurs infinitely
often and certifies the exclusion. The theorem gives no bound on the
time until the next event for a finite word.

### Keeping a common degree floor(3N/4)

For the three target ratios, the construction fits the window
degree as well. Set D=floor(3N/4). For N>=12, both the new row and the
shifted preceding row have degree at most D and coefficient l1 norm at
most n^2. Clearing both at D gives each the bound

```text
T <= n^2 P^(D+1).
```

All three ratios satisfy Q^4>P^3. Thus the resulting guarded row or pair
has price at least Q^N/[n^2 P^(D+1)], tending to infinity along its events.
Padding a row to a higher clearing degree multiplies its U,V,T by the
appropriate power of P and lowers its price accordingly; the bound above
includes that cost. A pure X shift still earns nothing.

This proves completeness at these common degrees for the strengthened
scheme, even without restricting to balanced windows. It does not prove
completeness of the scheme using only real guards: admitting a
root test against positive integers is essential to the argument.

For the general P<Q^2 extension, choose any second exponent between theta
and log(Q)/log(P). Its degree eventually contains both rows and gives the
same common-degree conclusion with the polynomial height factor.


## Standing, integrality and controls

This proof is author-recorded, tier0, with no outside mathematical premise.
The positive integer control P=3,Q=2,y=1 follows ceil(3y/2) forever;
its eligible rows eventually align at1, so the theorem does not force
universal success. The fixed rational6/5 instead gives eventual root6/5,
which the arithmetic guard accepts but real source-floor guards reject.
The exact controls and their distinct scopes are in
[[research/models_computation/annular_gluing/coupled_payment/original_bank/arithmetic_comparisons/_index|the construction and control account]].
The native3x-1 cycles have nonpositive coordinates; the native5x+1 lap
has P<Q. They do not meet the positive expanding-source hypotheses.
Equation(5) is where one ordinary integer is recovered from congruences
of increasing precision. No separate CRT original is substituted along
an infinite path. The theorem establishes completeness of a certificate
scheme; it does not establish the three native exclusions or bank renewal.
