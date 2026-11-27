---
name: theory/g0_cycles/L2911_fixed_division_return_exclusion/_proof
desc: "Hole width forces two adjacent return lengths; their ordered branches give a whole-conductor swap and a complete effective remainder."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2911_fixed_division_return_exclusion/_proof

Use the [claim card's](_index.md) notation. Suppose such a cycle
exists and take its primitive return cycle. It has n distinct hole
values, with minimum a and maximum z. Every integer hole satisfies
3h+1=2 modulo four, so 3h+1>=4b+2 and h>4b/3. Consequently

\[
                 z/a<3/2.                                      \tag{1}
\]

The case H=0 has no holes. For any other H, a cycle reaching the
ordinary state 1 could never leave it, so every expanded state in
this hypothetical cycle is an odd integer at least 3.

## Complete affine labels and the two possible lengths

Write W_r=(1,k,1^r). Direct literal composition gives

\[
 F_r(x)=\frac{3^{r+2}x+C_r}{2^{k+r+1}},\qquad
 C_r=(2^{k+1}+5)3^r-2^{k+r+1}.
\]

Put c=(2^{k+1}+5)/9>0 and
lambda_r=3^(r+2)/2^(k+r+1). The useful identity is

\[
 F_r(x)+1=\lambda_r(x+c),\qquad
 \lambda_{r+1}=\frac32\lambda_r.                                \tag{2}
\]

If r_min and r_max both occur, their sources and targets lie in
[a,z]. Dividing their two versions of (2) gives

\[
 (3/2)^{r_{\max}-r_{\min}}
 \le\frac{z+1}{a+1}\frac{z+c}{a+c}<(3/2)^2.
\]

Thus at most two values of r occur, and they are consecutive. This
deduction uses actual bounded cyclic source and target values, not
an assumption that every path has a bounded old suffix.

## One length or a mechanical two-length word

If only one r occurs, the primitive cycle of the increasing affine
map F_r has n=1: an affine map with positive slope other than one
has no nonfixed periodic point. Its slope is not one, since positive
powers of two and three differ. Put D=2^(k+r+1)-3^(r+2).
Closure at a positive integer gives D>0 and D divides C_r. Since

\[
 C_r+D=4\,3^r(2^{k-1}-1),\qquad \gcd(D,6)=1,
\]

we obtain D dividing M=2^(k-1)-1. Reduction to the primitive
single-return cycle is necessary here; the conductor of a repeated
presentation need not divide M.

Otherwise let U=W_r and V=W_(r+1), and write lambda=lambda_r.
From their target bounds, every V input is at most
2(z+1)/(3lambda)-c and every U input is at least (a+1)/lambda-c.
The latter exceeds the former by

\[
                   \frac{3a-2z+1}{3\lambda}>0.
\]

Their output ranges have the opposite order: every V image is at
least (3/2)lambda(a+c)-1, while every U image is at most
lambda(z+c)-1. The gap is

\[
                   \frac{\lambda}{2}(3a-2z+c)>0.
\]

Both branches increase strictly. If t is the number of V inputs,
V occupies the first t ranks and U the remaining n-t. Successor
rank is j+n-t modulo n. Primitivity forces gcd(n,t)=1, so all
intercept readings are cyclic rotations of the same return word.

Compare starting ranks t-1 and t. At position zero they read V
and U, and at position one they read U and V. Increasing an
intercept by one changes its letter only at residues t-1 and n-1;
these have just occurred. All remaining letters agree. Hence two
actual cyclic readings are VUZ and UVZ, with the same suffix Z.

## A divisor of the whole conductor

For a physical exponent word w, let K(w), E(w) be its length and
sum and define its full carry by
S_w(x)=(3^K(w) x+rho(w))/2^E(w). Literal composition gives

\[
 \rho(uv)=3^{K(v)}\rho(u)+2^{E(u)}\rho(v).
\]

Substitute the carries from (2). With M=2^(k-1)-1, the result is

\[
 \rho(VU)-\rho(UV)=-2^{k+r+3}3^r M.                            \tag{3}
\]

Appending the common suffix Z multiplies this difference by
3^K(Z). Let K,E be the total physical length and exponent sum
of the primitive cycle and put D=2^E-3^K. Positive ordinary
closure makes D>0 and D divide the full carry at every return
start. It therefore divides (3) times 3^K(Z). As gcd(D,6)=1,

\[
                         D\mid M.                             \tag{4}
\]

This is divisibility by the full conductor, not separate local
congruences. Ordinary integrality enters exactly in this step.

## Effective cutoff and complete finite remainder

Every return contributes r_i+2 physical steps and k+r_i+1
divisions, hence

\[
 K\ge2n,\qquad E=K+(k-1)n.
\]

Multiplying the ordinary equations around the expanded cycle gives
2^E=product_i(3+1/x_i), with x_i>=3. Thus
3^K<2^E<4^K, so (k-1)n<K and in particular k-1<K.

With its stated source qualification, L328 implies

\[
 \Lambda=E\log2-K\log3>
 \frac{\log2}{360K^{133/10}}>\frac1{720K^{14}}.
\]

Consequently

\[
 D=3^K(e^\Lambda-1)>\frac{3^K}{720K^{14}},\qquad
 D\le M<2^K.                                                   \tag{5}
\]

At K=256 the exact comparison is
3^256>720*2^256*256^14. The quotient
3^K/(2^K K^14) increases thereafter, because
3*256^14>2*257^14 and (1+1/K)^14 decreases. Equation (5)
therefore forces K<256.

The retained checker exhausts the following superset, without
assuming any height bound, branch frequencies, or coprimality:

\[
 2\le K<256,\quad 1\le n\le\lfloor K/2\rfloor,\quad
 2\le k\le\lfloor(K-1)/n\rfloor+1,
 \quad E=K+(k-1)n.
\]

There are 152858 triples, of which 66506 have D>0. In every one
of the latter, D does not divide 2^(k-1)-1. This exhaustive exact
remainder contradicts (4), proving the stated qualified claim.

## Controls and remaining coverage

For 3x-1, the affine carry has the opposite sign and a positive
cycle has D<0. The positive-conductor endgame (5) is unavailable.
For 5x+1, both the branch multipliers and the commutator change.
The evidence preserves the known positive cycles of both maps.

When k varies, c in (2) varies too. The two-length bound and the
common-factor swap no longer follow. A literal positive rational
first-return cycle with k=12 and 14, retained in the
[[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete
return analysis]], meets all the width and first-return guards.
It defeats a purely geometric proof that k must be constant;
it is not an ordinary integer countercycle. Variable k and
general old suffixes remain outside this exclusion.
