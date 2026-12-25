---
name: theory/g2_divergence/L14530_sharp_endpoint_moduli/_proof
desc: |
  Split the weighted sum at the entrance exponent. Two intervals
  of reachable integers give both directions. A positive shortcut
  orbit witnesses failure at mass seventeen.
tags: []
sources: []
created: 2026-12-24T03:28:53Z
updated: 2026-12-24T03:28:53Z
---

# theory/g2_divergence/L14530_sharp_endpoint_moduli/_proof

***

Use the notation of [[theory/g2_divergence/L14530_sharp_endpoint_moduli/_index|L14530]].
For a list $d$ of length $n$ write
$$
 W(d)=\sum_{i=0}^{n-1}8^i9^{n-1-i}d_i,\qquad W(\varnothing)=0.
$$
The same definition uses the length of each sublist.
Since $8B_{i+1}=9B_i-d_i$, we have
$W(d)=9^nB_0-8^nB_n$. Coprimality and $p,q\le n$ make the
two endpoint conditions equivalent to $8^p9^q\mid W(d)$.

## 1. Split at the entrance exponent

Assume the divisibilities and $p+q\ge n$. Split $d$ just before
index $p$ and denote the two weighted sums by $W_1,W_2$. Then
$$
 W=9^{n-p}W_1+8^p W_2,\qquad
 \frac{W}{8^p9^{n-p}}=U_p+V_p,\quad
 U_p=\frac{W_1}{8^p},\quad V_p=\frac{W_2}{9^{n-p}}.
$$
Reducing the first identity modulo $8^p$ and $9^{n-p}$ shows
that both summands are integers. Their sum is divisible by
$9^{p+q-n}$. The prefix and suffix quotients satisfy
$$
 U_0=V_n=0,\qquad
 8U_{i+1}=9U_i+d_i\quad(i<p),\qquad
 9V_i=8V_{i+1}+d_i\quad(i\ge p).
$$
Each intermediate $U_i$ has denominator dividing $8^i$ from
the left and $9^{p-i}$ from the split. Each $V_i$ has denominator
dividing $9^{n-i}$ from the right and $8^{i-p}$ from the split.
Thus every intermediate value is integral.

The possible $d_i$ lie in a single interval containing zero
of length at most $m$. In particular $|d_i|\le m$, so
$|U_p|\le F_p$. Backwards, a bound $v$ becomes
$\lfloor(8v+m)/9\rfloor$. For $m\le8$ it stays zero.
For $9\le m\le16$ it increases by at most one and cannot
exceed $m-8$ starting at zero. Hence
$$
 |V_p|\le G=\min(n-p,\max(0,m-8)).
$$
The strict inequality on the card now forces $U_p+V_p=0$.

## 2. Zero weighted sum

When $W=0$, join $z_i=-U_i$ for $i\le p$ to $z_i=V_i$
for $i\ge p$. This gives an integer path with $z_0=z_n=0$
and $9z_i-8z_{i+1}=d_i$. The following is the extremum argument
of [[theory/g2_divergence/L14381_collision_spread_on_edited_words/_proof|L14381, Section 1]].
View the path cyclically. If it is nonconstant, a step leaving
its maximum $A$ has $d_i\ge A+8$, and one leaving its minimum
$a$ has $d_i\le a-8$. Their difference is at least $17$,
impossible in one interval of length at most $16$.
Thus $z$ and $d$ vanish.

## 3. Sharpness

All lists with $0\le d_i\le m$ can be realized. Use $m$
rows of length $n$ at shifts $0,n,\ldots,(m-1)n$, all weights
one and $c=0$. Place $d_i$ ones in column $i$ and concatenate
the rows. For the resulting binary tape $e$ of length $L=mn$
take an arbitrarily large positive integer
$$
 M_0\equiv 9^{-L}W(e)\pmod{8^L}.
$$
Reduction modulo $8^t$ gives $9^tM_0\equiv W(e_0,\ldots,e_{t-1})
\bmod 8^t$ for every $t\le L$. The resulting integer states
satisfy $8M_{i+1}=9M_i-e_i$, which also gives $M_i\bmod 8=e_i$.

If $p+q<n$, use a single one at $i=p$. Its weight is divisible
by $8^p9^q$. Otherwise suppose $F_p+G\ge9^{p+q-n}$.
Every integer from zero through $F_p$ is reachable forwards.
For $m<8$ this is just zero. For $m\ge8$ the possible successors
of $u$ are exactly the integers from $\lceil9u/8\rceil$ to
$\lfloor(9u+m)/8\rfloor$. Consecutive intervals leave no gap,
since $9(u+1)\le9u+m+1$ and the numerators are integers.
Backwards one can hold $v$ with digit $v$ or raise it by one
with digit $v+9$ while $v<m-8$. This reaches every integer
from zero through $G$. Choose the two values independently
to sum to $9^{p+q-n}$. Now $W=8^p9^q\ne0$, as required.

## 4. The two boundary masses

For $m=16$, $q=n$, $n\ge2$ the test with $p=1$ reads
$9>2+\min(n-1,8)$, giving exactly $n\le7$. For $p=2$ it
reads $81>4+\min(n-2,8)$. For the first failing width $n=8$
take $d_i=16-i$ for $0\le i<8$. Section 3 realizes this list
and $W=8\cdot9^8$, so $9^8\mid B_8$ and $B_0\equiv8\pmod{16}$.

To see why sixteen always suffices, take the split at zero.
Then $V_0=W/9^n$ is an integer of magnitude at most eight.
If $16\mid B_0$ then $16\mid W$ since $16\mid8^n$. Hence
$16\mid V_0$ and $V_0=0$, so Section 2 applies.

For $m=17$ take $M_0=2169$. The five states are
$2169,2440,2745,3088,3474$, giving digits $1,0,1,0$.
These also come from the shortcut start $4331$ with parity
blocks $110,101,110,101$ under $M=(x+7)/2$ at block boundaries.
Use $n=2$, $b_0=8$, $b_2=9$ and $c=9$. Then
$$
 B_0=657\cdot64,\qquad B_2=657\cdot81,\qquad
 (d_0,d_1)=(8,-9).
$$
Both full powers divide their endpoints.
