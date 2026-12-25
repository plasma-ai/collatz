---
name: theory/g2_divergence/L14544_maximal_matches_of_two_block_words/_proof
desc: |
  Multiply a determinant by a box of monomials. The same
  exponent dominates in two absolute values on exceptional
  subspaces. Subtract the common geometric term to recover
  periodic paths. Sparse changes preserve the pair tests.
tags: []
sources: []
created: 2026-12-24T05:47:15Z
updated: 2026-12-24T05:47:15Z
---

# theory/g2_divergence/L14544_maximal_matches_of_two_block_words/_proof

***

Use the [notation of L14544](_index.md). Normalize
$|p|_p=p^{-1}$.

## 1. The determinant in (1)

Suppose on an infinite sequence with $N\to\infty$ that
$D=\max |K_i|\le P^{(1-\varepsilon)N}$ but
$F=K_2X_1-K_1X_2\ne0$. Since $P^{n_i}\le D$, each
$n_i\ge\varepsilon N$. Thus $d=\min |K_i|\to\infty$,
$|X_i|\asymp |K_i|/C$ and
$$
 \begin{aligned}
 |F|&\ll_H |X_1|+|X_2|\ll_H D/C,\\
 |F|_3&\le P^{-N},\qquad F\in\mathbb Z[1/2].
 \end{aligned}
$$
The real bound cancels the common main term. At three
$|\lambda|_3=P^{-1}$ and each product uses both widths.

### Fixed rational forms

Pass to fixed support sizes and coefficient lists. Label
the exponents in the two lists $t_1,\ldots,t_r$. For each
$u\in\mathbb Z^r$, pass to a subsequence where $u\cdot t$
is constant or tends to one of the two infinities. This is
possible for an integer sequence. Diagonal selection gives
all these alternatives simultaneously, with constancy
understood eventually.

Identify two such sequences when their difference is
eventually constant. The classes are ordered by eventual
size, the order is translation invariant and gaps between
distinct representatives diverge. For $J\ge0$ take the box
of classes represented by $\|u\|_\infty\le J$. Denote its
set of representatives by $\mathcal B_J$, retaining old
choices as $J$ grows. Write $[g]$ for the representative of
the class of $g$. Then $\lambda^{g-[g]}$ is eventually a
fixed nonzero rational.

Put $s_J=|\mathcal B_J|$. Since $1\le s_J\le(2J+1)^r$,
there is a fixed $J$ with
$$
        S-s<\varepsilon s/2,\qquad s=s_J,\quad S=s_{J+1}.
$$
Otherwise the sizes grow at least geometrically. All the
finitely many identities used for these boxes hold after
discarding a finite prefix.

Use the $2S$ coordinates $K_i\lambda^g$ for $i=1,2$ and
$g\in\mathcal B_{J+1}$. Use coordinate forms at two and
three. At infinity replace $s$ coordinate forms by the
forms evaluating to $\lambda^g F$, $g\in\mathcal B_J$.
Their coefficients are fixed rationals since every
$g+t_h$ occurs in the larger box up to a constant shift.

To select the replaced coordinates group $X_1$ by class,
combining coefficients and deleting zero groups. At least
one group survives since $X_1\ne0$. Take $t_*$ from its
largest surviving class. Then $|X_1|\asymp\lambda^{t_*}$
by real dominance. For row $g$ replace the coordinate
form for $K_2\lambda^{[g+t_*]}$. These columns are
distinct and ordered by $g$. All other surviving terms
in the $K_2$ columns of that row precede this column.
The minor on replaced columns is triangular with nonzero
diagonal. The unchanged coordinate forms therefore
complete the rows to an independent system.

### Product and exceptional subspaces

Each replacement multiplies the absolute product by
$$
 \frac{|\lambda^g F|}{|K_2|\lambda^{[g+t_*]}}
 \ll\frac{|X_1|+|X_2|}{|K_2||X_1|}\ll 1/d .
$$
Powers of $\lambda$ have product one over the three
places. Each pair of original coordinates costs at most
$|K_1K_2|/P^N$ by divisibility and integrality. The
product after replacement is therefore
$$
 \ll \left(\frac D{P^N}\right)^s
       \left(\frac{Dd}{P^N}\right)^{S-s}
 \le P^{-\varepsilon Ns/2}.
$$
Clear denominators by a common product of powers of two
and three. This preserves the product. The nonzero
integral vector has maximum norm at most $\exp(O(N))$
since $J,r,A$ are fixed, all exponents are $O(N)$ in
absolute value and $D\le P^N$. Thus the product is
eventually bounded by a fixed negative power of this
norm. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem at infinity, two and three]]
applies in fixed dimension $2S\ge2$ without a primitivity
condition. One of finitely many proper rational subspaces
contains a subsequence.

Undo the scaling in a nontrivial rational relation on
that subsequence to get $K_1 U+K_2 V=0$, where $U,V$ are
fixed rational linear combinations of $\lambda^g$ for
$g\in\mathcal B_{J+1}$. A combination with a nonzero
coefficient is eventually nonzero by its top term.
Since $K_1K_2\ne0$, both $U,V$ are eventually nonzero.
Relabel and pass to $|K_2|=D$. Then
$$
            F/K_2=(UX_1+VX_2)/U .
$$
Regroup the nonzero numerator and denominator by exponent
class, using the next box if needed. For each sum with
top surviving exponent $h$, the real absolute value is
comparable to $\lambda^h$ and the two-adic absolute value
to $Q^h$. Indeed the coefficients are fixed, gaps diverge
and $|\lambda|_2=Q>1$. Since $|F/K_2|\ll1$, the numerator's
top exponent minus the denominator's is bounded above.
Hence $|F/K_2|_2\ll1$ and integrality gives $|F|_2\ll1$.
The dyadic denominator and the product formula give
$$
           1\le |F||F|_2|F|_3\ll DP^{-N}\to0 .
$$
This proves (1).

## 2. Integer endpoints and the interval bound (2)

Write $x_t=T^{kt}x$ in the block model. For a block $i$,
$Qx_{t+1}=Px_t+C_i$ with positive integer $C_i$.
The $C_i$ are distinct modulo $Q$. Indeed every parity
word of length $k$ occupies one residue modulo $2^k$.
Inductively adding $2^j$ preserves the first $j$ parities
and changes the state at $j$ by the odd number $3^v$,
where $v$ counts odd departures before $j$.
It toggles the next parity. Since $P$ is odd, the
congruence $Px_t+C_i\equiv0\bmod Q$ identifies the class.

Let $D'=P-Q$, $C_*=\max C_i$, $\Delta=C_*-\min C_i$.
Put $S_t=D'x_t+C_*$ and $z_t=C_*-C_i$ at a departure
using block $i$. Then
$$
      Q S_{t+1}=P S_t-D'z_t,\qquad
      S_t>\Delta,\qquad 0\le z_t\le\Delta .
$$
The symbols are distinct modulo $Q$. The state $S_L$
is integral even when the last output is even. For
101 and 110 the constants are 7 and 5, so $S_t=x_t+7$.
Using $(x_t+7)/2$ instead could give a half-integer at
the last output. In the separate digit model take
$S_t=M_t$, $z_t=M_t\bmod8$, $D'=1$ and $\Delta=7$ or
1 according to the alphabet. The same formulas hold.

In both models $S_t$ increases strictly. On a finite cut
of length $L$, summing backwards gives
$$
 S_t=C\lambda^t+
       \frac{D'}P\sum_{0\le j<L-t}\lambda^{-j}z_{t+j},
 \qquad C=\lambda^{-L}S_L\ge S_0-\Delta\ge1.
$$
The error is at most $\Delta$ by the geometric series.
Also $S_t\le S_0\lambda^t$ and $S_0\asymp x$.

For sign $\sigma$ let $f_+(y)=y$ and, for a binary
alphabet only, $f_-(y)=\Delta-y$. At a match put
$$
 \begin{aligned}
 B_t&=S_{b+t}-f_\sigma(S_{a+t}),\\
 d_t&=z_{b+t}-f_\sigma(z_{a+t}).
 \end{aligned}
$$
Then $Q B_{t+1}=P B_t-D'd_t$ and $B_0>0$. On matched
positions $d_t=0$, hence
$$
 K=B_n=\lambda^n B_0,\qquad Q^n\mid B_0,\qquad P^n\mid K.
$$
This rules out infinite right extension at a fixed pair
of starts. A maximal extension exists since the left end
can move back only finitely often. We may cut an infinite
path after all relevant right mismatches for any finite
collection of matches.

Put $X=\lambda^E-\sigma\lambda^{E-p}$ and $R=X/K$.
Then $K=CX+O(1)$ on the common cut. We show that maximal
matches with equal $R$ have identical outer intervals and
a common signed period.

### Recovering the end and start

The distinct exponents give
$v_2(R)=-kE-v_2(K)$, with $v_2(2)=1$. If $E<L$, maximality
and distinct residues give $Q\nmid d_n$. The recurrence
with $P,D'$ odd gives $v_2(K)=v_2(d_n)<k$. At $E=L$ use
only $v_2(K)\ge0$. Consequently
$$
             E=\min(L,\lfloor -v_2(R)/k\rfloor).
$$

For $t\le E$ put $Y_t=S_t-\lambda^t/R$. The subtracted
term has valuation $k(E-t)+v_2(K)$ at two. Thus $Y_t$ has
odd denominator and for $t<E$ satisfies
$$
       P Y_t\equiv D'z_t\pmod Q,\qquad
       Y_{t+1}=(P Y_t-D'z_t)/Q .
$$
Reduction uses the inverse of the odd denominator. The
symbol and next state are unique whenever defined. For
a binary alphabet reflection about $\Delta/2$ preserves
the rule by reflecting both state and symbol. An admissible
state cannot be fixed by reflection, which would allow
both symbols.

The equality $B_0=(\lambda^b-\sigma\lambda^a)/R$ gives
$Y_{a+p}=f_\sigma(Y_a)$. The segment of $p$ steps can
therefore continue periodically, reflecting alternate
copies for sign $-1$. Its period divides $2p$ and it
agrees with the given shifted states through $E$ and
symbols through $E-1$ by uniqueness. For a second match
with the same ratio the two continuations agree from
$Y_E$ forward. Their two-sided periodic extensions agree
everywhere by translating forward by a common multiple
of the periods. If one start were later, its signed
period would hold one symbol to its left in the earlier
continuation. Both compared symbols there lie in the
given word, contradicting maximality.

### Recovering the lags

For a common ratio take the least $q\ge1$ with
$Y_{a+q}=f_\tau(Y_a)$ for an allowed sign $\tau$.
Such a $q$ exists by any one lag and the sign is unique.
The signed relation propagates by the rule. Writing
$p=lq+r$ with $0\le r<q$ gives
$Y_{a+p}=f_{\tau^l}(Y_{a+r})$. Minimality forces $r=0$,
then $\sigma=\tau^l$. Conversely every pair wholly within
the interval with lag $lq$ matches with sign $\tau^l$.

If (2) fails by a fixed fraction of $N$, all exponents
in both $X_i$ are between $n_i$ and $O(N)$, and
$$
   \max_i |K_i|\ll x\lambda^{\max E_i}
                 \le P^{(1-\varepsilon)N}
$$
after reducing the positive saving to absorb constants.
The coefficients and approximation errors are bounded.
By (1) the ratios agree, contradicting different outer
intervals. When $x$ is fixed and $b_i\le B n_i$ with
$n_1\le n_2$, (2) gives
$(B+1)n_2\ge\rho(n_1+n_2)-o(n_1+n_2)$.
Division by $n_2$ gives the stated gap.

## 3. The common pattern in (3)

Extend any two eligible matches maximally at their lags
and signs. Their later starts can only decrease. Order
the extended widths $n\le u\le v$. Then
$$
 \max E_i\le\gamma n+v
      \le \max(1,(\gamma+1)/2)(u+v).
$$
For $\gamma\ge1$ use $n\le u\le(u+v)/2$ on the excess
$(\gamma-1)n$. The coefficient is strictly less than
$\rho$. As $\log x=o(n)$, (1) forces equal ratios just
as in §2. Any sequence of exceptions would violate (1),
so this holds simultaneously for all eligible pairs
at large $n$. A single match also supplies a signed
period by §2. The necessity in (3) now follows by
including every match in the comparison. Sufficiency
follows from the propagated signed relation. The later
starts run from $a+q$ to $\min(\lfloor\gamma n\rfloor,E-n)$.

For $P=9,Q=8$, the integer inequalities
$8^{37}>9^{35}$, $9^{18}>8^{19}$ and $8^{1026}>9^{971}$
give $36<2\beta+1$, $\beta<18$ and
$\rho/(18-\beta)>54$. For $P=243,Q=128$,
$128^{17}>243^{15}$, $243^8>128^9$ and
$128^{171}>243^{151}$ give $16<2\beta+1$, $\beta<8$
and $\rho/(8-\beta)>19$.

For sharpness take $h\ge2$, $1\le u<8^h$ with
$9^hu\equiv1\bmod 8^h$, and $M_0=8^h u$. The first $h$
digits are zero and $M_h=9^hu$. Apply the recurrence
to $M_t-1$ to see that the next $h$ digits are one.
On this cut the two constant runs give maximal ordinary
lag-one matches of width $h-1$. Since
$\log_\lambda M_0+2h<2\rho h$, no larger coefficient
of $N=2h-2$ in (2) works uniformly.

## 4. Separate endpoint tests

We construct (4) without the Subspace Theorem. Start
with 000. For $k=1,2,\ldots$ concatenate 11111 followed
by the binary expansion of $k$ with each 0 replaced by
010 and each 1 by 0110. Encode this concatenation by
$1\mapsto10$, $0\mapsto01$, leaving the initial 000
outside the encoding.

Set $L_0=3$ and $L_i=64\lceil\log_2(i+2)\rceil$ for
$i\ge1$. The encoded tail begins with 1 and contains
neither 000 nor 111. Thus no later equal or flipped
copy of the first three digits occurs. For $i\ge1$ the
next record starting at or after $i$ has index at most
$i+1$. The preceding record, this record and the next
delimiter need at most $30+16\lceil\log_2(i+2)\rceil$
bits, with room also for the initial partial prefix if
$i=1,2$. So $L_i$ bits include a full delimiter, payload
and next delimiter. The transition from delimiter to
payload gives equal adjacent bits across an encoded
pair boundary. This fixes alignment in any later copy,
even under complementation. Decoding a flip would give
five zeros, impossible. Five ones occur only at delimiters
and the lengths of the runs of ones in the payload recover
the record index. Thus a match at $a<b$ has $n<L_a$.

For a word $v$ of length $d$ let
$W(v)=\sum_{j<d}8^j9^{d-1-j}v_j$. The future residue
$9^{-d}W(v)\bmod8^d$ and past residue
$-8^{-d}W(v)\bmod9^d$ are the states at entrance and
exit of the formal recurrence $8^d M'=9^d M-W(v)$
modulo the respective powers. Each encoding is injective
by stripping the nearest digit modulo 8 or 9 and iterating.
Each commutes with complement since the all-one word
has $W=9^d-8^d$.

Set $M_0=512$, encoding the first three digits. Starting
at $b=1$ use successive blocks of length
$\ell=\lceil\log_2(b+2)\rceil$, advancing $b$ by $\ell$.
At $b$ prescribe the future residue to depth
$H=L_{b+\ell}+\ell$ and the past residue to depth
$\min(b,H)$ using the constructed digits. Also impose
$8M_b\equiv9M_{b-1}-e_{b-1}\bmod F_b$, where $F_b$ is
the largest factorial at most $b$ stripped of its factors
of two and three. The moduli are pairwise coprime.
Choose the least solution greater than $M_{b-1}$ and
at least $512\lambda^b+b$, with $\lambda=9/8$. Use the
exact recurrence inside the block. Each exact step
consumes one future digit and adds one past digit.
Thus every $i$ has future precision $L_i$ and past
precision $\min(i,L_i)$. The constructed states increase
strictly and have the prescribed residues modulo 8.

For $n\le L_a$ the future test follows by injectivity.
For larger $n$ even a congruence would force a match of
length $L_a$. For the past test put $i=a+n$. If $n\le L_i$
use injectivity. Otherwise a congruence would match the
last $L_i$ digits, impossible since $L_{i-L_i}\le L_i$.
This proves both equivalences.

Only block boundaries can have defects, and the lengths
diverge. For fixed $d$ the adjacent future residues at
depths $d+1,d$ eventually force the recurrence modulo
$8^{d+1}$, and the past residues at depths $d,d+1$ force
it modulo $9^{d+1}$ by the same word formula. The factorial
condition supplies every fixed factor prime to six eventually.

The combined modulus is polynomial in $b$ since $H=O(\log b)$
and $F_b\le b$. The numbers $z_i=M_i\lambda^{-i}$ are
nonincreasing inside each block and at its start satisfy
$$
 512\le z_b\le\max(512,\lambda^{-1}z_{b-1})
            +O((b+2)^{c_0}\lambda^{-b})
$$
for a fixed $c_0$. The errors are summable, hence the
sequence is bounded. Its upper limit $Z$ is attained
as a limsup along starts, so $512\le Z\le\max(512,Z/\lambda)$.
Eventually $M_{b-1}<512\lambda^b$. The excess at a reset
is then between $b$ and a polynomial in $b$. Propagation
over $\ell$ steps multiplies it by at most $\lambda^\ell$,
also polynomial, with a bounded backward digit correction.
This gives the required polynomial error. An exact tail
would instead give $0\le M_i-512\lambda^i\le1$ there by
summing backwards to infinity, contradicting the resets.

Finally, if at one fixed width $m\ge1$ all equal words
satisfied exact transport
$8^m(M_{b+m}-M_{a+m})=9^m(M_b-M_a)$, then
$$
 \begin{aligned}
 G_i&=8^m M_{i+m}-9^m M_i+W(e_i\ldots e_{i+m-1})\\
    &=\sum_{j<m}8^j9^{m-1-j}D_{i+j}
 \end{aligned}
$$
would depend only on the word. Its finitely many values
tend to zero modulo every power of two, so it eventually
vanishes. Then $8G_{i+1}-9G_i=8^mD_{i+m}-9^mD_i$ forces
$8^{lm}\mid D_i$ on the tail for every $l$, a contradiction.
The example concerns only the two individual congruences.
