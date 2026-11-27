---
name: theory/g1_tower/L3439_period_two_residual_index/_proof
desc: Parity Vandermondes, residual condensation valuations, and a finite-field rank argument control the periodic image index.
tags: []
sources: []
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T19:30:00Z
---

# theory/g1_tower/L3439_period_two_residual_index/_proof

***

Use the binary clocks and normalized determinants of
[[theory/g1_tower/L3435_bordered_bit_bank_pairs/_index|L3435]],
specializing to b_j=j mod 2. Write h=2/3 and q=h^4. The normalized
determinant depends only on its start parity epsilon and its size n:
factoring out the absolute-start powers from rows and columns removes
all other dependence. Its initial values are D_(epsilon,0)=D_(epsilon,1)=1.
Normalized condensation becomes

    D_(epsilon,n) D_(epsilon,n-2)
      =2^((n-1)a) D_(epsilon,n-1)^2
       -3^((n-1)c) D_(1-epsilon,n-1)^2,
    c=3 if epsilon=0, c=5 if epsilon=1,
    a=c for even n, a=8-c for odd n.                    (1)

The alternating local word gives these exponents directly in L3435's
recurrence. Each D is an integer prime to six.

## A common divisor of all coefficient cofactors

Work first in Z[1/6]. Removing row and column units from the local
moment matrix gives

    K_(i,j)=q^(ij) kappa^(1_(i odd and j odd)),
    kappa=h^(-1) for epsilon=0, kappa=h for epsilon=1.   (2)

For example the bit sum at an even start contributes
ceil((i+j)/2)-ceil(i/2)-ceil(j/2)=-1 precisely when both indices
are odd; the odd start gives +1 in that case. The quadratic clock
contributes q^(ij).

In any n-row coefficient cofactor, separate even and odd rows. For i=2a
the entries are (q^(2a))^j; for i=2a+1 they are
q^j kappa^(j mod 2)(q^(2a))^j. Treat each row node as an independent
indeterminate. The determinant is an alternating polynomial within
each of the two row groups, and is divisible by the Vandermonde
polynomial for each group. After substituting the geometric nodes,
the product, up to units, is

    product_(j>=1)(q^(2j)-1)^((ceil(n/2)-j)_+
                                +(floor(n/2)-j)_+).

Its prime-to-six part is exactly

    V_n=product_(j=1..floor((n-1)/2))(3^(8j)-2^(8j))^(n-2j).

The polynomial argument allows every choice of the n columns, including
all n+1 coefficient cofactors of an evaluated border. Multiplication
by the integral normalization of L3435 only changes powers of 2 and 3.
Since V_n is prime to six, divisibility in Z[1/6] implies ordinary
integer divisibility after that normalization. The border evaluations
are combinations of the cofactors with coefficients 1 or
sigma_j=sum_(k<j)c_k in Z[1/3]. Thus V_n also divides both integral
evaluations, and hence their full content C_(s,n). In particular

    R_(epsilon,n)=D_(epsilon,n)/V_n

is an integer prime to six. This is a lower divisor of content; it
does not give an upper bound on that content.

## Residual index bound

Put eta_n=1 for even n and eta_n=A_((n-1)/2) for odd n. Comparing
the exponents of each A_j in the products gives

    V_n V_(n-2)/V_(n-1)^2=eta_n,
    V_n/V_(n-1)=P_floor((n-1)/2).

Divide (1) by the corresponding V factors:

    eta_n R_(epsilon,n) R_(epsilon,n-2)
      =2^((n-1)a) R_(epsilon,n-1)^2
       -3^((n-1)c) R_(1-epsilon,n-1)^2.                (3)

For fixed m, dividing the integral order-k row I by V_k gives an
integer multiple of its actual primitive row I/C. Thus the module of
these coefficient-normalized rows is contained in the primitive image.
By [[theory/g1_tower/L3437_released_order_images/_index|L3437's adjacent cross identity]],
the prime-to-six parts of its two adjacent minors at k=n-1,n are

    K_k=|D_(0,k)D_(1,k)|/(V_k V_(k-1))
       =P_floor((k-1)/2) |R_(0,k)R_(1,k)|.

The primitive index divides every minor of that submodule. Consequently
Omega_(m,n,2) divides gcd(K_n,K_(n-1)). With t=floor((n-2)/2),
the latter is

    P_t gcd(eta_n R_(0,n)R_(1,n), R_(0,n-1)R_(1,n-1)).  (4)

Fix a prime ell>=5 and let c0 be the smaller valuation of the two
residuals at order n-1. If the valuations are equal, the second
product in (4) bounds the gcd valuation by 2c0. If they differ,
both right sides of (3) have valuation exactly 2c0. Writing e=v_ell(eta_n),
integrality of the order n-2 residuals gives

    v_ell(eta_n R_(0,n)R_(1,n))<=4c0-e<=4c0.

Thus (4) divides P_t J_(n-1)^4 at every prime. All factors are prime
to six. This proves the residual index bound uniformly in m>n>=3.

## Prime support through finite-field rank

Fix ell>=5, and use h=2/3 in F_ell. In particular h is neither zero
nor one. Let d be the multiplicative order of h^8, q=h^4, and use
either kappa=h or h^(-1) in (2). Put

    x_j=q^(2j), w_j=q^j kappa^(j mod 2).

Even rows are x_j^a, odd rows w_j x_j^a. The d nodes x_0,...,x_(d-1)
are distinct. Columns j and j+d have the same node but unequal
weights. Indeed q^d is 1 or -1. If d is even, writing the order of
h as 2^a times an odd number shows a>=4 and q^d=-1; the parity
factor is unchanged. If d is odd, equality of weights would imply
h=1 or h=-1. The first is excluded; in the second case d=1 and
q^d=1, so the weights are again unequal.

Subtract within the d pairs of columns in the first 2d-square block.
The even rows give one invertible Vandermonde matrix, and the odd
rows on the difference columns give another, times nonzero weight
differences. That block is invertible. The full coefficient sequence
also has a recurrence of order at most 2d: shifting the index by 2d
multiplies every coefficient by the same field unit, since h^(8d)=1.
Its infinite Hankel rank is therefore exactly 2d, for either start parity.

The first joint zero of D_(0,n),D_(1,n) occurs at n=2d+1. To prove
that no smaller order is a joint zero, suppose n is the first such
order. Equation (1) implies both order n-1 determinants are nonzero:
if one were zero the other would be zero too, contradicting minimality.
Start-parity invariance gives these nonzero order n-1 determinants at
every start. They determine a unique order n-1 linear recurrence from
each block of n-1 equations. The vanishing order n determinant extends
that recurrence to one further equation. Consecutive blocks overlap in
an invertible system, so the recurrence coefficients agree at every
start. This forces infinite Hankel rank at most n-1. It contradicts
rank 2d when n<=2d. Above rank 2d all determinants vanish. Hence

    ell divides gcd(D_(0,n),D_(1,n)) if and only if 2d<n. (5)

If ell divides the actual three-order Omega, L3437 implies it divides
both products D_(0,n)D_(1,n) and D_(0,n-1)D_(1,n-1). Use (1) for
whichever order-n determinant vanishes. Since at least one order n-1
determinant also vanishes, (1) forces both of them to vanish. By (5),
2d<n-1. Therefore d<=floor((n-2)/2), so ell divides A_d and hence P_t.

This last argument restricts prime support only. It supplies no bound
on valuations after removing V_n, and in particular does not prove
J_n=1. The separate residue-class estimate is not a consequence of
either the support statement or the residual index bound.
