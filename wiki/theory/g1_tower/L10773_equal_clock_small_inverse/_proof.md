---
name: theory/g1_tower/L10773_equal_clock_small_inverse/_proof
desc: |
  Exact source congruences and numerator extrema, followed by the
  least-inverse reduction and its complete depth tail.
tags: []
sources: []
created: 2026-10-28T23:23:54Z
updated: 2026-10-28T23:23:54Z
---

# theory/g1_tower/L10773_equal_clock_small_inverse/_proof

***

Write $B=Q-A>0$ and $M=X+Y$. The
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|integer run
valuation lemma]] gives $Bm+s=A^u z$ at the beginning of $U$, with $z$ a
positive odd integer. If $U$ ends at $n$, its run identity is

$$Yz-s=BHn. \tag{1}$$

Since $n$ is odd, (1) is equivalent to the exact-valuation congruence
$Yz\equiv s+H\pmod{2H}$. Bank integrality gives
$A^u z\equiv s\pmod B$. These are the first asserted congruences.

The valuation calculation starts at the final drop of $U$ and moves backward
through its $u-1$ floor letters. It does not require the preceding letter of
$V$ to be a drop: $U$ may be the terminal portion of a longer run.

## Numerator extrema

Let $P_j=(Q^j-A^j)/(Q-A)$. Among all floor-$h$ words of length $u$ and
clock $hu+E$, the exact numerator satisfies

$$P_u\le S\le S_{\max}:=Q^{u-1}+AH P_{u-1}. \tag{2}$$

The lower value puts all excess in the last letter; the upper value puts it
in the first. Each numerator term is increasing in every earlier prefix,
so these extremizers follow directly from the closure sum. In particular
$S_U=P_u$.

By
[[theory/g1_tower/L10762_unit_toll_exact_closure/_index|exact composition]],

$$m=\frac{YS_U+XS_V}{|g|M}.$$

Substituting $S_U=P_u$ and $S_V\le S_{\max}$ and using
$z=(Bm+s)/A^u$ gives

$$z\le Z:=\frac{(H-1)Q^{u-1}(Q+AH)}{|X^2-Y^2|}. \tag{3}$$

For example, the numerator simplification uses

$$BS_{\max}=-g+A(H-1)Q^{u-1},\qquad s|g|=g.$$

Bounding both $S_U$ and $S_V$ by $S_{\max}$ gives the weaker but useful

$$z\le\frac{(H-1)Q^{u-1}}{A^{u-1}|g|}. \tag{4}$$

Now $(H-1)/|g|<Y/A^u$. If $g<0$, this follows from
$A^u(H-1)<Y$ and $|g|\ge1$. If $g>0$, write
$A^u(H-1)=Y+g-A^u$ and observe

$$Yg-(Y+g-A^u)=(Y-1)(g-1)+A^u-1>0.$$

This proves $Z<(Q/A)^{2u-1}$ by the same upper-bound comparison:
the bound (3) is at most (4), whose right side is strictly less than the
asserted power. All these steps apply equally to both signs and to $Q=5^d$.

## A lower bound on the half-period

Now put $Q=3^d$, $d\ge256$, $\theta=\log_2 3$, and $\alpha=133/10$.
Multiplying the edges of the one integer cycle gives the clock windows

$$Q^u<2^N\le(Q+1)^u\quad(s=1),$$

$$(Q-1)^u\le2^N<Q^u\quad(s=-1),\qquad N=hu+E. \tag{5}$$

This uses $m_i\ge1$ on every bank. It also works for nonprimitive cycles.

The numerical premise in
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives

$$\frac1{360(du)^\alpha}<|N-du\theta|
<\frac{u}{(Q-1)\ln2}.$$

Using $\ln2>2/3$ and $\alpha<14$ yields $Q-1<540d^{14}u^{15}$.
If $u\le d^2$, this contradicts

$$3^d-1>540d^{44}\qquad(d\ge256). \tag{6}$$

At the base depth, (6) is the exact integer comparison
$3^{256}-1>540\cdot256^{44}$. Its left side grows per depth by more than
three, and its right side by at most
$(1+1/d)^{44}\le d/(d-44)<3$. Hence the complete tail holds and $u>d^2$.

## The small inverse bound

Put $\delta=|X-Y|/Y$. Dividing (4) by $H$ gives

$$\frac zH<\frac1{QA^{u-1}\delta}. \tag{7}$$

For the native sign, the lower clock separation gives
$\delta>\ln2/[360(du)^\alpha]$.
For negative three, put
$a=\ln2/[360(du)^\alpha]\in(0,1)$. Monotonicity and
$1-\exp(-a)>a/2$ give
$\delta>\ln2/[720(du)^\alpha]$.
Thus for either sign the right side of (7) is less than

$$\frac{1080(du)^{14}}{QA^{u-1}}. \tag{8}$$

For integer $d\ge256$, $u\ge d^2$,

$$1080^2(du)^{28}<2^{u-1}. \tag{9}$$

At $u=d^2$, use $1080^2<2^{22}$, $d\le2^{d-1}$ and
$84d-62<d^2-1$. For fixed $d$, the quotient $u^{28}/2^{u-1}$ decreases
for $u>56$, since $(1+1/u)^{28}\le u/(u-28)<2$. This proves the full
integer range of (9). Taking square roots in (9) and substituting into
(8) proves

$$0<z/H<1/(Q2^{(h-1/2)(u-1)})<1.$$

Since $Y$ is odd, the congruence $Yz\equiv s\pmod H$ has one residue
in $[1,H)$. That residue is therefore $z$; all larger lifts are excluded.

Without rounding $\alpha$ upward, the proof also gives

$$\log_2(H/z)>
\log_2Q+h(u-1)-\log_2C_s-\alpha\log_2(du),$$

where $C_+=360/\ln2$ and $C_-=720/\ln2$. The bank congruence, the next
binary digit specifying the exact valuation, and the full partner decoder
remain necessary. No assertion about the distribution of the small inverses
is made.

## Integrality, controls and verification

The positive integer banks give (5). Their run-start divisibility supplies
a positive integer $z$, so the bound $z<H$ identifies an actual modular
inverse. Rational periodic points, even when their banks exceed one, do not
supply this integer cofactor.

Known native, negative-three and natural-five controls verify the exact source
interface. They lie below the three-map cutoff. The zero transformed banks of
the negative-three $Q-A=1$ fixed points are excluded explicitly. No
$\log_2 5$ measure is used, so the large-depth specialization is not asserted
for five.

The proof is author-recorded. Exact tail anchors, numerator identities, source
congruences and retained fixtures run with the
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|shared
evidence]]. They do not constitute an independent review or a proof by finite
enumeration of the remaining inverse-selection problem.
