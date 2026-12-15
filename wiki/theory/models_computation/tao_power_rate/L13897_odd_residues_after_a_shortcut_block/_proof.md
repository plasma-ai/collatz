---
name: theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_proof
desc: |
  Keep an auxiliary residue in the entropy estimate for one
  ternary digit. Use it to remove a congruence at each odd
  branch. A last-bit sign and a sum of squares make the
  remaining offset uniform away from two and three.
tags: []
sources: []
created: 2026-12-15T15:40:15Z
updated: 2026-12-15T15:40:15Z
---

# theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|the statement]].
We prove the two estimates needed to compare individual
classes. One allows a trit selection on a progression to
be removed. The other makes the affine offset of a fair
word uniform modulo an integer prime to six, jointly with
the count. All dyadic rationals are reduced modulo odd
integers by inverting two. Write $\theta=\log 3$ and use
$\ln$ for the natural log.

## 1. A ternary digit with another residue given

Let $Q\ge1$ be prime to six. Use independent gaps $g_i$ of
masses $2^{-g}$ at positive integers $g$, and put
$$
        L_j=\sum_{i=1}^j g_i,\qquad
        Y_j=\sum_{i=1}^j3^{i-1}2^{-L_i}.
$$
Index the ternary digits, or trits, of $Y_j$ starting at
$h=1$ for the units digit. For the law $p$ of a trit put
$$
              I(p)=3\sum_{i=0}^2(p_i-1/3)^2\le2.
$$
Let $I_h(j)$ be the expectation of $I(p)$ for the conditional
law of trit $h$ given $L_j,Y_j\bmod Q,Y_j\bmod3^{h-1}$.

For every $B>0$ there is $\eta_B>0$ such that for integral
$e\ge1$,
$$
         e+\log Q\le\eta_B j
        \quad\Longrightarrow\quad
               \sqrt{I_{j+e}(j)}\ll_B j^{-B}.                \tag{5}
$$
This also bounds the summed absolute mass error in replacing
that trit by a fresh uniform one jointly with the conditioning
data. Indeed $\|p-\mathcal U_3\|_1\le\sqrt{I(p)}$.

### Recursion

Prepending an independent gap $g$ sends $Y$ to
$2^{-g}(1+3Y)$. When $g$ is given, the new residue at $Q$
determines the old one and conversely. The lower trits and
total give the old lower trits and total, and the next trit
changes by an affine permutation. Forgetting $g$ decreases
the expected information by convexity. Also split at $r$
using
$$
               Y_j=Y_r+3^r2^{-L_r}Y'_{j-r}
$$
with a fresh list for the primed variable. Reveal the two
totals, both residues at $Q$, and the first $h-1$ and $h-1-r$
trits respectively. This gives all the required conditioning
data. The next trits are conditionally independent, the carry
is fixed and the multiplier on the second trit is a unit.
For a trit $I(p)$ is twice the squared modulus of its first
nontrivial Fourier coefficient by character orthogonality.
Hence $I(p*p')=I(p)I(p')/2$. Averaging over the two
independent lists and forgetting the extra data gives
$$
 \begin{aligned}
      I_{h+1}(j+1)&\le I_h(j),\\
      I_h(j)&\le I_h(r) I_{h-r}(j-r)/2
                    \qquad (1\le r<\min(j,h)).                \tag{6}
 \end{aligned}
$$

### Entropy

Use the auxiliary residue to shorten the list of trits.
For $r$ gaps write $L=L_r$ and set
$$
    N=\max(0,\lceil(L-\log Q)/\theta\rceil),\quad
    M=2^L Y_r,\qquad U=\left\lfloor M/(Q3^N)\right\rfloor .
$$
Given $L$ and the residues of $Y_r$ at $Q$ and $3^N$, only
$U$ is needed to recover $M$. Then recover the gaps. For
$r>1$, $M-3^{r-1}=2^{g_r}(2^{L_{r-1}}Y_{r-1})$ with odd
last factor, and at the last stage the total gives $g_1$.

Now $U\le Y_r$ and
$$
        \mathbb E\sqrt{Y_r}
         \le\sum_{i\ge1}\frac{3^{(i-1)/2}}{(2\sqrt2-1)^i}
         \ll1 .                                                \tag{7}
$$
This follows by subadditivity and independence. It gives
$H(U)=O(1)$ by comparison with probabilities proportional
to $2^{-\sqrt u}$ for $u\ge0$. Likewise $H(L)=O(\log(2r))$
by comparison with probabilities proportional to $2^{-l/r}$
for $l\ge1$, since $\mathbb E L=2r$. In both cases the
entropy is bounded by the expected negative log of the
comparison mass, by concavity of the log.

At each possible total $L=l\ge\log Q$ all $\binom{l-1}{r-1}$ compositions are
equiprobable. With $p_r(l)=2^{-l}\binom{l-1}{r-1}$ this gives
$$
 \begin{aligned}
 \theta N-H(Y_r\bmod3^N\mid L=l,Y_r\bmod Q)
 &\le \theta N+\log Q-\log\binom{l-1}{r-1}
                         +H(U\mid L=l)\\
 &\le \theta-\log p_r(l)+H(U\mid L=l).
 \end{aligned}
$$
For $l<\log Q$ the left side vanishes. Thus the mean deficit
is $O(\log(2r))$ uniformly in $Q$. Apply the entropy chain
rule at each total. The deficit of one trit satisfies
$\log 3-H(p)\ge I(p)/(6\ln 2)$ by the second derivative
of $x\log x$ on $(0,1]$, with continuity at zero. This
bounds the sum of the expected informations restricted to
$h\le N$, since the restriction is known from $L$.

Take $r=10v$ and $\log Q\le v/2$. Then
$\Pr(N<12v)\le\exp(-c_0v)$ for an absolute $c_0>0$,
since $12\theta+1/2<20$. Indeed apply Markov's inequality
to $2^{-\lambda L}$ for small fixed $\lambda>0$, using
$\mathbb E 2^{-\lambda g_i}=1/(2^{1+\lambda}-1)$.
Using $I(p)\le2$ on the omitted event gives
$$
                  \sum_{11v<h\le12v} I_h(10v)\ll\log(2v).
$$

### Iteration

Fix $e$ and put $F_h=I_h(h-e)$ for $h>e$. By (6) it is
nonincreasing. For $v>e$ and $\log Q\le v/2$,
$$
 F_{12v}\le v^{-1}\sum_{11v<h\le12v} F_h
      \le\frac{F_v}{2v}\sum_{11v<h\le12v} I_h(10v)
      \ll \frac{\log(2v)}{v}F_v.
$$
Choose an integer $p>2B+1$ and $\eta_B=1/(4\cdot12^p)$.
Starting at $v=\lfloor(j+e)/12^p\rfloor$, for large $j$
the hypotheses hold at every step. Iterate $p$ times and
use $12^pv\le j+e$ and $F_v\le2$. This proves (5).

## 2. One trit of a progression index

Let $P=3^v Q$ be odd and positive with $(Q,6)=1$. For each
$B>0$ there exists $\alpha_B>0$ such that if
$\log P\le\alpha_B r$ and $z$ is uniform on any $2^r$
consecutive integers with $Pz+a>0$ throughout, then
$$
 \|\mathcal L(z\bmod3,Z_r(Pz+a))-
       \mathcal U_3\otimes\mathcal L(Z_r(Pz+a))\|_1
                    \ll_B r^{-B}.                            \tag{8}
$$
Here $a$ is any integer. One can increase the observation
time at will, since $Z_t$ is determined by $Z_r$ for $t\ge r$.

Each parity word occurs once. Indeed adding $2^j$ to a start
preserves its first $j$ parities and changes its state then
by $3^{J_j}$, toggling the next parity. This gives the
bijection modulo $2^r$ by induction. Multiplication by $P$
permutes these classes.

For any word of length $r$ with $k$ ones at
$0\le i_1<\cdots<i_k<r$, composing the affine branches gives
$$
       y=3^k2^{-r}(Pz+a)+Y,\qquad
       Y=\sum_{j=1}^k3^{k-j}2^{i_j-r}.                       \tag{9}
$$
In particular $0\le Y\le(3/2)^k-1$, by putting the ones
last. Write $z_0$ for the first index. Take the representative
of $3^k2^{-r}a+Y\bmod P3^k$ in the real interval
$$
        3^k2^{-r}(Pz_0+a)+[0,P3^k).
$$
It equals $y$ unless the offset causes a crossing at the
right end. For $k\ge r/3$ this requires $z$ to be in the
last $2^{-r/3}$ fraction of its block, up to one index,
since $Y/(P3^k)\le2^{-k}$. The count has law
$\operatorname{Bin}(r,1/2)$, so smaller counts cost
exponentially little. The binomial tail here and below
follows by applying Markov's inequality to a fixed small
negative exponential of the count.

For a fixed $k\ge r/3$ the reversed positions of the ones
are $r-i_k,\ldots,r-i_1$. They are the successive totals
of $k$ positive gaps. The word sublaw of count $k$ is
the independent gap law multiplied by
$$
                   2^{L_k-r}{\bf1}_{L_k\le r},
$$
since each admitted word has mass $2^{-r}$. In this law
$Y=Y_k$. The multiplier is at most one and is known from
the total. Use (5) with $B+1$, $j=k$ and $e=v+1$.
For instance $\alpha_B=\eta_{B+1}/6$ suffices for large
$r$, since $v+1+\log Q\le\log P+1$.

The lower $k+v$ trits and the residue at $Q$ already
determine the chosen representative $\tilde y$. The index
trit, using that representative, is
$$
      Q^{-1}\frac{2^r(\tilde y-Y)-3^ka}{3^{k+v}}\bmod3 .
$$
The numerator is divisible by $3^{k+v}$ by construction.
The displayed trit is a permutation of the next trit
of $Y$, with multiplier $-2^r Q^{-1}$ modulo three given
the retained information. It equals $z\bmod3$ off the
crossing by (9). Apply (5) before the
bounded tilt and sum the errors over $k$. Restore the actual
endpoint and index trit, also in the marginal, at exponentially
small cost. This proves (8).

## 3. Moduli prime to six

Read a fair word in reverse chronological order as independent
fair bits $\epsilon_1,\ldots,\epsilon_m$. Write
$$
    K_j=\sum_{i=1}^j\epsilon_i,\qquad
    W_j=\sum_{i=1}^j\epsilon_i3^{K_{i-1}}2^{-i}.
$$
Here $K_0=W_0=0$. Then $W_m$ is the offset $Y$ of (9).
It has uniformly bounded square-root moment by (7), since
continuing with fresh fair bits gives the positive gap
series in the limit. At a split into lengths $l$ and $s$,
$$
           W_{l+s}=W_l+3^{K_l}2^{-l}W'_s                    \tag{10}
$$
with an independent second word.

For each $B>0$ there exists $\beta_B>0$ such that
$\log Q\le\beta_B m$, $(Q,6)=1$, imply
$$
  \|\mathcal L(W_m\bmod Q,K_m)-
          \mathcal U_Q\otimes\mathcal L(K_m)\|_1
                   \ll_B m^{-B}.                            \tag{11}
$$
The case $Q=1$ is immediate. Suppose $Q>1$.

### An estimate for one character

Write $\mathrm e(x)=\exp(2\pi i x)$ and
$\chi_Q(x)=\mathrm e([x]_Q/Q)$ with $[x]_Q$ the least
nonnegative residue. Put
$$
     M_l=\sup_{a\ne0\bmod Q,\ |\psi|\le1}
        |\mathbb E[\chi_Q(aW_l)\psi(K_l)]|.
$$
The supremum allows complex functions of the count. At
fixed $a$ the supremum over $\psi$ equals
$\mathbb E|\mathbb E(\chi_Q(aW_l)\mid K_l)|$, by choosing
the phase separately at each count. Also
$M_{l+s}\le M_l M_s$. By (10), conditional on the first
word the continuation has frequency $a3^{K_l}2^{-l}$,
still nonzero since the multiplier is a unit, even when
$a$ is not. Its contribution is a function only of $K_l$
bounded by $M_s$.

We show that
$$
                    \log Q\le l/2
           \quad\Longrightarrow\quad M_l\ll l^{-2/5}.        \tag{12}
$$
Choose the nonzero centered integer representative of $a$
and put $n=1+\nu_2(a)\le l/2+1$. First suppose $n\ge2$.
On a piece of $n$ fresh bits there is an exact identity
$$
        \chi_Q(aW_n)=(-1)^{\epsilon_n}\mathrm e((a/Q)W_n),
                                                                  \tag{13}
$$
where the right hand rotation uses the real offset.
Indeed $a=2^{n-1}a_0$ with $a_0$ odd. Inverting two
modulo $Q$ by $(Q+1)/2$ introduces the sign of the
parity of $a_0 2^nW_n$, which is $\epsilon_n$.

Test this piece against any function of its count bounded
in modulus by one. The two cases with equal last bits
contribute at most $1/2$ in total. The two mixed cases
have the same count and opposite signs. Their offsets
differ by $\lambda/4$, where the preceding slope
$\lambda=3^{K_{n-2}}2^{-(n-2)}$ has mean one. Thus by
$|\mathrm e(x)-1|\le2\pi|x|$ and $|a/Q|\le1/2$, the
mixed cases cost at most $\pi/16$ after weighting by
their probabilities. If $n=1$, use two bits instead.
The two mixed phases differ in turns by $(a/Q+j)/4$
modulo one for an odd $j$, since $a+jQ$ must be
divisible by four. Their distance modulo one is at
least $1/8$. The total bound is then
$(1+\cos(\pi/8))/2$. Both bounds are at most a fixed
$\rho<1$.

For large $n$ there is a stronger estimate. Take
$u=\lfloor n/2\rfloor$ and in the real rotation in (13)
replace $W_n$ by $W_{n-u}$. By (10), the square-root
moment and $|\mathrm e(x)-1|\ll\sqrt{|x|}$, the error is
$$
       O\left(\left(\frac{1+\sqrt3}{2\sqrt2}\right)^{n-u}\right).
$$
Given the first $n-u$ bits and the count $k$ in the final
$u$ bits, the sign has mean $1-2k/u$. Its expected absolute
conditional mean is at most $1/\sqrt u$ by the binomial
variance. Thus the cost is $O(l^{-2/5})$ when $n\ge l^{4/5}$.

Apply the tests in succession at the current nonzero
frequency, stopping at the first large test or after
$\lceil C\ln l\rceil$ tests with $C$ fixed so that
$\rho^{C\ln l}\le l^{-1}$. Before the last test the bits
consumed are $O(l^{4/5}\ln l)=o(l)$, so the bound
$n\le l/2+1$ leaves room. After any tested piece the
continuation depends on that piece only through its count
apart from the character already taken out. Divide by
the largest continuation bound over the possible counts
when it is nonzero. Applying the test and inducting
backwards therefore gives at most the largest product
of the bounds along any branch. This proves (12).

For every $E>0$ it follows that
$$
               M_m\ll_E m^{-E}\quad
               \text{if }\log Q\le\zeta_E m                 \tag{14}
$$
for some $\zeta_E>0$. Take a fixed integer $p$ with
$2p/5>E$ and split into $p$ nearly equal lengths. One may
take $\zeta_E=1/(3p)$ by (12) and submultiplicativity.

### From characters to absolute masses

Use the first $l=\lceil\log Q\rceil$ reversed bits.
Set $H=m^{2B+4}$, discarding $W_l>H$ at cost $O(H^{-1/2})$.
For a given count $j$ use the subprobability
$$
       \mu_j(z)=\Pr(W_l\equiv z\bmod Q,\ W_l\le H\mid K_l=j).
$$
The integer $2^lW_l$ determines the word at that count.
Its parity reads the last bit, and when that bit is one
subtract $3^{j-1}$ and decrement the count before halving.
Repeat with the shorter word. Hence each atom is at most
$(1+2^l H/Q)/\binom lj$, by counting integers in one
class in $[0,2^lH]$. For the Fourier transform
$\widehat\mu(a)=\sum_x\mu(x)\chi_Q(ax)$ this gives
$$
 \mathbb E_j\sum_{a\bmod Q}|\widehat\mu_j(a)|^2
 \le Q(l+1)2^{-l}(1+2^lH/Q)\ll(l+1)(1+H),                   \tag{15}
$$
by character orthogonality and the binomial weights.

Retain the two independent counts $j,k$ in the two pieces
of lengths $l,m-l$. Conditional on them, each coefficient
of the retained mass is
$$
     \widehat\mu_j(a)\,
     \mathbb E[\chi_Q(2^{-l}3^j a W'_{m-l})\mid K'_{m-l}=k].
$$
For $a\ne0$ the mean over $k$ of the squared modulus of the
second factor is at most $M_{m-l}$ by the count test above.
For any measure on $Q$ points the square of its distance
in summed absolute masses from uniform of the same mass
is at most the sum of the squared nonzero coefficients,
by Cauchy–Schwarz and orthogonality. Thus the averaged
distance is
$$
             O\big(\sqrt{(l+1)(1+H) M_{m-l}}\big).
$$
Choose $E=4B+8$ in (14) and
$\beta_B=\min(1/4,\zeta_E/2)$. Then $m-l\ge m/2$ for
large $m$. Restoring the lost mass on both sides and
retaining just the total count proves (11). The mean
over counts is needed throughout.

## 4. Comparing two prescribed classes

Return to $x=dn+a$ on the $D$ indices of the statement.
Fix $A,c$ and put
$$
       b=\log D,\qquad \lambda=\min(1,c)/8,\qquad
       r=\lfloor\lambda b\rfloor,\qquad B=A+3.
$$
Choose
$$
       0<\delta<
       \frac{\lambda}{10\theta}\min(1,\alpha_B,\beta_B).
                                                                  \tag{16}
$$
Write $s=\nu_2(d)$. All initial parities through $s$
steps are fixed, since the starts are congruent modulo
$2^s$. If their common odd count is $j_0$, the new start
has the form $d'n+a'$ with odd $d'=3^{j_0}d/2^s$
and integral $a'$, by (9). The added count $j_0$ is
the same in both laws. Use the remaining time $t'=t-s$
and put
$$
                P=d'q=3^vQ,\qquad (Q,6)=1 .
$$
Indeed $s\le\delta b$ and
$\log P\le\log(dq)+(\theta-1)s\le\theta\delta b$.
Consequently for all large $D$,
$$
 t'\ge2r,\quad \log P\le\alpha_B r,\quad
 \log Q\le\beta_B\lfloor r/2\rfloor,\quad v\le r/6.
$$

If $n_0$ is the first index, put
$I=[d'n_0+a',d'n_0+a'+d'D)$. Prescribing $n\bmod q$
amounts to keeping one class $R'\bmod P$ in $I$.
We compare the laws from any two such classes. Use an
arbitrary test $f$ of the observed pair with $|f|\le1$.
At each node of the next calculation use sums over the
integers in a positive half-open real interval $I'$ in
a class modulo $P$, divided by $|I'|/P$. Here $|I'|$
is real length. At the root this normalization differs
from probability normalization by $O(q/D)$ on the test.

### Removing each extra congruence

Suppose the current class is $R_*\bmod P$. For an even
departure the image is the class $2^{-1}R_*\bmod P$ in
$I'/2$. For an odd departure the image is the class
$$
                 2^{-1}(3R_*+1)\bmod 3P
                          \quad\text{in }(3I'+1)/2.
$$
Both assertions are exact by the inverse formulas.
In particular the odd inverse requires $2y-1\equiv3R_*$
modulo $3P$, even if $3\mid P$. In the odd child, first
keep only the reduced class modulo $P$. Among these
points the stronger congruence selects one trit of the
progression index.

At depth $i\le r$ after $k$ odd branches, the real length
divided by $P$ is $3^k2^{-i}D/q\ge2^{-r}D/q$. At the odd
child tile its indices by blocks of $2^r$ consecutive
integers. The leftover has relative cost $O(q2^{2r}/D)$,
including the rounding of the real length. There are at
least $r$ remaining steps. The test at this node uses the
remaining endpoint and count with the accumulated count
added. Thus (8) replaces the trit selection on each block
by $1/3$ with normalized error $O_B(r^{-B})$. This is
a test of a joint law on the block. It involves no division
by the mass of the original selected class.

The even child has length ratio $1/2$ and the odd child
has ratio $3/2$ multiplied by $1/3$. Thus after replacement
both weights are $1/2$ in their own normalizations. The
accumulated error over $r$ levels is
$$
                  O_B(r^{1-B}+r q2^{2r}/D).
$$
This follows by summing the uniform errors at each level
with total weight one.

### The remaining class

We now have a fair chronological word of length $r$ with
count $k$ and offset $Y$ in (9). The final sum is over
$$
   3^k2^{-r} I+Y,\qquad
           y\equiv3^k2^{-r} R'+Y\bmod P.
$$
Keep the congruence but remove the shift $Y$ from the
real interval. Its symmetric difference in this class
has at most $O(1+Y/P)$ points. Since $Y\le(3/2)^k-1$,
the normalized cost is $O(q2^r/D)$. The remaining sum
is a function only of $k$ and the displayed class,
bounded in modulus by $1+O(q2^r/D)$.

Split the chronological word after $m=\lfloor r/2\rfloor$
steps. Retain the first count $k_1$ and the complete
second word of count $k_2$. With offsets $Y_1,Y_2$ in
chronological order the final class is
$$
       3^{k_2}2^{-(r-m)}
                (3^{k_1}2^{-m}R'+Y_1)+Y_2\bmod P .
$$
Except with exponentially small probability $k_2\ge v$,
so its reduction modulo $3^v$ depends only on $Y_2$.
Modulo $Q$ the coefficient of $Y_1$ is a unit. Apply
(11) to the first word read in reverse. This makes the
class modulo $Q$ uniform jointly with the retained data
up to $O_B(m^{-B})$, since the second word is independent.
By the Chinese remainder theorem the resulting law of
the count and class is independent of $R'$ to that error
and the exceptional probability.

By (16) all errors together are $O_{A,c}(b^{-A})$.
Taking the supremum over bounded tests gives this distance
between any two prescribed classes. Their mixture is the
unrestricted law, proving (1).

## 5. Consequences and the entropy bound

Weight (1) by the actual probabilities of the classes.
Their summed absolute difference from uniform is at most
$q/D$ by rounding. This proves (2). For $d=1$ write
$g(x)$ as a function of $Z_t(x)$ on the sample. Test (2)
with that function times $\omega^{n+a}$ and use the zero
sum of the nontrivial character. This proves (3). Equal
endpoints already imply a meeting.

For (4) let $d=1$ and $D=2^t$. The word is fair by the
bijection in Section 2. Except on mass $o(1)$ its count
and real offset satisfy
$$
              k\ge t/2-t^{2/3},\qquad Y\le2^{t^{2/3}}
$$
by the binomial variance and (7) applied to the reversed
word. Given $Z_t(x)=(y,k)$, the starts satisfying these
bounds lie in an interval of length at most
$$
              2^{t+t^{2/3}}3^{-k}
                     \le 2^{\gamma t+(1+\theta)t^{2/3}}
$$
by (9), or there are none. The same bound plus one thus
controls the number of possible index residues on this
event. Recording its indicator costs at most one bit, and
on the exceptional set at most $t$ bits specify the entire
index. This gives (4), uniformly even when $q>D$.

Finally test membership of the index residue in the set
just described for the observed pair. Under the actual
joint law this has probability $1-o(1)$. Under independent
uniform residues it has probability at most
$(1+2^{\gamma t+(1+\theta)t^{2/3}})/q$, tending to zero
in the stated range. The distance in (2) therefore tends
to two.
