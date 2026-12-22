---
name: theory/models_computation/L14001_small_universal_maps/derivation/shared_row
title: Three exceptional returns through one row modulo 22
desc: |
  Three subtraction loops can pass zero. Row 11 recovers the right
  control in each case. The two rows for halving also close a cycle
  on every positive integer congruent to 235 modulo 242.
tags: []
sources: []
created: 2026-12-15T23:45:07Z
updated: 2026-12-15T23:45:07Z
---

# Three exceptional returns through one row modulo 22

***

Use the [[theory/models_computation/L14001_small_universal_maps/derivation/_index|pass words and addresses]]
for $D=22$. The map acts directly on positive integers. It divides
multiples of 22 by 22 and sends every other input to a strictly larger
multiple of 22. At a subtraction that passes zero the number of
divisions changes. All three such cases arrive at row 11, where their
different offsets determine the next control.

## Reading a letter

Recall that $S$ is the square of the product of the odd integers up to
$v$, $M=vS+51$, $d_i=M+i$ and $C\bmod d_i=j(i)$. Set $K=25^C$ and
$\delta=4S$. At a guard boundary $(a,b)=(30N+7,0)$.

Put $Z=19^a31^b$. At address $i$ enter with working value $X=KZ3^{d_i}$ and
scratch counter $Y=0$. Put

$$
\begin{aligned}
 A_0&=31^2\,3^M K, & B_0&=19\cdot3^M K, & \tau&=589\cdot3^\delta,\\
 P&=31^3\,3^{M+\delta}K, & Q&=19^2\,3^{M+\delta}K.
\end{aligned}
$$

Thus $\tau A_0=19P$ and $\tau B_0=31Q$.

**Reload.** Exchange all factors of 3 for 16 one at a time. At least one
factor of 25 remains whenever this operation is called. If $75\mid X$, replace
$X$ by $400(X/75)$. When all threes are gone, $X\equiv25\pmod{75}$ since all
of $19,31,16,25$ are $1\bmod3$. Keep this value unchanged and start
consumption.

**Consume.** Divide by $400=16\cdot25$, then multiply by 3. Whenever a factor
of 25 remains, continue if the result is even and reload if it is odd. Every
consumption uses one factor of 25. The exponents of 3 and 16 always sum to
$d_i$, and exactly $d_i$ consumptions exhaust a full supply of factors of 16.
Thus the $C$ consumptions end with exactly $C\bmod d_i=j(i)$ factors of 3 when
this remainder is positive. When it is zero they end with $d_i$ factors of 3,
before another reload.

For $j=j(i)>0$ the final result is

$$
 X=Z16^{d_i-j}3^j.
$$

It is even. Since $19\equiv-1$ and $31,16\equiv1$ modulo 5, its residue modulo
5 is $(-1)^{a+j/2}$. The address choice gives $X\equiv4\pmod{10}$ for A and
$6\pmod{10}$ for B. While factors of 25 remain the only possible residues are
0 and 5.

**Execute.** A divides $X$ by 19, multiplying the quotient by $A_0$ on
success. B divides by 31 and multiplies by $B_0$ on success. When the tested
counter is zero the remainders are respectively 1 and 18. Indeed, $i,j$ are
multiples of 90, $M\equiv51\pmod{45}$, and $16^{45}\equiv3^{90}\equiv1$ modulo
either prime. Here $S$ is divisible by 45 and all address indices are even.
The failed A has $a=0$, $b\equiv2\bmod30$, and the failed B has
$b=0$, $a\equiv5\bmod30$. Since $31^6\equiv1\pmod{19}$ we obtain

$$
16^{51}31^2\equiv1\pmod{19},\qquad
16^{51}19^5\equiv18\pmod{31}.
$$

On failure return $PX$ or $QX$, respectively. Strip all factors of 2 by
halving. The result in every case is $K19^{a'}31^{b'}3^{M+i'}$, precisely the
new data with $i'=j$ on success or $i'=j+\delta$ on failure. Each halving
starts with a multiple of $2K$ because $K$ is odd.

**Stop.** When $j=0$ the result after consumption is instead the odd value
$X=19^{30N'+7}3^{d_i}$ with final register $N'$. We have $d_i\equiv1\pmod{20}$
since $M+i\equiv1\pmod4$ and $M+i\equiv1\pmod5$. As
$19^{30}\equiv3^{20}\equiv1\pmod{110}$ this gives $X\equiv17\pmod{110}$. The
last part of the proof identifies the cycle.

## The map

Use $\eta=233$ and put

$$
 L=110P+5,\quad J=1000L,\quad G=2^L\eta^5,\quad N_*=145\cdot22^{10}.
$$

In particular $P\equiv5\pmod{10}$ and $L-P\equiv0\pmod{10}$. Encode the
control $s$ and the two counters by

$$
 R_s(X,Y,t)=k_s2^X11^Y\eta^t+o_s.
$$

Here $t$ is a new variable, the exponent of the auxiliary factor $\eta$, and
the label C is distinct from the constant $C$ in $K=25^C$.

| $s$ | $k_s$ | $o_s$ |
|---|---|---|
| H | $11^{-422}$ | $-4$ |
| A | $11^{-A_0}$ | $-2$ |
| B | $1$ | $-3$ |
| F | $11$ | $-1$ |
| D | $11$ | $4-33\cdot2^{18}\eta^5$ |
| C | $2^{L-35}$ | $145-4\cdot2^{40}11^{22}G$ |
| E | $2^L$ | $N_*-3\cdot2^{18}G$ |
| U | $2^{L-P}$ | $N_*-2\cdot2^{18}G$ |

**Direct evaluation.** Given $z>0$ use $r=z\bmod22$. Row 0 divides by 22. For
every other row, use the columns of [the coefficient table](../evidence/assets/table22.csv) to return

$$
 f(z)=2^{a_r}11^{b_r}\eta^{c_r}(z-o_s)+22^{m_r}o_{s'}.
$$

The table writes A0, B0 and T for $A_0,B_0,\tau$. Its columns `s,t` name
$s,s'$ respectively. Row 11 uses $o_{\text{0}}=0$ and $o_{\text{Nstar}}=N_*$.
Juxtaposition denotes multiplication, so for example `100L+3B0` means
$100L+3B_0$. The residue alone specifies the affine rule.

Equivalently, row 11 returns

$$
22^{18}(G\,11^{-18}z+N_*).
$$

For the other twenty nonzero rows, the following table gives $s,s',u,w,c$ in
the formula

$$
 f(z)=22^m\left(\frac{k_{s'}}{k_s}2^u11^w\eta^c(z-o_s)+o_{s'}\right).
$$

Use $m=1$ on row 15, $m=L$ on row 12 and $m=100L$ elsewhere in this table.

| $r$ | $s\to s'$ | $u$ | $w$ | $c$ |
|---|---|---|---|---|
| 1 | C to H | $-225$ | $1200$ | $J+5$ |
| 2 | E to E | $1$ | $-1$ | $J$ |
| 3 | C to F | $0$ | $0$ | $J$ |
| 4 | D to D | $-2K$ | $K$ | $J$ |
| 5 | C to B | $-111$ | $3B_0$ | $J+3$ |
| 6 | U to D | $0$ | $0$ | $J$ |
| 7 | H to E | $0$ | $0$ | $J$ |
| 8 | B to U | $18Q$ | $0$ | $J+5$ |
| 9 | A to E | $0$ | $0$ | $J+5$ |
| 10 | F to C | $0$ | $0$ | $J$ |
| 12 | E to D | $0$ | $0$ | $0$ |
| 13 | C to C | $3$ | $-16$ | $J+6$ |
| 14 | E to H | $-225$ | $1200$ | $J+5$ |
| 15 | D to E | $0$ | $0$ | $0$ |
| 16 | U to U | $\tau$ | $-1$ | $J$ |
| 17 | C to A | $-57$ | $3A_0$ | $J+7$ |
| 18 | H to H | $-75$ | $400$ | $J+5$ |
| 19 | B to B | $-31$ | $B_0$ | $J$ |
| 20 | A to A | $-19$ | $A_0$ | $J$ |
| 21 | F to F | $-400$ | $16$ | $J$ |

### Every row is valid on its full residue class

All eight offsets lie strictly between $-2^{2L}$ and 0 by the formulas above,
since $L>1200$. For a row with $m=100L$ write its slope before multiplication
by $22^m$ as $2^p11^q\eta^c$. We have $|p|,|q|<10L$ by inspection, using
$K,A_0,B_0,\tau,Q\le P<L/110$. Thus the overall slope is a positive integer
divisible by 22. Even before padding, the slope exceeds $2^{2L}$ since
$c\ge1000L$ and $22<2^5$. As $z-o_s\ge z+1$, the offset at the destination
cannot prevent strict increase. Row 11 has slope $2^{L+18}\eta^5$, sends
multiples of 11 to multiples of 22 and strictly increases them.

For rows 15 and 12 respectively, divide their outputs by $22$ and $22^L$ to
obtain two inverse affine maps

$$
 V(z)=\frac{2^L}{11}(z-\theta),\qquad
 V^{-1}(z)=\frac{11}{2^L}z+\theta,\qquad
 \theta=o_D-\frac{11o_E}{2^L}=4-\frac{11N_*}{2^L}\in(3,4).
$$

The actual rows have integer coefficients and slopes $2^{L+1}$ and $11^{L+1}$.
They increase their least positive inputs 15 and 12, hence their entire
classes. In row 15, $z-o_D$ is a multiple of 11. In row 12, $z-o_E$ is even.
The factored formula now gives divisibility of the actual outputs by 22. This
proves totality and strict increase on all 21 nonzero rows.

## Proof of the simulation

On an ordinary transition, substitution gives

$$
 f(R_s(X,Y,t))=22^m R_{s'}(X+u,Y+w,t+c).
$$

If the next encoded state is an integer of nonzero residue, exactly $m$
divisions recover it. We check these residues and the three exceptions below.
The seed and every image are positive. The intermediate integers
obtained by exact division are therefore positive as well.

### Entry and tests

H, A and B perform repeated subtraction. To keep the net power of 11 positive,
every entry to one of them already performs the first three subtractions. For
B, first subtract another 18 from the dividend, without adding anything to
$Y$. Thus the entry changes to $(X,Y)$ are $(-225,1200)$, $(-57,3A_0)$ and
$(-111,3B_0)$ respectively. These changes are safe. At each H entry the
dividend has at least one factor of 25 and $d_i$ factors of 3 or 16 in total,
even during a reload. For A and B at least $M-j\ge51$ factors of 16 remain.
Use the starting integer

$$
 \boxed{\quad z_0(N)=2^{X_0-225}11^{778}\eta^{J+5}-4,\qquad
 X_0=K19^{30N+7}3^{M+2S}.\quad}
$$

This equals $R_H(X_0-225,1200,J+5)$ and is positive.
At later guard boundaries the same expression uses the new $N$,
the current address and a marker exponent at least $J+5$.
Hence the clock gives an unbounded subsequence on any infinite run.

For H, A, B, F and D the net power of 11 is always positive. Consequently
their continuing residues for $X>0$ are just $o_s\bmod22$. Their exit residues
for $X=0$ are $o_s+11\bmod22$. In order these pairs are
$(18,7),(20,9),(19,8),(21,10),(4,15)$.

For C, E and U the scale contains a factor of 2. At $Y>0$ they use
$o_s\bmod22$, namely $13,2,16$ respectively. At $Y=0$ the residue is
$o_s+k_s2^{X+t}\bmod22$, since $\eta\equiv2\pmod{11}$ and both terms being
compared are even. Here the exponent $X+t$ matters only modulo 10.

The marker conditions below are modulo 10.

| Control | $t$ |
|---|---|
| H | $5-X$ |
| C | $2X$ |
| A, B | $5$ |
| D, F, U | $0$ |
| E | $5$ after H, $0$ otherwise |

Initially $X_0\equiv5\pmod{10}$, so the H condition holds after the three
subtractions. Row 18 preserves it by adding 5 to $t$ modulo 10 as it subtracts
75 from $X$. Row 13 preserves the C condition by adding 6 to $t$ for every 3
added to $X$. Other continuing steps preserve the required marker directly.

### Subtractions that pass zero

For H at input $75q$ or A at input $19q$ the loop stops at zero. For B the
initial shift means the loop stops at zero for input $31q+18$. The other three
cases take a final step from $X=25,1,13$ respectively. In the affine identity
the new exponent of 2 is then negative, say $-d$. This is just a calculation
of the scalar output, which still includes $22^{100L}$. After $100L-d$
divisions the following integers remain. Here $t$ includes the last continuing
step's marker increment.

| Input before the entry changes | Formal $X$ | $Y$ | Integer at the first nonzero residue |
|---|---|---|---|
| H, $75q+25$ | $-50$ | $400(q+1)$ | $11^{28+400q}\eta^t+22^{50}o_H$ |
| A, $19q+1$ | $-18$ | $A_0(q+1)$ | $11^{18+A_0q}\eta^t+22^{18}o_A$ |
| B, $31q$ | $-18$ | $B_0q$ | $11^{18+B_0q}\eta^t+22^{18}o_B$ |

For instance, the first power of 11 comes from $-422+400(q+1)+50=28+400q$. The
displayed integers are odd multiples of 11, so each uses row 11. In all three
$t\equiv5\pmod{10}$. Substitution in row 11 gives, in the same order,

$$
\begin{aligned}
 &22^{28} R_C(25,400q,t+5),\\
 &22^{18} R_U(P,A_0q,t+5),\\
 &22^{18} R_E(0,B_0q,t+5).
\end{aligned}
$$

For example, dividing the first output by $22^{28}$ leaves
$2^{L-10}11^{400q}\eta^{t+5}$ together with
$N_*/22^{10}-4\cdot2^{40}11^{22}G=o_C$. This is why the power $28$ in the
first row matters. The three destination markers are zero modulo 10 as
required.

### Transfers and selection

* **C and F.** F subtracts 400 and accumulates 16 per subtraction until $X=0$.
  Its input is a multiple of 400. Row 10 starts C with $X=0$ and marker 0. C
  converts each 16 of $Y$ into 3 of $X$. Thus F followed by C consumes one
  factor of 25 and exchanges 16 for 3. After the exceptional H case, C instead
  restores $25+75q$, which is an even multiple of 25. At $Y=0$ the C exit
  depends on $3X\bmod10$. For $X\equiv0,5,4,6\pmod{10}$ the rows are
  $3,1,17,5$ respectively. They select F, H, A, B as required. The
  corresponding marker increments modulo 10 are $0,5,7,3$, giving markers
  $0,5,5,5$ after the entry changes. The remaining case, stop, is treated
  below.
* **E.** This control adds $Y$ to $X$ one unit at a time. A normal H exit
  sends $400q$ through E with marker 5, performing one exchange of 3 for 16. A
  normal A exit or the exceptional B exit sends $A_0q$ or $B_0q$ through E
  with marker 0. Each gives the positive branch of the intended letter. A D
  exit uses E with marker 0 as well. Thus at the end of E, $X$ is always a
  multiple of 5. If $X+t\equiv0\pmod{10}$, row 12 sends an even result to D.
  If $X+t\equiv5\pmod{10}$, row 14 sends the result to H. This includes every
  return from an H exchange and every odd output of a halving. In both cases
  for row 14 the increment of 5 modulo 10 restores the H marker after
  subtracting 225.
* **U.** The exceptional A exit starts at $P$ and the normal B exit at $18Q$.
  U adds $\tau$ for each unit of $Y$. This yields $P+\tau A_0q=P(19q+1)$ or
  $18Q+\tau B_0q=Q(31q+18)$, precisely the zero branches. Both are even
  multiples of $K$ with marker zero, so row 6 selects D.
* **D.** Starting at a positive multiple of $2K$, D subtracts $2K$ repeatedly
  and adds $K$ to $Y$ each time. Row 15 takes the exact result to E, giving a
  halving. Rows 15 and 12 leave the marker unchanged. Halving repeats until E
  has an odd result, which begins the next instruction.

These checks cover all ordinary destinations, including those after row 11.
Each loop on the scratch counters is finite since it consumes a fixed positive
amount of one counter per step. The exchanges, consumptions and halvings are
finite as well.

## Halt cycles and output

At the halt address C finishes with $Y=0$ and $X\equiv17\pmod{110}$. Its marker is $t\equiv2X\equiv4\pmod{10}$. The scalar at this
point is

$$
 z=2^{L-35+X}\eta^t+145-4\cdot2^{40}11^{22}G.
$$

We have $2^{110}\equiv\eta^{10}\equiv1\pmod{121}$ and $L\equiv5\pmod{110}$.
Hence $z\equiv 2^{97}\eta^4+145\equiv114\pmod{121}$. Since $z$ is odd,
$z\equiv235\pmod{242}$.

In fact every $z=235+242l$ for $l\ge0$ lies on a cycle. It has residue 15, and
row 15 gives $22w$ where

$$
 w=V(z)=(21+22l)2^L+N_*.
$$

After one division, $w\equiv12\pmod{22}$ because $2^L\equiv10\pmod{22}$. Row
12 returns $22^L V^{-1}(w)=22^L z$, and $L$ divisions return to $z$. Thus the
period is exactly $L+3$. Only the initial state in this walk has residue 15.

No earlier scalar state in the simulation can belong to this
progression. Before the halt the only visits to row 15 are exits
from D. Each has just transferred at least one group of $K$ to $Y$.
After row 15 and one division the E control therefore uses row 2.
A point of the progression would use row 12 instead.

On this first visit the integer $z$ still determines the output.
In the C encoding the marker base is odd. Thus
$$
 X=v_2(z-o_{\rm C})-L+35,\qquad
 N'=\frac{v_{19}(X)-7}{30}.
$$
Here $b=0$ because the final B drain was complete. Return $v_2(N')$
for the [[theory/models_computation/L14001_small_universal_maps/_proof|guarded interpreter]]. On arbitrary inputs
return zero if any valuation would have a nonpositive argument or
the division is inexact. This stopping test uses modulus 242. Row
15 by itself would also stop ordinary halvings.

Finally, if $d$ is any affine modulus, its multiples include infinitely
many multiples of 22. This forces their rule to be $z/22$. If $22\nmid d$,
infinitely many of them lie in a strictly increasing row, a contradiction.
The least affine modulus of this particular map is therefore 22.
