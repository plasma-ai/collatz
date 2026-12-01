---
name: theory/g2_divergence/L13515_game_bound_digit_forms/_proof
desc: |
  Proofs that the exponential bound for the paid-move game of L13506 is
  equivalent to a logarithmic floor for one explicit integer recursion
  and to a linear bound for 2-adic valuations of sparse sums at 8/27;
  that the polynomial bound is equivalent to a bound for the digits of
  one division by 27/8 and to a bound for valuations of polynomials
  with few terms; and that a bound for polynomials with strictly
  increasing partial valuations would suffice. The setting, the six
  proofs, and what they do not give.
tags: []
sources: []
created: 2026-11-30T22:41:00Z
updated: 2026-11-30T22:41:00Z
---

# theory/g2_divergence/L13515_game_bound_digit_forms/_proof

[[theory/g2_divergence/L13515_game_bound_digit_forms/_index|..]]

This page holds the arguments for
[[theory/g2_divergence/L13515_game_bound_digit_forms/_index|L13515]].
It is author-recorded. Every statement on it is an equivalence between
open statements or a sufficient condition for one; none of the bounds
is proved. Section 1 fixes the setting. Sections 2 and 3 treat the
exponential bound, clauses (a) and (b) of the claim. Sections 4 to 6
treat the polynomial bound, clauses (c) and (d). Section 7 proves the
sufficient condition of clause (e). Section 8 says what the proofs do
not give.

## 1. Setting

**The game**, as in
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506]].
A state is a positive integer. A free move takes $x$ to $27x/8$ when 8
divides $x$. A paid move takes $x$ to a positive integer $y$ with
$\lvert8y-3^bx\rvert\le44$ for some $b\in\{2,3,4\}$. $R_k$ is the set of
states reached from 1 with at most $k$ paid moves, $M_k=\max R_k$, and

$$
K(u)=\min\{k:u\in R_k\}.
$$

By L13506 (a) every $R_k$ is finite and contains the integers from 1 to
$10^k$, so $K(u)$ is defined for every positive integer $u$, and
$M_k=\max\{u:K(u)\le k\}$.

**The two bounds.** The **exponential bound** is: there is $A>1$ with
$M_k\le A^{k+1}$ for every $k\ge0$. The **polynomial bound** is: there
are $C,d>0$ with $\ln M_k\le C(k+1)^d$ for every $k\ge0$. Both are open.

**Rounded divisions.** For $b\in\{2,3,4\}$ and an integer $z$,

$$
S_b(z)=\left\lfloor\frac{8z+(3^b-1)/2}{3^b}\right\rfloor,\qquad S=S_3 ,
$$

the integer nearest to $8z/3^b$; there are no ties. Put $\rho=8/27$,
and let $v_2$ and $v_3$ be the 2-adic and 3-adic valuations.

**The recursion $B$.** $B(n)=0$ for $0\le n\le100$, and for $n>100$

$$
B(n)=\min\{1+B(S_2(n)),\ \mathbf 1_{27\nmid n}+B(S_3(n)),\ 1+B(S_4(n))\}. \tag{1}
$$

The three arguments are positive and smaller than $n$.

**One division.** For $m\ge1$ put $q_0=m$ and $q_{j+1}=S(q_j)$ until
the first zero, at index $L(m)$. The **digits** are $8q_j-27q_{j+1}$,
of absolute value at most 13, and $D(m)$ is the number of non-zero
digits among the first $L(m)$.

## 2. The exponential bound as a bound for sparse sums

A **representation** is a sum

$$
P(\rho)=\sum_{j=1}^m a_j3^{h_j}\rho^{e_j},\qquad J(P)=m+\sum_{j=1}^{m-1}\lvert h_{j+1}-h_j\rvert,
$$

with $m\ge1$, integers $0=e_1<\cdots<e_m$, $h_j\ge0$, $1\le\lvert a_j\rvert\le44$ and $\lvert h_{j+1}-h_j\rvert\le e_{j+1}-e_j$, in which every non-empty initial sum, the total included, is non-zero.

**Proposition 2.1.** *The exponential bound holds if and only if there is $H_*>0$ with $v_2(P(\rho))\le H_*J(P)$ for every representation. From $A$ one may take $H_*=5+3(2\ln A+\ln(13/2))/\ln(9/8)$, and from $H_*$ one may take $A=16^{2H_*/3}$. The same holds with the representations restricted to those in which no non-empty subcollection of the terms sums to zero.*

*Proof.* First suppose $M_k\le A^{k+1}$. Let $v=v_2(P(\rho))$, $L=\lfloor v/3\rfloor$, and suppose $L\ge1$. Fill the unused ordinary exponents $i\ge0$ with $a_i^*=0$, using $a^*_{e_j}=a_j$. Interpolate the heights by integers $H_i$ with $H_{e_j}=h_j$, changing by one towards the next prescribed value and then staying constant. Keep the last height constant. This realizes exactly the variation in $J(P)$. Write $c_i=a_i^*3^{H_i}$ and

$$
 X_0=0,\qquad X_i=27^{i-1}8^{-i}\sum_{s<i}c_s\rho^s\quad(1\le i\le L).
$$

These are ordinary integers. The omitted tail has 2-adic valuation at least $3i$, as does $P(\rho)$; multiplication by $27^{i-1}$ clears the prefix denominator. All $X_i$ for $i\ge1$ are nonzero by the prefix condition. We have $8X_{i+1}=27X_i+c_i$. For $1\le i\le L$, $3^{H_{i-1}}$ divides $X_i$: at $i=1$ use $8X_1=c_0$, and in the induction use $H_i\le H_{i-1}+1$ and coprimality with 8. Set $Y_i=X_i/3^{H_{i-1}}$. Then

$$
 8Y_{i+1}=3^{3+H_{i-1}-H_i}Y_i+a_i^*\qquad(1\le i<L).
$$

The exponents belong to $\{2,3,4\}$. The absolute values give a positive path because $\big|8|Y_{i+1}|-3^b|Y_i|\big|\le |a_i^*|$. An unchanged height and zero coefficient give an exact free step. The initial state $|Y_1|=|a_1|/8$ is an integer from 1 to 5 and uses at most one paid move from 1. Hence $|Y_L|\in R_{J(P)}$. Also $3^b|Y_i|\le(8+|a_i^*|)|Y_{i+1}|$; multiplying these inequalities and using $3^b\ge9$ yields

$$
 (L-1)\ln(9/8)\le\ln |Y_L|+m\ln(1+44/8).
$$

The assumed bound on $M_{J(P)}$ gives $v\le3L+2=O(J(P))$. The case $L=0$ is immediate.

Conversely start from any positive path $x_0=1,\ldots,x_N=u$ of budget at most $k$. Write $8x_{i+1}=3^{b_i}x_i+d_i$. Put $s_0=0,\ s_i=\sum_{\ell<i}(b_\ell-3)$ and $H=\max_{0\le i\le N}s_i$. Form a polynomial with coefficient $8\cdot3^H$ at zero and coefficients $d_i3^{H-s_{i+1}}$ at $i+1$, omitting zeros. Its listed heights are nonnegative, change by at most the elapsed exponent difference, and have total variation at most $k$. It has at most $k+1$ terms, hence $J(P)\le2k+1$. Every ordinary prefix through exponent $i$, for $0\le i\le N$, evaluates to

$$
                  8\,3^{H-s_i}\rho^i x_i .
$$

The identity holds at $i=0$; adding the next coefficient and using the path equation gives it at $i+1$. Thus all required prefixes are nonzero, and $v_2(P(\rho))=3(N+1)+v_2(u)$. The linear valuation estimate bounds $N$ by $O(k+1)$. Since one positive step gives $x_{i+1}\le(81x_i+44)/8\le16x_i$, it follows that $M_k\le A^{k+1}$ for some $A>1$. The terminal exponent $N$ in the prefix identity may exceed the degree when the path ends with free moves.

There is a two-place estimate at every exponent gap in this test. For successive listed indices $i,j=i+1$, let $g=e_j-e_i$, let $A_i\ne0$ be the sum through $e_i$, and put $w_j=3^{h_j}\rho^{e_j}$. If $v_2(P(\rho))\ge3e_j$, then

$$
 |A_i|\ge w_j\,3^{3g-(h_j-h_i)},\qquad |P(\rho)-A_i|\le396w_j .
$$

Indeed all later terms have valuation at least $3e_j$. The number $3^{3e_i-h_i}A_i$ is a nonzero integer since $3e-h$ is increasing. It is divisible by $8^{e_j}$, which gives the first bound. For the second, the later weights decrease relative to $w_j$ at least as fast as $(8/9)^{e-e_j}$, and $44\sum_{n\ge0}(8/9)^n=396$. In particular a gap $g\ge3$ fixes the ordinary sign of $P(\rho)$, and the error of $A_i$ as an approximation to it is at most $396/9^g$ of $\lvert A_i\rvert$. An exactly vanishing sum with no vanishing proper prefix can have no such gap. The desired bound concerns nonzero values, for which the ordinary residual is still present.

In fact the linear estimate need only be proved for **nondegenerate sums**, meaning that no nonempty subcollection of the listed monomials evaluates to zero. To see this, repeatedly remove an inclusion-minimal vanishing subcollection. Each removed group $G$, read in its original order, satisfies the same height-increment condition. Applying the two-place bound to its zero total and nonzero proper prefixes shows that its ordinary exponent span is at most $2(|G|-1)$. The surviving terms form a nonempty nondegenerate sum since the original total is nonzero. Let $a$ be the smallest surviving exponent. Each integer cut $j=0,\ldots,a-1$ is crossed by the exponent span of some removed group. Otherwise the original prefix through $j$ is the sum of whole removed groups and equals zero. Therefore $a\le\sum_G 2(|G|-1)\le2m$. Divide the surviving polynomial by $X^a$. Its cost is at most the original $J(P)$, since taking a subsequence cannot increase total variation, and the valuation lost is just $3a\le6m$. Thus the nondegenerate test implies the stated linear estimate; the converse is immediate. This permits estimates for nondegenerate sums of $S$-units to be applied after exact vanishing subsums have been removed. The primes in the $S$-units are 2 and 3 if the bounded $a_j$ are treated as coefficients.

Exact cancellations also have a finite-state test. Translate a candidate group's first exponent to zero and interpolate its heights as above. If its total is zero, its integer lift ends at $Y=0$. Working backwards gives $|Y_i|\le(8|Y_{i+1}|+44)/9$, hence $|Y_i|\le44$ at every state. Conversely a run from zero to zero satisfying the displayed integer recurrences evaluates to zero by telescoping. One may therefore test that group using just the signed integers from $-44$ to $44$, checking divisibility at every step.

## 3. The exponential bound as a floor for the recursion $B$

**Proposition 3.1.** *For every integer $u\ge1$, $B(u)\le7K(u)$ and $K(u)\le B(u)+2$. So the exponential bound holds if and only if there are $c>0$ and $C\ge0$ with $B(n)\ge c\ln n-C$ for every $n\ge1$: from $A$ take $c=1/\ln A$ and $C=3$, and from $c,C$ take $A=\exp((7+C)/c)$. Moreover $\lvert B(n+1)-B(n)\rvert\le1$ for every $n\ge0$.*

*Proof.* We prove

$$
                  B(u)\le7K(u),\qquad K(u)\le B(u)+2.                     \tag{2}
$$

Reverse a witnessing path from $u$ to 1. Write $8n_i=3^{b_i}n_{i+1}+d_i$, with $|d_i|\le44$. A free edge has $b_i=3,d_i=0$. Follow its letters from $z_0=u$ using $z_{i+1}=S_{b_i}(z_i)$. The integer discrepancy $e_i=z_i-n_i$ starts at zero. At a paid edge,

$$
              |e_{i+1}|\le (8/9)|e_i|+44/9+1/2 .
$$

At a free edge, $e_{i+1}=S(e_i)$ exactly. For every signed integer $v$, $|S(v)|\le |v|/2$: check $|v|\le2$ directly and use $8|v|/27+1/2\le |v|/2$ for $|v|\ge3$. It follows that $|e_i|\le49$, and after six consecutive free edges the discrepancy vanishes. All further edges of that free stretch have zero cost in (1). The initial free stretch starts with zero discrepancy. Before the path ends, $z$ reaches the stopping set since its final value is at most 50. Counting at most six extra digits per paid edge proves the first inequality in (2).

Conversely follow minimizing choices in (1) from $u>100$ to its first value at most 100. This value is positive, as every last step starts above 100. Each edge of this canonical path has $|8z_i-3^{b_i}z_{i+1}|\le40$. A zero-cost edge reverses to an integral free edge, and every other edge reverses to an allowed paid edge. Every positive integer through 100 is in $R_2$. This also handles $u\le100$ and proves (2). The linear equivalence follows from $M_k=\max\{u:K(u)\le k\}$.

The canonical correction at each of the three parents is unique. For example (1) is 1-Lipschitz on adjacent nonnegative integers. Under the same letter two adjacent inputs give equal or adjacent outputs. With $b=2,4$ both charges are one. With $b=3$, if either input is divisible by 27 the outputs coincide, since $8/27<1/2$. Otherwise both charges are one. Induction down the integers proves the assertion in both directions, including the cutoff since $B(101)\le1$. These identities allow direct integer sequence and carry estimates.

## 4. The polynomial bound as a bound for one division

**Proposition 4.1.** *For every $m\ge1$, $m\in R_{D(m)}$. For every $k\ge0$ and $u\in R_k$, $D(3^ku)\le8(k+1)^2$. So the polynomial bound holds if and only if there are $C',s>0$ with $\ln(1+m)\le C'(1+D(m))^s$ for every $m\ge1$: a witness $d$ gives $s=d$, and a witness $s$ gives $d=2s$. It also holds if and only if there are $C,s>0$ with $\min(v_2(m),v_3(m))\le C(1+D(m))^s$ for every $m\ge1$, and likewise with $v_2(m)$ alone.*

*Proof.* The centered quotient has digits in $[-13,13]$, with no ties. For $m\ge1$ the last nonzero state is 1. Reversing the canonical trajectory from 1 to $m$ gives a free edge for each zero digit, and a legal $b=3$ paid edge for each nonzero digit encountered. In particular $m\in R_{D(m)}$.

Conversely, if $u\in R_k$, we claim

$$
                          D(3^k u)\le 8(k+1)^2 .                         \tag{3}
$$

Use the reversed path above with at most $k$ paid moves. Put $h_0=k$, $h_{i+1}=h_i+b_i-3$ and $p_i=3^{h_i}n_i$. Every $h_i$ belongs to $[0,2k]$. Then

$$
                     \frac8{27}p_i=p_{i+1}+3^{h_i}d_i/27 .
$$

Start the single canonical trajectory at $q_0=p_0=3^k u$. Its discrepancy $q_i-p_i$ has modulus at most $4\cdot3^{2k}$ by induction, since at one step the upper bound updates to $(8/27)|q_i-p_i|+44\cdot3^{2k}/27+1/2$. On a free edge the discrepancy follows $S$ exactly. Fewer than $4k+4$ consecutive halvings suffice to synchronize; once synchronized only zero digits occur on the remainder of that stretch. The initial stretch is already synchronized. Count at most $k$ digits at paid edges and at most $(4k+4)k$ digits in subsequent free stretches. At the end $q\le5\cdot3^{2k}$; the remaining canonical path contributes at most $4k+4$ digits by the same halving bound. Their sum is at most $8(k+1)^2$. This proves (3), including $k=0$.

The two inclusions give both implications in the polynomial equivalence with the indicated exponents. In particular a superpolynomial sequence for the original game would yield integers $3^k u$ whose single canonical digit count is smaller than every positive power of their logarithm along that sequence. A sequence violating every digit power supplies explicit paths by reversing its divisions.

It even suffices to control divisibility at one integer at a time. Put $\mu(m)=\min(v_2(m),v_3(m))$ for $m\ge1$. The polynomial bound is equivalent to the following open estimate:

> There are $C,s>0$ such that $\mu(m)\le C(1+D(m))^s$ for every positive integer $m$.

The logarithmic height estimate implies this one since $\mu(m)\le\ln m/\ln 2$. Conversely let a stretch of $r$ zero digits start at the positive quotient $q_j$. Integrality and coprimality give $q_{j+i}=8^i27^{r-i}t$ for $0\le i\le r$, with $t$ a positive integer. At $i=\lfloor r/2\rfloor$ we have $\mu(q_{j+i})\ge3\lfloor r/2\rfloor$, while $D(q_{j+i})\le D(m)$ by deletion of the initial digits. Thus $r\le1+2C(1+D(m))^s/3$. There are at most $D(m)+1$ zero stretches. The length $L$ of the whole division therefore satisfies $L=O((1+D(m))^{s+1})$. Since $q_j\le(27q_{j+1}+13)/8$ and $q_L=0$, we have $m\le(13/19)((27/8)^L-1)$. This gives the logarithmic height estimate with exponent $s+1$. The same equivalence holds with $v_2(m)$ alone in place of $\mu(m)$, by $\mu(m)\le v_2(m)\le\ln m/\ln 2$. The midpoint version makes both prime powers available at the same quotient of a single word.

## 5. Polynomials with free exponents

For $P(X)=\sum_ia_iX^i$ with integer coefficients let $k(P)$ be the number of its non-zero coefficients.

**Proposition 5.1.** *The polynomial bound holds if and only if there are $C,s>0$ with $v_2(P(\rho))\le C(1+k(P))^s$ for every $P$ with $a_0\ne0$ and $\lvert a_i\rvert\le13$; no bound is put on the degree. The same holds with 13 replaced by 26, and fails at 27. For every $k\ge1$ the largest of these valuations over $k(P)\le k$, written $V(k)$, is finite and equals $\max\{3L(m)+v_2(m):m\ge1,\ D(m)\le k\}$.*

*Proof.* The polynomial bound is equivalent, with the same exponent as the bound in terms of $D$, to this open estimate:

> There are $C,s>0$ such that $v_2(P(8/27))\le C(1+k(P))^s$ for every integer polynomial $P$ with $a_0\ne0$ and $|a_i|\le13$.

The exponents may be chosen freely, with no orbit, positivity, degree or endpoint condition. Evaluation never vanishes, since $27X-8$ is primitive and its leading coefficient 27 would divide the leading coefficient of $P$ by the rational-root test. Given $m\ge1$, list its centered digits in forward order, starting at $x_0=0$ and ending at $x_L=m$, with $8x_{i+1}=27x_i+a_i$. The first coefficient is 8. Then $k(P)=D(m)$ and telescoping gives

$$
             P(\rho)=8^L m/27^{L-1},\qquad v_2(P(\rho))=3L+v_2(m).
$$

The upper bound for $m$ in terms of $L$ just proved gives one implication.

Conversely take any such $P$, pad its coefficients by zeros, and write $v=v_2(P(\rho))$, $L=\lfloor v/3\rfloor$. If $L=0$ there is nothing to bound. For $1\le j\le L$, both $P(\rho)$ and its tail from index $j$ are divisible by $8^j$ in $\mathbb Z_2$. Hence

$$
             x_j=27^{j-1}8^{-j}\sum_{i<j} a_i\rho^i
$$

is an ordinary integer: after the factor $27^{j-1}$ the numerator is integral and its 2-adic valuation is at least $3j$. These integers obey the forward recurrence above. The first is $a_0/8=\pm1$. Reflect all signs if necessary. Since $8x_{i+1}\ge27x_i-13$, induction gives $x_j\ge13/19+(6/19)(27/8)^{j-1}$. Each step reverses under $S$ because $|a_i|\le13$, so $D(x_L)\le k(P)$. A log-height upper bound in terms of $D$ bounds $L$, and $v\le3L+2$ proves the converse. This construction turns high valuation of an arbitrary polynomial in the stated class into a positive root-one path. In particular one can test arbitrary sparse polynomials on the 2-adic side and use their initial coefficients to recover a path.

The coefficient radius can be enlarged to 26 for the equivalence with the polynomial game bound. For $L\ge1$, reflection gives $x_1\in\{1,2,3\}$. For integral $x_j\ge1$ the next integer stays positive because $27x_j-26>0$. Every subsequent zero coefficient gives a free move, and every nonzero one gives a paid $b=3$ move of size at most 26. Reaching $x_1$ from 1 takes at most one paid move, covered by the first nonzero coefficient. Thus $x_L\in R_{k(P)}$. A transition $1\to1$ uses the nonzero coefficient $-19$; once $x_j\ge2$ we have $x_{j+1}\ge(7/4)x_j$. Consequently $L\le k(P)+2+\ln(M_{k(P)})/\ln(7/4)$. This proves the larger-alphabet valuation bound from the polynomial game bound; the converse uses the centered alphabet already treated. At radius 27 the unconditional estimate is false: $P_N(X)=8-27X+X^N$ for $N\ge2$ has three terms and $v_2(P_N(\rho))=3N$. The initial two terms vanish at $\rho$, so the prefix construction returns to zero and cannot furnish the positive path used above.

There is an exact extremal identity. Write $L(m)$ for the number of divisions of $m$ through its first zero. For each $k\ge1$,

$$
 \max_{\substack{a_0\ne0,\ |a_i|\le13\\ k(P)\le k}} v_2(P(\rho))
       =\max_{\substack{m\ge1\\D(m)\le k}}\bigl(3L(m)+v_2(m)\bigr).
$$

The right side is finite because these integers belong to $R_k$. Every integer on the right gives a polynomial on the left by the telescoping identity. For the converse take $P$ and $L=\lfloor v/3\rfloor$ as above. For $L=0$, the polynomial 8 and the integer 1 suffice. If the prefix through index $L-1$ uses all the nonzero coefficients, its endpoint gives the claimed valuation exactly. Otherwise one more coefficient is available. Choose $a\in[-4,4]$ making $27x_L+a$ divisible by 8. The integral successor is positive and has at most $k$ nonzero digits, so its value on the right is at least $3L+3>v$. This also proves that the unrestricted maximum on the left exists.

## 6. Arbitrary integer coefficients

**Proposition 6.1.** *Let $P$ range over the integer polynomials with $a_0\ne0$ all of whose non-empty prefixes, starting at $a_0$, are non-zero at $\rho$, and put*

$$
 W(P)=\sum_{a_i\ne0}(1+\lceil\log_2(1+|a_i|)\rceil),\qquad
 U(P)=W(P)+\sum_{a_i\ne0}\lceil\log_2(1+i)\rceil .
$$

*Then the polynomial bound holds if and only if the following estimate does, and it implies the same estimate with $W$ in place of $U$:*

> There are $C,s>0$ such that $v_2(P(8/27))\le C(1+U(P))^s$ for every integer polynomial just specified.

*Proof.* For the forward implication we prove even the bound in $W(P)$. Use the integral prefix $x_0,\ldots,x_L$ constructed above. The prefix condition gives $x_j\ne0$ for $1\le j\le L$. Sign changes are permitted. From $27|x_i|\le(8+|a_i|)|x_{i+1}|$ for $i\ge1$, and $|x_1|\ge1$, we get

$$
 (L-1)\ln(27/8)\le \ln |x_L|+\sum_{1\le i<L}\ln(1+|a_i|/8).
$$

It remains to control $D(|x_L|)$. Follow the centered divisions backwards from $x_L$ and let $e$ be the signed discrepancy from the corresponding $x_i$. Write $\lambda(e)=0$ for $e=0$ and $1+\lfloor\log_2 |e|\rfloor$ otherwise. At each zero coefficient $e'=S(e)$; if $e=0$ the digit costs zero, and otherwise $\lambda(e')\le\lambda(e)-1$. At a nonzero $a$, the digit costs at most one, and

$$
 |e'|\le (8|e|+|a|)/27+1/2,\qquad
 \lambda(e')-\lambda(e)\le 1+\lceil\log_2(1+|a|)\rceil .
$$

For the latter inequality use $|e|<2^{\lambda(e)}$ and the displayed bound. The discrepancy starts at zero. After the last comparison the initial $x_0$ is zero, and the remaining canonical digits cost at most $\lambda(e)$ by halving. Summing the charges gives $D(|x_L|)\le 2W(P)$, using symmetry of signed rounding. The log-height estimate in terms of $D$ now bounds $v\le3L+2$ by a polynomial in $1+W(P)$. Values with $L=0$ are already bounded.

Conversely, suppose the displayed bound in $U$ holds. Given a polynomial in the centered alphabet, truncate after exponent $\lfloor v/3\rfloor$, where $v=v_2(P(\rho))$. Every omitted term has valuation strictly above $v$, so the truncation has the same valuation. Its nonempty prefixes do not vanish by the rational-root test. Its ordinary sparse encoding has size $O((1+k(P))(1+\ln(1+v)))$. Consequently $v\le C'(1+k(P))^s(1+\ln(1+v))^s$, implying $v\le C''(1+k(P))^{2s}$ by absorbing the logarithm. This gives the centered valuation estimate and the polynomial game bound. Polynomial dependence on the bit lengths of the exponents is therefore allowed. The zero-prefix condition is essential even for this ordinary encoding, as $8-27X+X^N$ has encoding size $O(1+\ln N)$.

## 7. A sufficient estimate from increasing partial valuations

**Proposition 7.1.** *Suppose there are $C,d>0$ such that (4) below holds for every $t\ge1$ and every polynomial $Q$ as described. Then $V(k)$ is bounded by a polynomial in $k$, and the polynomial bound holds.*

Let $Q(X)=\sum_{j=1}^t b_jX^{e_j}$ have nonzero integer coefficients, $0=e_1<\cdots<e_t$, and finite, strictly increasing valuations of the successive nonempty sums at $\rho$. The estimate is

$$
 v_2(Q(\rho))\le C\left((1+t)^d+\sum_{j=1}^{t}\log_2(1+|b_j|)\right).       \tag{4}
$$

The linear dependence on the total number of coefficient bits is part of the estimate.

*Proof.* Let $V(k)$ be the maximum of Proposition 5.1. Take any centered polynomial with at most $k$ terms and valuation $v$. Form groups of its monomials. As long as their minimum valuation is below $v$, at least two groups share that minimum, by the ultrametric inequality applied to their total. Merge two of them. Their valuation strictly increases, and no group vanishes because every nonempty subset of the centered monomials has leading coefficient of modulus at most 13. Select the eventual group containing the constant term. Its valuation is at least $v$; its merges form a binary tree. At every internal node its children's valuations agree and its own valuation is strictly larger. This also bounds the valuation of every leaf by the valuation of its group.

For a group $G$ of $s$ leaves with first and last exponents $\alpha,\beta$, its normalized polynomial $X^{-\alpha}G$ is eligible for $V(s)$. Thus

$$
 3\beta\le v_2(G(\rho))\le3\alpha+V(s).
$$

In addition $T=G(\rho)/\rho^\beta$ is a nonzero integer: its only possible denominator is a power of 2 and $v_2(T)\ge0$. Its ordinary size is at most $13\sum_{i=0}^{\beta-\alpha}(27/8)^i$. Consequently $\log_2(1+|T|)\le C_0(1+V(s))$ with an absolute $C_0$. Write $v_2(T)=3h+r$, $0\le r<3$. Replace $G(\rho)$ by the equal monomial $b\rho^{\beta+h}$ with $b=27^h T/8^h$. Its exponent is $\lfloor v_2(G(\rho))/3\rfloor$, and its coefficient still has at most $C_1(1+V(s))$ bits.

From the root trace the larger child by leaf count at every split, down to a single leaf. Read back upwards. Use the leaf and the successive siblings as disjoint pieces of sizes $s_j$. For $k\ge2$ each has size at most $k/2$ and $\sum_j s_j\le k$. Their evaluations in this order have nondecreasing valuations: the first two agree, then every next sibling matches the preceding partial sum. Each added sibling strictly increases that sum's valuation. Replace each piece by the equal monomial just constructed. Its exponent is nondecreasing in this order. Combine ties. A combined coefficient can vanish only if the corresponding union of original monomials vanishes, which was excluded. The total coefficient bit cost of the resulting monomials is at most $C_2\sum_j(1+V(s_j))$, using $1+\sum |b_j|\le\prod_j(1+|b_j|)$. The nonempty partial valuations at distinct exponents are strictly increasing.

Let $e$ be the first exponent. The piece containing the original constant has valuation at most $V(s_j)$, so $3e\le V(s_j)$ for that piece. Divide by $X^e$ and apply (4) to the resulting polynomial. This proves for a constant $C_3$ depending only on (4) that

$$
 v\le C_3\left((1+k)^d+\sum_j(1+V(s_j))\right).
$$

The one-leaf tree is covered by the same bound directly. Choose $D\ge\max(d,2)$ so large that $C_3\,2^{1-D}\le1/2$. If $V(h)\le A h^D$ at all smaller positive $h$, then $\sum_j V(s_j)\le A(k/2)^{D-1}\sum_j s_j\le A\,2^{1-D}k^D$. Enlarging $A$ absorbs the remaining $C_3((1+k)^d+k)$ and the base case. Induction gives $V(k)\le A k^D$ for every $k$, which suffices for the polynomial game bound. The merging operation accounts for paths whose original partial valuations drop.

## 8. What the proofs do not give

- **Neither bound.** The exponential bound and the polynomial bound for
  $M_k$ are open, and so is each of their forms on this page.
- **No converse in section 7.** The estimate (4) is sufficient for the
  polynomial bound. It is not shown to follow from it.
- **The relative error of section 2 is relative to the prefix.** With
  $\lvert A_i\rvert\ge w_j9^g$ and $\lvert P(\rho)-A_i\rvert\le396w_j$,
  the error is at most $396/9^g$ of $\lvert A_i\rvert$, and at most
  $396/(9^g-396)$ of $\lvert P(\rho)\rvert$ when $g\ge3$. The smaller
  bound does not hold with $\lvert P(\rho)\rvert$ in the denominator.
  At height zero take the coefficients $8,-11,-6,-10,-1$ at the
  exponents 0 to 4 and $-44\cdot3^{i-4}$ at $i=7,\dots,16$: every
  prefix is positive, the gap is 3, the valuation is at least 21, and
  $\lvert P(\rho)-A\rvert/\lvert P(\rho)\rvert
  =106173873388/176255663093>396/729$.
- **The alphabet matters.** At coefficient radius 27 the polynomial
  $8-27X+X^N$ has three terms and valuation $3N$ at $\rho$, for every
  $N\ge2$. The forms of sections 5 and 6 exclude it by the bound 13 or
  26 on the coefficients, or by the condition on prefixes.
- **Nothing about orbits by itself.** The forms are statements about
  integers, digits and polynomials. Their consequences for orbits come
  only through L13506 (b) and (c).
