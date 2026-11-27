---
name: theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_proof
desc: |
  A unique least tail term, three column differences, and explicit primitive cancellation prove the mixed-grid margin.
tags: []
sources: []
created: 2026-10-26T12:00:00Z
updated: 2026-10-26T12:00:00Z
---

# theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_proof

***

We keep an odd multiplier a>2 until the last inequality, with q=a/2.
The claim specializes a=3. Both signs eta are retained.

### The same bank and the mixed grid

For the reset coordinates of
[[theory/g1_tower/L3162_convex_tail_normalization/_index|L3162's exact bank recurrence]],
specialized to d_j=d+ceil(j/3), g_j=1, let y_j=2^d_j m_j.
The reset identity gives

    y_(j+1)=(q^d_j y_j+eta)/2,
    y_1=(a^d M+eta)/2,
    y_(j+1)(M)=-2^(-j-1)w_j(q,-a^d M).

The compatible value of the one original bank is

    rho=-eta a^(-d) sum_(l>=0)2^l q^(-p_l).                 (1)

This is a dyadic series. A single integer realizing the full tape must
equal it in Q_2. Put

    Theta_n(M)=det(y_(i+3j+1)(M))_(0<=i,j<n).

Factoring powers of 2 from rows and columns gives

    Theta_n(M)=(-1)^n 2^(-2n^2+n) Z_n(q,-a^d M).           (2)

These two polynomials have the same primitive normalization up to sign.

### Exact nonvanishing at the compatible bank

For i=3l+s, 0<=s<3, the elementary phase identity is

    p_(s+r)-p_s-p_r=floor(sr/3).

Subtracting the finite prefix from (1), and using this identity, yields

    y_(i+3j+1)(rho)
      =-eta sum_(r>=1) 2^(r-1)q^(-p_r)
                            q^(-floor(ir/3))q^(-rj).      (3)

Thus there is one column node q^(-r) per positive integer r. For an
increasing n-set of levels r_1<...<r_n, its Cauchy--Binet term consists
of the product of the weights, the determinant

    det(q^(-floor(i r_j/3)))_(0<=i<n, 1<=j<=n),

and the ordinary Vandermonde on the nodes q^(-r_j). The weight at r has
valuation r-1+p_r, and the difference of two distinct nodes has
valuation min(r,s). The middle determinant has valuation at least its
minimum assignment cost sum_i floor(i r_pi(i)/3). That minimum is
coordinatewise nondecreasing in the ordered levels.

For n divisible by 3 and the first n levels, this minimum is uniquely
attained by r=n-i. Here is a direct assignment proof. For i=3b+s, the
increments of e(i,r)=floor(ir/3) as r increases by one are, according
to r modulo 3,

    r=0: b+(0,0,0)_s,
    r=1: b+(0,0,1)_s,
    r=2: b+(0,1,1)_s.

Each list, including the transition to the next b, is nondecreasing
in i. Row 0 must receive column n: otherwise exchanging with the row
j>0 that receives n decreases cost strictly, since jn/3 is an integer
and jr/3<jn/3 for r<n. With that row removed, row 1 must receive
n-1. The last step n-2 to n-1 has increment zero at row 1 and at
least one at every later row, and all other steps have nonnegative
exchange cost by the displayed monotonicity. Similarly row 2 must
receive n-2: use the last step n-3 to n-2. After removing these
three rows and columns, subtracting the column constant r turns
e(i+3,r) into e(i,r). Induction proves uniqueness. Its coefficient is
plus or minus one, so it is a dyadic unit.

Every other n-set increases at least one ordered level. Its weight
valuation strictly increases, while both its Vandermonde valuation and
minimum middle cost cannot decrease. The first n-set is therefore the
unique least Cauchy--Binet term. The finite expansions pass to the
infinite one because weight valuations grow quadratically, and all
larger subsets have valuations tending to infinity. Hence, exactly,

    R_n:=v2(Theta_n(rho))
       =sum_(r=1..n)(r-1+p_r)
         +sum_(r=1..n)(n-r)r
         +sum_(i=0..n-1)floor(i(n-i)/3).                  (4)

The three cubic contributions are 1/18, 1/6, and 1/18, respectively.
Thus R_n=(5/18)n^3+O_d(n^2). Equations (2) and (4) give exact
nonvanishing of Z_n at the actual compatible bank.

### A sufficient q-power divisor

Here q is formal and w_j belongs to Z[q,X] for j>=0. Let B shift
the moment index by 3, and define

    F_k(B)=product_(s=0..2)(1-8q^(3k+s)B),
    U_(l,j)=product_(k=0..l-1) F_k(B) w_j.

Three steps of the recurrence give

    w_j=q^(j+3d)w_(j-3)-u_j,
    u_j=eta(2^j+2^(j-1)q^(d+ceil(j/3))
                  +2^(j-2)q^(2d+ceil(j/3)+ceil((j-1)/3))).

The three sources in u have column ratios 8, 8q, and 8q^2, so
F_0 u=0. Commuting B past q^j gives the exact identity

    U_(l,j)=q^(j+3d)F_-1(B)U_(l-1,j-3).                  (5)

To use it without boundary exceptions, extend the one-step recurrence
to all integer j over Z[1/2,q,q^(-1)][X]. For j<0 it gives

    w_j=q^p_j X+eta sum_(l=j+1..-1)2^l q^(p_j-p_l).

The quadratic phase formula defines p_j at negative j too. Its minimum
is -C_d=-3d(d+1)/2. Convexity puts the maximum on [j,-1] at an
endpoint, which gives p_j-p_l>=min(0,p_j+d)>=-C_d. Therefore
ord_q w_j>=-C_d at every integer j.

The orders of F_-1's coefficients at B degrees 0,1,2,3 are
0,-3,-5,-6. For l>=1 their orders minus 3(l-1) times degree have
minimum -9l+3, at degree 3. Induction in (5) gives

    ord_q U_(l,j)>=l*j-6l^2+3d*l-C_d.                    (6)

Column j of Z_n may apply the product defining U_(l_j,.) provided
3l_j<=j. The constant coefficient is one and only earlier columns
are used, so the operation is unit triangular. Choose

    l_j=min(floor(j/3),floor((n-1+2j)/12)).

These integers are nondecreasing. Applying (6) to every determinant
term and pairing the row indices oppositely to l_j gives

    q^Q_n divides Z_n(q,X),
    Q_n=max(0,sum_(j<n)[l_j(n-1+2j+3d)-6l_j^2]-n*C_d).   (7)

This is divisibility in Z[q,X]. There is no upper bound on the true
content in this assertion. A Riemann sum gives

    Q_n=(25/144)n^3+O_d(n^2),
    25/144=integral_0^(1/2) t/3 dt
                       +integral_(1/2)^1 (1+2t)^2/24 dt.

### Ordinary size and the full primitive division

At the real value q=a/2>1, the series sum 2^l q^(-p_l) converges.
It bounds coefficients only; its real value is not equated with (1).
For a fixed K_(a,d),

    ||w_j(q,-a^d M)||_1<=K_(a,d) q^p_j.

Discrete convexity of p shows by pair exchanges that
sum_i p_(i+3pi(i)) is maximized by pi(i)=i. Put

    E_n=sum_(i<n)p_(4i)=(8/9)n^3+O_d(n^2).

The determinant expansion gives

    ||Z_n(q,-a^d M)||_1<=n! K_(a,d)^n q^E_n.             (8)

The polynomial A_n=2^E_n Z_n(a/2,-a^d M) is integral. Its full
coefficient gcd has odd part at least a^Q_n: divide first by the monic
formal q^Q_n, then clear the remaining degree E_n-Q_n. Write the
full gcd as 2^c_n C_n^odd. Division subtracts c_n from the dyadic
valuation and c_n+log2 C_n^odd from the logarithmic norm. The dyadic
content thus cancels exactly, and (2), (4), (7), and (8) give

    liminf_(3|n) (V_n-log2||P_n||_1)/n^3
      >=5/18-(log2 a-1)(8/9)+(log2 a)(25/144)
       =7/6-(103/144)log2 a.                            (9)

Replacing logarithmic height by bit length changes the numerator by
at most one. At a=3, the integer inequality 3^5<2^8 gives
log2 3<8/5, so (9) is strictly greater than 1/45.

The degree is n: the identity

    p_(i+3j)=p_i+p_(3j)+ij

makes the leading coefficient a nonzero row and column monomial times
the Vandermonde on 1,q,...,q^(n-1). Hence (V_n-H_n)/degree(P_n)
tends to infinity.

If rho=A/B were rational in lowest terms, B would be odd since rho
is a dyadic unit. Exact nonvanishing and integrality would give

    2^V_n <= |B^n P_n(A/B)|
           <= max(|A|,|B|)^n ||P_n||_1,

contradicting (9). Thus rho is irrational. The same-bank implication
in (1) excludes a positive integer realizing the entire specified tape.

### Controls and exact limitation

The sign identity Z_n^-(q,X)=(-1)^n Z_n^+(q,-X) preserves contents
and norms. The argument excludes this unbounded-depth tape for 3x-1;
its constant-depth cyclic controls are outside the hypothesis. With a=5,
the algebra and valuation persist, but the lower coefficient in (9) is
negative; it gives no exclusion. Actual multiplier-5 banks must also
satisfy the chart condition 2^d M=eta modulo 3.

The polynomial is nonzero at the actual compatible bank by (4), not
because its coefficients happen to be nonzero. Other positive roots
are not silently discarded. In particular the separate seed-seven
control Delta(s)=9(s-7)/4096 keeps its root s=7, with original bank
M=1. Coefficient content has not been substituted for endpoint content.

Both (3) and the three-source operator in (5) require the exact phase
ramp. They do not follow from H1, arbitrary convex clocks, or a family
of finite residue realizers. The result settles a fixed schedule only.
