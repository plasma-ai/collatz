---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/return_transfers
desc: "Source-dependent first-passage transfers, positive increments, exact wrap obstructions and a qualified noncancellation trace theorem."
tags: []
sources: []
created: 2026-10-28T04:05:31Z
updated: 2026-10-28T04:05:31Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/return_transfers

***

This is a sufficient route to ordinary cycle exclusion, not a proved weaker
subproblem. Each odd cut of a hypothetical cycle has a first completed odd
step at which its linear coefficient contracts, within one period. If every
nonterminal first-passage least realizer strictly descends, all such returns
on ordinary inputs above one descend; their finite cut graph has a directed
cycle, a contradiction. The sufficient uniform sign assertion is open.

Only odd endpoints are used. No equivalence with a shortcut-map stopping-time
conjecture whose first dip can end at an even value is asserted.

## Exact transfer and danger strip

A first-passage word satisfies \(S_j<j\log_2 3\) for \(0<j<K\),
and \(A>K\log_2 3\). Set

\[
D=2^A-3^K,\quad M=2^{A+1},\quad
R=[\rho D^{-1}]_M,\quad C=(DR-\rho)/M.
\]

The ordinary trajectory starting at \(R\) ends at \(R-2C\), and
the half-drop at \(R+Mt\) is \(C+Dt\). For the terminal word \((2)\),
\(R=1,C=0\), but its higher realizers strictly descend. When \(K>1\),
the initial exponent is one and the least realizer cannot be one.

First-passage prefixes give

\[
\rho=3^{K-1}\sum_{j<K}\frac{2^{S_j}}{3^j}<K3^{K-1},
\qquad \rho/M<K/6,\qquad -K/6<C<D.
\]

The first bound is non-strict at \(K=1\), without affecting the others.
A bad first-passage return consequently rises by less than \(K/3\).

At fixed \((K,A)\), every first-passage composition can be obtained from
\((1^{K-1},A-K+1)\) by adjacent transfers of one exponent unit to the
left, staying below the target prefix ceilings. For example, raise the
greatest deficient prefix. Its next exponent is at least two, so the move is
legal, and the sum of prefix deficiencies decreases. The base margin is
positive, apart from the terminal word, by the qualified one-block inequality
in the [image analysis](image_and_returns.md).

A move at positions \(j,j+1\), with \(S=S_{j+1}\), changes exactly
one numerator summand:

\[
T=\rho'-\rho=3^{K-j-2}2^S,\quad Q=[TD^{-1}]_M,\quad
\varepsilon=\lfloor(R+Q)/M\rfloor,\quad \Delta=(DQ-T)/M.
\]

Here \(0<Q<M\), \(\varepsilon\in\{0,1\}\), and

\[
R'=R+Q-\varepsilon M,\qquad
C'=C+\Delta-\varepsilon D. \tag{W}
\]

All residues come from the same source recurrence. The unresolved inequality
is positivity of \(C(\text{base})+\sum\Delta-D\sum\varepsilon\),
or a cyclic-source substitute sufficient for the return graph. At an adverse
wrap the dangerous endpoint occurs within

\[
D-\rho'/M\le C+\Delta\le D.
\]

The left endpoint is a harmless enclosing bound; actual realizers have
\(C'>-\rho'/M\). This strip has width below \(K/6\). No uniform
argument prevents an exact hit at \(C'=0\).

## Positive increments, conditional on the effective measure

The precise external premise is
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's strict effective measure]],
\(A-K\log_2 3>1/(360K^{133/10})\). Its published-Rhin source proof is
not reconstructed here; this qualification applies to every all-length
conclusion in this section and the trace theorem below.

For all positive-conductor pairs with \(K\ge2\), this premise gives

\[
D^2>3^{K-1}/2. \tag{G}
\]

For \(K\le160\), the evidence checks the least admissible \(A\);
larger \(A\) only increases \(D\). For \(K\ge160\),
\(D>3^K/(540K^{133/10})\), using \(\log2>2/3\) and
\(2^\delta-1>\delta\log2\). The exact threshold is
\((2\cdot3^{161})^5>540^{10}160^{133}\); its ratio increases because
\(161^{27}<3\cdot160^{27}\).

Under (G), every permitted first-passage transfer has \(0<\Delta<D\).
For the lower bound write \(Q=2^S u\), with \(u\) positive odd.
The congruence defining \(Q\) gives

\[
3^{j+2}u+1=t2^{A+1-S},\qquad t\ge1.
\]

If \(\Delta\le0\), then \(Du\le3^{K-j-2}\), hence
\(D\le3^{K-j-2}\). Multiplying the displayed congruence by \(D\)
and using this inequality gives \(Dt\le2^{S-1}\). Since the first-passage
prefix has \(2^S<3^{j+1}\), these bounds contradict (G). The upper bound
follows from \(Q<M\) and \(T>0\). Positive increments alone still allow
the subtraction of \(D\) at a wrap.

## Counterexamples to proposed sign repairs

The legal move \((1,1,3)\to(1,2,2)\) changes \(C=4\) to \(C=3\),
with \(D=5,M=64,T=4,Q=52,\Delta=4,\varepsilon=1\). Thus ordinary
margin is not monotone. Summing over rotations is not monotone either:
\(1114\to1123\), with \(D=47,M=256\), changes
\((26,39,35,29)\) to \((1,25,14,34)\), and sum 129 to 74.

The coefficient-only bound \(H=K3^{K-1}/D\) cannot replace the exact
fixed point in a realizer-floor argument. The first-passage segment from 27
has \(K=37,A=59\), ends at 23, and has

\[
p=1100931843921811423/126176846412426125<27,
\]
\[
H=5553501505988967477/126176846412426125>27.
\]

The least realizer is 27 and its margin is two. The segment from 63 has
\(K=34,A=54\), ends at 61, and has margin one. These are ordinary integer
fixtures, not independently assembled residues.

Positive base and positive increments alone also fail in nearby offset maps.
For \(3x+71\), the first-passage word \((1,2,1,2,4)\) closes the
positive cycle \((29,79,77,151,131)\). With \(D=781,M=2048\), a
legal path \(11116,11125,11134,11224,12124\) has margins
\(710,142,568,497,0\). Its increments are \(213,426,710,284\),
all positive, and even \(2D^2>71^2 3^4\) holds.

Requiring every normalized coordinate of the final complete source to exceed
one does not repair this abstract implication. For \(3x+233\), take
\(w=(1,2,1,2,1,1,2,3)\), \(D=1631,M=16384\). The normalized
\(3x+1\) list has rotation numerators
\((11557,18151,14021,21847,16793,26005,39823,30275)\) and quotient
numerators \((3297,3913,2303,15953)\), all exceeding \(D\).
Multiplying by 233 gives an ordinary closed source starting at 1651.
The one-block base margin is 932, all 194 legal transfers in this
\((K,A)=(8,13)\) cell have positive increments, and 13 words have zero
margin. The increment set is \(\{233,466,699,932,1165,1398\}\).

These are counterexamples to the abstract sign-and-height premises, not to
\(3x+1\) zero avoidance. For offset one each increment is a unit modulo
\(D\), because \(\Delta\equiv-T/M\pmod D\); the offset-233 example
does not preserve that extra property. No zero-avoidance theorem from that
unit property is proved here.

## Complete-rotation trace without signed cancellation

For one word use the same modulus \(M=2^{A+1}\) at all cuts and put

\[
R_i=[\rho_iD^{-1}]_M,\qquad C_i=(DR_i-\rho_i)/M,
\qquad\Psi=\sum_i C_i.
\]

Conditional on (G), one has \(\Psi\ge0\), with equality exactly when
\(D\mid\rho_0\). This theorem does not exclude the integral zero fibre.

At fixed \(K,A\), the sum of rotation numerators is maximized at a one-block
word. Holding two exponent coordinates' sum fixed makes the objective
\(b2^u+c2^v+\text{constant}\), with \(b,c\ge0\), so convexity moves
a maximum to \(u=1\) or \(v=1\). Repetition leaves one larger coordinate.
Direct summation gives

\[
\sum_i\rho_i/M\le
H(K,A)=\frac{2(2^{A-K}-1)(3^K-2^K)-KD}{2^{A+1}}
<(3/2)^K-1.
\]

The individual maximum is at most
\(3^{K-1}+2^{A-K+1}(3^{K-1}-2^{K-1})\). Both bounds, after division by
\(M\), decrease with \(A\). Guard (G) gives \(D>3(3/2)^K\) for
\(K\ge14\), since \(4^{14}>54\cdot3^{14}\) and the ratio increases.
Exact minimal-weight checks for \(K\le13\) show
\(\rho_i/D<M/3\) universally and \(D>3H\), except \((K,A)=(5,8)\).
The latter exception has 35 positive compositions; all have positive trace,
with minimum 25 at \((1,1,3,1,2)\), whose margins are \((4,6,9,5,1)\).

For integer carries \(t_i\), the source recurrences give

\[
2^{e_i}R_{i+1}-3R_i-1=Mt_i,\qquad
2^{e_i}C_{i+1}-3C_i=Dt_i.
\]

If both adjacent margins are negative, \(R_i<x_i<M/3\) makes
\(t_i\ge0\), while \(C_i>-\rho_i/M>-D/3\) makes \(t_i<1\).
Thus \(t_i=0\). A wholly negative vector would close under the homogeneous
multiplier \(3^K/2^A<1\), impossible. A zero margin implies
\(D\mid\rho_i\), hence all rotations integral; their height below
\(M\) then gives all margins zero.

A nonzero vector with a negative entry must therefore have a
positive-to-negative edge. There \(t_i\le-1\), so
\(3R_i+1\ge M+2\) and \(C_i>D/3-\rho_i/M\). Every negative
margin is greater than \(-\rho_j/M\), whence, outside the finite exception,

\[
\Psi>D/3-\sum_j\rho_j/M>0.
\]

A nonzero vector with no negative entries already has positive sum. This
proves the theorem and its exact zero condition.

## Exact scope and continuation

The shared [evidence](evidence/_index.md) retains the finite transfer domains,
the complete exceptional trace cell and signed-margin witnesses through 165,
257 and 1071. The trace theorem prevents cancellation of positive and negative
margins; it does not prove that one margin is nonzero on an ordinary cycle.
On such a cycle all \(R_i=x_i\), all \(C_i=0\), and \(\Psi=0\).

The remaining return-transfer question is correlation of the exact source
numerator with the accumulated wrap count, not the relative width of the danger
strip. A numerical census with positive margins does not answer it. An
alternative [energy construction](_index.md) uses full cyclic joining and odd
weights; its universal strict-interval/noncollision selector is also open.
