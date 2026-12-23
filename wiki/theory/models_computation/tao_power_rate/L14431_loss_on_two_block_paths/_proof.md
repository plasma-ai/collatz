---
name: theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths/_proof
desc: |
  The last negative difference forces a prescribed sequence
  of gaps ending at distance four. An inverse comparison at
  the start of that sequence determines which losses extend
  back to the original start. Two finite searches give the
  first depths.
tags: []
sources: []
created: 2026-12-23T03:06:21Z
updated: 2026-12-23T03:06:21Z
---

# theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths/_proof

***

Use the notation of the
[[theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths/_index|statement of L14431]].
The tests follow from the shortcut arithmetic. The sharp depths
also use the [finite checks](evidence/_index.md).

## 1. Comparing paths at odd returns

Suppose $N$ holds with source $y$. Write $w_j=S^j y$,
$g_j=g(x_j)$, $h_j=g(w_j)$ and
$$
 D_j=H_n(v)-H_n(y)+H_j(y)-H_j(v),\qquad
 R_j=2^{D_j}w_j-x_j.
$$
Then $R_0<0$, $(D_n,R_n)=(0,0)$ and
$$
 D_{j+1}=D_j+h_j-g_j,\qquad
 2^{g_j}R_{j+1}=3R_j+2^{D_j}-1.                         \tag{1}
$$
The difference $D_j$ drops by at most one. When $R_j=0$,
oddness gives $D_j=0$ and $w_j=x_j$, so equality persists.
If $n$ is odd, continue both paths to $l=n+1$ to complete the
block. Otherwise put $l=n$. The continuation changes neither
the differences through $n$ nor the first equality.

Stripping the initial halvings from any smaller synchronized
partner of $v$ gives a competitor of this kind. Indeed write the
partner as $2^a y$ with $y$ odd. At $H_n(v)$ it has made $n$
odd departures and reached the odd site $x_n$, so
$a+H_n(y)=H_n(v)$. Conversely a normalized competitor gives
such a partner $2^{D_0}y$ exactly when $D_0\ge0$. For the sign
argument $D_0$ can have either sign.

### Upper bounds for positive differences

Starting at $U_l=V_l=0$, put
$$
 U_j=(1+2^{g_j}U_{j+1})/3,\qquad
 V_j=(1+2^{h_j}V_{j+1})/3.
$$
Substituting $R_{j+1}=U_{j+1}-2^{D_{j+1}}V_{j+1}$ in (1)
and using $g_j+D_{j+1}=h_j+D_j$ gives by backward induction
$R_j=U_j-2^{D_j}V_j<U_j$ for $j<l$. At an aligned
index $j$ (an even index) the two-gap update for $U_j$ is
$(5+8U_{j+2})/9$ or $(7+8U_{j+2})/9$. Hence $U_j<7$ there.
At an odd index $U_j<5$ for $g_j=1$ and $U_j<29/3$ for
$g_j=2$. In particular $R_j<10$ everywhere and $R_{j+1}<7$
after a gap two, since that next site is aligned or has gap one.

At an aligned site with $D_j=0$, a positive $R_j$ is at most
four. The two paths have the same remaining duration and odd
count to $x_l$. Three shortcut steps from residues $3,1\bmod8$
give the words $A,B$ and maps $(9x+5)/8,(9x+7)/8$ respectively.
Thus for $u=(9/8)^{(l-j)/2}$ we have $x_l+7\le u(x_j+7)$.
On the competing path $T(w)+1\ge 3^{w\bmod2}(w+1)/2$
gives $x_l+1\ge u(w_j+1)$. Thus $w_j-x_j<6$ and this
difference is even.

For $R_j>0$ we have $D_j\le3$. Indeed at $D_j\ge4$ the
residual is an odd positive integer. By the two bounds just
obtained,
$$
 3R_j+2^{D_j}-1<
 \begin{cases}
 20 & g_j=1,\\
 28 & g_j=2.
 \end{cases}                                             \tag{2}
$$
This excludes $D_j\ge5$ and leaves only $R_j=1,3$ at
$D_j=4$. For $R_j=3$, $x_j=16w_j-3$ is $5\bmod8$, forcing
a gap at least three. For $R_j=1$ the gap is one, giving
$R_{j+1}=9$ and $D_{j+1}\ge4$, already excluded by (2).
A positive residual is never terminal.

## 2. The last negative difference

Take the last $i$ with $R_i<0$. Then $D_i>0$ by (1).
A transition directly to zero would require $D_{i+1}=0$,
hence $D_i=1$ and $3R_i=-1$, impossible for integral $R_i$.
Thus $R_{i+1}>0$. Since $R_i$ is a negative odd integer,
(1) gives $D_i\ge3$, while $D_{i+1}\le3$ gives $D_i\le4$.
For $D_i=4$ only $R_i=-1,-3$ could give a positive next
residual. They give $x_i\equiv17,19\bmod32$ respectively,
each with $x_{i+1}\equiv5\bmod8$. The next gap would be at
least three. Thus $(D_i,R_i)=(3,-1)$.

Here is the continuation until $D$ first returns to zero.
At a pair $(D,R)$ with $D>0$, the identity $x=2^D w-R$
with $w$ odd determines $x\bmod4$. Under the gap restriction
this determines the gap, one at $3\bmod4$ and two at
$1\bmod4$.

* From $(3,-1)$ the gap is two and the next pair is $(d,1)$
  with $d=2,3$. At $(3,1)$ we have $x\equiv7\bmod8$, hence
  two gaps one. They give residuals $5$ and at least $11$,
  contradicting the upper bound. This leaves $(2,1)$.
* From $(2,1)$ the gap is one and the next pair is $(d,3)$
  with $d=2,3$. The pair $(3,3)$ would have $x\equiv5\bmod8$.
* From $(2,3)$ the gap is two and the next pair is $(d,3)$
  with $d=1,2$ by the same exclusion of $(3,3)$. At most
  one repetition of $(2,3)$ is possible since three gaps two
  cannot occur consecutively.
* From $(1,3)$ the gap is one and the next pair is $(d,5)$
  with $1\le d\le3$. At $(3,5)$ the next gap one gives
  residual $11$. At $(2,5)$ the residue $7\bmod8$ forces
  two gaps one, giving residuals $9$ and at least $15$.
* From $(1,5)$ the gap is two and the next residual is four.
  The new $D$ is nonnegative and must be zero by parity.

Each step used here exists since each preceding nonzero
residual implies that the index is still below $n$.

The resulting $(0,4)$ must be aligned. Otherwise the preceding
gap two and the block structure give a gap one. The site four
larger also has gap one. Equation (1) would give aligned
$(0,6)$, which is impossible. Now the optional repetition
above would give gaps $2,1,2,2,1,2$ ending at an aligned site
and hence a whole pair $(2,2)$. The only sequence left is
$$
 (3,-1),\ (2,1),\ (2,3),\ (1,3),\ (1,5),\ (0,4).        \tag{3}
$$
Its gaps $2,1,2,1,2$ begin halfway through a block, so
prepending that block's first gap gives three $A$ blocks.

The aligned $(0,4)$ must itself begin $A$. If it began $B$,
the reference would be $1\bmod8$, with gap two, and the
partner $5\bmod8$, with gap at least three. This gives
$(d,3)$ with $d\ge1$ at a site of gap one. Only $(1,3)$
fits, and its forced continuation leads to an unaligned
$(0,4)$ after gap two, which was excluded.

Consequently $i=2p+1=m$ for a prefix $PA^4$, and $w_m=q$
since $x_m=(3X+1)/2=8q+1$. At $m+5=2p+6<n$ the two paths
are at $Z,Z+4$ with equal remaining durations and odd counts.
This gives test 1 at the stated deadline, even if an extra
gap was used to complete a block in the estimates.

## 3. Restoring the prefix

On block $A$ the state plus five is multiplied by $9/8$.
Thus $X=512L-5$, $Z=729L-5$ for a positive integer $L$,
even since $Z$ is odd. We have $q=96L-1$. From $q$ the
next five gaps are one and give $729L-1=Z+4$, since $q+1$
is divisible by $64$. The reference takes eight shortcuts
from $x_m$ to $Z$. Under test 1, the rest of the two paths
has equal duration and odd count through the odd endpoint.

Hence for every positive odd $y$ with $S^m y=q$ under
test 1 we have
$$
 S^n y=x_n,\qquad
 H_n(v)-H_n(y)=3p+4-H_m(y).
$$
Substituting $H_m(v)=3p+1$ and $x_m=8q+1$ gives
$$
 8E_m(y)>E_m(v)-1
 \quad\Longleftrightarrow\quad
 2^{3p+4-H_m(y)}y<v.                                    \tag{4}
$$
This proves both directions for $N$. By the initial halving
argument the comparison gives $O$ exactly when it is possible
with $H_m(y)\le3p+4$.

The smaller starts $X-3$ and $X-1$ read $0001$ and $0100$
respectively to reach $q$ after four steps with one odd
departure. Five more steps give $Z+4$ at the same time and
count as the reference reaches $Z$. Thus test 1 suffices
for $F$. Conversely a smaller synchronized partner at any
$z_j$ gives a normalized loss for the word beginning there.
The case $2j=n$ has zero duration and cannot give a partner.
Applying sections 1 and 2 to the suffix gives test 1 with
the block index translated back by $j$. This proves the
three equivalences.

## 4. Earliest synchronization at distance four

For each $1\le a\le16$ enumerate all residues modulo $8^a$
reading $a$ blocks. There is no restriction on the parity of
the final state in this enumeration. A shift of the start by
$2^h k$ preserves the first $h$ bits and shifts the state at
time $t\le h$ by $2^{h-t}3^{J_t}k$, where $J_t$ counts odd
departures before $t$. This follows at once by induction.
Shifting both starts equally therefore preserves every test of
synchronization through $h$, including the first successful time.

From a representative with $a-1$ blocks and endpoint $u$,
adding $8^{a-1}b$ to the start adds $9^{a-1}b$ to $u$.
For $0\le b<8$ choose the two digits with $u+b$ congruent
to $3$ or $1$ modulo eight. These are exactly the two block
residues. Starting with zero at the empty word gives all
$2^a$ classes without duplication.

For each representative the [program](evidence/main.py)
compares it to the start four larger at every time through
$3a$, with unrestricted partner bits. There is no hit for
$a\le15$. At $a=16$ exactly two of the $65536$ representatives
succeed,
$$
 36238392974331,\qquad 88357787556859.
$$
Both first synchronize at time 48 with 32 odd departures.
This includes all earlier times in any longer word by truncation.

From $Z$ a deadline less than 32 odd returns away comes before
step 48, since 16 full blocks take 48 steps. If fewer than
16 full blocks are available, the shorter searches suffice.
Thus test 1 requires $n\ge 2p+6+32=2p+38$.

## 5. Finite search for the prefix comparison

### Duration for an unrestricted optimum

For a positive odd target prime to three at depth $k\ge1$,
maximize $E_k$ over all positive odd sources, including
multiples of three. Inverting the last gap $h\ge1$ at target
$u$ gives $(2^h u-1)/3$. This is positive odd whenever
integral. It must be prime to three if another inverse step
is needed. A predecessor prime to three always exists at
some $h\le4$, since one of $2^h u$ for $1\le h\le4$ is
$4$ or $7\bmod9$ (the six powers of two cycle through
$1,2,4,8,7,5$).

For a fixed source, the last odd return divides three times
the preceding site plus one by $2^h$. Subtracting the linear
part gives $E_k=2^{-h}(1+3E_{k-1})$. Hence
$0\le E_k\le(3/2)^k-1$ by induction from zero. A branch
with $h\le4$ as above guarantees at least $1/16$, while
the upper bound on $E_{k-1}$ makes the update tend to zero
uniformly as $h$ grows at fixed $k$. Hence a maximum exists
by induction over finitely many relevant last gaps.

Every prefix of a maximizer must maximize the offset into
its own terminal, since a larger offset remains larger under
the remaining positive affine updates. At depth one a gap
one or two suffices for an odd predecessor. Thus along an
optimal path $E_i\ge b_i$ for $1\le i\le k$, where
$$
 b_1=1/4,\qquad b_{i+1}=(1+3b_i)/16.
$$
Here the later bounds follow by choosing a predecessor prime
to three with gap at most four and optimizing the shorter path.

Write $A_i=2^{H_i}$, $G_i=A_iE_i$, $B_0=1$, $B_i=2^{4i-2}$
for $i\ge1$, and $C_0=0$, $C_i=B_i b_i$ for $i\ge1$. Then
$$
 A_0=B_0=1,\qquad G_0=C_0=0,\qquad
 G_{i+1}=A_i+3G_i,\qquad C_{i+1}=B_i+3C_i.
$$
Inductively $G_i\le C_i$ and $A_i\le B_i$. First the
recurrences give $G_{i+1}\le C_{i+1}$, then
$A_{i+1}b_{i+1}\le G_{i+1}\le B_{i+1}b_{i+1}$.
Therefore $H_k\le4k-2$ on an optimizer. This cap suffices
for strict comparison with any given threshold.

### Inverse tests

Write $X=(9^p v+C)/d$ with $d=8^p$. Starting at $(C,d)=(0,1)$,
append a block by replacing this pair with $(9C+cd,8d)$,
where $c=5$ for $A$ and $7$ for $B$. Then
$$
 t=\frac{E_m(v)-1}{8}=\frac{3C-d}{16d},\qquad
 q=t+\frac{3^m v}{16d}.
$$
The rational $t$ gives both the threshold and the residue of
$q$ modulo $3^m$, using the inverse of $16d$ modulo $3^m$.
Thus the prefix alone determines test 2.

At remaining depth $k$ and budget $b$, try each last gap
$1\le h\le b-k+1$. Replace both the target residue and the
threshold by $u\mapsto(2^h u-1)/3$, requiring integrality
for the residue and decreasing the budget by $h$. Each such
step uses one ternary digit. At depth zero, accept just when
the threshold is negative, with no further restriction on the
source. If the transformed threshold reaches
$(3/2)^{k-1}-1$, this gap cannot succeed. Then the prior
threshold is positive, so all larger gaps fail as well.

The [program](evidence/main.py) uses exact integer comparisons
on all $2^p$ prefixes at each indicated length. The failures are

| Budget | No failures through | First failing length | All failures there |
| --- | ---: | ---: | --- |
| $3p+4$ | 3 | 4 | $ABBA,BAAB,BABA$ |
| $4m-2$ | 5 | 6 | $BBAABB,BBBABB$ |

The first row keeps the original deadline. The second suffices
without any duration restriction by the optimizer bound, since
$q=96L-1$ is prime to three.

## 6. Sharp depths

By section 4, $N$ requires $n\ge38$. Through depth 45 any
prefix passing test 1 has $p\le3$ and therefore passes the
bounded test 2. Thus $N$ implies $O$ there. Through depth 49
any such prefix has $p\le5$ and passes the unrestricted test 2.
Thus $F$ implies $N$ there.

Put $W=A^6B^9A^2B^2$. The exact examples below read $PW$
and end at the indicated odd site.

| $P$ | $v$ | $n$ | $x_n$ |
| --- | ---: | ---: | ---: |
| empty | 84277516196904955 | 38 | 789968281871017955 |
| $BAAB$ | 921169594140949700489 | 46 | 13830809853817964025137 |
| $BBAABB$ | 33547760932280252512377 | 50 | 637494732572520297658835 |

In each row $n=2p+38$, so only prefixes of length at most $p$
before $A^4$ can qualify. Among those positions only the one
after $P$ begins $A^4$. The [direct replay](evidence/main.py)
checks the bits, count and endpoint. It gives first synchronization
of $Z,Z+4$ at time 48 and of $X$ with each of $X-3,X-1$ at
time 57, measured from the respective starts.

At $p=0$ this already gives $O$ and hence $N$. At $p=4$ the
prefix $BAAB$ passes the unrestricted comparison but fails the
bounded one. Indeed $y=2v-7$ takes 70 shortcuts against 69
from $v$. The first nine gaps of $y$ are $1,2,3,2,1,3,2,2,1$
to $q$, and $2v,y$ first synchronize at time 70 with 46 odd
departures. At $p=6$ the prefix $BBAABB$ fails even the
unrestricted comparison, leaving $F$ without $N$. These
realize all three minima.
