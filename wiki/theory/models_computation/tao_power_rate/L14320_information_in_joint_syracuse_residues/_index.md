---
name: theory/models_computation/tao_power_rate/L14320_information_in_joint_syracuse_residues
desc: |
  In a joint binary and ternary residue after t odd returns,
  the information about the initial residue is its bit size
  less the halving count, cut off at zero, up to a logarithmic
  error. At the transition the mean grows as sqrt(t/pi).
  This is a sampling law, with no estimate for a fixed orbit.
tags: []
sources: []
id: L14320
statement: |
  Use binary logs. For integers a>=1, b>=0, t>=1 sample by
  natural density among all positive odd starts first. Take
  X,Y the residues mod M=2^a 3^b initially and after t odd
  returns Sx=(3x+1)/2^(v_2(3x+1)), and D the total halvings.
  Put F=log(M/2), h=log(2+min(t,b)), W=min(D,F), and
  i=log(p(Y given X)/p(Y)) at the realized pair. Then
  e=abs(i-(F-D)_+)=abs(-log p(X given Y)-W) has E e=O(h)
  and Pr(e>5+2log(t+1)+4s)<=5*2^(-s) for s>=0. Thus
  I(X,Y)=E i=E (F-D)_+ + O(h). For w>=0 let P(w) be the maximum
  probability of including X in a list of floor(2^w) or fewer
  residues chosen from Y. For u>0,
  Pr(W<=w-u)-O(h/u)<=P(w)<=Pr(W<=w+u)+O(h/u)+2^(-u/2).
  All constants are absolute. As t tends to infinity, if
  (F-2t)/sqrt(2t) tends to finite z then i/sqrt(2t) tends in
  law and first moment to (z-Z)_+ for standard normal Z. At
  F=2t+O(1), I(X,Y) is asymptotic to sqrt(t/pi). For fixed v,
  w=2t+v sqrt(2t) and (F-w)/h tending to positive infinity,
  P(w) tends to Pr(Z<=v). For a>=3, b>=2 all conditional
  output laws given X coincide exactly for t>=a+b-1 and at
  no earlier t. One return earlier, the maximum pairwise
  total variation distance is at least (10/21)(41/63)^(b-2).
  The maximizing ternary event in Section 5 of the proof
  retains the same probability difference up to relative o(1)
  as b grows on any blocks of at least 15^b consecutive starts
  within each maximizing input class specified there, uniformly
  in a and the initial ternary residues.
  [map: positive odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:37:40Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14320_information_in_joint_syracuse_residues

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14320_information_in_joint_syracuse_residues/_proof|_proof]]: Count the possible affine numerators for each duration.
Encode the unknown gaps to bound the mean error in terms
of ternary precision. Follow the last unequal rows through
successive ternary digits.

***

**At $2t$ bits of precision, the residue after $t$ odd
returns reveals an average of roughly $\sqrt{t/\pi}$ bits
about the starting residue.**
The variation in the number of halvings determines this scale.

## Statement

For a positive odd integer $x$ set $g(x)=v_2(3x+1)$ and
$Sx=(3x+1)/2^{g(x)}$. Take integers $a\ge1$, $b\ge0$, $t\ge1$.
First take the limit for a uniform odd start through a bound
tending to infinity, including multiples of three. Use this
natural density law $p$ before varying any parameter. Put
$$
 M=2^a3^b,\qquad X=x\bmod M,\qquad Y=S^t x\bmod M,
 \qquad D=\sum_{i=0}^{t-1}g(S^i x).
$$
Use binary logarithms, $u_+=\max(u,0)$ and
$$
 A=a-1,\qquad B=b\log 3,\qquad F=A+B,\qquad
 r=\min(t,b),\qquad h=\log(2+r),\qquad W=\min(D,F).
$$
Only $Y$ is observed. Write $p(Y\mid X)$ for the conditional
mass of the realized output at the realized input, and likewise
for the other masses. The information density $\iota$ and the
posterior surprise $H_*$ satisfy
$$
 \iota=\log\frac{p(Y\mid X)}{p(Y)}=F-H_*,
 \qquad H_*=-\log p(X\mid Y).
$$
For $e=|\iota-(F-D)_+|=|H_*-W|$ we have
$$
 \mathbb E e\ll h,\qquad
 \Pr\big(e>5+2\log(t+1)+4s\big)\le 5\cdot2^{-s}
 \quad(s\ge0).                                                 \tag{1}
$$
In particular the mutual information is
$I(X,Y)=\mathbb E\iota=\mathbb E(F-D)_++O(h)$.

For $w\ge0$ let $P(w)$ be the largest probability of including
$X$ in a list of at most $\lfloor2^w\rfloor$ residues selected
using $Y$. For $u>0$ and an absolute constant $C$,
$$
 \Pr(W\le w-u)-Ch/u\le P(w)
 \le\Pr(W\le w+u)+Ch/u+2^{-u/2}.                              \tag{2}
$$
Success is certain at $w\ge F$. All error constants in (1)
and (2) are uniform in both precisions and in $t$.

Let $t\to\infty$ and write $\Phi,\phi$ for the distribution
function and density of a standard normal $Z$. If
$(F-2t)/\sqrt{2t}\to z$ finite, then
$$
 \frac{\iota}{\sqrt{2t}}\ \Longrightarrow\ (z-Z)_+,\qquad
 \frac{I(X,Y)}{\sqrt{2t}}\ \longrightarrow\ z\Phi(z)+\phi(z).
                                                                    \tag{3}
$$
In particular $I(X,Y)\sim\sqrt{t/\pi}$ at $F=2t+O(1)$.
For fixed real $v$, if $w=2t+v\sqrt{2t}$ and
$(F-w)/h\to+\infty$, then $P(w)\to\Phi(v)$.

For $a\ge3$ and $b\ge2$, all rows $p(Y\mid X=u)$ first
agree at $t=A+b$ and remain equal thereafter. One return
earlier, the maximum total variation distance between two
rows, with maximum possible distance one, is at least
$$
 \frac{10}{21}\left(\frac{41}{63}\right)^{b-2}.               \tag{4}
$$
Inputs $-1$ and $2^A-1$ modulo $2^a$ attain the maximum with
any initial ternary residues. Section 5 of the
[[theory/models_computation/tao_power_rate/L14320_information_in_joint_syracuse_residues/_proof|proof]]
specifies a maximizing event on the output modulo $3^b$.
Its probability difference agrees with the natural density
difference up to relative $o(1)$ as $b\to\infty$ even on
arbitrary blocks of at least $15^b$ consecutive members of
each of these two classes modulo $M$, sampled uniformly
within each block. This holds uniformly in $a$ and the
initial ternary residues.

## What it says

When $D<F$, the output reveals roughly $F-D$ bits.
The remaining uncertainty about the input is roughly $D$
bits. The list bound quantifies how well one can recover
the input without observing the duration. At the last date
before independence, just two binary classes distinguish
the extreme rows.

## What it does not give

The order of limits matters. Sampling only the odd starts
through $t$ at $a=2t+1$, $b=0$ gives $F=2t$ but every observed
output has mass at least $1/\lceil t/2\rceil$. Hence $\iota$
is at most $\log\lceil t/2\rceil$ in this sample, which
rules out (3) for this sampling scheme. The logarithmic
error in the mean alone cannot give exact independence.

## Comparison

[[theory/models_computation/tao_power_rate/L14091_partially_revealed_syracuse_clock/_index|L14091]]
estimates total variation for the same residue pair, allowing
a report about the duration. Here the ratio of the actual
masses measures the number of bits retained. At $F=2t+O(1)$
the unmarked distance in L14091 tends to one half while the
mean information in (3) grows.
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
gives entropy rates for a ternary offset.
[[theory/models_computation/tao_power_rate/L13793_extra_ternary_digits/_index|L13793]]
keeps the total when testing extra ternary digits. In (1)
and (2) the duration is hidden and both residues have the
same joint precision.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and
argument come from working notes on joint Syracuse residues.
Two separate Astra readers reconstructed and challenged the
information estimates, the list bound and the exact cutoff
independently of this writeup. The challenge identified the
extra free gap in the second input class of (4). The proof
here derives all the bounds, including the two separate
finite sample counts. No formal verification is claimed.

**Dependency roles.** The cited cards give comparisons only.
The proof derives the gap and residue laws directly and uses
the ordinary central limit theorem for independent identically
distributed variables of finite variance.

## How to verify

Check the lift count with both residues fixed and then with
only the output fixed. In the first case the congruence for
the lift has odd multiplier. In the entropy estimate keep the
known zeros of the unfinished gap. For (4) check that the
second class has $b$ free gaps and the first has $b-1$.
No finite search is needed.

## Roadmap

The bounds apply to the stated sampling laws. They give no
control of the sequence of residues of an exceptional fixed
positive start as the precision grows.
