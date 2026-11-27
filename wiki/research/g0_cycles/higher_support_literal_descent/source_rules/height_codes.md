---
name: research/g0_cycles/higher_support_literal_descent/source_rules/height_codes
desc: "High-order height multisets are rigid, while source-dependent codes can need unbounded lookahead for a specified native descent."
tags: []
sources: []
created: 2026-10-28T11:25:56Z
updated: 2026-10-28T11:25:56Z
---

# research/g0_cycles/higher_support_literal_descent/source_rules/height_codes

***

The two results here address restricted construction mechanisms. They do not
assert that every possible source-conditioned construction is a bounded-window
code or a permutation of height residues. The
[[research/g0_cycles/higher_support_literal_descent/source_rules/_index|ordinary lower-target supplier]] remains open.

## Height representation with coprime totals

Let $w=(a_0,\ldots,a_{K-1})$ have positive entries, total $A$, and prefixes
$s_j=\sum_{i<j}a_i$. Suppose $\gcd(K,A)=1$, $K\ge2$, $A>K$, and
$Q>1$ divides $|2^A-m^K|$, with odd $m>1$. Choose integers $i_0,j_0$ with
$Aj_0-Ki_0=1$, and define

$$g=2^{i_0}m^{-j_0}\pmod Q,\qquad h_j=Aj-Ks_j.$$

All inverse powers are defined because $Q$ is coprime to $2m$.
Using $2^A=m^K\pmod Q$ gives

$$g^K=2^{-1},\qquad g^A=m^{-1},\qquad
C(w)=m^{K-1}\sum_{j=0}^{K-1}g^{h_j}\pmod Q.$$

The last equality follows term by term from
$g^{Aj-Ks_j}=m^{-j}2^{s_j}$. Rotation translates the cyclic set of integer
heights; reversing the cyclic exponent word negates it up to translation.

For noncoprime totals a torsion factor cannot be discarded. Write
$d_0=\gcd(K,A)$, $A'=A/d_0$, $K'=K/d_0$, choose $A'j_0-K'i_0=1$, and put

$$\zeta=2^{A'}m^{-K'},\quad g=2^{i_0}m^{-j_0},\quad
h'_j=A'j-K's_j,\quad n_j=j_0s_j-i_0j.$$

Then $\zeta^{d_0}=1$ and the exact representation is

$$C(w)=m^{K-1}\sum_j\zeta^{n_j}g^{h'_j}\pmod Q.$$

Expanding the powers gives $\zeta^{n_j}g^{h'_j}=2^{s_j}m^{-j}$ directly.
Dropping $\zeta$ in general changes the carry condition.

## High-order fibre rigidity

The theorem [[theory/g0_cycles/L2576_high_order_height_fibre_rigidity/_index|L2576]]
concerns the coprime case. Put $L=(K-1)(A-K)$ and let $o$ be the order of
$g$ modulo $Q$. If $o>2L$, two positive exponent words with these counts
whose height-residue multisets agree up to translation modulo $o$ are rotations
of one another.

First, every height set has diameter at most $L$. An arc of $r$ consecutive
entries, $1\le r\le K-1$, has exponent sum $s$ satisfying
$r\le s\le A-(K-r)$. Its endpoint height difference is $Ar-Ks$, which lies
between $-(K-r)(A-K)$ and $r(A-K)$, and hence has absolute value at most $L$.
Applying this to the maximum and minimum height proves the bound.

The heights are distinct because $h_j\equiv Aj\pmod K$ and $A$ is a unit
modulo $K$. Under $o>2L$ their residues on the circle of length $o$ occupy
an interval of length at most $L$. The complementary gap has length at least
$o-L>o/2$, so it is the unique gap longer than half the circle. Cutting at
that gap recovers their integer lifts uniquely up to translation. Therefore
translated-equal residue multisets have translated-equal integer height sets.

Finally the integer set determines the word up to rotation. Each residue
modulo $K$ occurs once; label it by the unique $j$ satisfying
$h\equiv Aj\pmod K$. Translation merely shifts those labels cyclically.
In cyclic order the entries are recovered from

$$a_j=\frac{A+h_j-h_{j+1}}{K},\qquad h_K=h_0.$$

Thus the two words are rotations. This proves the theorem without any
admission assumption. Equal sums $\sum g^{h_j}$ are much weaker than equal
height-residue multisets, and are not excluded by it.

The exact checker covers every canonical positive exponent word for
$m=3,5$, $2\le K\le7$, $K+1\le A\le2K+1$ with coprime totals, and
$Q=|2^A-m^K|$ or a distinct prime divisor of it. Among these, 59 cells meet
the high-order condition, containing 3441 canonical word/modulus pairs.
This supplements the written proof rather than replacing its unbounded part.

## Additive escape and the path restriction

Complete admitted-word enumeration gives the following residue fibres. Here
admission means $C(w)=0\pmod Q$, and fibre equality includes translation.

| $(m,K,A,Q)$ | $o$ | Admitted cyclic words | Fibre sizes |
| --- | --- | --- | --- |
| $(3,8,13,7)$ | 6 | 15 | $12,2,1$ |
| $(3,14,23,45641)$ | 6520 | 2 | $1,1$ |
| $(3,13,17,163)$ | 162 | 2 | $1,1$ |
| $(3,7,11,139)$ | 138 | 1 | $1$ |
| $(5,3,7,3)$ | 2 | 2 | $2$ |
| $(5,2,5,7)$ | 6 | 1 | $1$ |

For $11311213\to12121222$ on the native 233-grid, $g=5\pmod7$ and the
source and target height lists are

$$ (0,5,10,-1,4,9,6,11),\qquad (0,5,2,7,4,9,6,3). $$

Their residue histograms modulo 6 differ by $(0,1,1,1,-1,-2)$.
This is a genuine additive relation,

$$5+4+6-2-2\cdot3=7=0\pmod7,$$

not a permutation of residue heights. The actual lower target and its full
native admission are established in [[research/g0_cycles/higher_support_literal_descent/source_rules/boundary_surgery|the coupled swap
construction]]. At prefix positions this change raises $s_2$ by one, lowers
$s_3$ by one, and raises $s_7$ by one. Positive path constraints survive.

Two-level height labels are also constrained paths, not arbitrary subsets.
Writing $h_j=r_j+Ke_{r_j}$ with $r_j=Aj\bmod K$ and $e_r\in\{0,1\}$
still requires $(A+h_j-h_{j+1})/K\ge1$ at every cyclic edge. Only 6 of 8
assignments at $(K,A)=(3,5)$, 18 of 32 at $(5,8)$, and 108 of 256 at
$(8,13)$ satisfy that condition. Any additive selector must keep it as well
as full-modulus admission and primitive-rank decrease.

## Source-dependent finite codes

A forward code of width $h$ assigns an output bit to each observed cyclic
length-$h$ window of one source parity word. It extends to a code on all
binary inputs by assigning arbitrary values to unobserved windows. Its output
period divides the input period; the primitive periods need not be equal.
Every primitive word of binary period $A$ has distinct length-$A$ windows,
so any prescribed target with period dividing $A$ is realizable by such a code.
That statement supplies a code after the target has been supplied.

There is no common width bound even for the following particular native
descent family, as proved by
[[theory/g0_cycles/L2577_unbounded_source_code_window/_index|L2577]].
For $n\ge1$ with $4\nmid n$, take

$$w_n=(1^{5n-1},3n+1),\qquad v=(1,2,1,2,2).$$

The source parity word is $z_n=1^{5n}0^{3n}$, primitive with original odd
period $5n$. Its determinant and carry are

$$D_n=2^{8n}-3^{5n}>0,\qquad C_n=3^{5n}-2^{5n}.$$

Since $2^8=3^5=9\pmod {13}$, 13 divides $D_n$. Also
$C_n=9^n-6^n\pmod {13}$, which is nonzero precisely when $4\nmid n$,
because 8 has order four modulo 13. Thus 13 divides the reduced source
conductor. The target $v$ has phases $(319,485,367,557,421)/13$ and
primitive odd period 5. It has lower original rank: for $n>1$ its period is
smaller; for $n=1$ its maximum $557/13$ is smaller than $1121/13$.

Consider codes mapping $z_n$ to the parity word of $v$, repeated $n$ times,
up to output rotation. The least possible forward width is exactly $5n-1$.
If $h\le5n-2$, at least three consecutive source positions have the same
all-one window, forcing three equal consecutive output bits. The target
parity $11011010$ has no three equal consecutive bits, so this is impossible.

At $h=5n-1$, exactly two windows are all ones. Every other window is mixed
and unique: the width is shorter than the one-run and longer than the zero-run,
and the positions of its transitions determine its starting point. Align
the two repeated windows with a pair of consecutive target ones and assign
all remaining observed windows their required output bits. This constructs
the code. It proves an unbounded minimum width for this chosen target, not
a lower bound for every possible descent from $w_n$.

The evidence verifies the exact minimum for $n=1,2,3,5,6,7$. It also runs a
source-only selector: group equal observed windows, enumerate their Boolean
assignments with the target weight fixed to the source weight, retain the
full carry modulus, then test positive literal closure and lower primitive
rank. The retained 13-grid source first succeeds at width 8; the eight-source
at width 6; the ordinary $5x+1$ source through 13 at width 3; and offset-59
$111313$ at width 2. The full 1-grid retained test and the remaining declared
controls have no success within their stated caps. The exact words, caps
and full searches are retained in [[research/g0_cycles/higher_support_literal_descent/source_rules/evidence/_index|the evidence]].

These source-dependent constructions invalidate an inference from fixed-map
finite windows to a uniform window for all selected maps. They leave open
the ordinary-unit existence quantifier: no finite code census supplies a
changed lower admitted target for every hypothetical ordinary source.
