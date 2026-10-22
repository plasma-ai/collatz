---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/evaluated_denominator_selection/algebra
title: Same-row divisors, corrected jets and their exact costs
desc: |
  Actual-degree homogenization proves the G2 divisor and its higher-jet
  correction. A primitive integral tangent carrier recovers the full
  denominator at a stated degree and height price. Root correction
  remains conditional on its evaluated multipliers.
tags: []
sources: []
created: 2026-10-21T20:34:53Z
updated: 2026-10-21T20:34:53Z
---

# Same-row divisors, corrected jets and their exact costs

This is a self-contained elementary author argument by Plasma AI for
the [evaluated-denominator investigation](_index.md). Write x=128,
D=243, alpha=x/D, C=DX-x. For a polynomial T of degree at most d,
its homogeneous form is

```text
T^[d](X,Y)=sum_j T_j X^j Y^(d-j).
```

The degrees delta=max(deg P,deg Q) and beta=max(deg U,deg V)
are the actual whole-row degrees. Throughout Q(alpha)V(alpha)!=0
and P(alpha)/Q(alpha)=U(alpha)/V(alpha)=a/b in lowest terms,
with b>0. Numerator zero is allowed.

## The exact denominator and first derivative

Put `Ph=P^[delta](x,D)`, `Qh=Q^[delta](x,D)`, and similarly
Uh,Vh at degree beta. All four are integers. Since gcd(a,b)=1,
there are integers t,u with

```text
(Ph,Qh)=t(a,b), (Uh,Vh)=u(a,b).
h=gcd(|t|,|u|)=gcd(Ph,Qh,Uh,Vh),
g=gcd(|Qh|,|Vh|)=b h.
```

In particular

```text
b=g/gcd(g,Ph,Uh).                                      (1)
```

Suppose both rows have formal contact at least M with the same
integer series F, and Delta=PV-UQ is nonzero. Subtracting their
contact equations gives X^M dividing Delta. Their common model
gives C dividing Delta over Q[X]. The primitive polynomial C is
coprime to X, so Gauss's lemma gives

```text
Delta=X^M C S, S in Z[X],
s=delta+beta-M-1>=0, deg S<=s, Sh=S^[s](x,D) in Z.
```

This homogenizes with no missing degree factor to

```text
P^[delta] V^[beta]-U^[beta] Q^[delta]
 =X^M(DX-xY)S^[s].                                    (2)
```

Every term in the Y derivative of the left side, evaluated at
(x,D), has an undifferentiated entry divisible by h. The derivative
of the right side there is exactly -x^(M+1)Sh. Hence

```text
h divides x^(M+1)Sh,
B1=g/gcd(g,x^(M+1)Sh) divides b.                       (3)
```

Indeed a multiple of h has gcd with g=bh divisible by h. This
also proves (3) at a repeated root, but then Sh=0 and B1=1.
A simple root is precisely Sh!=0. There is no extra D or other
model-normalizing constant in (3).

A small sharpening uses both homogeneous variables. The integer
direction w=(-59,-112) satisfies

```text
128*(-112)-243*(-59)=1,
C(x-59T,D-112T)=-T.
```

The first derivative of (2) along w is -x^M Sh, still divisible
by h. Consequently g/gcd(g,x^M Sh) also divides b. The displayed
candidate (3) is valid even without this sharpening.

## A quantitative sufficient gcd, not a source estimate

Write g_odd=g/2^v_2(g). Because x is a power of two, (3) gives

```text
b>=B1>=g_odd/|Sh|                                     (4)
```

when Sh!=0. This includes the 3-part of g_odd. There is no reason
to remove it in the G2 model.

For a sign contact of degree cap L, let H1=H(Q), H2=H(V) and
m=min(delta,beta). The original numerator bounds and convolution
give H(Delta)<=2(m+1)(L+1)H1H2. Descending division by C gives
H(S)<=H(Delta)/115, because removal of X^M does not change height.
The geometric bound at alpha therefore gives

```text
|Sh| <= [486(m+1)(L+1)/115^2] H1 H2 D^s.              (5)
```

For example, g_odd greater than 230 times the right side of (5)
is sufficient for denominator exclusion. Both original heights
appear in (5). No source theorem gives that gcd inequality.
Conversely, if the common model has denominator 115, then (3)
forces v_3(g)<=v_3(Sh), since x and 115 are units at 3.
This is a restriction on a putative model, not a lower valuation
bound supplied by the contact span.

## Corrected higher Hasse derivatives

Fix any integral direction (u,v). For the first row define P_k,Q_k
as the coefficients of T^k in

```text
P^[delta](x+uT,D+vT), Q^[delta](x+uT,D+vT),
```

and define U_k,V_k at degree beta. All jets are integral and their
zero jets are Ph,Qh,Uh,Vh. Put

```text
J_k=sum_(j=0)^k (P_j V_(k-j)-U_j Q_(k-j)),
M_k=sum_(j=1)^(k-1) (P_j V_(k-j)-U_j Q_(k-j)),
E_k=J_k-M_k=P_0 V_k+P_k V_0-U_0 Q_k-U_k Q_0.          (6)
```

Every summand of E_k contains an undifferentiated entry. Thus
h divides E_k, for every k>=1. For any finite K this proves

```text
B_K=g/gcd(g,E_1,...,E_K) divides b.                    (7)
```

The same conclusion holds for an arbitrary chosen set of jet orders,
and for an identically zero determinant. It requires neither contact
nor polynomial independence once the common rational evaluation is
given. It creates no new row, so the only coefficient costs are those
of the original two rows. Computing large integers is not being
identified with a new contact-row height.

If Delta=X^M C^e S_e with exact multiplicity e>1, put
`s_e=delta+beta-M-e` and `Sh_e=S_e^[s_e](x,D)`. Along the Y direction,

```text
J_e=(-1)^e x^(M+e)Sh_e,
```

and along (-59,-112), J_e=(-1)^e x^M Sh_e. Neither formula
implies h divides J_e: the omitted M_e need not be divisible by h.
The [qualified double-root control](finite_test.md) has
v_3(g)=5, v_3(J_2)=2 and v_3(E_2)=5 although 3 does not divide b.
The uncorrected proposed divisor therefore has an invalid factor 27.

The small residual-factor bound (5) cannot be transferred to E_e
without controlling M_e. For comparison, in the Y direction, with
C1=max(H(P),H(Q)), C2=max(H(U),H(V)) and k<=max(delta,beta),
the direct bound is only

```text
|E_k| <= 2(243/115)^2 C1 C2 D^(delta+beta-k)
          *[binom(delta,k)+binom(beta,k)].              (8)
```

Use zero for a binomial coefficient outside its range. This follows
by bounding each jet by binom(d,k)D^(d-k)H(T)/(1-alpha).
Unlike (5), (8) has no reduction of degree by contact M. Keeping
middle terms repairs divisibility but does not supply their favorable
residues modulo g. Additional contact at zero alone does not do so.

## A paid primitive carrier recovers the whole denominator

Suppose (P,Q) is an original G2 row, Q is primitive and Q(alpha)!=0,
and its actual degree delta is at most L-1. Set

```text
ell(X)=187-355X,
(U,V)=ell(X)(P,Q).
```

These are two original contact rows of degrees delta and delta+1.
They have the same model, and H(V)<=542H(Q). Their numerators are
their required truncations because contact M>L and the product stays
under cap L. Primitivity costs nothing: for any G2 row, the coefficient
content of Q divides P, so division by that content normalizes the
whole row and lowers its height.

The homogeneous linear form ell^h=187Y-355X satisfies
ell^h(128,243)=1 and ell^h(-59,-112)=1. Along that primitive
direction, therefore,

```text
(U(T),V(T))=(1+T)(P(T),Q(T)),
Uh=Ph, Vh=Qh, g=|Qh|,
E_(k+1)=Ph Q_k-Qh P_k,       1<=k<=delta.              (9)
```

Although the determinant polynomial is identically zero, the endpoint
jets in (9) need not vanish. If b is the reduced denominator, then

```text
g/gcd(g,E_(k+1))=b/gcd(b,Q_k).                         (10)
```

To check (10), write Ph=a t, Qh=b t with gcd(a,b)=1. Taking
gcd with |Qh| reduces E_(k+1) modulo Qh to Ph Q_k, giving
|t|gcd(b,a Q_k)=|t|gcd(b,Q_k).

The substitution

```text
(X,Y)=(128Z-59T,243Z-112T)
```

is unimodular over the integers. It preserves the coefficient content
of every binary form, since its inverse also has integer coefficients.
Setting Z=1 lists its coefficients as Q_0,...,Q_delta. Thus
gcd(Q_0,...,Q_delta)=1. As b divides Q_0, taking all the divisors
in (10) gives the exact identity

```text
g/gcd(g,E_2,...,E_(delta+1))=b.                        (11)
```

The degree-zero case has primitive Q=+1 or -1 and b=1; it needs
no jets. The general constructor is a paid way past both repeated
and identically zero determinants. It does not prove b>230, b not
dividing 230, or that a desired primitive row has spare degree.
Equation (1) remains a simpler exact numerical test once a row is
supplied. Equation (11) explains exactly what the complete jets add
and what arithmetic they leave unresolved.

## Root correction with both original prices retained

Here take delta<=beta, t=beta-delta and the original nonzero
evaluated denominators. Put

```text
a0=Qh/g in Z, w=Vh/(g D^t).
```

There is f in Z[X] of degree at most t with f(alpha)=w and
H(f)<=|w|+135. To construct it, write w=N/D^t. Choose its leading
coefficient in [-121,121] so that N-f_t x^t is divisible by D,
divide by D and continue. Coprimality of x and D permits each step.
The constant coefficient has absolute value at most
|w|+121 alpha/(1-alpha)<|w|+135.

Both entries of a0(U,V)-f(P,Q) vanish at alpha. Primitive division
by C gives an integral row

```text
(U1,V1)=[a0(U,V)-f(P,Q)]/C,
deg(U1,V1)<=beta-1,
det((P,Q),(U1,V1))=a0 Delta/C.                        (12)
```

Contact at least M survives because C has nonzero constant
coefficient over Q. The integral quotient also has an integral
residual. Descending coefficient comparison in T=C W gives
H(W)<=H(T)/(D-x)=H(T)/115. Therefore the original denominator
price of this operation is

```text
H(V1) <= [|a0|H(V)+(t+1)(|w|+135)H(Q)]/115.           (13)
```

A simple root becomes evaluated independence after this operation.
Repeated roots need further operations, each with its new degree,
gcd and height; (12) does not bound their total cost. At the fixed
G2 anchor the common literal value does not grow with r. A discount
depending on its magnitude is a fixed constant, not a new asymptotic
saving in (13). The finite repairs in the companion account meet
their prices directly; no uniform bound for (13) is inferred.
