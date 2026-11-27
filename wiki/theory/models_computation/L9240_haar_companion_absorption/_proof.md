---
name: theory/models_computation/L9240_haar_companion_absorption/_proof
title: "Proof of almost-sure companion absorption"
desc: "The exact chain returns to a finite set and every finite state has an absorbing cylinder."
tags: []
sources: []
created: 2026-10-28T07:05:32Z
updated: 2026-10-28T07:05:32Z
---

# Proof of almost-sure companion absorption

***

## Exact coordinates and Haar bits

Put \(r=3^k\), \(d=N/3^{\max(-k,0)}\). Direct substitution of the
two microsteps gives

\[
r'=(A'/A)r,\qquad d'=(A'd+B'-r'B)/2.
\]

This is the integer transition on the claim card. The stated exponent and
evenness follow by the four possible pairs of ternary exponents and the
parity \(\beta'\equiv\beta+N\pmod2\). On every exposed finite
cylinder the current first coordinate is an affine image with odd slope
after the consumed power of two has been divided out. It is therefore
Haar conditional on the past. Its next parity is a fresh fair bit.

For the companion initialization, a hit at \((0,0,0,0)\) says the two
exact affine germs agree at a common binary clock and both are at full
letter boundaries. The count and numerator interpretation follows from
[[theory/models_computation/L9238_zero_head_companions/_index|L9238]]. Restricting the initial input to the even coset
merely fixes its first bit; the ensuing finite relative state is still
covered by the theorem.

## Transverse drift

Absolute values, square roots and logarithms in the drift argument are
ordinary real ones applied to the rational relative coordinates. Haar
measure and the exposed input cylinders remain 2-adic.

Set

\[
D=\frac d{1+r}=\frac N{1+3^{|k|}},\quad V=\sqrt{|D|},\quad
\rho=\frac{1+\sqrt3}{2\sqrt2}<1.
\]

The transition has \(D'=MD+c\), where

\[
M=\frac{A'(1+r)}{2(1+r')},\qquad
c=\frac{B'-r'B}{2(1+r')},\qquad |c|\le\tfrac12.
\]

When the two ternary exponents agree, the two possible multipliers are
\(1/2,3/2\). Otherwise they are

\[
M_1=\frac{3(1+r)}{2(3+r)},\qquad
M_2=\frac{3(1+r)}{2(1+3r)}.
\]

Their sum \(s=6(1+r)^2/(3r^2+10r+3)\) is at most 2, and
their product is \(3s/8\). Consequently
\((\mathbb E\sqrt M)^2=(s+2\sqrt{3s/8})/4\le\rho^2\).
The same bound holds in the equal-exponent case. Subadditivity of the
square root gives

\[
\mathbb E(V'\mid\text{state})\le\rho V+1/\sqrt2
\le (31/32)V+1. \tag{1}
\]

The rational rounding follows from
\((449/256)^2>3\) and \(1/2+449/1024=(31/32)^2\).
Let

\[
\mathcal A=\{V\le64\}
=\{|N|\le4096(1+3^{|k|})\}.
\]

Outside \(\mathcal A\), the right side of (1) is at most
\((63/64)V\). Killing the process on entry into \(\mathcal A\)
therefore gives, from any initial state outside it,

\[
\mathbb P(T_{\mathcal A}>t)
\le (V_0/64)(63/64)^t. \tag{2}
\]

In particular the hit is almost surely finite. This is a return statement
about the joint state, not optional sampling of a bound valid only at
deterministic times.

## Activity and pauses

Let \(I=(N+p+q)\bmod2\). The first coordinate's ternary increment is
\(\beta\mathbin{\mathrm{xor}}p\); the second's is
\(\beta\mathbin{\mathrm{xor}}(N\bmod2)\mathbin{\mathrm{xor}}q\).
If \(I=0\), both bit outcomes leave \(k\) unchanged; if \(I=1\),
they change it by \(-1,+1\) with equal probability. Hence

\[
\mathbb E(\Delta k\mid\text{state})=0,\qquad
\mathbb E((\Delta k)^2\mid\text{state})=I. \tag{3}
\]

For \(k\ne0\), let \(v=v_2(3^k-1)\). Odd-power factorization and
repeated squaring give \(v=1\) for odd \(k\), and
\(v=2+v_2(k)\) for even \(k\), also for negative \(k\). Thus
\(v\le2+\log_2|k|\).

When \(p=q\), no activity for \(L\) successive steps means that the
two coordinates expose identical itinerary bits. Since every common
numerator slope is odd, this is exactly
\((3^k-1)x+d\equiv0\pmod{2^L}\). Its conditional Haar probability is
zero if \(v_2(d)<\min(v,L)\), and otherwise
\(2^{\min(v,L)-L}\), at most \(2^{v-L}\).

When \(p\ne q\) and the current step is inactive, exactly one bit
synchronizes the phases and the other leaves them different. The chance
to stay inactive and asynchronous for \(m\) steps is at most \(2^{-m}\).
If synchronization occurs by time \(m\), condition on that history and
apply the preceding bound to the next \(m\) steps. Taking \(m=v+3\)
proves

\[
\mathbb P(\text{no active step before }n(k))\le
2^{-m}+2^{v-m}\le3/16<1/4,\qquad n(k)=2v+6. \tag{4}
\]

The bound also covers equal initial phases, and
\(n(k)\le2\log_2|k|+10\). At the first active step the direction is
still a fresh fair choice. Choosing the direction toward zero at each
successive active step thus gives a finite positive-probability path
from any nonzero \(k\) to \(k=0\). This is accessibility; recurrence
requires the next argument.

## A sampled martingale with controlled increments

Start in \(\mathcal A\). Run \(n=n(k)\) microsteps, using \(n(0)=8\),
then stop at the first visit to \(\mathcal A\) at or after time \(n\).
Write \(\tau=n+H\). Iterating (1) gives \(\mathbb E V_n\le64\).
Conditioning at time \(n\) and using (2) gives the unconditional bound

\[
\mathbb P(H>t\mid\text{starting state in }\mathcal A)
\le(63/64)^t. \tag{5}
\]

This does not condition on a specially selected later value of \(k\).
In particular \(H\) is stochastically dominated by a positive geometric
variable of mean 64, whose first three moments are at most
\(64,2\cdot64^2,6\cdot64^3\).

Since \(|k_t-k_0|\le t\), (5) justifies optional stopping by dominated
convergence for \(k_t\) and for
\((k_t-k_0)^2-\sum_{j<t}I_j\). With \(\Delta=k_\tau-k_0\), (3),
(4) and the moment bounds yield

\[
\mathbb E\Delta=0,\qquad
\mathbb E\Delta^2=\mathbb E\sum_{j<\tau}I_j\ge3/4\quad(k\ne0),
\qquad
\mathbb E|\Delta|^3\le\mathbb E\tau^3\le(n+192)^3. \tag{6}
\]

Sampling successively by this state-dependent rule defines a countable
Markov chain entirely in \(\mathcal A\). The final bound follows by
expanding \((n+H)^3\) with the displayed first three moment bounds.

## Return to a finite set

For \(f(k)=\log(1+|k|)\), \(k\ne0\), \(t=1+|k|\) and any integer
\(\Delta\),

\[
f(k+\Delta)-f(k)\le
\frac{\operatorname{sgn}(k)\Delta}{t}
-\frac{\Delta^2}{2t^2}+\frac{9|\Delta|^3}{t^3}. \tag{7}
\]

For \(|\Delta|\le t/2\), the sign does not cross zero and Taylor's
theorem bounds the cubic remainder by \((8/3)|\Delta|^3/t^3\).
For larger increments use
\(f(k+\Delta)-f(k)\le|\Delta|/t\). Writing \(z=|\Delta|/t\ge1/2\),
the remainder after subtracting the linear and quadratic terms is at
most \(2z+z^2/2\le9z^3\).

Set \(K=2^{32}\). If \(2^j\le|k|<2^{j+1}\), \(j\ge32\), then
\(n+192\le2j+204\) and

\[
\frac{9(2j+204)^3}{2^j}<\frac3{16}.
\]

The latter is an integer check at \(j=32\), and the left side decreases
thereafter because \((270/268)^3<2\). Combining (6) and (7) gives

\[
\mathbb E(f(k_{\mathrm{next}})-f(k)\mid\text{state})
\le-\frac3{16(1+|k|)^2}\quad (|k|\ge K). \tag{8}
\]

The set \(\mathcal F=\mathcal A\cap\{|k|<K\}\) is finite: both
integer coordinates and both phases have finite ranges. Its enormous
size is irrelevant to this qualitative proof.

No finite subset of sampled states outside \(\mathcal F\) can be
closed. At a state with maximal \(k\) in such a subset, the martingale
property would force \(k_{\mathrm{next}}=k\) almost surely, contrary
to the positive variance in (6). Hence every finite annulus
\(\mathcal A\cap\{K\le|k|<M\}\) is exited almost surely: otherwise
the finite chain killed on exit would contain a closed class.

Stop the nonnegative supermartingale \(f\) on hitting \(\mathcal F\)
or \(|k|\ge M\). Optional stopping at bounded times followed by Fatou's
lemma gives

\[
\mathbb P(\text{hit }|k|\ge M\text{ before }\mathcal F)
\le\frac{f(k_0)}{\log(1+M)}.
\]

A path that never hits \(\mathcal F\) must exit every finite annulus
through the outer boundary. Letting \(M\) tend to infinity proves an
almost-sure hit of \(\mathcal F\) from every state in \(\mathcal A\).
Together with (2), this holds from every finite state.

## Finite accessible cylinders

It remains to show a positive-probability path to the target from each
state. Equation (4) supplies a path to \(k=0\), so write \(y=x+N\).
The following cylinders end at \(k=0,p=q=0\), with common counts
\((a,b)\) and translation \((3^aN+c)/2^b\). The column \(x\) gives
the initial residue modulo \(2^b\).

| initial phases | condition on \(N\) | \(x\) | \(b\) | \(a\) | \(c\) |
| --- | --- | --- | --- | --- | --- |
| (0,1) | odd | 1 | 1 | 1 | -1 |
| (0,1) | 0 mod 8 | 1 | 3 | 1 | 0 |
| (0,1) | 2 mod 8 | 5 | 3 | 2 | -2 |
| (0,1) | 4 mod 8 | 4 | 3 | 2 | -4 |
| (0,1) | 6 mod 8 | 6 | 3 | 1 | -2 |
| (1,1) | even | 1 | 1 | 0 | 0 |
| (1,1) | 1 mod 8 | 7 | 3 | 2 | -1 |
| (1,1) | 3 mod 8 | 1 | 3 | 1 | -1 |
| (1,1) | 5 mod 8 | 4 | 3 | 1 | 1 |
| (1,1) | 7 mod 8 | 0 | 3 | 2 | 1 |

For phases \((1,0)\), exchange \(x,y\), use the \((0,1)\) row
with \(-N\), and exchange back. Phases \((0,0)\) need no change.
Replaying the microstep table proves these rows for their complete residue
classes: replacing \(N\) by \(N+2^b z\) preserves every exposed bit
and changes the endpoint translation by \(3^a z\).

Now suppose both phases are zero. If \(4\mid N\), the common \(p\)
cylinder \(x\equiv2\pmod4\) sends \(N\) to \(N/4\). Otherwise
the 48 rows in the retained
[translation-rule table](../../../research/cofactor_approximation/companion_dynamics/evidence/assets/translation_rules.json)
give one six-bit cylinder for each nonmultiple of four modulo 64. Each
row specifies the two input residues, their literal endpoints, their
common ternary count \(a\le3\), and the integer \(c\), with

\[
N'=\frac{3^aN+c}{64},\qquad |c|\le64-3^a. \tag{9}
\]

This is a finite lemma with exhaustive residue coverage, not a heuristic
search. Its checker replays both words from their displayed residues,
requires binary count exactly six and equal ternary count, recomputes
\(c=64(y'-x')-3^a(y-x)\), and checks the inequality and all 48 classes.
For any other \(N\) in the same class, the same words apply and their
odd slopes give (9) exactly.

For \(N>1\), (9) implies \(|N'|<N\) and
\(|N'|-1\le(27/64)(N-1)\). At \(N=1\), the row
\(24\xrightarrow{\mathtt{upu}}3\),
\(25\xrightarrow{\mathtt{opop}}3\), with counts \((2,6)\), gives
\(N'=9(N-1)/64=0\). Negative \(N\) is treated by exchanging the
coordinates. Thus every integer translation reaches zero in finitely
many selected cylinders, each of positive probability. No cylinder is
being forced on a prescribed deterministic orbit.

## Absorption

Every state in the finite set \(\mathcal F\) now has a finite path of
positive probability to \((0,0,0,0)\). Take the maximum of the finitely
many path lengths and the minimum of their positive probabilities to get
a common trial horizon \(L\) and success bound \(\delta>0\).

After an unsuccessful trial, (2) returns the microscopic chain to
\(\mathcal A\) almost surely, and the sampled return argument returns
it to \(\mathcal F\) almost surely. Begin the next trial after the
previous horizon so trials are disjoint. The conditional chance of
failing the first \(j\) trials is at most \((1-\delta)^j\), which tends
to zero. The target state has been hit almost surely. This proves the
claim for every finite initial state and then its companion consequence.
