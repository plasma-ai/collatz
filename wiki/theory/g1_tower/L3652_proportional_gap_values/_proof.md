---
name: theory/g1_tower/L3652_proportional_gap_values/_proof
desc: A periodic dyadic kernel certifies first-packet cancellation and all rectangular minor values.
tags: []
sources: []
created: 2026-10-26T23:01:58Z
updated: 2026-10-26T23:01:58Z
---

# theory/g1_tower/L3652_proportional_gap_values/_proof

***

## Tail costs and the first packet

Use the ordered nodes $\beta_0,\alpha_1,\beta_1,\alpha_2,\ldots$
from L3650. For node number $r\ge0$, put $k=\lfloor(r+1)/2\rfloor$.
Its row-$i$ weight has odd factor $a^{-h(i,r)}$ and dyadic exponent

$$
h(i,r)=S_{i+k+\boldsymbol1_{2\mid r}}-S_i,\qquad
e(i,r)=G_{i+k}-G_i+h(i,r).
$$

Signs are column units. The successive row differences are
$k+g_{i+k}-g_i$ for $\alpha_k$ and
$k+1+g_{i+k}-g_i$ for $\beta_k$. They are nondecreasing along
the ordered nodes. Thus the reverse assignment minimizes the weight
cost, with ties allowed. For $n=2m=20b$ the first packet has minimum

$$
\begin{aligned}
W_n&=\sum_{r=m}^{2m-1}R_r-\sum_{r=0}^{m-1}R_r
       +\sum_{r=m}^{2m-1}(10+r)\\
   &=(13/80)n^3+(279/80)n^2+(19/4)n.
\end{aligned}
$$

The polynomial formula follows by summing the ten residue classes;
for $10\mid N$ one has
$\sum_{r<N}R_r=(13/60)N^3+(249/40)N^2-(373/60)N$.

The first middle determinant is not an assignment-uniqueness argument.
For example it vanishes at $n=2,3$, because the first two weight
columns have constant ratio $16$. At $20\mid n$ the exact
cancellation is supplied by the following kernel lemma.

## Periodic kernel and its finite induction certificate

For integer indices define $l_i=\lfloor i/2\rfloor$, $s_i=i\bmod2$,

$$
\begin{aligned}
u_0&=0,& u_i-u_{i-1}&=g_{\lfloor i/2\rfloor-1}-\lfloor i/2\rfloor,\\
v_j&=G_{l_j}-jl_j-u_j,&
E_{ij}&=G_{i-\lceil j/2\rceil}-il_j-u_i-v_j,\\
H_{ij}&=2^{E_{ij}}a^{-(l_i-l_j)^2-s_i(l_i-l_j)}.
\end{aligned}
$$

Here $u_i$ is an auxiliary clock, not an affine bank shift. Summing its
increments gives

$$
u_{i+20}-u_i=-7i-1,\qquad
u_{20c+s}=u_s-70c^2+(69-7s)c\quad(0\le s<20).
$$

Substitution proves the identities

$$
E_{i+20,j+20}=E_{ij},\qquad
E_{i,j+20}-E_{ij}=13(j-i)+127-7(j\bmod2).
$$

For $0\le i<20$ and $-25\le j-i\le25$, the evidence checks
$E_{ij}\ge0$ and $E_{ij}\ge8$ if $|i-j|>5$.
The second identity increases outwards on both sides beyond this box,
so these inequalities hold for all indices. The odd factor is also
periodic under simultaneous translation by twenty. Modulo $256$,
the infinite matrix therefore has band width five and depends only
on the odd residue of $a$ modulo $256$.

The following finite algorithm acts on precision classes: row $i$
is known modulo $2^{p_i}$, initially with $p_i=8$. In each row choose
the remaining entry of least valuation $v<p_i$, breaking ties by
the first column. Swap that column into pivot position. Divide the
row by $2^v$, then divide by its odd pivot. This extracts exactly
$v$ from the determinant, and leaves precision $p_i-v$ in that row.
Subtracting $c$ times it from row $r$ retains precision

$$\min\{p_r,p_i-v+v_2(c)\}.$$

A represented zero $c$ is divisible by $2^{p_r}$ and does not lower
the precision. Every step is valid for every dyadic lift of the
represented rows; it is not a determinant computation at insufficient
fixed precision.

At a cut after twenty rows the complete boundary state consists of
remaining column labels relative to the cut, row precision deficits,
and every residue change relative to the original periodic matrix.
For **each of all 128 odd classes modulo 256**, the evidence checks:

| Finite transition | Exact extracted valuation |
| --- | ---: |
| First twenty rows with further columns present | 8 |
| Twenty rows starting at the resulting state $S_a$ | 10 |
| Last twenty rows starting at $S_a$ | 12 |
| A single twenty-square section | 10 |

The first transition has one displaced label: position $0$ has
label $-3$, and all other positions keep their labels. Only row $0$
has a precision deficit, equal to two. Changes are confined to rows
$0,\ldots,4$ and columns $0,\ldots,3$. The middle transition
returns **the identical state $S_a$, including all residues**.

These transitions use a forty-square window. No chosen pivot position
exceeds $24$, no affected row exceeds $29$, and all retained precisions
are at least four. Processed rows have zero represented entries in
positions $25$ and beyond. With the band bound this accounts for the
entire infinite matrix: distant rows have zero pivot-column residues
and distant columns have zero processed-row residues. Their possible
higher bits are covered by the precision rule. Thus the finite check
certifies an indefinitely repeatable boundary transition, not a
pattern fitted to finitely many sizes.

For $b\ge2$ it follows that

$$v_2(\det H_{20b})=8+(b-2)10+12=10b.$$

The fourth check handles $b=1$. No full Smith-form assertion is used.
The executable certificate contains all formulas and exhausts the
residue classes without external inputs. Separate direct determinant
checks of arbitrary integral lifts exercise the precision calculation.

## Link back to the tail determinant

Reverse the first $n$ node columns. Column $j$ is
$\alpha_{m-l_j}$ for even $j$ and $\beta_{m-l_j-1}$ for odd $j$.
Its dyadic exponent is

$$G_{i+m-\lceil j/2\rceil}-G_i+S_{i+m-l_j}-S_i.$$

Subtract the row exponent $i(m+3b)-G_i+u_i$ and column exponent
$G_m-3b\lceil j/2\rceil+S_{m-l_j}+v_j$. The remainder is $E_{ij}$.
The removed exponents sum to $W_n$, since $E$ is nonnegative with
zero diagonal. The odd factor has nonseparable part $a^{il_j}$.
The odd factor defining $H$ has the same nonseparable part; the
quotient is a product of row and column units. Hence the first middle
determinant has exact valuation $W_n+n/2$.

For any increasing $J$, strict rearrangement gives a unique least
term in the node alternant, with valuation
$\sum_{r<n}\theta_rj_{n-1-r}$. The componentwise smallest alternative
node packet replaces $\alpha_m$ by $\beta_m$. Its minimum middle
cost rises by $m+10$, and its alternant cost rises by $10j_0$.
All other ordered packets are componentwise at least this one.
Thus every later packet has valuation at least $m+10+10j_0$ above
the first packet's minimum, whereas its internal cancellation costs
only $m$. The gap is at least ten. Dyadic convergence permits
Cauchy--Binet and proves nonvanishing with the stated exact value
before denominator clearing.

## Primitive normalization

The coefficients of every entry $y_t(M)$ have valuation at least
$10-R_t$. Its leading coefficient is $2^{10}a^{S_t}2^{-R_t}$.
The bilinear clock identity shows that the diagonal assignment
maximizes $\sum_iR_{i+10j_{\sigma(i)}}$ uniquely, since the coupled
term is $13ij$. Consequently $2^{E_J}$ clears the whole polynomial
and makes its leading coefficient odd. Its degree is $n$ and there
is no even content. Full primitive division removes only odd content,
which does not change its dyadic value. Adding $E_J$ gives

$$v_2(P_J(\rho))=E_J+W_n+\sum_{r<n}\theta_rj_{n-1-r}+n/2.$$

This proves the claim for all stated $J$, signs, and odd multipliers.
The proof does not compare ordinary coefficient norms. The constant
depth cyclic controls of L3650 do not meet its hypotheses.

**Verification record.** Author-recorded proof and executable finite
certificate. The reduction from the infinite kernel to its boundary
states and its connection to the original bank remain unreviewed
mathematical bridges; successful execution awards no higher tier.
