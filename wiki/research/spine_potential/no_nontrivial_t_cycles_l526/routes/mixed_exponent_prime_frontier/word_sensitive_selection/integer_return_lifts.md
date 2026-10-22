---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/integer_return_lifts
title: Integer return defects and the exact limit of modular lifting
desc: |
  The least positive integer realizing a word gives a return defect
  with exactly the original gcd. Qualified width control bounds its
  magnitude below the conductor, but leaves zero unresolved. Integer
  lifts close modulo m precisely when gcd(m,Delta) divides the retained
  gcd; lifting cannot supply a new deficient numerator valuation.
tags: []
sources: []
created: 2026-10-21T03:28:39Z
updated: 2026-10-21T03:28:39Z
---

# Integer return defects and the exact limit of modular lifting

**Target and standing.** Author-recorded work by Plasma AI. This attempts
the actual-integer extraction step in the
[proof map](extraction_proof_map.md): construct a nonzero integer smaller
than the original conductor and divisible by its whole gcd. Exact
integer trajectories are retained before any modular projection. The
size bound below is proved on qualified L328 and a complete finite
remainder. Nonvanishing on every remaining integral word is not proved;
indeed the zero case is exactly the original cycle condition. Thus this
is a certificate operation and a mapped failure of its proposed
suppliers, not a new proof of L526 or an easier reformulation of its
hardest link.

## The integer lift and its whole-gcd identity

Let \(w=(e_0,\ldots,e_{K-1})\) have positive entries, set
\(E_i=\sum_{j<i}e_j\), and put
\[
 A=\sum_i e_i,\quad X=2^A,\quad Y=3^K,\quad
 \Delta=X-Y,\quad D=|\Delta|,\quad M=2X,
 \qquad \rho=\sum_{i<K}3^{K-1-i}2^{E_i}.
\]
Initially only \(\Delta\ne0\) is required. Allow a sign
\(c\in\{1,-1\}\) in the exact integer map
\(U_c(n)=(3n+c)/2^{v_2(3n+c)}\). Define
\[
 r=(X-c\rho)Y^{-1}\pmod M,\qquad 1\le r<M.              \tag{1}
\]
The residue is odd, so the representative in (1) exists and is unique.
It is the least positive integer with exactly the prescribed word,
including an odd last endpoint. The modulus is \(2^{A+1}\), not
\(2^A\): the latter alone does not impose that last oddness.

Here is a direct proof. For the length-\(j\) prefix and its remaining
suffix, concatenation gives
\(\rho=3^{K-j}\rho_{\rm pre}+2^{E_j}\rho_{\rm suf}\).
Reducing (1) modulo \(2^{E_j}\) therefore shows that
\(n_j=(3^jr+c\rho_{\rm pre})/2^{E_j}\) is an integer.
For \(j<K\), reducing the same identity modulo
\(2^{E_j+1}\) and using oddness of the suffix numerator shows
that \(n_j\) is odd; \(n_K\) is odd directly by (1).
Consequently every forward valuation is exactly \(e_j\).
Starting at positive \(r\), each forward integer state is positive
for either sign. Conversely any such trajectory satisfies (1) by its
last odd endpoint. The other positive starts are precisely
\(r+Mt\), \(t\ge0\).

For the trajectory from \(r\), define its signed half-return defect
\[
 B=\frac{r-n_K}{2}=\frac{\Delta r-c\rho}{M}\in\mathbb Z.
                                                               \tag{2}
\]
Put \(g=\gcd(D,\rho)\). Since \(M\) is a unit modulo \(D\),
\[
 B\equiv\mu\rho\pmod D,\quad
 \mu=-cM^{-1}\pmod D,\qquad
 \boxed{\gcd(D,B)=g.}                                    \tag{3}
\]
This includes \(B=0\). There is no complementary factor and no
nonunit cancellation. In the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|original
torsion quotient]], \(\beta_w\) maps to \(\rho\), so (3)
is also an exact statement about that word element.

At any prime \(p\mid D\), necessarily \(p\ge5\), put
\(e=v_p(D)\) and \(s=v_p(B)\), with \(v_p(0)=+\infty\).
If \(s<e\), then
\[
 v_p(\rho)=s,\qquad p^{s+1}\mid D,\qquad
 p^{s+1}\nmid\rho.                                      \tag{4}
\]
Equivalently \(\beta_w\notin(h,p^{s+1})\). When \(s\ge e\),
only saturation through \(p^e\) follows; the exact higher numerator
valuation is not supplied. For nonzero \(B\), (3) gives the full bound
\(g\le |B|\).

## The size estimate closes; the zero case does not

Assume now \(c=1\), \(K\ge2\), \(K<A<2K\), and
\(\Delta>0\). On the qualified width input below,
\[
             0<\rho/\Delta<M,\qquad |B|<\Delta.          \tag{5}
\]
This holds for every rotation, without primitivity or integrality.

Every positive word in a cell satisfies the exact envelope
\[
 \rho\le R_{K,A}:=
 3^{K-1}+2^{A-K+1}(3^{K-1}-2^{K-1})
 <2^{A-K}3^K.                                           \tag{6}
\]
Indeed \(E_i\le A-K+i\) for \(i\ge1\), and all these maxima
are attained together by putting every excess exponent in the first
letter. The geometric sum gives (6).

[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
qualified width bound]] \(2^A/\Delta<1024K^{14}\), by the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|width-lemma
derivation]]. Hence
\[
 \frac{\rho}{\Delta M}<\frac{512K^{14}}{2^K}.             \tag{7}
\]
At \(K=512\) the right side is \(2^{-377}<1\).
Its ratio at successive integers is less than
\(K/(2(K-14))\le128/249<1\), using the binomial series bounded
by the geometric series with ratio \(14/K\).

For \(2\le K<512\), all cells \(K<A<2K\) with
\(2^A>3^K\) are checked directly by the integer inequality
\(R_{K,A}<2^{A+1}(2^A-3^K)\). There are 54038 such cells;
the largest ratio is \(1121/6656<1\), at \((5,8)\).
The [evidence entry point](evidence/_index.md) reruns this complete
remainder from the formula, rather than enumerating words or reading
cached results. The reduction (6) covers every word in each cell.
L328 retains its tier-1 derivation and its unverified published-source
proof and computation qualification. No Hercher period floor or
p-adic source bound is used for (5).

Since \(r\) and \(\rho/\Delta\) both lie in \((0,M)\),
(2) proves the second part of (5). Thus a nonzero \(B\) selects
an omitted original prime power by (3)--(4). But under the same size
bound,
\[
 B=0\quad\Longleftrightarrow\quad
 \Delta\mid\rho\quad\Longleftrightarrow\quad
 r=n_K=\rho/\Delta.                                    \tag{8}
\]
For the reverse implication, the integral fixed point is odd, since
\(\rho\) and \(\Delta\) are odd, belongs to the residue class
(1), and lies below \(M\). It must therefore be \(r\).
On the primitive domain other than \((2)\), (8) is precisely the
original nontrivial-cycle question. The established size bound does
not make the nonvanishing obligation easier.

## Word-sensitive valuations and sign controls

The word names below refer to the exact words on the
[bounded-digit page](bounded_digit_carries.md); their full inputs also
remain in the tracked evidence.

| Word | \(r\) | \(n_K\) | \(B\) | Original \(g\) | Selection |
| --- | --- | --- | --- | --- | --- |
| First \((17,27)\) word | 75011819 | 72174077 | 1418871 | 1 | 5 |
| Second \((17,27)\) word | 195357791 | 187967251 | 3695270 | 5 | 71 |
| Original \((6,10)\) word | 1391 | 991 | 200 | 5 | 59 |
| Twin word, \(c=1\) | 4079 | 4357 | -139 | 139 | none |
| Twin word, \(c=-1\) | 17 | 17 | 0 | 139 | none |

The first two words share \(D=5077565\) and \(\mu=4300839\),
but their return defects have different divisibility. The first omits
5, which the second saturates. At each displayed selected prime,
\((v_p(D),v_p(\rho),v_p(B),v_p(\mu))=(1,0,0,0)\).
The orders of \((2,3,\mu)\) are respectively
\((4,4,2)\) modulo 5, \((35,35,10)\) modulo 71, and
\((58,29,29)\) modulo 59. The \((6,10)\) control retains
5 and selects the factor 59 lost by a one-component carrier.

On the retained word \((1,2,2)^5(2,1,2)^{20}\),
\[
 B=27618890173265792047988959493567686645,
 \qquad (v_5(D),v_5(\rho),v_5(B),v_5(\mu))=(3,1,1,0).
\]
It selects 25 from the original \(5^3\). Unlike the earlier
difference certificate, its multiplier is a unit. The orders of
\((2,3,\mu)\) are \((20,20,5)\) modulo 25 and
\((100,100,25)\) modulo 125. Equation (3) still retains every
unselected component, giving the exact gcd 3841105.

The actual twin trajectory is
\(17,25,37,55,41,61,91,17\), with \(c=-1\).
It is integral and has zero defect; the positive-sign lift of the
same word has \(|B|=D=139\). Neither is excluded by the
positive-conductor size statement or the local criterion.

## Attempt to force a positive defect

A proposed supplier was that a positive total conductor forces
\(B>0\) at the least integer lift. It fails on the exact word
\[
 (4,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3).
\]
It has \((K,A)=(17,27)\), \(r=165\),
\(\rho=1106233681\), \(n_K=167\), and \(B=-1\).
Every branch is an actual positive integer branch. This refutes the
sign proposal, not nonvanishing and not a statement requiring cyclic
closure. Taking \(|B|\) repairs the sign of the certificate but
does not resolve (8).

Requiring the initial integer to be prime to 3 does not repair it.
The retained word \((2,2,2,3,2,1,1,1,1,2,2,1,2,1,1,2,1)\)
has least lift 257, last endpoint 263, \(\rho=2110240573\),
the same conductor 5077565, and \(B=-3\). Every state is
positive, odd and prime to 3, and all its states are distinct.

A different repair restricts to the first shortcut coefficient dip.
For a shortcut parity prefix of length \(j\), write
\(T^j(n)=(3^a n+C)/2^j\), and let \(r_*>1\) be the least
member exceeding 1 in its parity class. The required first-dip
inequality is
\[
                   (2^j-3^a)r_*>C.                     \tag{9}
\]
Requiring (9) for every first-dip class is the coefficient-stopping
conjecture, not a new consequence of (5). The
[[theory/models_computation/L22_sigma_chi_agreement/_index|tier-1 L22
result covers only first coefficient dips through shortcut level 30]].
Its [[research/models_computation/sigma_chi_agreement_l22/doors/beyond_level_30/_index|unbounded boundary]]
owes exactly the uniform least-class margin. This comparison uses the
claim's recorded scope; it does not extend its finite audit.

[[../library/lagarias_1985_generalizations/_index|Lagarias's original
1985 survey, Section 2.3, states the conjecture and Theorem E's
least-class exception]]. The source is claims checked, its proof
unverified here. Its eventual estimate leaves the least member,
just as (5) makes every lift \(r+Mt\), \(t\ge1\), descend
while leaving \(t=0\). The attempt to use width to settle that
last case therefore stops at a known missing estimate. No new
first-dip census is used to claim progress. The \(165\to167\)
control has first shortcut dip 2, where it does descend; it is not
a counterexample to (9).

## Attempt to obtain the missing information from modular closure

The next supplier retained actual integer rows and demanded that the
last endpoint match the first modulo selected integers. The exact
lifting calculation settles what this adds.

For \(t\ge0\), the path starting at \(r+Mt\) has states
\[
 n_j(t)=n_j(0)+3^j2^{A+1-E_j}t,
 \qquad B(t)=B+\Delta t.                               \tag{10}
\]
All prescribed valuations remain exact, and all states grow beyond
any fixed cutoff as \(t\) grows. For a positive integer \(m\),
\[
 \boxed{\exists t\ge0:\ B(t)\equiv0\pmod m
       \quad\Longleftrightarrow\quad \gcd(m,D)\mid g.}   \tag{11}
\]
Indeed a linear congruence in (10) is solvable exactly when
\(d=\gcd(m,D)\) divides \(B\); by (3), this is equivalent
to \(d\mid g\). When it is solvable, its complete solution is
\[
 t\equiv -(B/d)(\Delta/d)^{-1}\pmod{m/d}.               \tag{12}
\]
The case \(m/d=1\) imposes no restriction. This gives arbitrarily
large positive integer paths with endpoint difference divisible by
\(2m\), without asserting exact closure.
They may also start prime to 3. If \(3\mid m\), closure modulo
3 enforces that condition, because the last odd endpoint is prime
to 3. If \(3\nmid m\), the period in (12) is prime to 3 and
one can avoid the single forbidden residue of \(t\). Every later
state is automatically prime to 3.

At a conductor prime \(p\), the truncated valuation
\[
            \min\{v_p(B(t)),v_p(D)\}
             =\min\{v_p(\rho),v_p(D)\}                 \tag{13}
\]
is independent of the lift. If it is deficient, every lift has that
same exact valuation. If it is saturated, some lifts have valuation
exactly \(v_p(D)\), but none acquires a deficit below it. Thus
lifting within the actual itinerary cannot manufacture the numerator
valuation that the selector needs.

For the \((6,10)\) control, closure modulo 5 is possible, whereas
closure modulo 59 or 295 is impossible. For the \((75,125)\)
control, closure modulo 5 is possible and closure modulo 25 is
impossible. These tests keep the original component, including its
multiplicity. A collection of moduli replaces \(m\) by their lcm
in (11), and leaves every untested conductor component explicit.
Using \(m=D\) makes modular feasibility equivalent to original
integrality; it does not prove an omission.

There is also an exact unbounded control for every fixed \(m\).
Remove its factors 2 and 3 to obtain \(m_0\). Choose \(K\ge3\)
with \(2^K\equiv3^K\equiv1\pmod{m_0}\), vacuously if
\(m_0=1\), and take \(w=(1,2,\ldots,2)\) of length \(K\).
Then
\[
 A=2K-1,\quad \Delta=2^{2K-1}-3^K>0,\quad
 \rho=\Delta+2\cdot3^{K-1},\quad g=1.
\]
The word is primitive. Since \(2\Delta\equiv-1\pmod{m_0}\)
and \(\Delta\) is prime to 6, \(\gcd(m,\Delta)=1\).
Its canonical values are explicitly
\[
 r=\frac{2\cdot4^K+1}{3},\qquad
 n_K=1+4\cdot3^{K-1},\qquad B=\frac{2\Delta-1}{3}.
\]
Equations (10)--(12) supply arbitrarily large exact integer paths
with this word, closing modulo \(2m\), but never closing exactly.
Their states can all be distinct. After the first step, exponent
2 makes states above 1 strictly decrease. Equality with the initial
state would close a prefix \((1,2,\ldots,2)\); prefixes of length
1 or 2 have a negative fixed point, and every longer one has the
displayed gcd 1 and conductor at least 5, hence no integral fixed
point. Taking a sufficiently large admissible lift keeps every
state above 1 and prime to 3.
These are not integral-cycle survivors. They refute a supplier that
replaces exact endpoint matching by any fixed modular test, even
after preserving positivity, the actual unit forcing, a primitive
word, distinct states and a positive total conductor. This leaves open
a theorem that selects a deficient component from additional word
information.

## Post-mortem and remaining obligation

Canonical lifting carries the whole original gcd and makes the size
comparison uniform on its qualified input. Its deciding remaining
case, however, is \(B=0\), exactly (8). No target case was removed
by giving this zero a new representation. The all-word positive-sign
proposal fails on an integer path; the first-dip repair returns to
the known least-residue margin; and modular lifting has the exact
criterion (11), which requires rather than supplies a deficient
original component.

The supported choice is to retain (3)--(4) as a simple valuation
certificate and to reject these three proposed uniform suppliers.
A retry of the first-dip route needs a proved uniform margin at the
least class member. A retry of modular closure needs new arithmetic
forcing \(\gcd(m,D)\nmid g\) for a specified word-dependent
\(m\); a stronger conductor valuation cap alone does not do so.
Direct nonvanishing in (8), without an additional construction or
estimate, remains the original problem. None of these attempts
advances the hardest extraction link on the surviving integral
complement. The earlier bounded-combination and structured-family
operations remain available at their recorded scopes.

The [exact evidence](evidence/_index.md) checks the same-cell
valuations and orders, both signs of the twin, the negative defect,
the full size remainder, the CRT feasibility classes, lift valuation
invariance and instances of the fixed-modulus family. Those checks
do not establish nonvanishing or verify any source proof.
