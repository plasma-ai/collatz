---
name: theory/g2_divergence/L14044_joint_records_with_sparse_corrections/_proof
desc: |
  Split a distinguished count and endpoint into joint records.
  Encode partial counts by large additions that preserve all departure bits.
tags: []
sources: []
created: 2026-12-17T09:58:58Z
updated: 2026-12-17T09:58:58Z
---

# theory/g2_divergence/L14044_joint_records_with_sparse_corrections/_proof

[[theory/g2_divergence/L14044_joint_records_with_sparse_corrections/_index|..]]

***

## One ordinary coordinate

Use the notation of the statement. By [[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|L14043]] with zero corrections, for every $\xi>0$ the multiplicities $m_P$ of ordinary pairs $P_n$ in an interval of $V$ consecutive integers satisfy
$$
 \sum_P m_P^a\ll_\xi V^{a+\xi}\qquad(n\ge C_\xi\log(2V)). \tag{1}
$$
Choose $C$ large enough that (1) applies at $B$ to every $V\le2^m+2$. For any real $b,v$ with $|v|\le2^m$ and positive input floors, let $M$ bound the number of ordinary pairs $P_B(\lfloor b+vt\rfloor)$ and let $Z$ bound the sum of their probabilities raised to $a$, both on the full parameter interval. Uniformly one may take
$$
 M\ll_\xi 2^{(a+\xi)m},\qquad Z\ll_\xi 2^{\xi m}.
 \tag{2}
$$
For $|v|\ge1$, the range lies in $V\le |v|+2$ consecutive integers. Every occupied pair contributes at least one in (1), and each initial integer has probability at most $1/|v|$. For $|v|<1$ there are at most two initial integers.

## Removing the corrections up to the cutoff

Fix the tuple label. Coordinates of zero slope now have fixed records and can be omitted. Call a remaining coordinate intact if its first entry to $S_i$ is at or after $B$, including no entry. For an earlier entry it suffices to specify the entry time $u<B$, the marked site and $A_{i,u}$. These give at most $eB(B+1)/2$ records. No mark occurred earlier, and the tuple fixes the continuation at the absolute dates from $u$ onward.

Split by the intact subset and, for every intact $i$, by the values $A_{i,u+1}$ at $u<B$ with $c_{i,u}\ne0$. Including labels, the total number of classes is at most
$$
 Q=2^{\delta m+r}\binom{r(B+1)+s}{s},\quad s=\lfloor\delta m/\log(2+r)\rfloor.
$$
Indeed the counts within each coordinate are nondecreasing. Recording their multiplicities in $r(B+1)$ slots costs at most the indicated number of choices for a total of at most $s$ entries. By the binomial bound the log of this factor is $O_C(\delta(1+\log(1/\delta)))m$ for $0<\delta<1/2$. To see this, use $\binom{N+s}{s}\le(\mathrm{e}(1+N/s))^s$ at $N=r(B+1)$ for $s>0$, increasing $s$ to $\delta m/\log(2+r)$ in the log estimate.

Within a class put
$$
 \Gamma_{i,k}=\sum_{u<k}2^{u+1}3^{-A_{i,u+1}}c_{i,u}\qquad(0\le k\le B)
$$
for each intact $i$. All these numbers are fixed. Choose the integer $h_i\in[0,2^B)$ congruent to $\Gamma_{i,B}$ modulo $2^B$, using odd denominators. Write $X_i=x_i(t)+h_i$. Then
$$
 J_k(X_i)=A_{i,k},\qquad
 T^kX_i-y_{i,k}=3^{A_{i,k}}2^{-k}(h_i-\Gamma_{i,k})
 \qquad(0\le k\le B).
 \tag{3}
$$
Indeed at $k<B$, $h_i-\Gamma_{i,k}$ is divisible by $2^{k+1}$ at two. The difference in (3) is even, so the departures have the same parity. The actual departure is unmarked, and subtracting $c_{i,k}$ in the next difference gives (3) by induction.

Thus $P_B(X_i)$ determines the actual count and state at $B$ in the class, hence the whole record, even at first entry exactly at $B$. No test for a mark is made on the shifted path.

## Counting the remaining coordinates

Put $D=\max((B+1)(B+3),eB(B+1)/2)$. In a class with no intact nonconstant coordinate there are at most $D^r$ records. Otherwise follow the parameter comparison in [[theory/g2_divergence/L13884_joint_images_of_affine_inputs/_proof|L13884 (3)]] on the shifted inputs. For each intact nonconstant coordinate put
$$
 D_{i,u}=u-(\log 3)J_u(X_i),\qquad L_i^*=\max_{0\le u\le B}D_{i,u}.
$$
Choose $j$ minimizing $L_i^*-\log|v_i|$ among them, breaking ties by index. Fix $j$, $d=\lfloor L_j^*\rfloor$ and $P_B(X_j)$. We have
$$
 2^{D_{i,u}}T^uX_i=X_i+\tfrac13\sum_{w<u,\ T^wX_i\ {\rm odd}}2^{D_{i,w}} .
$$
At $i=j,u=B$ the left side is fixed and the added term lies in $[0,(2B/3)2^d]$. Since $X_j=\lfloor b_j+h_j+v_jt\rfloor$, the parameter diameter is at most $(1+(2B/3)2^d)/|v_j|$.

For another intact nonconstant $i$ set $p=\max(0,d+\log|v_i/v_j|)$. Minimality gives $p\le L_i^*$. At the first $u\le B$ with $D_{i,u}\ge p$ we have $p\le D_{i,u}<p+1$ since upward steps are of size one, with $u=0$ if $p=0$. Thus $u$ fixes $J_u(X_i)$ since $\log 3>1$. The input diameter is at most $1+(1+2B/3)2^p$. Earlier deficits are below $p$, so at fixed $u$ the diameter of $T^uX_i$ is at most
$$
 2^{-p}\big(1+(1+2B/3)2^p+(B/3)2^p\big)\le B+2.
$$
The stopped ordinary pair determines $P_B(X_i)$ by ordinary iteration, then (3) gives the actual record. Thus each further coordinate costs at most $D$ choices.

## Probabilities and constants

In each class at fixed $j,d$ and pair $P$, the at most $D^{r-1}$ records share total mass at most the probability of $P_B(\lfloor b_j+h_j+v_jt\rfloor)=P$ on the **full** parameter interval. Use the fixed $h_j$ of this class on that entire interval. We need no uniformity of the conditional law of $t$ in a class. By concavity the sum of the powers of the restricted masses costs at most $D^{(r-1)(1-a)}$ times that full probability to power $a$. Sum over pairs using (2), and use subadditivity when reuniting parts of a record. Thus
$$
 \#\{R\text{ attained}\}\le Q\big(D^r+r(B+1)D^{r-1}M\big),
$$
$$
 \sum_R p_R^a\le Q\big(D^{r(1-a)}+r(B+1)D^{(r-1)(1-a)}Z\big).
$$
Choose $\xi=\epsilon/4$, then $C$ as in (2), then small $c,\delta$ in terms of $C,\epsilon$. Since $e$ is fixed,
$$
 \log\big(Q(1+r(B+1))D^r\big)\le (O_C(\delta(1+\log(1/\delta)))+2c+o(1))m.
$$
This proves both bounds.

## Reading partial counts

Use $k$ consecutive blocks of length $l$ in each coordinate,
with $b=kl\le m$ and $U=2^b$. Observe at a common date $B\ge m$.
Choose real origins independently and uniformly in $[1,1+U)$
and slopes independently and uniformly in $[2^{m-1},2^m]$,
all choices independent of $t$. There are no marks.
Take $D=2^{2B+m+2}$ and on every coordinate, for $1\le i\le k$,
add
$$
 2^{B-il}D^i
$$
immediately after step $il$, that is at correction index $il-1$.
Make no other additions. There are $kr$ nonzero entries.

At date $h\le B$ the difference from $T^h x$ is the sum over
$il\le h$ of $2^{B-h}D^i3^{J_h-J_{il}}$. This follows by
induction since the difference is even for $h<B$. Thus all $B$
departure bits agree with the ordinary ones. At $B$ the endpoint is
$$
 T^B x+\sum_{i=1}^k D^i3^{J_B-J_{il}}.
$$
There is no carry in this base since $3^B<D$ and
$T^B x\le2^B x<D$. The endpoint and $J_B$ recover all $k$
block counts.

For fixed $t,t'$ with $|t-t'|\ge 2^{1+b-m}$ consider a single
coordinate of origin $u$ and slope $v$. The residue of $u+vt$
modulo $U$ is uniform on $[0,U)$ independently of $v$.
The residue of $v(t'-t)$ has density at most $2/U$, by the
length of the slope interval. The two floored residues thus
have joint point masses at most $2/U^2$. Independent uniform
residues modulo $U$ give independent uniform binary parity words
of length $b$. Indeed, adding $2^h$ preserves the first $h$
departures and adds the odd integer $3^{J_h}$ to the endpoint,
giving the other next bit. This proves the bijection by induction.

For two independent words the probability that all block counts
agree is $(4^{-l}\binom{2l}{l})^k$. It follows by independence of
the coordinates and integration over $t,t'$ that for some fixed
choice of coefficients
$$
 \sum_R p_R^2
 \le 2^{2+b-m}+
 \left(2\left(4^{-l}\binom{2l}l\right)^k\right)^r.
$$
Take $k=\lceil2m/(r\log r)\rceil$, $l=\lfloor r/4\rfloor$.
Then $kr=O_c(m/\log r)$ and $b=o(m)$. Since
$4^{-l}\binom{2l}l=O(l^{-1/2})$, this gives $2^{-m+o(m)}$.
Cauchy bounds the support below by the reciprocal collision
probability. Jensen with weights $p_R$ gives
$\sum_R p_R^a\ge(\sum_R p_R^2)^{a-1}$.
