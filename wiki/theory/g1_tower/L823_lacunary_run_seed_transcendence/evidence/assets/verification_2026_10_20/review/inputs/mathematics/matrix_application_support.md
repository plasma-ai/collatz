[cut]

All constants in the proof may depend on the fixed matrix, initial column,
and observations. No uniform transcendence measure is asserted.
Coordinate observations are included, since each coordinate of v is positive.
The theorem allows singular S and a reducible characteristic polynomial;
primitivity of the matrix itself is retained. It also allows bounded positive
gaps, so positivity of the Perron projection of the gap stream is not assumed.

The conclusion gives infinitely many nonzero seed bits for every member,
independently of DIV* or H1. In particular it supplies TIF* on every DIV*/H1
member of this stratum, with H1's literal implication quantifier, including
its pd-free cases. The
[[theory/g1_tower/L601_tape_infinitude_form/_index|tape-infinitude
formulation names that consequence]]; its wider equivalence is not a premise
of this proof. No assertion of integer realizability is made.
[cut]

## 1. Positive coordinates and the finite-prefix identity

Let ell be a positive left Perron eigenvector. The Perron theorem gives

```text
S^j q_0 = c rho^j v + o(rho^j),
c = (ell^t q_0)/(ell^t v) > 0.
```

For any fixed real column u with v^t u>0, it also gives

```text
(S^t)^j u = rho^j ell (v^t u)/(ell^t v) + o(rho^j).
```

Thus every component of the last column is eventually positive and
comparable to rho^j. This applies to a, b, S^t a, S^t b, and
a+(S^t-I)b: their respective projections on v are positive, and the last
one is a^t v+(rho-1)b^t v>0.

Choose a single J after which all these components are positive. Replace
a,b by (S^t)^J a,(S^t)^J b, leaving S and q_0 unchanged. This replaces
N_j,W_j by N_(J+j),W_(J+j), and therefore gives precisely the tail of the
original word starting at block J. Commutation with S^t justifies the
simultaneous shift of all five columns.

This loss of a finite prefix does not change transcendence. If u is a
binary word of length L with o ones, set

```text
sigma(u) = sum_(0<=t<L) u_t 2^t / 3^(sum_(s<=t) u_s).
```

Splitting the defining seed series gives the exact identity

```text
nu(uw) = -sigma(u) + (2^L/3^o) nu(w).                 (1)
```

The affine coefficients are rational and the multiplier is nonzero.
From now on relabel the shifted data by a,b,N,W; all carrier exponents
below are positive. Formula (1) restores the original word at the end.

## 2. Literal block telescope

Put

```text
r_j = N_j-N_0,        A_j = W_j-W_0,        e_j = r_j+d_j,
u_j = 2^r_j/3^A_j,   v_j = 2^e_j/3^A_(j+1).
```

Block j occupies positions r_j through r_(j+1)-1, with ones exactly
before e_j. Its contribution to the positive seed sum is the finite
geometric sum

```text
sum_(h=0)^(d_j-1) 2^(r_j+h)/3^(A_j+h+1) = u_j-v_j.
```

Therefore, for every M>=1,

```text
sum_(t<r_M) w_t 2^t/3^O_(t+1)
    = 1 + sum_(j=0)^(M-1) (u_(j+1)-v_j) - u_M.       (2)
```

All exponents r_j,e_j tend to infinity, so all the corresponding terms
tend to zero 2-adically. The seed series itself converges because the
term at position t has valuation at least t. Passing to the limit in (2),

```text
-nu(w) = 1 + (3^W_0/2^N_0)
                sum_(j>=0) [
                    2^N_(j+1)/3^W_(j+1)
                    - 2^(N_j+d_j)/3^W_(j+1)
                ].                                  (3)
```

Both the constant 1 and the normalization are part of the identity.

## 3. The signed analytic carrier

Use two blocks of n independent variables z=(x,y), and define

```text
F_x(x) = sum_(j>=0) x^q_j,
F_y(y) = sum_(j>=0) y^q_j,
f(x,y) = F_x(x)-F_y(y).
```

The q_j are distinct. Indeed ell^t q_j=rho^j ell^t q_0 is strictly
increasing. Their total degrees tend to infinity like a positive multiple
of rho^j. Thus these are formal power series with integer coefficients,
convergent on the open unit polydisc over C_2.

Fix the monomial-map convention

```text
(Tz)_i = product_l z_l^(S_(l,i)),       (Tz)^q = z^(Sq).
```

The matrix of this monomial map is S^t; it need not be invertible.
Use it on each variable block, and take the rational point

```text
x_i = 2^((S^t a)_i) / 3^((S^t b)_i),
y_i = 2^(a_i+((S^t-I)b)_i) / 3^((S^t b)_i),
alpha_k = (T^k x,T^k y).
```

All its coordinates are nonzero and have positive 2-adic valuation.
Direct multiplication of exponents gives, for all j,k>=0,

```text
X_j(alpha_k) := (T^k x)^q_j
              = 2^N_(k+j+1)/3^W_(k+j+1),
Y_j(alpha_k) := (T^k y)^q_j
              = 2^(N_(k+j)+d_(k+j))/3^W_(k+j+1).       (4)
```

Equations (3) and (4), and then a shift of the convergent series, give

```text
-nu(w) = 1 + (3^W_0/2^N_0) f(alpha_0),                (5)
f(alpha_k) = f(alpha_0)
            - sum_(i=0)^(k-1) [X_i(alpha_0)-Y_i(alpha_0)]. (6)
```

The values in (6) are nonzero. The numerator exponents of the two streams
satisfy

```text
N_k+d_k < N_(k+1) < N_(k+1)+d_(k+1).
```

Thus the first negative term is the unique term of smallest 2-adic
valuation in f(alpha_k); specifically v_2(f(alpha_k))=N_k+d_k.
No value-independence statement about F_x and F_y separately is needed.
[cut]

## 6. Explicit controls [cut]

The following examples identify necessary scope distinctions; finite
computations of them supplement the proof and do not replace it.

**Reducible characteristic polynomial and bounded gaps.** Take

```text
S = ((4,3,0),(1,2,4),(2,2,3)),      q_0 = (1,2,3)^t,
W_j = (q_j)_1,                    N_j = (q_j)_3.
```

S^2 is positive, and direct multiplication proves by induction

```text
q_j = (2*7^j-1-3j, 2*7^j+3j, 2*7^j+1)^t,
d_j = 12*7^j-3,                  g_j = 3.
```

The characteristic polynomial is (X-7)(X-1)^2. Equation (4) gives
X_j(alpha_0)=8Y_j(alpha_0) for every j, hence F_x=8F_y at this
evaluation point. Full linear independence of the two values with 1
is false. Their signed difference is 7F_y [cut].
This is a counterexample to that stronger proposed interface, not to
[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_index|L765's
more restricted value-independence statement]].

**Singular matrix.** Put u=(2,3,1)^t, S=u(1,1,1), q_0=u, and use
the first and second coordinates for W and N. All entries of S are
positive, but it has rank one. Here

```text
W_j=2*6^j,    N_j=3*6^j,    d_j=10*6^j,    g_j=5*6^j.
```

No matrix inverse occurs anywhere in the argument.

**Outside every tail of the finite cone.** Let B have initial values
(30,35,41,48,56) and satisfy B_(j+5)=B_(j+1)+B_j. Put W=7B,
N=11B. This has a primitive-matrix representation with q_0=e_1,
S=M^t, a=11B_initial and b=7B_initial, where M shifts this
five-coordinate recurrence state. The graph of M has cycles of lengths
4 and 5 and is strongly connected, so M is primitive. Its Perron
root satisfies rho^5=rho+1 and 1<rho<5/3.

The differences B_(j+1)-B_j satisfy the same recurrence and have
initial values (5,6,7,8,9); hence they are positive and grow
asymptotically like a positive multiple of rho^j. Consequently d_j>0,
g_j=(4/7)d_j>0, and

```text
Q_j := 3d_(j+1)-2g_j,     Q_j/d_j -> 3rho-8/7 > 0,
D_j := 5d_j-Q_j,          D_j/d_j -> 43/7-3rho > 0.
```

Thus Q_j tends to infinity and D_j is eventually positive with a
divergent sum. At anchor r_j=N_j-N_0 put Bscore_j=3d_j-2r_j.
The exact relations are

```text
Bscore_(j+1)-Bscore_j = -D_j,
Bscore_(j+1)+2e_j = Q_j.
```

All sufficiently late anchor scores strictly decrease to minus infinity;
inside a run the score decreases by 5 per letter, and at zero letters
it is -2t. Positivity of Q_j makes the next anchor dominate the
preceding gap. Hence all sufficiently late anchors are pd, there are
no sufficiently late pd points in gaps, and at a point of remaining
run depth h in run j,

```text
pd(t) if and only if 5h >= Q_j.
```

Since Q_j tends to infinity, this is the TENDING quantifier: for each V,
all sufficiently late pd positions have depth exceeding V. This proves
membership directly on the word and does not apply a realized-orbit
claim to an unrealized word.

At block starts, with P_t=3^O_t/2^t,

```text
P_(r_j) = (3^7/2^11)^(B_j-B_0) -> infinity,
```

because 3^7>2^11. Within a block P_t increases on the ones and
decreases on the zeros, so its minimum is at an endpoint. Therefore
P_t tends to infinity at all times, and the nonnegative real seed
partial sums imply DIV*. In contrast,
3W_j-2N_j=-B_j has strictly negative first differences at every j.
No tail meets L765's positive-difference condition on that stream.
This supplies a nonvacuous DIV*/TENDING family beyond that finite cone.

[cut]
