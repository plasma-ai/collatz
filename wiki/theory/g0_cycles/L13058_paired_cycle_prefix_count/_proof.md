---
name: theory/g0_cycles/L13058_paired_cycle_prefix_count/_proof
desc: "Integer prefix separation, an exact finite-to-uniform band count, and certified continued-fraction height bounds."
tags: []
sources: []
created: 2026-10-30T07:50:19Z
updated: 2026-10-30T07:50:19Z
---

# theory/g0_cycles/L13058_paired_cycle_prefix_count/_proof

This is the author-recorded proof of [L13058](_index.md).

## Exact cylinders and distinct cycle states

At complete block boundaries write $x=18z+1$. Labels $i=0,1,2$
denote $1^i22$. Their exact integer maps are

$$F_0(z)=\frac{9z}{16},\qquad
F_1(z)=\frac{27z+1}{32},\qquad
F_2(z)=\frac{81z+5}{64}.$$

Their domains are respectively $z=0\pmod {16}$,
$z=13\pmod {32}$, and $z=11\pmod {64}$.
For a word $w$ of mass $A$ and row count $K$, write

$$F_w(z)=\frac{3^Kz+\tau_w}{2^A}.$$

Its exact admissible set is one class modulo $2^A$. Indeed, adjoining
a block of mass $a$ with domain class $c$ gives

$$3^Kz+\tau_w\equiv 2^A c\pmod {2^{A+a}},$$

which specifies exactly one class since $3^K$ is odd. Induction
also shows that each such input realizes every intermediate native block.

Choose the primitive period. Its $B$ block states are distinct.
The block parsing is unique cyclically when there is an exponent one;
an all-two positive cycle is the base. Thus the primitive paired period
has the primitive odd-row length to which L12550 applies.

Let $\Delta=z_{\max}-z_{\min}>0$ and choose the least integer $L$
with $2^L>\Delta$. Take the shortest prefix of mass at least $L$
from each cyclic shift. Its mass lies between $L$ and $L+5$.
Two identical prefixes force their initial states to be congruent modulo
at least $2^L$, hence equal. Therefore these $B$ stopping prefixes
are distinct.

## An unrestricted range bound

Put $\beta=5/4$ and $d=\log\beta/\log2=1/p$. The sum of the
three branch weights is

$$\beta^{-4}+\beta^{-5}+\beta^{-6}=\frac{15616}{15625}<1.$$

For the prefix-free stopping tree at mass $L$, the sum of the weights
$\beta^{-A(w)}$ is at most one. Each stopping word has mass at most
$L+5$, so their number is at most $\beta^{L+5}$.
Consequently

$$B\le\beta^{L+5}\le\beta^5(2\Delta)^d,$$

where minimality of $L$ gives $2^L\le2\Delta$. Raising to $p$
gives the claimed bound

$$\Delta\ge\frac{B^p}{64}.\tag{1}$$

In particular $M-m\ge18\Delta$. This argument has no
irrationality-measure input and uses integrality only at the distinct-prefix
step. It does not provide an upper bound for $M/m$.

## Height inputs at their stated standing

Set $u=(x+1)/2$ and $\mu=(m+1)/2$. Each complete block sends

$$u\longmapsto \lambda_i u+7/16,
\qquad \lambda_i=(9/16)(3/2)^i.$$

With $\varepsilon=A\log2-K\log3$, the cycle product gives

$$0<\varepsilon
=\sum_j\log\left(1+\frac{7}{16\lambda_j u_j}\right)
<\frac{7B}{9\mu},
\qquad m<\frac{14B}{9\varepsilon}.\tag{2}$$

L328's qualified measure gives
$\varepsilon>\log2/(360K^{133/10})$. Since $B\le K/2$ and
$\log2>6931/10000$, this yields $m<404K^{143/10}$, and hence
$m<256K^{15}$ for $K\ge2$.
L12550 gives $K\ge8192$ and therefore $B\ge2048$.
The exact native minimum check retained with L13057 rejects every possible
minimum $m=199\pmod {1152}$ up to $548000000$, by grammar exit or
descent below the start. Thus

$$m>548000000>2^{29}.\tag{3}$$

The evidence reruns that minimum check. Its conclusion is valid for every
paired cycle, even though L13057 uses it only for a narrower band.

## Reducing the band to a uniform counting problem

Assume for contradiction that $M/m\le R=14/5$.
The two exponent-two rows preceding any block boundary imply

$$\mu\le u_j\le\frac{9Rm+23}{32}.$$

For the first $t$ blocks put $P_t=\prod_{j<t}\lambda_j$.
The exact identity

$$P_t=\frac{u_t}{u_0}\prod_{h=1}^t
       \left(1-\frac{7}{16u_h}\right)\tag{4}$$

shows that, through $n$ blocks, the maximum/minimum ratio of the
homogeneous prefixes is at most

$$\frac{9Rm+23}{16(m+1)}
  \left(1-\frac{7n}{8(m+1)}\right)^{-1}.\tag{5}$$

Here the factor in parentheses is positive in the application below;
the estimate follows by applying the elementary product lower bound to
the subword between any two prefixes.

Our stopping word has $n\le(L+5)/4$. Write $2^j\le m<2^{j+1}$;
then $j\ge29$. Since $\Delta\le(R-1)m/18=m/10$, minimality of
$L$ gives $L\le j$. Consequently

$$\frac{7n}{8(m+1)}
\le\frac{7(j+5)}{32\,2^j}
\le\frac{238}{32\,2^{29}}
<\frac1{1000001}.$$

The middle expression decreases for $j\ge29$. Also $23<9R$, so
(5) is strictly less than the fixed rational band

$$H=\frac{63}{40}\frac{1000001}{1000000}.\tag{6}$$

Let $Q_H(s)$ count words whose homogeneous prefixes have range ratio
at most $H$, stopped at the first mass at least $s$. The distinct-prefix
argument proves $B\le Q_H(L)$.

## A finite count controls every larger mass

Every band word extends indefinitely while keeping the same band interval.
Normalize the interval to $[1,H]$. At a current value
$v\ge32/27$, choose label one, whose multiplier is $27/32$.
At $v<32/27$, choose label two, whose next value is below
$(81/64)(32/27)=3/2\le H$. Both choices stay in the interval.
These are symbolic extensions; no integer realization is asserted.

Therefore $Q_H(s)$ is nondecreasing. More generally, extend a word
stopped at mass $s$, and cut its extension into
$\lceil s/h\rceil$ consecutive pieces, each stopped at mass $h$.
Each piece is a band word, and their concatenation contains the original
word as its unique first prefix reaching $s$. This is an injection into
tuples of $h$-stopping words. Hence

$$Q_H(s)\le Q_H(h)^{\lceil s/h\rceil}.\tag{7}$$

The exact count gives

$$Q_H(264)=2032<2^{11}.\tag{8}$$

For completeness, the finite recurrence counts states
$(c,v)$, where each coordinate is an integer exponent pair $(b,i)$
representing $(9/16)^b(3/2)^i$: $c$ is current/minimum and $v$ is
maximum/minimum. Appending label $i$ adds $(1,i)$ to the current
pair, shifts the origin if a new minimum is attained, and updates the
maximum otherwise. Retain the transition exactly when the new range
is at most (6). All comparisons are between integer powers of two and
three after clearing denominators. A transition from mass $a$ to mass
$a'$ contributes its multiplicity to each stopping mass
$a<s\le a'$. This gives every stopping word exactly once.
The evidence also compares small stopping counts to an explicit rational
word enumeration, with no merged states.

For $2^b\le B<2^{b+1}$, where $b\ge11$, (2) and L328 give

$$\Delta<m/10<\frac{256(4B)^{15}}{10}
<2^{15b+50},\qquad L\le15b+50.\tag{9}$$

For $11\le b\le34$, the recurrence verifies
$Q_H(15b+50)<2^b$. These are the 24 consecutive dyadic ranges,
not just checks at isolated periods. The first and last counts are
$Q_H(215)=800<2048$ and $Q_H(560)=430080<2^{34}$.

For every $b\ge35$, (7)--(8) yield

$$\log_2 Q_H(15b+50)
\le11\left\lceil\frac{15b+50}{264}\right\rceil
\le\frac{165b+3454}{264}<b,$$

since $99b>3454$. In every case,
$B\le Q_H(L)\le Q_H(15b+50)<2^b\le B$, a contradiction.
Thus $M/m>14/5$ for all periods.

## Certified finite-range tallness

Let $\alpha=\log_2 3$. For $q_n\le K<q_{n+1}$, the
best-approximation property of continued fractions gives, for any integer
$A$,

$$|K\alpha-A|\ge|q_n\alpha-p_n|
>\frac1{q_n+q_{n+1}}
\ge\frac1{(a_{n+1}+2)K}.$$

The strict lower bound follows directly by writing the complete quotient
after $a_n$ as $a_{n+1}+t$, with $0<t<1$; the usual
second-kind best-approximation property applies before $q_{n+1}$.
Together with (2), $K\le4B$, and $\log2>56/81$, this gives

$$m<9(a_{n+1}+2)B^2.\tag{10}$$

The evidence certifies $a_0,\ldots,a_{2999}$ by integer intervals,
and finds $\max_{1\le j\le2999}a_j=4878$.
It uses

$$\log\frac{b+1}{b-1}
=2\sum_{j\ge0}\frac1{(2j+1)b^{2j+1}},\qquad b=2,3.$$

Scale by $2^{12288}$, floor each summand, and bound both the accumulated
rounding error and the geometric tail. The resulting strict intervals for
$\log3$ and $\log2$ enclose their ratio. At each continued-fraction
step the lower and upper endpoints have the same integer part;
reciprocation reverses the endpoints. All 3000 steps certify, and
$q_{2999}$ has 5090 binary digits. Agreement of floating approximations
is not used.

Finally $M-m\ge18\Delta$, (1), and (10) imply

$$\frac Mm>1+
\frac{B^{p-2}}{32(a_{n+1}+2)}.\tag{11}$$

This bound becomes stronger with $B$ within the certified range. Beyond
$q_{2999}$, (1) still holds, while (10)--(11) have no certified uniform
bound for the next partial quotient. The all-period band exclusion does
not depend on that finite continued-fraction computation.

## Controls and the remaining gap

The eight native signed and multiplier-five cycles are recomputed using
their own recurrences. Only the positive base belongs to the cyclic paired
grammar used here; the base is excluded from the statement. The
positive rational cycle retained with L13057 also survives. Congruence
of rational states with odd denominator does not imply equality from an
interval shorter than $2^L$; after clearing a denominator $D$, the
separation condition would require $2^L>D\Delta$.

No estimate here prices the minimum of an arbitrary returning excursion
in terms of its peak, or proves uniform first-contraction descent. The
remaining wide ordinary cycles require that additional arithmetic step.
