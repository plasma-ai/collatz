---
name: theory/g2_divergence/L14094_quadratic_gaps_between_nonzero_hankel_orders/_proof
desc: |
  Extend two allowed ratios by the symmetric square of a
  linear rule. Bound a rational cycle point using a polynomial
  of small degree and remove a geometric factor on long fits.
tags: []
sources: []
created: 2026-12-18T01:37:59Z
updated: 2026-12-18T01:37:59Z
---

# theory/g2_divergence/L14094_quadratic_gaps_between_nonzero_hankel_orders/_proof

[[theory/g2_divergence/L14094_quadratic_gaps_between_nonzero_hankel_orders/_index|..]]

***

Use the notation of the statement. Write $S$ for the forward
shift. Logs are binary.

## 1. From a finite rule to periodic ratios

Trim a rule to its support endpoints $a,a+u$. Restart at
$z=x_a\le2^a x$ and normalize $B_i=b_{a+i}/b_a$. There are
$\ell=N-d+u$ observed ratios, with $a+u\le d$. In particular
$\ell>\log z+3u$, and even $\ell>\log(z+1)$ since $d\ge1$.

For a rule on $b$ the trimmed polynomial gives a reversible
recurrence of order $u$ on $B_0,\ldots,B_\ell$. Here $u=0$ is
impossible by positivity. For a rule on $f$ or $c$ multiply the
trimmed polynomial by $1-X$ or $3X-1$ respectively. This gives
a reversible recurrence of order $u+1$ on the same list.
In each case extend $B$ to all integer indices by this rule.

For order $r$ the state of $r$ consecutive entries advances
by an invertible linear map. Its symmetric square has dimension
$D(r)$ and advances all quadratic observables, including
$$
                   (B_{i+1}-B_i)(3B_{i+1}-B_i).              \tag{3}
$$
For $r=1$ express the next entry by the rule. The observed
ratios make (3) vanish at $\ell$ consecutive indices. For the
first test $\ell\ge D(u)$. In the second test a geometric
solution of ratio $1$ or $1/3$ gives an invariant line of
squares annihilated by (3), even for a multiple root.
On the quotient $\ell\ge D(u+1)-1$ still suffices. Both length
inequalities follow by subtracting $d-u$ from the hypothesized
length. Cayley-Hamilton propagates these zeros in both directions
since the induced map is invertible. Compare the quadratic
test for a binary alphabet in
[[theory/models_computation/L10899_quadratic_binary_recurrence_rigidity/_proof|L10899]].

No entry can vanish, since (3) would force both neighbors to
vanish and $B_0=1$. Normalizing each state by its first entry
leaves only finitely many states, since each ratio is $1$ or
$1/3$. The induced map permutes the visited states. Thus the
ratios are periodic from the start. Constant ratios would give
either $2^\ell\mid z$ or $2^\ell\mid z+1$, both excluded.

Let $q$ be a period with $0<k<q$ ratios equal to $1/3$.
Then $B_{i+q}=3^{-k}B_i$. In the second test the output
of the trimmed rule on $B$ scales per step by $1$ or $1/3$.
The lap scaling forces that output to vanish. Thus in both
tests $B$ satisfies a rule of order at most $u$.

## 2. Bounding the rational starting point

All entries are rational. The row rank of the translates of
$B$ is unchanged on extending scalars from the rationals to
the reals, by finite minors. Its primitive integral minimal
polynomial $Q$ has degree $1\le v\le u$ and divides
$3^kX^q-1$ by division and Gauss's lemma. Thus $|Q(0)|=1$,
each reciprocal root has modulus $3^{k/q}<3$, and
$Q(1/2)\ne0$.

Run the indicated affine branches from their unique rational
lap fixed point $y_0$, with cyclic states $y_i$. Their denominators
divide $|2^q-3^k|$, prime to six. For $W_i=B_i y_i$,
$$
               2W_{i+1}-W_i=(B_i-B_{i+1})/2 .
$$
Hence $Q(S)W$ scales by $1/2$ at each step and by $3^{-k}$
each lap, so it vanishes. With $D_*=2^vQ(1/2)$ this gives
$$
 A=D_*y_0=-\sum_{j=0}^v2^{v-j}Q_j
                   \sum_{0\le i<j}2^i(B_i-B_{i+1})/2 .
$$
The right side has denominator a power of three, so $A$ is
integral. Factoring $Q$ from its constant term gives
$|D_*|\le5^v$ and $\|Q\|_1\le4^v$. Since each injection
$(B_i-B_{i+1})/2$ for $i\ge0$ is between zero and $1/3$,
we have $|A|<8^v/3$.

The first $\ell$ branches coincide on the two paths. Their
difference after these steps has odd denominator. Thus
$$
 2^\ell\mid D_*z-A,\qquad
 |D_*z-A|<8^v z<2^\ell ,
$$
using $5/8+1/3<1$. So $z=y_0$. At every further application
the next rational state has odd denominator and denominator
dividing two if the current state is integral. It is therefore
integral, forcing the prescribed parity. This proves both
finite tests, with cycle entry by date $a\le d$.

## 3. First failure of the rule

Suppose the orbit escapes and $H_m\ne0$. Solve uniquely for
a monic degree $m$ polynomial $R$ with $e_i=R(S)h_i=0$ for
$0\le i<m$. Set $P(X)=R(2X)$. Then
$$
             2^iP(S)c_i=e_{i+1}-e_i .
$$
A first failure $e_J\ne0$ must occur, by the finite test
on $c$. The next nonzero order is $s=J+1$ by the defect
argument of
[[theory/g2_divergence/L1011_full_tape_primitive_seed_hankel/_proof|L1011]].
Indeed every order from $m+1$ to $J$ has the dependent column
$m$. At order $J+1$, in descending column order $j=J,\ldots,m$,
replace column $j$ by the combination from $R$ ending there.
The top right block vanishes and the bottom right block is
anti-triangular with anti-diagonal $e_J$.

Now $P$ kills the first $J-1$ rows of $c$, a rule on
$N=J+m-1=s+m-2$ digits. The second test forces either
$N<D(m+1)-1$ or $N\le\log x+3m$, giving (1).

## 4. Removing the extra factor in a long fit

Assume
$$
 N\ge40m+\log(x+1),\qquad L=N-2m .
$$
Here $L$ counts rows of length $2m+1$ in the first $N$ terms
of $c$. Their rank is at most $m$ since all $m+1$ translates
of $P$ kill these rows and are independent. Multiply row $i$
by $3^{J_{i+2m}}$. The resulting entries are integers in
$[0,3^{2m}]$. Test coefficient lists in $\{0,\ldots,B\}^{2m+1}$,
$B=(2m+1)3^{2m}$, on a row basis. There are at most
$(B^2+1)^m<(B+1)^{2m+1}$ outputs. Subtract two lists with
equal outputs to obtain a nonzero integral polynomial $Q$ of
degree at most $2m$ with
$$
 \|Q\|_1\le K=(2m+1)^2 3^{2m}\le3^{4m},\qquad
 Q(S)c_i=0\quad(0\le i<L).
$$

Put $Y_i=2^{-i}h_i=b_i(x_i+1)$. We have
$$
 (2S-1)Y=c,\qquad (3S-1)b=2c,\qquad 0<Y_i\le x+1 .
$$
The last inequality follows by iteration since $0\le c_i\le1$.
Dividing out a factor $2X-1$ or $3X-1$ preserves integrality
and does not increase the coefficient norm, by the reverse
triangle inequality.

First divide out each $2X-1$. The quotient applied to $c$
has outputs $U_i$ with $U_0=2^L U_L$. Thus $3^{2m}U_0$ is
an integer divisible by $2^L$ since $U_L$ has odd denominator.
Its absolute value is at most $3^{2m}K<2^L$. The quotient
therefore still kills the rows. With these factors removed,
the same halving argument applied to $Q(S)Y$, with bound
$3^{2m}K(x+1)<2^L$, gives zero through row $L$.

Iterating from row $L$ gives
$$
 Y_{L+j}/b_L=2^{-j}(x_L+1)+u_j,\qquad 0\le u_j<1 ,
$$
since $c_{L+i}\le b_L$ for $i\ge0$. The equation at $L$ and
$|Q(1/2)|\ge2^{-2m}$ give $x_L+1\le2^{2m}K$.
Write $\theta=\log 3$. Since $3^{J_L}x\le2^L x_L$,
$$
 L-J_N\ge(1-1/\theta)L-(2/\theta+6)m>4m.
$$
Here $J_N\le J_L+2m$, $L\ge38m$ and $\theta>3/2$.

Now divide out each $3X-1$. For the quotient applied to $c$
we have $U_0=3^L U_L$, with $3^{J_N} U_L$ integral.
Thus $U_0\in3^{L-J_N}\mathbb Z$ and $|U_0|\le K$ force zero.
For the resulting $Q$ the same argument applies to $Q(S)b$.
The halving argument on $Y$ also still applies. Both outputs
vanish through $L$ and $Q(1/3)Q(1/2)\ne0$.

For $0\le i<J$, $P(S)b_i$ is a geometric sequence of ratio
$1/3$, since $P(S)c_i=0$ for $0\le i<J-1$. Applying $Q$
at row zero gives its first entry times $Q(1/3)$ since
$2m<J$. This vanishes by commutation and $m\le L$.
So $P$ kills $b$ on all $J$ rows, a rule on $b_0,\ldots,b_N$.
Section 2 forces $N<D(m)$, proving (2) in this case. When
the length assumption fails, the linear term of (2) suffices.

## 5. Content and nonvanishing

Under the same long fit, $P$ divides $Q$. Indeed the remainder
on division has degree below $m$ and kills the first $m$ rows
of $Y$. This uses $P(S)Y_i=2^{-i} e_i$ and $2m<J$. The
leading matrix of $Y$ of size $m$ is invertible by rescaling
that of $h$. Thus $R(1)=P(1/2)\ne0$.

Changing the initial value in $h$ from $x+1$ to $X+1$ adds
$(X-x)\mathbf1\mathbf1^\top$ to each evaluated matrix.
At sizes $m+2\le r\le J-1$ the padded coefficients of $R$
and $XR$ give two independent null vectors before the change,
so even the changed determinant vanishes identically.
At sizes $m+1$ and $J$ the nullspace is one-dimensional,
spanned by the padded coefficients of $R$. At $m+1$ use
$H_m\ne0$. At $J$ use the descending column operations of
Section 3. Delete row and column $m$. The remaining top right
block vanishes and the bottom right block is anti-triangular
with anti-diagonal $e_J$. Since the original evaluated matrix
is symmetric, its adjugate is a nonzero multiple of the outer
square of the null vector. Its pairing with $\mathbf1$ on
both sides is nonzero since $R(1)\ne0$. Thus at the two edges
the polynomial is a nonzero multiple of $X-x$ and primitive
reduction gives the stated forms.

Finally put $E_i=1-p_i$. The leading determinant of $Y$
reduces modulo two to that of $E$. On an escape $E$ cannot
be eventually periodic, by the integer lap argument of L1011.
Over the binary field there must be infinitely many nonzero
leading orders of $E$. Indeed its first nonzero entry gives
one by reversing columns. A last invertible order would give
a fitted rule as in Section 3. The first failure would give
a larger invertible order. With no failure the finite state
sequence is eventually periodic. Compare
[[theory/models_computation/L11172_native_unit_hankel_orders/_proof|L11172]]
for the native parity sequence.

At each such order $r\ge2$ the determinant of $Y$ is a
binary unit, so $H_r\ne0$ and $v_2(H_r)=r(r-1)$.
At least one permutation in the determinant uses only odd
$x_i+1$, so the assignment minimum in L1011 is zero.
Substitution in the determinant identity there gives
$v_2(L_r(x))=2r-2-v_2(g_r)=\nu_r$, including any loss from
scalar content. The comparison concerns exactly the evaluated
form and does not bound the size of its primitive coefficients.
