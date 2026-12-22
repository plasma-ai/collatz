---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/windows
title: "Three tests on the original input"
desc: |
  Entropy gains over three windows bound the initial smoothing cost.
  The main path starts with five doublings.
tags: []
sources: []
created: 2026-12-20T04:37:24Z
updated: 2026-12-20T04:37:24Z
---

# Three tests on the original input

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

This comparison targets $P_b(2^5X)$ for $b=100,110,125,155$. The path
used for the main sweep begins with **five doublings and no odd
inversions**. The other paths are tests on the original input law.
They need only extend to the corresponding earlier clocks. In
particular the main path retains all its ternary digits.

Use the notation of the [variable inversion sweep](sweep.md).
Write the input as $i+3X$ at precision $n$ with a fixed unit digit
$i$. Its free-coordinate deficit is $\delta=(n-1)\log_2 3-H(X)$.
The law has density at most $2^D$ with respect to uniform. Let
$X(n-q,C-d)$ denote a lower bound on the deficit of failures at those
clocks. Assume we start on failures and every test leads to failures
at its remaining clocks. Write
$$
 d_{q,d}=\delta-X(n-q,C-d),\qquad
 P_a(V)=H(2^aV+U_{2^a})-H(V),
$$
where $U_l$ is fresh independent uniform noise on $[l]=\{0,\ldots,l-1\}$.
Logs and entropy are binary unless $\ln$ is written.

## The estimate

Split the initial $b$ bits into windows ending at 26, 57 and $b$.
The [policy file](evidence/assets/preliminary.txt) uses the same integer format as the
[binomial power check](headers.md). A row with leading
fields $d,h,K,t,s,56$ has exponent $\beta=t/s$ and weights $a_q$
given by dividing the following 23 fields by $2^{56}$. Here $h$ is
the **starting clock** of a window measured from the original input,
so the actual smoothing exponent there is $h-5$.

For a policy at $h=31,d=62$ put $e_h=.0658$. For a policy at
$h=62,d=b+5$ put $e_h=.00376$. Define its charge by
$$
 W(h,d)=
 \frac{\delta+\log_2\left(\sum_q a_q2^{-X(n-q,C-d)}\right)+e_h}{\beta}
 +\begin{cases}
 .532\,2^{D-K}& K<d-h,\\
 0& K\ge d-h.
 \end{cases}
$$
Then independently for every pair of such policies,
$$
 P_b(2^5X)
 \le 5d_{5,31}+.0003+W(31,62)+W(62,b+5).                         \tag{1}
$$
If the computation uses $D\le K-g$ for a gap $g$ in both capped
windows, each applicable extra charge is at most $.532\,2^{-g}$.

The [restricted test](near.md) improves the first term to
$4.124d_{5,31}+.0018$. The [sweep](opening.md) uses that version.

## The first 26 bits

Write $X=v+243Y$ with $v\in[243]$. Fix either unit output trit $y$.
A 31-step inverse path with five odd inversions has free output
$2^{31}Y+t$ with
$$
 t=\frac{2^{31}(i+3v)-243y-N}{729},\qquad
 N=\sum_{j=1}^5 3^{5-j}2^{b_j},\qquad 0\le b_1<\cdots<b_5<31.
$$
Keep the integral translations $t$ on each slice, as in the
[five-mark comparison](five.md), and call the
resulting set $T_v$.

Put $M=276168$, so $2^{26}=243M+40$. On every slice the sum of four
copies of $T_v$ contains a translate of $[M]$. The
[integer check](evidence/util/direct.cpp) enumerates the 31-position numerators,
separates the 486 possible unit residues modulo 729, and subtracts
the minimum of $\lfloor N/729\rfloor$ on each residue. Begin with a
singleton zero and take unions of bitset shifts by the resulting
nonnegative set four times. Truncating at $2^{23}$ is valid since no
summand is negative. A run of $2^{22}$ values can be retained with
zeros for the rest. Counting only full 64-bit words gives a minimum
run of 288832 positions across all residues. Reflection and translation
preserve the assertion about an interval in the sumset.

Write $V=2^{31}Y$. Conditional on $v$, the gain of adding $U_M$
to $V$ is thus at most four times the maximal entropy gain with
translations in $T_v$, by
[capacity subadditivity](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/BudgetBlock.lean#L35-L46).
The mean of these maxima is at most $d_{5,31}$ by choosing an
entropy maximizer on each slice and mixing. Indeed the full drop
of deficit includes the extra nonnegative terms $\log_2 243-H(v)$
and the mutual information of $v$ with the output.

Take a second test with just one translation per slice and denote its
free output by $O$. The same replay finds a choice with $N\le17857$
on every slice. For $W=2^{31}X+U_{243M}$ on the original group,
$$
 H(W)-H(X)
 =\mathbb E_v[H(V+U_M\mid v)-H(V\mid v)]
      +\log_2 243-H(v)+I(v;W).
$$
This follows by conditioning on $v$, multiplying by 243 and adding
independent $U_{243}$. Also
$$
 243O=2^{31}X+(2^{31}i-243y-N)/3
$$
in the original group. Given $O$, $W$ thus lies in a translate of
an interval of length at most $243M+5953$. Given $v,O$, its entropy
is $\log_2(243M)$ since the noise is independent and we work at
$n\ge2400$. Hence
$$
 I(v;W)\le I(v;O)+\log_2(1+5953/(243M)).
$$
Now $\log_2 243-H(v)+I(v;O)$ is precisely the drop of deficit of
the deterministic test, also at most $d_{5,31}$.

Replacing the noise length $243M$ by $2^{26}$ adds at most
$h_2(p)+p\log_2 40\le p(26+1/\ln2)$ for $p=40/2^{26}$.
Indeed condition on the last 40 positions and use $H(W)\ge H(X)$.
These two errors total less than $.0003$. This proves
$$
 P_{26}(2^5 X)\le 5d_{5,31}+.0003.
$$

## The other windows

Use the [row inequality](sweep.md)
directly on the input, before any previous row. Put $B=2^{d-h}$,
$L=2^{h-5}$, $V=2^d X$. The entropy increment in that inequality is
$$
 H(V+B U_L+U_B)-H(V+B U_L)
   =P_{d-5}(2^5X)-P_{h-5}(2^5X).
$$
There are two details in applying the inequality.

* It suffices to take $f_{z,v}(j)$ equal to $3^q/L$ times the sum
  over indices $l\in[L]$ with $z+j+Bl\equiv v\bmod 3^q$.
  Its mean over $v$ is exactly $f_z(j)$ without divisibility of $L$
  by $3^q$. The comparison to the enlarged sum of the output density
  uses the same factor $3^q/L$. The convexity step works for all
  nonnegative functions, so no normalization on each residue is needed.
* For $q>0$ choose output digit 2. The translation in the original
  free group is $(2^d i-2\cdot3^q-N)/3$. Subtract the common offset
  $\lfloor 2^d i/3\rfloor$ when bounding its range, including the
  pure doubling option $q=0$. Equivalently, in the carry equation
  $j+t=j'+B c$ use one common interval containing the actual $c$,
  whose starting point can be arbitrary. Its span is at most
  $2+(\max(N/B)+2\cdot3^{q_{\max}})/3$ if one uses separate maxima.
  More precisely take the maximum over $q$ of
  $2+(\max_q(N/B)+2\cdot3^q)/3$. The enlarged average in the proof
  of the row inequality then costs $\log_2(1+\mathrm{span}/L)$.
  No translation of the output subgroup is required.

At $h=31$ the permitted odd counts are 0 and 5, of radii 0 and 2.
At $h=62$ they are $0,4,6,8,10,12$ of radii $0,2,3,4,5,6$.
For $q>0$ place the low marks in the first $d-h$ slots and complete
the remaining $s$ marks starting at slot $d-h$. Use the
[header table](headers.md) with bound
$((3/2)^s-1)2^w$ for $w$ available slots. For the following pairs
use the sharper maximal least numerator from the explicit enumeration
in [direct.cpp](evidence/util/direct.cpp).

| $q$ | $s$ | $w$ | Maximum |
| ---: | ---: | ---: | ---: |
| 5 | 5 | 15 | 17857 |
| 5 | 3 | 24 | 9175616 |
| 10 | 5 | 46 | 35184372114776 |
| 12 | 6 | 51 | 1125901526913712 |

The required upper residue is a unit since the low terms are divisible
by three. In bounding $N/B$, add $(3^q-1)/2$ for the low terms.
The [rational check](evidence/util/opening.py) verifies that the span divided by
$L\ln2$ is bounded by $e_h$ in each case. Applying the row inequality
and the lower deficit bound after each allowed option gives the
two remaining terms of (1).
