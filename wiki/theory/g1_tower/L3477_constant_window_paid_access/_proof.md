---
name: theory/g1_tower/L3477_constant_window_paid_access/_proof
desc: Two interleaved Gaussian root families give exact paid contacts, an all-tail nonvanishing guard and a uniform positive quadratic gain.
tags: []
sources: []
created: 2026-10-28T02:45:00Z
updated: 2026-10-28T02:45:00Z
---

# theory/g1_tower/L3477_constant_window_paid_access/_proof

***

Use the complete source and real norm bound from
[[theory/g1_tower/L3473_binary_burst_nonvanishing_coset/_index|L3473]],
and the coordinate weights and integral coefficient construction from
[[theory/g1_tower/L3474_binary_paid_volume/_index|L3474]]. Fix n>=1 and suppose
delta_k=epsilon in {0,1} for 2n<=k<5n. No restriction is imposed before 2n
or from 5n onward. Write d0=D_(2n), m=4n, v=U^7, z_e=z U^epsilon, and

    R(X)=product_(k=m)^(m+n-1) (1-q^k X)(1-v q^k X),
    Q*_j=z_e^j q^(-j(j+1)/2) [X^j]R(X),   0<=j<=2n,
    B=261n^2-31n-1+2d0+4epsilon n,
    Q=3^B Q*, P=(QH)_<m.

Then Q_j/W_j are integers, Q meets all n contact equations, P is integral,
and its error e=Q(1)H_2(1)-P(1) is nonzero with exactly

    v2(e)=414n^2-10n+3d0+9epsilon n.                    (1)

The full coefficient cost satisfies

    ||P||_1+||Q||_1 <= 2*3^B.                           (2)

Consequently the paid gain is bounded below by

    [414-261log2(3)]n^2+(27log2(3)-4)n+log2(3)-1,       (3)

uniformly over the unrestricted prefix, epsilon, and the unrestricted future.
The quadratic coefficient is positive because 2^46>3^29. A tape with such
windows for unbounded n therefore has irrational H_2(1), and hence no fixed
rational compatible bank. This statement concerns those formal binary tapes;
it does not assert that every binary tape, or every actual H1 orbit, has such
windows.

## Exact contact and local valuations

Throughout each contact window all used source indices lie in [2n,5n).
There the source is the constant multiple U^(d0-2epsilon n) of

    q^binom(k,2) z_e^k (1-U^(epsilon+1) v^k).

For G_k=q^binom(k,2)z_e^k, dividing [Y^k]Q*G by G_k gives R(q^(-k)).
For v^k G_k the corresponding expression is R(v^(-1)q^(-k)). Both vanish
for m<=k<m+n by the two displayed root families. The global prefix is
irrelevant to these contact equations, but is paid in B and P.

At two the root factors q^k and vq^k have strictly interleaved valuations
36k and 36k+21. For each coefficient of R, the unique term of smallest
valuation chooses the j smallest roots. This gives, for the binary weight
exponent c_j=v2(W_j),

    v2(Q*_j)=c_j+3epsilon j.                            (4)

At three the root denominator exponents 29k and 29k+14 are strictly
interleaved. The unique least-valuation term chooses the j largest roots.
For epsilon=0 and j=2l or 2l+1 this yields

    v3(Q*_(2l))=87l^2+8l-58l(m+n),
    v3(Q*_(2l+1))=87l^2+95l+26-29(2l+1)(m+n).

For general epsilon subtract 2epsilon j. Put b0(k)=29binom(k,2)+32k+2.
The deficit b0(m-1-j)-v3(Q*_j) for epsilon=0 equals

    b0(m-1)-29l^2+(58n+15)l                       (j=2l),
    b0(m-1)-29l^2+(58n-14)l+29n                   (j=2l+1).

The even maximum is at l=n; the odd maximum at l=n-1 is 15 less. The
maximum is 261n^2-31n-1. On the constant window,
D_(m-j)=d0+epsilon(2n-j). Including this in the paid denominator exponent
adds the same quantity 2d0+4epsilon n to every deficit. Thus 3^B clears
every paid three deficit, while (4) pays every two deficit. There are no
other denominator primes. Hence Q_j/W_j are integers. The paid-coordinate
construction makes every coefficient of P integral, including the entire
unrestricted prefix.

## Nonvanishing uses the whole tail

Writing u_j=Q_j/W_j, (4) gives v2(u_j)=3epsilon j. For every tail index
k>=5n, the binary valuation comparison of L3473 gives, relative to its
last column j=2n, a difference at least

    36a^2+(72(k-5n)+15)a          for j=2(n-a), a>=1,
    36(b^2+(k-5n)(2b-1))-21b    for j=2(n-b)+1, b>=1.

Multiplying by u subtracts at most 6a, respectively 3(2b-1), from these
differences. Both remain positive (their smallest bounds are 45 and 12).
Thus the last term is uniquely least for every tail coefficient, despite
v2(u_(2n))=6epsilon n possibly being greater than the earlier 14-bit guard.
Its valuation strictly increases with k. It follows that the first tail
coefficient dominates the infinite 2-adic remainder, with valuation
E_n+6epsilon n, which is exactly (1). No assumption on later bits is used.

## Ordinary cost

Every root in R has ordinary size at most q^m. Therefore

    |Q*_j| <= binom(2n,j) z_e^j q^(mj-j(j+1)/2)
            <= binom(2n,j) (z_e q^(2n))^j.

Since q,z_e<1/2 and n/4^n<=1/4, binom(2n,j)<=(2n)^j bounds their sum
by 1/(1-2nz_e q^(2n))<=4/3. The complete binary source satisfies
H_R(1)<1/4, so the full norm is less than (5/4)(4/3)3^B<2*3^B.
Subtracting the logarithm of (2) from (1) gives

    (414-261L)n^2+(31L-10)n+(3-2L)d0
      +(9-4L)epsilon n+L-1,   L=log2(3).

Here d0<=2n, 3-2L<0 and 9-4L>0. Taking the worst permitted prefix and
epsilon gives (3). The rational-bank integer comparison is the proved
consumer: if H_2(1)=a/b with fixed a,b, the nonzero integer aQ(1)-bP(1)
has forced valuation (1)+v2(b) and size at most (|a|+b) times (2), which
cannot hold along unbounded n.

## Controls and the remaining supplier

The proof takes no coefficient-content credit and retains the complete
original prefix in P. A fixed rational bank is used in the integer
comparison. Neither finite compatible positive residues nor a sequence
of changing banks supplies that premise.

A bit change inside the contact window generally destroys the two
root-family contacts. Thus this construction does not supply arbitrary
binary tapes. The constant-bank cycles are outside the growing-burst
source hypotheses; their short forms remain captured, and the control
Delta(s)=9(s-7)/4096 is unchanged. Replacing three by five makes the
quadratic coefficient 414-261log2(5) negative. No exhaustive H1 selector
or general five-map exclusion is asserted.
