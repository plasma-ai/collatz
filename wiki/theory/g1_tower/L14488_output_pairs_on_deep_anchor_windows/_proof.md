---
name: theory/g1_tower/L14488_output_pairs_on_deep_anchor_windows/_proof
desc: |
  Reduce the incoming equality at three to determine depth
  parity. Use the next equality at two before counting pairs.
  A repeated pair separates the output depths exponentially.
tags: []
sources: []
created: 2026-12-23T04:47:13Z
updated: 2026-12-23T04:47:13Z
---

# theory/g1_tower/L14488_output_pairs_on_deep_anchor_windows/_proof

***

Use the [statement's constants](_index.md) and the order formula
and depth inequalities of
[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579(i,ii)]].

## 1. Counting pairs on one stretch

Suppose $d>(G+\log_2 M)/(\ell-1)>G$. A hop of input depth
$a$, input mantissa $m$, output depth $b$ and output mantissa
$\mu$ satisfies
$$
 2^{b+g}\mu=3^a m+c_g.
$$
Indeed $a$ odd steps give $3^a m-1$, followed by $g$ halvings.
The bounds of L579(ii) give
$$
 \ell a-G-\log_2 M < b < \ell a+\log_2(M+1).
$$
Thus depths strictly increase throughout, and every input has
$a>G$. Since $0<c_g<3^a$, we have $v_g<a$ and
$v_3(\mu)=v_g$. Division by $3^{v_g}$ and reduction modulo three
give the unique parity $e$ of $b$ in the statement.

Suppose all pairs $(\mu,g)$ in the stretch are distinct.
There are at most $P$. Whenever a next gap $h\ge3$ follows,
$3^b\mu-1$ is divisible by eight, so $3^e\mu\equiv1\pmod8$.
There are at most $R$ such hops. Each hop followed by a gap
of one or two has a distinct successor pair counted by $P_2$.
Allow one last hop. This gives at most $B$ hops in all.

## 2. Cost of a repeat

Take a repeated pair among the $B+1$ hops with output depths
$b_1<b_2$. Subtraction gives
$$
 3^d\mid \mu(2^{b_2-b_1}-1).
$$
No equality of the two input mantissas is required. The order
formula gives $b_2-b_1\ge 2\cdot3^{d-1-v_g}$. For odd $g$ we
have $v_g=0$. For even $g$, the same formula gives
$v_g=1+v_3(g/2)$. Thus $3^{v_g}\le V$ using also
$3^{v_g}\mid\mu$. Iterating the upper depth bound and using
$1/(\ell-1)<2$ gives
$$
 2\cdot3^{d-1}/V\le b_2-b_1<b_2
 <\ell^{B+1}(d+2\log_2(M+1)).
$$

## 3. Dependence on the caps

At valuation $v$ the number of gaps is $G a_v+O(1)$ with
$a_0=1/2$ and $a_v=3^{-v}$ for $v\ge1$, by the formula above.
The number of allowed odd outputs at that valuation is
$M/3^{v+1}+O(1)$. For each fixed gap, the extra restriction for
$R$ leaves $M/(4\cdot3^{v+1})+O(1)$ choices. Indeed, for each
of the two unit classes of $\mu/3^v$ modulo three the parity is
fixed, so exactly one of its four odd classes modulo eight
works. The moduli are coprime.

Summing the rounding error per gap costs $O(G)$. Replacing gap
counts by their main terms in the remaining sum costs $O(M)$
by geometric summation. As
$$
 \sum_{v\ge0}\frac{a_v}{3^{v+1}}
  =\frac16+\frac13\sum_{v\ge1}9^{-v}=\frac5{24},
$$
we have $P=5MG/24+O(M+G)$ and $R=5MG/96+O(M+G)$.
Now $R\le B\le R+P_2+1$ and $P_2=O(M)$.

Below the initial threshold $d=O(M+G)$. Above it take base-three
logarithms in Section 2 to obtain
$$
 d\le\alpha B+O(1+\log(2MG)+\log d).
$$
Absorbing the last logarithm first gives $d=O(MG)$ since
$B\le P\le MG$. Substitution then gives
$d\le\alpha B+O(\log(2MG))$. Combining the two cases proves
the stated bound.
