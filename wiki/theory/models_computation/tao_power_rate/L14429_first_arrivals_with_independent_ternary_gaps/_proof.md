---
name: theory/models_computation/tao_power_rate/L14429_first_arrivals_with_independent_ternary_gaps/_proof
desc: |
  Sum by integer trial positions. Bound ternary character sums
  with the gap total retained, compare two continuations of the
  same prefix, then replace a duration in a partition adapted
  to the remaining test. Summing over positions preserves mass.
tags: []
sources: []
created: 2026-12-23T03:05:48Z
updated: 2026-12-23T03:05:48Z
---

# theory/models_computation/tao_power_rate/L14429_first_arrivals_with_independent_ternary_gaps/_proof

***

For [[theory/models_computation/tao_power_rate/L14429_first_arrivals_with_independent_ternary_gaps/_index|L14429]]
we first remove the target from the upper bound. We use L13786
and L13889 for this step, the finite-place rational Subspace
Theorem and L591 (C.1) for two Fourier estimates, and L13744
(b1) for comparisons of nearby starts. All constants below
are uniform in the prescribed translate.

## 1. Sum over positions before counting dates

Use the shortcut map $v\mapsto(3^p v+p)/2$ with $p=v\bmod2$,
also on rationals with odd denominator. For positive odd such
rationals let $S$ be the next odd site, $G_j(v)$ the total
number of shortcuts to $S^j v$, and $G_0=0$. For a gap sequence
write $Z_n$ for the sum through gap $n$ and $Z_0=H_0=0$.
By [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]],
$f(v)\asymp(1+v)^{-2}$ for $v>0$ and
$\sum_{r\ge1}f((2^r v-1)/3)=3f(v)$. Hence the inverse process
is normalized. Its positive states $u_i$ are odd rationals,
$3^iu_i$ are integers, and
$$
 x-Z_i=3^i2^{-H_i}u_i,\qquad
 D_x\equiv 2^{-H_i}(3^iu_i)\pmod{3^i}.
$$
In particular $3^b\mid D_x$ forces $u_b$ integral. Each
positive inverse step has the stated gap under forward iteration
since the previous state is odd.

Write $\xi=a-Z_*$ and average over this sample last. For every
positive odd $q$ set $v=q/3^d$ and $z=S^d v$, a positive odd
integer. Reversing the path from $v$ through $z$ to $x$, the two
successive inverse word weights are
$3^{-b}f(z)/f(x)$ and $3^{-d}f(v)/f(z)$. The forward path is
unique. Thus
$$
 f(x)F(b,h)=\mathbb E\!
 \sum_{\substack{q>0\ {\rm odd},\ \tau_x(z)=b\\
 q\equiv 2^{G_d(v)+G_b(z)-h}\xi\bmod 3^d}} f(v).           \tag{2}
$$
Replacing the first hit by $S^b z=x$ gives the formula for $P$.
At one the omitted terms for $b>0$ are exactly those with
$S^{b-1}z=1$, and their last gap is two. The right side for
these terms is $f(1)P(b-1,h-2)$ since (2) already canceled
both normalizations. Five goes to one and never returns.

If $\tau_x(z)=b$ the odd departures are distinct and exceed
one. By [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]],
$$
 G_b(z)=\theta b+\log_2 z-\log_2 x+R,\qquad
 0\le R\le\log_2(29/20).
$$
Take $W=1+L+\log_2 x$. At depth $m$ and integer position $T$,
let $U_m(T)$ be the odd representative of $2^T\xi$ modulo $3^m$
in $(0,2\cdot3^m)$ divided by $3^m$. Define
$$
 B_{m,T}(v)={\bf1}_{\{|G_m(v)+\log_2 S^m v-T|\le W\}},
 \quad
 p_m(T)=\mathbb E B_{m,T}(U_m(T)),\qquad C_m=\sum_T p_m(T).
$$
For a contribution to (2) take $T=G_d(v)+G_b(z)-h$. Then
$v=U_d(T)+2j$ for some $j\ge0$ and $B_{d,T}(v)=1$ in the
specified band. Conversely, given $\xi,T,j$ there is at most
one first date, then at most one $h$. By nonnegativity it
suffices to bound
$$
 A_d=\mathbb E\sum_{T\in\mathbb Z}\sum_{j\ge0}
 f(U_d(T)+2j) B_{d,T}(U_d(T)+2j).                            \tag{3}
$$
We use $A_m$ for this expression at any depth. We will compare
it once to $C_m$, then iterate a bound for $C_m$ with leading
coefficient one.

## 2. Fourier estimates with the duration retained

The Fourier estimates concern the independent gaps of $Z_*$,
with mass $3/4^r$.
Use $e(t)=\exp(2\pi i t)$, taking the numerator of an additive
character modulo its indicated power of three. Put
$$
 \mathcal F(m,n,E,Y)=
 \sum_{0<|k|\le Y}\sum_l
 \left|\mathbb E\,{\bf1}_{H_n=l}e(2^E k Z_n/3^m)\right|.
$$
We need two estimates, for integral powers $E$.

1. For $m/2\le n\le m$ and $1.58m\le E\le C m$ with fixed
   $C$, there is a fixed $\lambda>0$ such that for every $A>0$,
   $$
    \mathcal F(m,n,E,\exp(\lambda m))\ll_{A,C} m^{-A}.       \tag{4}
   $$
2. For $m^{1/5}\le n\le m/100$, $m/2\le E\le3m$, put
   $Y_0=n(n/m)^{1/8}$. For some fixed $\lambda'>0$,
   $$
    \mathcal F(n,n,E,\exp(\lambda'Y_0))\le m^{O(1)}.         \tag{5}
   $$

The first estimate includes the case where the modulus has more
trits than there are gaps. The second one allows a polynomial
loss as the number of gaps becomes small relative to the power.

### 2.1. Forward averaging

Write $p$ for the modulus exponent, $m$ in (4) and $n$ in (5).
Generate an infinite string of independent bits $D_i$, $i\ge0$,
of mean $3/4$. The time through the $n$th one is $H_n$ and the
gaps between successive ones, starting at the left boundary,
have the required law. Put $Q_i=\sum_{j<i}D_j$, $J_i=p-Q_i$.
For each frequency use $A_i$ locally for a centered residue,
$$
 A_i=[2^{E-i-2}k]_{3^{J_i}},\quad
 \phi_i=A_i/3^{J_i},\quad
 d_i=2\phi_{i+1}-3^{D_i}\phi_i.
$$
Use these until the $n$th one. Since
$2A_{i+1}-A_i=3^{J_{i+1}}d_i$, the digits $d_i$ are integers
between $-2$ and $2$.

Scan forwards while $Q_i\le n-2$. Choose a pair starting at
$i$ if $|\phi_i|\ge1/5$ and a singleton otherwise, advancing
past the choice. Reveal singleton values and pair totals, then
the remaining bits through the stopping time. At each mixed pair
the two orders remain equally likely and independent. They
preserve all counts used for subsequent choices from $i+2$
onwards and preserve $H_n$. Their contributions to $Z_n$ differ
by $3^{Q_i}2^{-i-2}$ up to sign. Taking absolute values at
each $l$ and summing therefore bounds the inner sum by
$\mathbb E\mathcal C$, where $\mathcal C$ is the product of
$|\cos(\pi\phi_i)|$ over selected mixed pairs. We may now
discard irregular strings at their probability cost for each
frequency. Regularity need not be preserved by the pair swaps.

For a deterministic bit interval $I=[s,t)$ let $P_I$ count
$|\phi_i|\ge1/5$ there, $W_I$ count nonzero digits, and
$\mathcal C_I$ use pairs wholly in $I$. On coverage
$Q_t\le n-2$ we have
$$
 \mathbb E[{\bf1}_{Q_t\le n-2}\mathcal C_I^2
             e^{\gamma(P_I+W_I)}\mid D_{\rm outside\ I}]
          \ll 1                                                   \tag{6}
$$
for an absolute $\gamma>0$, taking the integrand zero off
coverage. Only bits at deterministic positions outside $I$ are
conditioned on. The stopping time stays hidden. A nonzero
digit requires a large phase at $i$ or $i+1$. A pair accounts
for at most two large phases and three nonzero digits, apart
from bounded losses at the ends of $I$. Skip an incoming second
bit and stop if the count cutoff is met. Each whole pair is
selected before its fresh bits are read and its squared factor
has conditional mean at most $1-(3/8)\sin^2(\pi/5)$. Choose
$\gamma$ so that this times $e^{5\gamma}$ is at most one.
Iterated conditioning of the stopped product proves (6).

### 2.2. Backward averaging

Read $I$ from right to left. Charge a nonzero digit
$1+\lfloor\ln(1+r)\rfloor$ when it follows $r$ zeros since the
last nonzero digit or the right boundary. Denote the sum by
$C_I^*$, with no charge for final unused zeros. To test duration
$l\ge t$ use the right exponent
$$
                  J_t=p-n+\sum_{t\le i<l}D_i .                \tag{7}
$$
This equals $p-Q_t$ on $H_n=l$. Ignore suffixes with more than
$n$ ones. With (7) fixed, add the ones read backwards in fresh
bits to obtain the other exponents. Use a fixed odd integer
$b_0\equiv2^Ek\bmod 3^p$ of absolute value at most $2\cdot3^p$
in place of $2^E k$ throughout, even at exponents above $p$.
The phases agree with the original ones on the duration event.
In this fresh experiment we claim
$$
              \mathbb E e^{\delta C_I^*-\gamma(P_I+W_I)}
                            \le m^{O(1)}                       \tag{8}
$$
for some absolute $\delta>0$. All intervals used have length
$O(p)$ in the first $O(p)$ positions.

At a stage about to read bit $i-1$ let $J$ be the current
exponent, $e_0=i+2$, $A=[2^{-e_0}b_0]_{3^J}$ centered and
$R=v_3(2^{e_0}A-b_0)-J$. The difference is odd and nonzero
and has size $\exp(O(p))$, so $0\le R=O(p)$. Let $k_h$ count
ones in the next $h$ bits in this direction, extending with
fresh bits if necessary. Let $\tau$ be the wait for $R+1$
ones and $L_0$ the wait for the first nonzero digit, including
it. Until that digit the numerator doubles at every step.
The proposed $2^h A$ has the required congruence exactly while
$k_h\le R$. Hence $L_0\le\tau$. Earlier failure at $h=L_0$
requires $2^h|A|>3^{J+k_h}/2$, so $k_h<h\log_3 2$.
This costs $O(e^{-c h})$ for each $h$ by binomial tails.
The case $L_0=\tau=h>3(R+1)/2$ costs the same since
$k_h<2h/3$.

On $L_0=\tau\le3(R+1)/2$ take
$M_0=\lfloor\frac14\log_3(R+2)\rfloor$ additional bits.
Let $P'$ count large phases just after bits $\tau$ through
$\tau+M_0$ in this stage. For $h=\tau+s$ with $0\le s\le M_0$,
write $j=k_h-R$ and $D=(2^{e_0}A-b_0)/3^{J+R}$. The phase is
$$
 \frac{2^hA}{3^{J+k_h}}-
 \frac{[2^{s-e_0}D\,2^\tau]_{3^j}}{3^j}\pmod 1 .
$$
The first term is $O(e^{-cR})$ since $2^{3/2}<3$. For large
$R$ use distance at least $1/3$ from an integer in the second
term as a sufficient test. Only after this replacement drop the
event restricting $\tau,L_0$ in the upper bound on the expected
discount.

Indeed the bits after $\tau$ are independent of $\tau$. Its
unrestricted probability at $h$ is
$\binom{h-1}R(3/4)^{R+1}(1/4)^{h-R-1}$ for $h\ge R+1$.
Consecutive ratios and Stirling's bounds give unimodality
and peak $O((R+1)^{-1/2})$. Each residue modulo $q$ has
mass at most $1/q$ plus twice the peak by summing on the two
sides of a mode. Take $q=2\cdot3^{M_0}$, the order of two
modulo $3^{M_0+1}$ since $v_3(4^{3^j}-1)=j+1$ by cubing.
As $q\ll(R+2)^{1/4}$, the law of $2^\tau$ costs at most a
constant times uniform on the units. This constant is paid once.
With probability $1-O(e^{-cM_0})$ there are at least $M_0/2$
further ones. Fix these further bits. Under uniform units take
the first slot for each successive $j$. At $j=1$ both residues
work. Thereafter $D$ is a unit and each new trit gives three
equally spaced lifts, at least one passing the test. Successive
conditioning bounds the expectation of $e^{-\gamma P'}$ times
the tested case indicator by $O(e^{-c'M_0})$.

Put $M=M_0$ on the tested case and $M=P'=0$ on the two tails.
For sufficiently small fixed $\delta>0$,
$$
        \mathbb E\exp\{\delta(1+\ln L_0+3M)-\gamma(1+P')\}
                      \le1                                    \tag{9}
$$
conditional on the past of the stage. On the tails the increase
from the positive exponent costs $O(\delta)$ by their exponential
bounds. On the tested case $\ln L_0=O(1+M_0)$, so its contribution
decays exponentially in $M_0$ for small enough $\delta$. Use
$e^{-\gamma}<1$ for the remaining tail mass and then continuity
at zero for bounded $R$.

Advance by $L_0+M$ bits. Each completed stage pays for its first
nonzero digit. The extra bits cost at most $2M$ for further
completed runs and at most $M$ for increasing the next run's
logarithm. Phase tests are disjoint and each completed stage
uses one unit of $W_I$. An incomplete last stage costs
$O(\ln m)$ since either the first nonzero lies outside or
$L_0\le |I|$ and $M=O(\ln m)$. For each possible number of
completed stages the expected product in (9) restricted to
that many completions is at most one. Drop the last completion
condition at each successive conditioning step. Summing over
at most $1+|I|$ choices proves (8).

### 2.3. Summation by digit cost

We will choose $B$ adjacent deterministic intervals forming
$I_*$ and impose regularity including coverage and $H_n\le4m$.
In each case we show that, given the bits on one interval
and the entering count, its digits distinguish all the tested
$k$ that can occur on regular paths with these data.

Let $U=C_{I_*}^*$. Cutting an interval only decreases total
charge and loses at most $O(\ln m)$ per cut, since only the
next charged digit can lose zeros. One of the $B$ intervals
has cost at most $U/B$. Reveal just its bits. Guess its
entering count, the number of nonzero digits, their values and
the preceding zero runs. This lists at most
$m^{O(1)}\exp(C_1 U/B)$ frequencies for an absolute $C_1$.
Indeed each positive run length plus one, or one for an empty
run, can be coded by its binary length in unary and its binary
digits, and there are four nonzero values. The count guess
is only a means of listing frequencies.

For $U>C_2\ln m$ and $B\ge4$, with $C_2$ sufficiently large,
one complementary interval $I$ on the left or right has cost
at least $U/4$. Fix a listed $k$, the chosen side and duration
$l$. Bound $\mathcal C$ by $\mathcal C_I$. Conditional on
outside bits, apply Cauchy with the integrand of (6) as the
first squared factor. In the second squared factor use the cost
event to gain $e^{-\delta U/4}$ and insert $e^{\delta C_I^*}$.
Keep $H_n=l$ until (7) has replaced the exponents. Then drop
that event and all other restrictions on the fresh bits.
Equation (8) bounds this second factor before taking square
roots by $m^{O(1)}e^{-\delta U/4}$. In particular we have not
conditioned fresh bits on the count guess being right.

Choose $B$ fixed with $C_1/B<\delta/16$. Summing over the
list leaves exponential decay in $U$, with a polynomial
factor for the possible intervals, durations and costs.
For $U\le C_2\ln m$ the list alone gives a polynomial bound.
Thus decoding proves a polynomial bound. If $U/\ln m$ tends
to infinity uniformly on the regular paths and frequencies,
it gives an error below every inverse power. In either case
add the irregular probability times the frequency count.

## 3. Decoding for the two estimates

### 3.1. Positive powers at the full modulus

For (4) take $s_0=\lfloor m/4\rfloor$ and $B$ successive
intervals of width $w=\lfloor m/(8B)\rfloor$ from $s_0$,
ending at $t_0=s_0+Bw$. These are covered for every string at
large $m$. Require $Q_i\ge0.70i$ throughout $[s_0,t_0]$ and
at least $0.70w$ ones per interval. Also require $H_n\le4m$.
The failure probability is exponentially small in $m$ by
binomial tails and $\mathbb E2^{H_n}=3^n$. Choose $\lambda$
small after $B$ so this remains exponentially small after
the frequency union. At all these positions for large $m$,
$$
  2^{i+2}3^{J_i}\le 2^{1.56m},
$$
since $\theta-(0.70\theta-1)/4<1.56$.

On an interval $[s,t)$ equality of digit strings with the same
bits and entering count gives by telescoping
$$
 U'=2^E(k-k')\equiv V'=2^{t+2}(A_t-A_t')\pmod {3^{J_s}} .
$$
For $k\ne k'$ both are nonzero since $|k-k'|<3^{J_s}$.
Use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
with coordinate forms at infinity and two, and $U'-V',V'$
at three. The product is at most
$2e^{\lambda m}3^{J_t-J_s}\le2e^{\lambda m}3^{-0.70w}$.
This is exponentially small after reducing $\lambda$, and
the height is at most exponential in $m$. Thus infinitely
many such collisions at growing depths would give a fixed
rational line on a subsequence. The ratio $|V'/U'|\to0$
excludes this since neither coordinate vanishes.

We prove the required uniform divergence of $C_{I_*}^*/\ln m$.
Otherwise fix a bound on that ratio on a subsequence. There are
$O(\ln m)$ nonzero digits and $O(1)$ preceding zero runs of
length at least $\sqrt m$. The shorter runs span $o(m)$ in
total. In the congruence
$$
 2^E k\equiv 2^{t_0+2}A_{t_0}
       -\sum_{i=s_0}^{t_0-1}2^{i+2}3^{J_{i+1}}d_i
                              \pmod {3^{J_{s_0}}},
$$
group the nonzero terms into boundedly many groups with common
limiting position divided by $m$, after passing to a subsequence.
Indeed the long runs first split the digits into groups of
span $o(m)$, and we combine those whose scaled positions have
the same limit. Include the endpoint term at $t_0$. Omit zero
group sums and fix the number and order of the others. At
least one remains by the bound on $|k|$.

Use the left side and the signed group sums as integer
coordinates. A group away from $t_0$ contributes $e^{o(m)}$
at most to the product of its real, binary and ternary absolute
values. Factoring out the least powers of two and three leaves
an integer that small since both exponents vary by $o(m)$.
For the group at $t_0$ the cost is at most
$3^{J_{t_0}}e^{o(m)}$ by the bound on $A_{t_0}$.
Take coordinate forms at infinity and two. At three replace
the first coordinate by itself minus the sum of the others.
The total product is at most
$$
 \exp(\lambda m+o(m))3^{J_{t_0}-J_{s_0}} .
$$
Again the height is at most exponential and this product is
exponentially small. The forms are fixed in fixed dimension.
The resulting fixed rational dependence cannot use the first
coordinate since it dominates all other terms by the real
size bound. Each group away from $t_0$ has binary valuation
its first index plus $o(m)$ by the factorization above. The
endpoint group has valuation at least its first index. Any
relation using two or more groups therefore has a unique
least binary valuation, impossible. This proves (4) by
Section 2.3.

### 3.2. Unequal intervals for the polynomial bound

For (5) put $P=B_0(m/n)^{1/(16B)}$. Use $D_j$ locally for
the distance parameter of the $j$th cut,
$$
 D_j=\frac{n}{10P^j},\qquad t_j=\lfloor4n/3-D_j\rfloor,
                  \qquad 0\le j\le B .
$$
Take $B_0$ large after $B$. Require $H_n\le4m$ and
$D_j/2\le J_{t_j}\le D_j$ at all cuts. Since $D_B\gg m^{3/20}$
this implies coverage. The mean of $n-Q_{t_j}$ is
$3D_j/4+O(1)$. The loss is $O_B(\exp(-c D_B^2/n))$ by
binomial tails, and $D_B^2/n=Y_0/(100B_0^{2B})$. Thus the
frequency union costs exponentially little in $Y_0$ for
sufficiently small $\lambda'$.

On $[s,t)=[t_{j-1},t_j)$ identical digits give
$$
  2^M a'\equiv w'=A_t-A_t'\pmod{3^{J_s}},
          \qquad a'=k-k',\quad M=E-t-2 .
$$
Here $m/3\le M\le3m$ for large $m$. If $a'\ne0$ then
$\nu=v_3(a')\le D_j/10$ after decreasing $\lambda'$, since
$Y_0/D_B\le10B_0^B$. Hence $w'\ne0$ has the same valuation
and $|w'|<3^{J_t}$. The rational unit $r=w'/a'$ has logarithmic
height at most $2D_j<M\ln2$. We obtain
$$
 J_s-\nu\le v_3(2^M-r)
       \ll D_j(1+\ln(1+m/D_j))^2 .                           \tag{10}
$$
For multiplicatively independent bases apply
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591 (C.1)]]
to $2,r$ at three with exponents $M,1$. The local and global
degrees are one, the principal-unit exponent is two and the
logarithmic parameters are $\ln3,2D_j$, giving
$b'=M/(2D_j)+1/\ln3$. This yields (10). Otherwise $r=\pm2^u$
for an integer $u$, by rational factorization. The valuation
is at most $1+v_3(M-u)$ by factoring $4^{M-u}-1$ and lifting,
where $0<M-u=O(m)$. This also suffices.

But $J_s\ge P D_j/2$ and
$$
 (1+\ln(1+m/D_j))^2
 \ll_B(1+\ln B_0)^2(1+\ln(m/n))^2 .
$$
The ratio $(1+\ln z)^2/z^{1/(16B)}$ is bounded on $z\ge1$.
Thus sufficiently large $B_0$ contradicts (10) uniformly.
The intervals decode, proving (5) by Section 2.3.

## 4. Reading low binary digits and preserving the wrap

Write $\langle y\rangle_q$ for the least nonnegative residue.
For $R=2^h$ and ternary input $y$, put
$$
 w=\langle 2^{-h}y\rangle_{3^m}/3^m,\quad
 t=\lfloor Rw\rfloor,\quad r=Rw-t .
$$
Then $r=\langle y\rangle_{3^m}/3^m$ and $r\equiv-t\bmod R$
as a rational of odd denominator. For unit $y$ its odd lift
divided by $3^m$ is $j+r$ with $j=1$ for even $t$, zero
otherwise. In particular the residue of the lift is $j-t$.

For (4) allow a translation depending on $l=H_n$, so
$w=\langle2^E(c_l-Z_n)\rangle_{3^m}/3^m$. Write $p_l=\Pr(H_n=l)$
and let $B_l$ sum the moduli in (4) at this $l$. Translation
does not change $B_l$. For an arc of length $b$ the mass with
$l$ retained differs from $b p_l$ by
$$
 O((b+\epsilon)B_l+\epsilon p_l),\qquad
 \epsilon=e^{-\lambda m/2}.
$$
Enlarge and shrink by $\epsilon$ and convolve with the probability
Fejér kernel of order $\lfloor e^{\lambda m}\rfloor$. The mass
beyond $\epsilon$ is $O(\epsilon)$ by integrating the bound
$O(e^{-\lambda m}/\|t\|^2)$ from the sine quotient, where
$\|t\|$ is distance to the nearest integer. Add or subtract
this tail bound to sandwich the indicator. Nonconstant
coefficients cost at most $b+2\epsilon$ each. This works also
for empty shrunk arcs and either convention at an endpoint.
For $R\le e^{\lambda m/4}$ the summed error over $R$ bins,
even split into a polynomial number of pieces per bin, and
over $l$, is $O_A(m^{-A})$ by (4).

In particular for $n=m$, $E=T-h$ in (4), the low $h$ bits
of $U_m(T)$ are within this error of uniform odd bits. For
the two-copy version take $K=\lfloor cm\rfloor$, $M=m-K$
for a sufficiently small fixed $c>0$, and $T=2m+o(m)$.
Use a common first $M$ gaps and two independent suffixes
$S_1,S_2$ of $K$ gaps each, independent also of the prefix.
Write $l=H_M$. The two lifts satisfy
$$
 U'=U+2z/3^K-2w_0,\qquad
 2z\equiv 2^{T-l}(Z_K(S_1)-Z_K(S_2))\pmod{3^K},\quad
 0\le z<3^K .
$$
Indeed the odd numerators differ by an even multiple of $3^M$.
Here $w_0={\bf1}_{U+2z/3^K>2}$ and equality is impossible
by oddness. Fix the suffixes and use (4) with $n=M$, $h=4K$,
$E=T-h$ and $c_l=a-3^M2^{-l}Z_K(S_1)$. Choose $c$ so that
the above bounds on $R,E$ hold. Split $(0,2)$ at one and at
the wrap cut $2-2z/3^K$. For each resulting interval of
length $b$ and each odd residue there is one bin $t$ on the
specified side $j$ of one with $j-t$ that residue. Its piece
in the $w$ variable has length $b/R$. Lebesgue measure thus
gives uniform odd bits independent of the wrap.

Summing the arc errors and restoring the true marginal masses
of the side data at most doubles the error by projection.
Average over the suffixes. We may therefore retain
$(l,S_1,S_2,w_0)$ jointly and replace $U\bmod 2^{4K}$ by
independent uniform odd bits with summed error $O_A(m^{-A})$.
The second lift still uses the displayed exact displacement.
This comparison does not keep the whole common prefix.

For (5) we need only an upper bound. A translated or reflected
bin of length $2^{-h}$ at modulus $3^n$ with frequencies
as in (5) has mass at most $m^{O(1)}2^{-h}$ whenever
$h\le c'Y_0$ with $c'$ sufficiently small. Indeed enlarge by
one bin on each side and convolve as above with order
$\lfloor e^{\lambda'Y_0}\rfloor$. The convolution is at least
$1/2$ on the original bin and every coefficient costs at most
three bin lengths. Sum (5) over the duration coordinate.

## 5. Restricting the trial positions

For $W\le m$ and large $m$ we may restrict both $A_m,C_m$ to
$$
             |T-2m|\le C_0(\sqrt{m\ln m}+W)                  \tag{11}
$$
at total additive cost $O(m^{-3})$. We give the details since
$T$ can depend on the whole sample.

Write $v=u_m=q_m/3^m$ and $u_i=S^{m-i}v=q_i/3^i$. Denote
by $g_i$ the gap from $u_i$ to $u_{i-1}$, and put
$T_i=T-G_{m-i}(v)$. Then $2^{g_i}q_{i-1}=q_i+3^{i-1}$,
so $q_i\equiv 2^{T_i}\xi\bmod 3^i$ successively downwards.
For a passing trial the same $\delta$ with $|\delta|\le W$
works at every cut in
$$
 T_i=\theta i+\log_2 u_i+A'_i+\delta,\qquad
 A'_i=\sum_{k=1}^i\log_2(1+1/(3u_k)).                       \tag{12}
$$
This follows by multiplying the return equations.

Each fixed $q_m>3^{3m}$ allows at most $2W+2$ integer $T$
before the congruence test. The tail in (3) is therefore
$O((1+W)3^{-m})$ by summing $O(3^{2m}/q_m^2)$. For the rest
$q_i\le3^{3m}$ throughout and $u_i\ge3^{-i}$, so (12) gives
$|T_i|\ll m^2+W$. Each $T$ has total weight $O(1)$ by the
quadratic envelope. For $W\le m^2$ discard $u_m>m^6+2$
at further cost $O(m^{-4})$, by a tail of $O(m^{-6})$ per
position. Canonical sites used in $C_m$ already meet these
cutoffs.

### 5.1. Simultaneous bounds on corrections

For $W\le m^2$ all trial exponents now lie in a deterministic
list of $O(m^2)$ integers. We claim that except on an event of
probability $O(m^{-8})$, simultaneously at $i\ge\sqrt m$,
$$
                 A'_i\ll i,\qquad u_i\ge m^{-C_3}.           \tag{13}
$$
The tilt gives each next gap parity probability at least $1/5$.
A prescribed offset modulo $3^l$ has probability at most
$(4/5)^l$, since its first trit fixes a gap parity, and after
the gap is exposed the next condition is on an independent
offset modulo $3^{l-1}$. Exposing the first $i-l$ tilted gaps
leaves the possible fractions $q_i/3^i\bmod1$ on a translated
grid of mesh $3^{-l}$, each of mass at most $(4/5)^l$ for
fixed $T_i$. Taking $l=\lceil C_4\ln m\rceil$ with large $C_4$
and then $C_3$ large gives the lower bound by a union over
indices and positions.

Call $i$ small when $u_i<1$. From any small $i\ge C_5\ln m$
consider the first small $j$ with $i<j\le(1+\epsilon)i$ and
$\sum_{k=i+1}^j g_k\ge i$. For the preceding small $r\ge i$
the sum through $r$ is below $i$. Also
$$
 2^{\sum_{k=r+1}^j g_k}
 =\frac{3u_j+1}{u_r}\prod_{k=r+1}^{j-1}(3+1/u_k)
 \le 4^{j-r}3^r .
$$
Thus the sum to $j$ is at most $3i$ for sufficiently small
$\epsilon$. Fix $i,T_i$ and this list of gaps. The condition
$0<u_j<1$ confines $u_i$ to an interval of length at most
$3^{\epsilon i}2^{-i}$ by the affine return formula. Since
$u_i<1$, it is the fractional representative. At most one grid
point fits for $l=\lfloor i/2\rfloor$ if $\epsilon$ is small.
The possible gap lists number at most
$\sum_{k\le\epsilon i}\binom{3i}{k}$ by partial sums. Choose
$\epsilon$ with $\epsilon\ln(3e/\epsilon)<\ln(5/4)/4$.
The probability of any such list is exponentially small in
$i$ up to a polynomial factor, even summing the trials.

Choose $C_5$ large enough to make the total failure probability
above $C_5\ln m$ at most $O(m^{-8})$. Below that cutoff the
bound $u_k\ge3^{-k}$ costs $O(\ln^2 m)$ in total. Divide each
dyadic range $[R,2R)$ above it into $O_\epsilon(1)$ parts of
length at most $\epsilon R$, truncating at any requested index.
Sites at least one cost $O(R)$ per part. Between the first
and last small indices $i,j$ of a part,
$$
 A'_j-A'_i=\sum_{k=i+1}^j g_k-\theta(j-i)+\log_2(u_i/u_j)
                    \le i+\theta j .
$$
The first term at $i$ also costs $O(R)$. Geometric summation
proves (13).

### 5.2. A proportional number of binary digits

Call $u_i$ moderate if $u_i\le m^6+2$. Set
$R_0=C_6(\sqrt m+W)$, with $C_6$ large. At every moderate
$i\ge R_0$ equations (12) and (13) give
$$
           1.58i\le T_i-h_i\le C_7 i,\qquad
                 h_i=\lfloor c_0 i\rfloor
$$
for sufficiently small fixed $c_0$, since $\theta>1.58$.
Use (4) and Section 4 at modulus $3^i$ with $n=i$, reducing
$c_0$ so $2^{h_i}\le e^{\lambda i/4}$. Test every deterministic
$i,T_i$ in range and every lift $U_i(T_i)+2j$ through the
moderate cutoff, before imposing any path condition.
Their low $h_i$ bits are each uniform odd up to arbitrary
inverse powers of $i$. The first shortcut parity is one, and
the remaining parities under uniform odd bits are independent
fair bits. Indeed after $s$ steps the slope is an odd integer
divided by $2^s$, so the next digit toggles the next parity.
By binomial tails every subinterval has odd count within
$O(\sqrt{i\ln m})$ of half its length outside one event of
probability $O(m^{-8})$. The polynomial union is allowed since
$i\ge\sqrt m$ and the accuracy and tail constants can both
be taken large.

There is a moderate odd site at some shortcut time
$s\in[h_i/10,h_i)$ from this start. Otherwise use the last
odd site in the block, which lies after $0.9h_i$ up to rounding
by the count bound. For the first $\lceil h_i/10\rceil$ steps
the value plus one grows by at most $3/2$ per step. From
there until this last odd site, odd inputs exceed $m^6$ and
the odd proportion is at most $0.51$. The value is multiplied
by at most $(3/2)(1+1/(3m^6))$ at each odd step and $1/2$
at each even step. Since
$0.1(\theta-1)+0.8(0.51\theta-1)<0$, that last odd site is
moderate, a contradiction.

If $j'$ odds precede the chosen site then $j'\gg h_i$ and
$|s-2j'|\ll\sqrt{i\ln m}$. Replace $i$ by $i-j'$ and $T_i$
by $T_i-s$. Starting from $m$, iterate until $i<R_0$.
The indices decrease geometrically and the last one is at
least $\sqrt m$ for large $C_6$, including when no step is
needed. At this moderate index (12) and (13) give
$|T_i-2i|=O(\sqrt m+W)$. Summing the errors proves (11).
The exceptional events cost $O(m^{-6})$ on the truncated list.

In particular when $W\ge\sqrt{m\ln m}$ both $A_m,C_m$ are
$O(1+W)$. For $W\le m$ use (11). For $m<W\le m^2$ use
(12) and (13) at the moderate starting site, leaving $O(W)$
positions. For $W>m^2$ use the deterministic count after
the large numerator tail. At bounded depths this last count
and tail always suffice.

## 6. Two continuations of one prefix

From now on take $W<\sqrt{m\ln m}$, $T$ in (11), $K,M$ as
in Section 4 with $c<1/100$. Put $H=G_K(U_m(T))$. Let
$\mathcal P$ be the first $M$ tilted gaps. Form a second
duration $H'$ using the same prefix and an independent suffix
as in Section 4. These original durations are independent given
$\mathcal P$. We compare their joint law to a pair of walks.

### 6.1. The relative signs

In the comparison of Section 4 first sample the retained data
$(l,S_1,S_2,w_0)$, then use independent uniform odd bits for
$U$. The two paths start with an odd step. At each date
$v\ge1$ through the available tape, the parities are the fresh
binary digit of $U$ plus two known bits modulo two, by the
odd numerator of the slope. Thus the signs $1-2p$ are
$(\varepsilon_v,\eta_v\varepsilon_v)$ with a fresh fair sign
$\varepsilon_v$ and a predictable $\eta_v\in\{-1,1\}$.

We claim that outside probability $O(K^{-3})$,
$$
 \left|\sum_{v=1}^{2K-1}\eta_v\right|
                  \ll K^{3/4}\sqrt{\ln K}.                    \tag{14}
$$
For real size estimates take any initial real point in the
wrap interval and the other point at the prescribed displacement,
both in $(0,2)$. Drive them by the sampled parity words using
the affine branches. The intercept in the relation below is
independent of this choice. Each real height has mean $O(1+v)$
since a fresh fair step increases the conditional mean by $1/4$.
With failure $O(K^{-8})$, through date $2K$ both heights are
at most $K^{10}$ and both counts are within $C\sqrt{K\ln K}$
of half elapsed time by Markov's inequality and binomial tails
summed over the dates. Also $l\le1.45M$ off exponentially
small probability by the Bernoulli representation.

At deterministic $v$ let $u=K-v/2\ge K^{3/4}$. Order the
tracks by odd counts before $v$, $J_A\ge J_B$, set
$r=J_A-J_B$ and $D=K-J_A$. On the bounds just given through
$v$, $D\asymp u$ and $r=O(\sqrt{K\ln K})$. The current states
obey
$$
 X_A=3^r X_B+I/3^D,\qquad
 I\equiv\pm2^{T-l-v}(Z_D(S_1)-Z_D(S_2))\pmod {3^D}.          \tag{15}
$$
Indeed multiplying the state difference $X_A-3^rX_B$ by
$2^v3^D$ gives $\pm(2z-2w_0 3^K)$ plus a multiple of $3^D$
by the affine formula. The dyadic denominator in $I$ cancels
by evaluating on any integer lift of the fair input bits and
its displaced companion. Both paths then have odd denominators
after the indicated steps. This proves integrality and (15).
The same intercept therefore applies in real and binary
calculations. Its integer part satisfies
$|\lfloor I/3^D\rfloor|\le1+2K^{10}3^r$.

Use a block of
$B_v=\lfloor c_1 u(u/K)^{1/8}\rfloor$ bits from $v$, with
$c_1$ sufficiently small after $c$. Guess the two counts,
orientation and $p'=\lfloor I/3^D\rfloor$. For a correct guess,
modulo $2^{B_v}$ the intercept $I/3^D$ is
$$
 p'-\left\lfloor
   2^{B_v}\langle 2^{-B_v}I\rangle_{3^D}/3^D
       \right\rfloor .
$$
This is the floor identity of Section 4. For a fixed guess
the mass of any specified intercept residue **together with
correctness** is at most $K^{O(1)}2^{-B_v}$. To prove this
bound, drop correctness and the wrap restriction after using
(15) in the floor expression. Fix $l$ and one suffix only.
The remaining suffix has its original product law. For
$l\le1.45M$ the exponent $E=T-l-v-B_v$ lies in $[m/2,3m]$
at large $m$. Also $m^{1/5}\le D\le m/100$ and
$B_v\le c'D(D/m)^{1/8}$ for small $c_1$. Thus (5) and the
bin bound of Section 4 apply to its first $D$ gaps.

Given the full past, the smaller-count track supplies an
independent uniform input modulo $2^{B_v}$ because the next
$B_v$ digits are multiplied by an odd integer. Therefore
the conditional probability of a large sign-product sum in
this block depends only on $r$ and the intercept residue.
Averaging this function over a uniform intercept makes the
two input residues independent uniform, hence the parity words
independent fair. By the preceding unnormalized bound, for
each guess the probability including correctness of exceeding
$K^{1/4}\sqrt{B_v\ln K}$ in absolute value is at most
$$
          2 K^{O(1)}\exp(-\sqrt K\ln K/2).
$$
This pays for $\exp(O(\sqrt{K\ln K}))$ guesses and all the
dates. Only restrictions through the start of each block
were used in the conditional estimate.

Use successive such blocks from $v=1$ until $u<K^{3/4}$,
leaving $O(K^{3/4})$ bits. On $u\asymp U_0$ there are
$O((K/U_0)^{1/8})$ blocks, contributing
$O(\sqrt K(U_0/K)^{7/16})$ to $\sum_v\sqrt{B_v}$ over the
block starts. Geometric summation proves (14).

### 6.2. Coupling the durations

Prepare two independent fair sign sequences with partial sums
$A_j,B_j$. When $\eta_v=1$ read the next unused sign from
the first sequence for $\varepsilon_v$, otherwise from the
second. This preserves the fair law by predictability. For
each track put $M_i(t)=t-2J_i(t)$ with $J_i(t)$ its count
before $t$. At $2K$ the two values are
$$
 (-1,-1)+(A_{N_+}+B_{N_-},A_{N_+}-B_{N_-}),\qquad
 N_\pm=(2K-1\pm\sum_{v=1}^{2K-1}\eta_v)/2 .
$$
By (14) both indices differ from $K$ by
$O(K^{3/4}\sqrt{\ln K})$. Simultaneously at every deterministic
index in that range both walks differ from their values at
$K$ by $O(K^{3/8}\ln K)$ off probability smaller than any
inverse power. Indeed the sign tail for an increment of
length $t$ at threshold $y$ is at most $2e^{-y^2/(2t)}$ by
$\cosh s\le e^{s^2/2}$. Sum this bound over the indices.

The duration to the next odd site after $K$ departures is the
position of the $(K+1)$st one, counting the forced initial
one. For each track this position is within $K^{11/20}+1$
of $2K$ off negligible probability by the same tails. Over
that whole range $|M_i(t)-M_i(2K)|\le K^{3/10}$ except with
superpolynomially small probability. At the required position
$t$ we have $M_i(t)=t-2K$. All tests fit within $4K$ bits.

Match common mass using Section 4 to return to the original
two durations. Thus outside probability $O(m^{-2})$ the pair
$((H-2K),(H'-2K))/\sqrt{2K}$ can be coupled within
$\eta=C m^{-1/8}\ln m$ in each coordinate to
$$
                 V=(A_K+B_K,A_K-B_K)/\sqrt{2K}.              \tag{16}
$$
On axis-parallel rectangles the law of $V$ differs from
two independent standard normals by $O(K^{-1/5})$. To see
this, sandwich each indicator by smooth cutoffs with padding
$\epsilon$, taking products of one-dimensional transitions
with derivatives of orders $j\le4$ bounded by $O(\epsilon^{-j})$.
One transition is the normalized integral of $s^4(1-s)^4$
on $[0,1]$, extended constantly. Replace the $2K$ signs one
at a time by independent standard normals. Taylor terms
through degree three agree by independence and matching moments.
The fourth order remainders total $O(K^{-1}\epsilon^{-4})$.
The resulting normal vector has identity covariance and the
boundary strips cost $O(\epsilon)$. Take $\epsilon=K^{-1/5}$.

Let $\nu$ be the law of a normal of mean $2K$ and variance
$2K$ rounded to the nearest integer. For a deterministic
collection of $J$ disjoint integer intervals $I$ put
$q_I=\Pr(H\in I\mid\mathcal P)$ and $\nu_I=\nu(I)$.
For $J=O(m^{1/16}\sqrt{\ln m})$ we have
$$
                  \sum_I\mathbb E(q_I-\nu_I)^2\ll\eta .       \tag{17}
$$
Indeed $\mathbb E q_I^2=\Pr(H,H'\in I)$ by conditional
independence in the original experiment. These events are
disjoint, so the coupling failure is charged once. Give each
interval half-integer boundaries to account for rounding.
Standardize the rectangles and enlarge each by $\eta$ in both
coordinates.
Then
$$
 \sum_I\mathbb E q_I^2\le O(m^{-2})
        +\sum_I(\nu_I+O(\eta))^2+O(Jm^{-1/5}).
$$
The marginal errors $|\mathbb E q_I-\nu_I|$ are $O(\eta)$ by
the same comparison. Expanding the squares gives (17) since
$J(\eta^2+m^{-1/5})=O(\eta)$. No independence of the fair
tracks conditional on the entire prefix was used.

## 7. Preserving the mark at the cut

Set
$$
 R_m(T)=(G_m(U_m(T))-T,S^m U_m(T)),\qquad
 \Phi(g,z)={\bf1}_{\{|g+\log_2 z|\le W\}} .
$$
Then $p_m(T)=\mathbb E\Phi(R_m(T))$. We use the pair estimate
of [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]].
With states $X,Y$ and an initial difference $d'$ of cumulative
odd counts, let
$I=3^{(-d')_+}X-3^{(d')_+}Y$ be integral. The probability
under fair first-track bits of failing to reach equal counts
and equal states in $k$ steps is at most
$$
       O\left(\frac{1+|d'|+\sqrt{|I|/(1+3^{|d'|})}}
                       {\sqrt{1+k}}\right).
$$
Indeed the other bit is determined by the first and $I\bmod2$.
Substituting the affine branches gives the same integer
transition as for integral inputs. More explicitly, for bits
$p,q$ put $d''=d'+p-q$. Then
$$
 2I'=3^{p+(-d'')_+-(-d')_+}I
           +3^{(-d'')_+}p-3^{(d'')_+}q .
$$
The exponent is zero or one. Thus for bounded initial $d'$
forcing the first bit to be one still gives failure
$O((1+\sqrt{|I|})/\sqrt k)$ for $k\ge1$, by taking this step
first. All tests use only the bits and the initial integer
relation, even for signed auxiliary starts.

For a central $T$ use the marginal comparison through $4K$
bits. At $H=G_K(U_m(T))$, the actual height $Y=S^K U_m(T)$
is $U_M(T-H)+2j$ for some $j\ge0$, by the congruence in
Section 5. With failure $O(K^{-1/8})$ we have $H<3K$ and
$Y\le K^{1/4}$. In the fair experiment the duration bound
follows from binomial tails. For the height use the affine
returns from real height two driven by the same gaps, extending
the fair bits indefinitely. This dominates the actual path
on agreement. The fair gaps have mass $2^{-g}$, so the square
root moment stays bounded by $\sqrt{3y+1}\le\sqrt{3y}+1$
and $\mathbb E\sqrt{3/2^g}=\sqrt3/(2\sqrt2-1)<1$.
Markov's inequality gives the stated cost.

At the stopping odd bit $H$ the fair tape has fresh following
bits. Test all even subtractions $2j$ up to $K^{1/4}$ for
merger within $K$ steps. Their total failure is at most
$$
 O\left(K^{-1/2}\sum_{0\le 2j\le K^{1/4}}(1+\sqrt j)\right)
                  =O(K^{-1/8}).
$$
No conditioning on the actual real lift is needed. Transfer
these tests and the height bound using the marginal comparison.
Since $K<M$, on merger the remaining $M$ odd returns have
the same duration and terminal mark from both starts. Thus
$$
                 \Pr(R_m(T)\ne R_M(T-H))\ll m^{-1/8}.        \tag{18}
$$

At deterministic $t=2M+O(\sqrt{m\ln m})$,
$U_M(t+1)=2U_M(t)+b'$ with $b'\in\{-3,-1,1\}$ by the
odd lifts. Give the higher position one shortcut first.
It reaches $3U_M(t)+(3b'+1)/2$ with one odd step counted.
Test all three bounded intercepts on the lower track with
initial count difference $-1$, using Section 4 at depth $M$
through $K$ bits. On merger within $K$ steps the higher path
uses one extra shortcut and the total odd counts agree before
either reaches $M$. Hence
$$
                 \Pr(R_M(t+1)\ne R_M(t))\ll m^{-1/2}.        \tag{19}
$$

The same fair comparison for $U_m(T)$ and $U_m(T)+2j$
gives failure $O((1+\sqrt j)/\sqrt m)$ at each fixed $j$.
A successful merger within $K$ steps makes their depth $m$
tests identical. Weighting failures by $O((1+j)^{-2})$
and summing over central $T$, with (11) for the tails, gives
$$
                  A_m\ll C_m+1+\sqrt{\ln m}                  \tag{20}
$$
when $W<\sqrt{m\ln m}$. We use this comparison only at the
starting depth.

## 8. Selecting intervals and summing over positions

For fixed central $T$ the test
$h\mapsto\Phi(R_M(T-h))$ is determined by $\mathcal P$ since
the first $M$ tilted gaps determine $\xi\bmod 3^M$. By (18)
we may use this test at $H$ with error $O(m^{-1/8})$. Restrict
to $|h-2K|\le C_8\sqrt{m\ln m}$ with $C_8$ large. Both the
original marginal tail and that of $\nu$ are $O(m^{-2})$
by the fair bit comparison and the sign and normal tails.

Bisect this integer interval deterministically into nearly
equal parts until each has at most $\lceil m^{7/16}\rceil$
points. Each level has $O(m^{1/16}\sqrt{\ln m})$ intervals.
On the realized prefix, stop descending whenever the test is
constant and select the stopped interval if its value is one.
At the last allowed width select every remaining mixed interval
for an upper bound. By (19) the expected number of adjacent
changes on the whole range is $O(\sqrt{\ln m})$. Every visited
interval below the root has a mixed parent containing such
a change. The expected number selected at any level is
therefore $O(\sqrt{\ln m})$.

For selection indicators $a_I$ at that level Cauchy and (17)
on the **entire deterministic level** give
$$
 \sum_I\mathbb E[a_I|q_I-\nu_I|]
 \le \left(\sum_I\mathbb E a_I\right)^{1/2}
      \left(\sum_I\mathbb E(q_I-\nu_I)^2\right)^{1/2}
 \ll m^{-1/16}(\ln m)^{3/4}.
$$
Under the independent law the excess paid for mixed terminal
intervals is $O(m^{-1/16})$. Each deterministic terminal
interval has probability $O(m^{7/16}/\sqrt m)$ of containing
a change by (19), and their deterministic $\nu$ masses sum
to at most one. Summing $O(\ln m)$ levels yields
$$
 p_m(T)\le\sum_{h\in\mathbb Z}\nu(h)p_M(T-h)
                   +O(m^{-1/16}(\ln m)^{7/4}).
$$
The replacement distribution is the same at every $T$.
Sum over (11) and extend the nonnegative convolution to all
integer positions. Its mass is exactly $C_M$, by translation
and $\sum_h\nu(h)=1$. Thus
$$
             C_m\le C_M+O(m^{7/16}(\ln m)^{9/4}).
$$
Keep $W,a$ fixed and iterate from $m=d$ until bounded depth
or $W\ge\sqrt{m\ln m}$. At large depth $M=m-\lfloor cm\rfloor$
decreases geometrically, so the errors sum to
$O(d^{7/16}\ln^{9/4}(2d))$. Section 5 bounds the last
$C_m$ by $O(1+W)$. Using (20) once or the large-$W$ estimate
of Section 5 directly, then dividing (3) by $f(x)$, proves
(1) of the card with room in the logarithmic factor.
