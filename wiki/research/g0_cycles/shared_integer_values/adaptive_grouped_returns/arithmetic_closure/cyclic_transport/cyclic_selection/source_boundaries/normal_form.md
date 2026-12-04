---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/source_boundaries/normal_form
desc: "The offset-43 conjugacy preserves both exact clocks; rational cycles refute exclusion by 43-adic closure alone."
created: 2026-10-29T19:22:28Z
updated: 2026-12-04T02:12:50Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/source_boundaries/normal_form

***

Use the [complete source and original period rank](_index.md). Set
$z=128(X+1)/3$ and $s_a=3^{a+4}/2^{a+8}$. Direct substitution gives

$$
z_{i+1}=s_{a_i}z_i+43.
$$

At an ordinary source $v_2(X_i+1)=a_i+1$ and $v_3(X_i+1)=1$, so

$$
z_i=2^{a_i+8}o_i,\quad 3\nmid o_i,\qquad
z_{i+1}=3^{a_i+4}o_i+43.
$$

Thus both clocks can be recovered from adjacent actual values:

$$
a_i=v_2(z_i)-8=v_3(z_{i+1}-43)-4,
\qquad Z(z)=3^{v_2(z)-4}\operatorname{odd}(z)+43.
$$

The shared part $o_i$ is both the odd part of $z_i$ and the 3-free part
of $z_{i+1}-43$. Consecutive values satisfy
$2^{a_{i+1}+8}o_{i+1}-3^{a_i+4}o_i=43$. In particular

$$
o_i\equiv-43\,3^{-(a_i+4)}\pmod {2^{a_{i+1}+8}},
\qquad
o_i\equiv43\,2^{-(a_i+8)}\pmod {3^{a_{i-1}+4}}.
$$

The first congruence fails at the next binary power. The adjacent-letter
triple therefore pins $o_i$ modulo the product of the displayed moduli;
already its residue modulo $2^8 3^4=20736$ depends only on $a_i$.
These local congruences do not supply ordinary cyclic closure.

Multiplying the edge equations gives

$$
3^K\prod_i z_i=2^E\prod_i(z_i-43).
$$

Equivalently, $E\log2-K\log3=\sum_i\log(z_i/(z_i-43))$.
On the ordinary source floor this is at most
$N\log(5632/5589)$, a direct height estimate rather than a new
arbitrary-switching exclusion.

All source anchors have $z_i\ge5632$. For $a\le2$,
$s_a\le729/1024$ and $43-(1-s_a)z<0$ on this domain; for $a\ge3$,
$s_a>1$. A local minimum therefore lies exactly at a junction with incoming
letter at most two and outgoing letter at least three. In particular its
$z$ value is divisible by $2^{11}$. This local condition does not add closure
to the [arbitrarily deep literal minimum paths](../minimum_paths.md).

Put

$$
C_z=\sum_{j=0}^{N-1}
3^{\sum_{i>j}(a_i+4)}2^{\sum_{i\le j}(a_i+8)},
\qquad q_z=\frac D{\gcd(D,C_z)}.
$$

Affine composition gives $z_0=43C_z/D$. Both $D$ and $C_z$ are prime to
three, and $D$ is odd. In the displayed sum the first term alone has the
least binary valuation $a_0+8$, and the last term alone is a ternary unit.
Applying the same observation at each cyclic rotation proves the exact
valuations above even on rational cycles. Consequently $z_0$ is an ordinary
integer exactly when $q_z\in\{1,43\}$. In that event every $z_i$ is integral
and divisible by $2^{a_i+8}$, so $X_i=3z_i/128-1$ is integral too. The
physical source conditions and original least-period property are still
additional requirements.

Modulo 43 the multiplier $s_a$ is a unit. The classes $43\mid z$ and
$43\nmid z$ are therefore invariant. If $q_z=1$, all $z_i$ are divisible
by 43, and the retained chart $H_{43}(X)=(40X-3)/43$ is integral at the
source. Its folded literal target has $K$ odd steps and positive values
greater than two, giving the existing strict-descent contradiction. The
missing case is $q_z=43$. The physical reduced denominator is
$q_{\rm phys}=\operatorname{den}(z_0)$, not $q_z$; the change from $z$ to
$X$ preserves that denominator because it is prime to six.
The corresponding forcing-43 block-start value is
$w=40X-3=15z/16-43$, with $w\equiv2\pmod {15}$ and
$w\equiv37\pmod {80}$ on the ordinary source. Changing coordinates
has not converted this forcing-43 target into a unit integer target.

The seven complete rational fixtures from the neighboring chart-component
evidence all have

$$
v_{43}(D)=1,\qquad v_{43}(C_z)=0,\qquad
q_z=43q_{\rm phys}>43,\qquad \gcd(q_{\rm phys},43)=1.
$$

Their $q_z$ bit lengths, in fixture order, are
$404,657,1933,657,657,1933,1926$. Every phase is a 43-adic integer unit,
and the exact rational equations close at every 43-adic precision. The
replay additionally checks every edge modulo $43^4$. These are exact
countermodels to incompatibility of local 43-adic closure and the missing
valuation. They are not ordinary integer countercycles: the other denominator
factors remain unpaid. Ordinary integrality, actual height and global closure
must enter any exclusion.

A separate complete bounded calibration enumerates all words of lengths
one through five over letters $0,\ldots,10$, retaining $D>0$. For the map
$z\mapsto s_a z+d$, the least positive offset making the closed values
integral is $D/\gcd(D,C_z)$. The only such least offsets below 2000 in
this domain are $175,269,295$; neither 1 nor 43 occurs. This finite census
does not classify unbounded cycles or supply the missing ordinary-source
theorem.

Standing: author-recorded algebraic arguments and finite exact replay in
[evidence/main.py](evidence/main.py). No independent verification is asserted.
