---
name: theory/models_computation/L7712_minplus_source_quotient_certificate/_proof
desc: "Canonical quotient tracking, monotone min-plus propagation, uniform boundary payment and the exact nonunit lift prove sufficiency."
tags: []
sources: []
created: 2026-10-27T15:49:09Z
updated: 2026-10-27T15:49:09Z
---

# theory/models_computation/L7712_minplus_source_quotient_certificate/_proof

This is the author-recorded proof of
[[theory/models_computation/L7712_minplus_source_quotient_certificate/_index|L7712]].
All matrix entries are natural costs or genuine infinity, except that the
comparison bounds \(C\) may have negative finite entries. Nonempty seeds,
a finite outgoing edge from every state for each digit, and finite final
costs give at least one finite natural path on every canonical word.
Thus each \(F_h\) is a total natural-valued function.

## Faithful source and quotient semantics

After a source prefix of at least two ternary digits the quotient by two
has started. Write \(n=2a+c\), \(c\in\{0,1\}\). Appending a trit
\(d\) gives

\[
\left\lfloor\frac{3n+d}{2}\right\rfloor
=3a+\left\lfloor\frac{3c+d}{2}\right\rfloor.
\]

The last term is the actual next quotient digit \(e\). There are no
extra leading zero states after this point. The leading source digit
and residue modulo six update exactly as in the statement. Every longer
canonical source grows from one of the six two-digit integers. Hence the
finite seed obligations concern the actual pair of vectors of the same
ordinary integer, not two independently chosen words.

Set \(u=v(\lfloor n/2\rfloor)\). If \(u\leq C_qv\), then
associativity and monotonicity give

\[
u'=M_eu\leq M_eC_qv\leq C_{q'}M_dv=C_{q'}v'.
\]

Induction proves the invariant for all ordinary sources of length at least
two, including prefixes divisible by three. The unit condition is imposed
only at the complete source boundary.

## Boundary and lift

For even \(n\) the target is the quotient. For odd \(n=2a+1\),
\(T(n)=3a+2\), so its canonical word is the quotient word followed by
the digit two. Thus its raw output is \(oE_qu\). The terminal override
at one can only lower a raw nonnegative output. The bound
\(oE_qC_q\leq o-\delta\) therefore implies
\(F(T(n))\leq F(n)-\delta\).

At one final control state, the earlier coordinates are all nonincreasing
and the specified coordinate decreases by at least one. If an earlier
coordinate already decreases it pays the lexicographic comparison;
otherwise the specified one does. The short unit edge \(2\to1\) is
checked separately. This proves every halted unit edge.

The unit domain is forward invariant. For a unit put \(e(n)=n\) and
\(\tau(n)=0\). For \(3\mid n\), let \(m\) be its odd part and put

\[
e(n)=\frac{3m+1}{2},\qquad \tau(n)=v_2(n)+1.
\]

Then \(e(n)\) is a unit. A nonunit even edge leaves \(e\) unchanged
and reduces \(\tau\) by one. A nonunit odd edge reaches \(e(n)\)
and changes \(\tau\) from one to zero. Consequently
\((F(e(n)),\tau(n))\) decreases on every halted positive edge.
A finite lexicographic product of natural numbers is well founded: its
first coordinate can decrease only finitely often, after which the same
argument applies inductively to the remaining coordinates. The orbit
must halt, and the only omitted source is one. This proves the conditional
conclusion.

## Finite unions are a genuine repair

The same proof allows finitely many \(C_{q,j}\) at each control state.
Each actual seed pair must belong to one cone. For every whole source
cone and digit choose one target cone and verify
\(M_eC_{q,j}\leq C_{q',j'}M_d\). A uniform payment index is required
for each final cone. Induction selects cones along the same source word;
it never selects a different integer. Checking separate generators with
different payment indices is insufficient.

One cone can lose necessary target-state information. For \(m\geq1\),
let \(v=(1,1)\) and consider \(u=(0,m)\) and \(u=(m,0)\).
Both have smaller scalar minimum. A single matrix \(C\) bounding both
pairs has every entry at least \(m-1\), whereas scalar payment would
require each column minimum at most \(-1\). This is impossible. Two
cones suffice:

\[
C_0=\begin{pmatrix}-1&-1\\\infty&\infty\end{pmatrix},\qquad
C_1=\begin{pmatrix}\infty&\infty\\-1&-1\end{pmatrix}.
\]

They cover the two pairs and each pays. If \(P\) swaps target coordinates
and the source is unchanged, \(PC_0=C_1I\) and \(PC_1=C_0I\).
These are whole-cone identities for every \(m\), not finite samples.
They establish the usefulness of a finite-union repair, but give no
Collatz cover.

## Controls and the positive offset

The native odd boundary for \((bn+\epsilon)/2\), in base \(b\),
appends \((b+\epsilon)/2\) to the quotient. Thus \(3x-1\) appends
one, \(3x+1\) appends two, and \(5x+1\) appends three in base five.
The actual signed cycle \(5\to7\to10\to5\) and quinary cycle
\(13\to33\to83\to208\to104\to52\to26\to13\) lie in
their respective unit domains and contradict any strictly decreasing
natural tuple. Their composite maps are \((9x-5)/8\) and
\((125x+39)/128\), fixing the stated integers. No certificate for these
controls can satisfy all the corresponding boundary conditions.

The retained halving certificate has scalar
\(2(L-1)+l-1\), where \(L\) is ternary length and \(l\) its
leading digit. If halving preserves length then the leading digit drops
from two to one; if it reduces length then the loss of two pays even a
possible unit leading-digit increase. Hence it strictly decreases. Its
finite cone inequalities are independently replayed. The positive ternary
offset enters the Collatz theorem through the append-two condition;
finding matrices that exploit it remains the missing construction.
