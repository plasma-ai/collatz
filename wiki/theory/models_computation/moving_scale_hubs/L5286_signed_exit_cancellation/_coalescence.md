---
name: theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_coalescence
title: "Variable-length coalescence and whole signed packets"
desc: "A ternary first-turn identity couples a source to a smaller integer; a terminating packet rewrite retains the exact unpaid roots and their complete futures."
created: 2026-10-27T16:57:36Z
updated: 2026-10-27T16:57:36Z
---

# Variable-length coalescence and whole signed packets

***

These supporting lemmas and counterexamples are author-recorded, tier 0.
They concern actual ordinary integers under \(T_c\), the shortcut
\(3n+c\) map with \(c\in\{1,-1\}\). They provide operations for the
[complete signed exit construction](_proof.md), not its missing uniform
upper bound.

## The first-turn switch

Let \(n+c=2^km\), with \(k\ge2\) and \(m\) positive odd. Define

\[
p=\frac{3n-c}{4}=3\cdot2^{k-2}m-c,\qquad
Y=3^km-c,\qquad Z=3^{k-1}m-c.
\]

Then \(p\) is a positive integer smaller than \(n\). The \(n\)-path
takes \(k\) odd steps to \(Y\), and the \(p\)-path takes \(k-2\)
odd steps to \(Z\). These statements include \(k=2\), when the
second odd run has length zero. The two even endpoints satisfy
\(Y=3Z+2c\).

If \(4\mid Y\), then \(Z\equiv2\pmod4\). The \(n\)-path takes
two halvings to \(Y/4\); the \(p\)-path takes a halving to the odd
integer \(Z/2\), then an odd step to \(Y/4\). Thus

\[
T_c^{k+2}(n)=Y/4=T_c^k(p).
\tag{1}
\]

Every intermediate value on both paths is at most \(Y\). The odd runs
increase, their endpoints are at most \(Y\), and the final steps are
smaller. Consequently, for every \(H>Y\), the complete exit vectors
satisfy \(e_H(n)=e_H(p)\), including the case of no exit. In extended
maximum notation,

\[
M(n)\le\max(Y,M(p)).
\tag{2}
\]

No assumption about the common later path is used. Absorbing \(n\)
would additionally require a proof that \(p\) is bounded, or a valid
induction that supplies this premise.

Since \(m\ge1\), the joining height obeys

\[
Y\le(n+c)^{\log_2 3}+1.
\tag{3}
\]

For the plus map and \(n=2^{2j}-1\), \(4\mid Y\) always holds.
Thus every even-length Mersenne odd run has this smaller-source coupling.
This does not assert boundedness of all those sources.

If instead \(Y\equiv2\pmod4\), then \(4\mid Z\). With \(w=Z/4\),
the exact remaining pair is

\[
T_c^k(p)=w,\qquad T_c^{k+1}(n)=6w+c,\qquad w\equiv-c\pmod3.
\tag{4}
\]

This branch retains two different futures; it is not paid by (1).

The finite evidence replays every applicable odd \(n\le10000\).
For plus there are 1250 joined and 1250 pair cases; for minus there are
1250 joined and 1249 pair cases. It also replays all even Mersenne
exponents through 256. The formulas, rather than those tests, prove the
infinite statements.

The analogous shifted-block candidate for \(5n+1\) is
\((15n+1)/12\), which is never integral and is larger than \(n\).
The ternary integrality and rank decrease therefore do separating work.
The minus switch remains valid and permits bounded cycles.

## Fixed templates and their obstruction

Other exact smaller-source templates for plus are

\[
\begin{array}{c|c|c|c}
\text{source class}&p&\text{meeting}&\text{joining height}\\ \hline
n\equiv4\pmod9&(8n-5)/9&T^3(p)=n&2n\\
n\equiv10\pmod{81}&(64n-73)/81&T^6(p)=n&(8n-2)/3\\
n\equiv273\pmod{1458}&(512n-537)/729&T^{10}(p)=T(n)&8n+2
\end{array}
\]

The partner parity words are, respectively, \(OOE\), \(OOOEOE\),
and \(OOOOOOEOEE\), where \(O(v)=(3v+1)/2\) and \(E(v)=v/2\).
Substitution of the displayed arithmetic classes makes every indicated
parity valid and gives the endpoints and peaks in the table. Replacing
the constants \(5,73,537\) by \(5c,73c,537c\), and the residues by
\(4c,10c,273c\), gives the corresponding minus identities when the
source and partner are positive. They can also be derived by reflecting
the affine words under \(n\mapsto-n\). At the few smallest sources a
nonpositive partner must be excluded; the packet procedure below uses
these templates only after its bounded seeds.

For the third plus family the smaller partner lies in \((n/2,n)\).
It is therefore a positive-band partner, not an extra negative unit to
add to the earlier upper-partner cancellation. Conditional absorption
and signed cancellation have different premises.

There is a general obstruction to covering all long odd runs by a
finite list of fixed templates. Write \(A(n)=(3n+1)/2\). Suppose a
fixed word \(W\) of \(t\) shortcut steps, with \(a\) odd steps,
satisfies

\[
W(p(n))=A^j(n),\qquad p(n)=\alpha n+\beta,\qquad \alpha<1,
\tag{5}
\]

on an infinite arithmetic progression of valid positive integer paths.
Equality of slopes gives

\[
\alpha=\frac{2^{t-j}}{3^{a-j}},\qquad r=a-j>0,\qquad t>j.
\]

Indeed \(a\le j\) would give
\(\alpha=2^{t-a}(3/2)^{j-a}\ge1\).
In the coordinate \(n+1\), an odd step multiplies by \(3/2\);
an even step multiplies by \(1/2\) and adds \(1/2\). Hence
\(\beta\le\alpha-1<0\). Integrality at one valid source implies
\(3^r\beta\in\mathbb Z\).

In fact \(\beta\) cannot be integral. Suppose it were. Choose arbitrarily
large \(n\equiv0\pmod{3^r}\), \(n\equiv-1\pmod{2^j}\).
The endpoint \(A^j(n)\) and the affine partner are then integral.
The prescribed reverse word from that endpoint is valid: if an odd
reverse step introduced a nonintegral denominator which is a power of 3,
later reverse steps could not remove it. Thus every intermediate is
integral, and the associated parities are the required ones. The
intermediates are positive for sufficiently large \(n\).

Now \(p(n)\equiv\beta\pmod{2^{t-j}}\), so the first \(t-j\)
parities also describe the path starting at the negative integer
\(\beta\). Every actual shortcut iterate of a negative integer is
negative. Let \(B_s\) be the numerator constant of the final \(j\)-step
suffix, which has \(a_s\) odd steps. Evaluating the affine identity (5)
at \(n=0\) would instead give the value after this first prefix as

\[
\frac{3^j-2^j-B_s}{3^{a_s}}\ge0.
\]

The inequality holds because among words of length \(j\) the all-odd
word maximizes the numerator constant, so
\(0\le B_s\le3^j-2^j\). This contradiction proves nonintegrality.

Thus a decreasing template cannot apply to \(n\equiv0\pmod{3^r}\).
A finite collection, with maximum \(r=R\), misses every sufficiently
large Mersenne source whose exponent is divisible by \(2\cdot3^{R-1}\).
Templates with \(\alpha>1\) decrease only finitely many positive
sources. When \(\alpha=1\), unique factorization gives \(t=a=j\),
so the word and partner are the identity comparison.

The finite symbolic check covers 18,440 slope-contracting word/prefix
pairs through word length 14. It supports the proof but does not replace
it. This obstruction is restricted to finitely many fixed words meeting
on fixed pure-odd prefixes. The variable first-turn identity (1) lies
outside those hypotheses.

## A terminating rewrite of every signed source

For an odd multiplier \(q\), use the source vector
\(\mu_x(n)=q\mathbf1_{a<n\le x}-1\) on
\(n\le b=\lfloor(qx+1)/2\rfloor\). The following deterministic
procedure sends each source to a root \(R(n)\le n\), retaining a joining
height at every step. Apply the first available rule in this order:

1. Absorb a seed through 32 only if its actual path has been followed to
   a repeated integer. Keep its full peak as part of the height. Seeds
   not resolved within the test limits remain unabsorbed.
2. Halve an even source.
3. For an odd source, take the complete odd step
   \(S_{q,c}(n)=(qn+c)/2^{\nu_2(qn+c)}\) if it is smaller than \(n\).
4. For \(q=3\), use (1) if its divisibility condition holds.
5. Use the first smaller positive odd predecessor
   \(p=(2^an-c)/q\), searching \(a\ge1\) with \(2^a<q\).
6. In the expanded ternary version, try the three fixed templates above,
   in their displayed order, requiring \(0<p<n\).
7. Otherwise retain \(n\) as an unresolved root.

Every nonterminal move strictly decreases an ordinary positive integer.
Termination therefore assumes no conjecture. Every move is either a
finite forward path or two actual finite paths to a common point; it
preserves the entire exit label above its joining height. Composition
retains the maximum of those heights. Seed absorption uses a completed
future, never a one-sided signed certificate.

Let \(J_x\) be the largest recorded height for sources through \(b(x)\),
and let

\[
v_x(r)=\sum_{\substack{n\le b(x)\\R(n)=r}}\mu_x(n)
\quad(r>0).
\]

Then for every \(H>J_x\),

\[
d_{x,H}=\sum_{r>0}v_x(r)e_H(r).
\tag{6}
\]

This is an identity of whole signed vectors, proved by substituting the
path equality for each original source once. It does not count repeated
visits or merge distinct sources into extra copies. In particular,
for \(q=3\), \(C(x,H)\le\sum_r(v_x(r))_+/3\).

For the displayed plus dictionary,

\[
J_x\le\max\left(4616,\ (b(x)+1)^{\log_2 3}+2,\ 8b(x)+2\right).
\tag{7}
\]

The seed maximum is 4616, the switch has bound (3), and every other
joining path has the stated linear bound. Later rewrites start at smaller
integers, so these bounds survive composition. Formula (7) bounds the
joining paths only; an unresolved root still has an unpaid complete future.
It gives no maximum bound for that root and no \(H=R^3\) residual tail.

The evidence separately replays (6) from the original source definition
in 56 boxes: \(x=31,39,63,127,288,511,1023\), two ceilings above
each \(J_x\), with basic and expanded plus, expanded minus and native
quinary rules. Thirty resulting exit vectors are nonzero. All finite-box
states are classified by exit or internal cycle.

The following positive masses are integer units, before division by 3:

| \(x\) | Basic plus | Expanded plus |
|---|---:|---:|
| 31 | 0 | 0 |
| 39 | 1 | 1 |
| 127 | 11 | 7 |
| 511 | 72 | 55 |
| 4095 | 568 | 547 |
| 65535 | 9326 | 8820 |

The first positive packet in both plus dictionaries is
\(v_{39}=\delta_{39}-2\delta_{43}\). Both roots are bounded in direct
finite verification; they are unresolved by this specified dictionary.
At \(x=65535\), expanded minus and native quinary masses are 8825
and 36791. No asymptotic estimate follows from these finite values.
Closure of this particular rule set is false. A uniform rule or joint
weighted estimate for its remaining root packets is open.

## An equivalent affine-pair alternative and a false height repair

For the plus map consider the assertion, for every positive \(w\),

\[
w\equiv2\pmod3,\quad M(w)<\infty
\quad\Longrightarrow\quad M(6w+1)<\infty.
\tag{8}
\]

It is equivalent to boundedness of all positive integer orbits. One
direction is immediate. For the other choose the least unbounded \(n\).
It is not even, and not \(1\pmod4\): those cases have a smaller
forward iterate, apart from the already bounded value 1. Thus
\(k=\nu_2(n+1)\ge2\) and \(p=(3n-1)/4<n\) is bounded.
Case (1) contradicts unboundedness directly. In case (4), \(p\)
reaches a bounded \(w\) and \(n\) reaches \(6w+1\), contradicting
(8). The minus version uses \(w\equiv1\pmod3\) and \(6w-1\),
with the bounded exceptional value 1. For minus, odd sources congruent
to 3 modulo 4 descend in a complete odd step; the remaining odd sources
have \(k=\nu_2(n-1)\ge2\), so the same switch/pair argument applies.

This alternative induction frame is not a strictly weaker keystone and
is not a premise of the packet identity. Nor should it require the two
orbits to merge: for minus, \(w=1\) and \(6w-1=5\) lie in different
bounded cycles.

A uniform linear maximum transfer is false even on explicit plus
sources. For \(h=6t+5\), \(t\ge0\), put

\[
w=(2^{h-1}-1)/3,\qquad v=6w+1=2^h-1.
\]

Here \(w\equiv2\pmod3\), \(T(w)=2^{h-2}\), and
\(M(w)=2^{h-2}\). The first \(h\) odd steps from \(v\) reach
\(3^h-1\). Hence

\[
\frac{M(v)}{M(w)}\ge\frac{3^h-1}{2^{h-2}}\longrightarrow\infty.
\]

More generally no uniform inequality
\(M(6w+1)\le C(w+M(w)+1)^\beta\) can hold for
\(\beta<\log_2 3\). This argument uses only a proved finite prefix
from \(v\); it makes no claim that \(v\) diverges. The qualitative
boundedness transfer (8) remains open.

## Verification scope and remaining input

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
in packet-only mode replays the rules under the literal maps, retains
unresolved roots, checks the displayed finite masses and vector identities,
and verifies 32 members of the height obstruction. All arithmetic is exact.
The infinite proofs above have author standing, without independent review.

To close the original consumer, the terminal packets need a uniform
actual-path rule or a joint weighted bound, closed under iteration and
accounting for both signs, bounded cycles and joining heights. The
[negative-reserve obstruction](_reserve.md) excludes automatic pre-peak
payment; finitely many added bounded exceptions do not supply the missing
uniform construction.
