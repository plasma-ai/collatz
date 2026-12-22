---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset15/input
title: One fixed marker for every input
desc: |
  Repeat a unary computation to cancel its unknown marker multiplier.
  One fixed sequence of seeds suffices for a many-one reduction and
  has a noncomputable density of halting indices for a universal source.
tags: []
sources: []
created: 2026-12-16T18:56:00Z
updated: 2026-12-16T18:56:00Z
---

# One fixed marker for every input

***

**Theorem.** For each computably enumerable set
$S_0\subseteq\mathbb N=\{0,1,\ldots\}$ there is a map with the
reset and strict growth of
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/_index|the modulus-15 construction]],
with fixed integers $A,B,C,D$ where $B,C>0$, $D>1$, such that for every
$j\ge0$
$$
 n_j=A+B\,3^{C D^j}>1,\qquad
 n_j\text{ reaches }1\quad\Longleftrightarrow\quad
 v_{19}(1+W_0j)\in S_0,
 \qquad W_0=3\cdot7\cdot11\cdot13\cdot17\cdot23.
$$
Here $A,B,C,D,W_0$ in the statement are local names for the sequence
constants. Choose $S_0$ to be the halting set. For each $a$ one can
effectively take $j\ge0$ solving $1+W_0j\equiv19^a\bmod19^{a+1}$. This
proves many-one completeness with one fixed map and one fixed sequence. In
particular, the input choice need not solve any marker equation depending on
$a$.

## A source with five work counters

Use the stack argument in the
[[theory/models_computation/L14001_small_universal_maps/_proof|proof of L14001]]
for a machine that halts on $S_0$ and runs forever elsewhere. For the
complete example choose the universal interpreter on the paired code of a
program and its input. Count its individual counter instructions, so a
bounded simulation can also recover its answer. Here we use five
counters for one unary input, namely an input counter, two base-$b$
stacks, a scratch counter and a permanent zero. The current tape symbol is in the finite control. Pushing a
digit multiplies one stack by $b$ by transferring through scratch, then adds
the digit. Popping divides by $b$ by counting decrements modulo $b$ and
transferring the quotient back. An empty stack returns blank. Pushing a
delimiter followed by one symbol per input unit initializes the unary tape.
These operations compile using only increments and conditional decrements.
Thus we can take a fixed machine which halts precisely on $S_0$.

Encode the five work counters by prime exponents at $3,7,11,13,17$,
respectively. Use 19 for a saved input and 23 for a countdown. The source
register $n$ can have arbitrary additional factors coprime to these seven
primes. Represent the register $n$ at a boundary by $(2n-1,2)$. A adds
$(-1,2)$ and B adds $(1,-1)$. On failure perform the other action.

* Start with a dummy pass doubling $n$, then test the countdown. At zero go
  to halt. Otherwise decrement it and start a body.
* Copy the saved input to the input counter, using the scratch register at
  13. To do this, repeatedly decrement the saved register and increment both
  input and scratch. At zero, transfer scratch back to the saved register.
* Run the fixed machine, and on its halt clear all the work counters by
  conditional decrements. End the body with the same dummy pass and return
  to the countdown test at the same physical address.

Only the countdown test inspects 23. Each completed body restores all
registers except the countdown. If the machine does not halt, the first body
never ends.

## Small letter groups

For a pass with group $A^{d-1}(BA)^{k_0}A$, skipping its first A once and
draining B after the first A failure, the encoded boundary changes from
$dG-1$ to $(2d+k_0)G-1$ in the first counter. In fact the first group starts
with one fewer A than the full word. Each full group changes the pair by
$(-d,2d+k_0)$. After $G$ groups the next A fails at $(0,(2d+k_0)G)$ and
performs B. There are then $(2d+k_0)G-1$ successful Bs before the failed B
performs A and restores the second counter to 2. Every BA pair has a final
unpaired A still to come, so both counters are positive before each
successful request. Here $d=1$ is used only with $k_0=0$, so skipping the
first A in that case means crediting one empty group. Use these choices.

| Operation | $d$ | $k_0$ | $G$ | New register |
|---|---:|---:|---:|---:|
| Dummy | 2 | 0 | $n$ | $2n$ |
| Increment at $\pi$ | 2 | $2\pi-4$ | $n$ | $\pi n$ |
| Test at $\pi$ | 1 | 0 | $2n$ | $2n$ |
| Positive arm after test | $\pi$ | $l_\pi-2\pi$ | $4n/\pi$ | $2l_\pi n/\pi$ |

In the final line $n$ denotes the register **before** the test. Set $l_\pi$
to the least number of the form $2^u5^v$ with $u,v\ge0$ at least $2\pi$. The
choices in order of increasing prime are $8,16,25,32,40,40,50$. In the test,
credit the skipped A, then use a cycle of $\pi$ A requests and remember
$G\bmod\pi$ when the first failure occurs. Since $\pi$ is odd, the positive
arm applies exactly when $\pi\mid n$. The zero arm needs no further pass.
The extra factors on every path have prime divisors only 2 and 5. Use
distinct copies of the finite instructions at the different places, except
for the common dummy. Its B drain has the same failed-B successor on every
visit.

Use a separate first group and a cycle of $\pi$ copies of the group for a
test, one copy otherwise. A test starts at the second slot of its cycle. The
failed A selects a B drain according to the residue of the group count. Each
drain loops on one instruction. Fix this finite program, then assign the
addresses and choose all scalar parameters by Sections 1–6 of the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/_index|scalar construction]]
before making any input choices.

## Finite precision through a pass

Fix the resulting scalar map. Put
$$
 \mathcal M=5^{t+k+1},\qquad E_*=\varphi(\mathcal M)=4\cdot5^{t+k}.
$$
Measure a request from entry at shifted H to the next such entry, or through
the final additional transfer turn at halt. Its marker is multiplied by a
unit modulo $\mathcal M$. For fixed physical address and outcome, this
multiplier depends only on the two incoming counters modulo some common
computable $J_*$ with prime factors 2 and 5. The same holds at halt for
$3^{b+X}$ in the final projection.

Here $I_*$ is separate from the normalization parameter $I$ of §3. Any
powers of $I$ introduced into the rational marker by normalization are 1
modulo $\mathcal M$, since $w_0>t+k+1$.

Indeed the address fixes the clock path, including the number of H and C
transfers and the remaining number of factors of $h$. The outcome fixes the
deficit at J and the choice of transfer. Thus there is a fixed finite list
of loop runs, including each D pass. For incoming counters $(a_1,a_2)$ every
run length has the form
$$
 c P^{a_1}Q^{a_2}+c'
$$
with fixed rational coefficients. This follows from the working exponent in
Section 2 of the scalar construction by multiplying by fixed rates, adding
fixed shifts and deficits, and dividing by fixed strides. A change in either
counter absorbs a factor $P^{\pm1}$ or $Q^{\pm1}$ into the coefficient. The
final $X$ also has this form. Only the run lengths and final exponent modulo
$E_*$ matter, since all marker multipliers and 3 are units.

Take $D_*$ to be the product of the 2-part and 5-part of a common
denominator of all these coefficients over the finite list of addresses and
outcomes. Take $J_*=\varphi(E_*D_*)$. The bases $P,Q$ are units modulo
$E_*D_*$. Congruent counters modulo $J_*$ give congruent products modulo
$E_*D_*$, hence the integral run lengths agree modulo $E_*$. Indeed
multiplication by the common denominator gives divisibility of the
difference by $E_*D_*$, and its remaining prime factors are coprime to
$E_*$. This argument includes the D counts where the padding $Z$ cancels.

**Pass periodicity.** Write $r_0=\pi$ for a test and $r_0=1$ otherwise. For
fixed incoming address and $G\ge3$, the pass multiplier modulo $\mathcal M$
and its outgoing address depend only on
$$
 G\pmod{J_*r_0E_*}.
$$
To see this, increase $G$ by $J_*r_0E_*$. Throughout the original successful
groups, counters agree modulo $J_*$ and all addresses agree. From the third
group on, the addresses in successful groups repeat every $r_0$ groups,
since even the preceding letter now comes from the repeating cycle. The
counters at corresponding positions repeat modulo $J_*$ every $J_*r_0$
groups. Thus the added groups contribute $E_*$ copies of one product of
units, giving 1 modulo $\mathcal M$. The following failed A has the same
address, outcome and counter residues as before. The ensuing B drain has
$(2d+k_0)G-1$ successful Bs. After its first B, the address is constant and
the counters repeat modulo $J_*$ every $J_*$ steps. Its added successes
again give an $E_*$-th power. The failed B at the end has the same address
and counter residues, proving the assertion.

## Repetitions

Take $I_*=J_*E_*$. All its prime factors belong to $\{2,5\}$. It is
independent of the input. Each register prime is coprime to $I_*$.

For $I_*\mid n$ the dummy, increment and positive-arm pass sizes are
multiples of $I_*$. In particular, $\pi\mid n$ gives $I_*\mid n/\pi$ and
every pass size is at least three. The test size modulo $I_*\pi$ depends
only on $n\bmod\pi$. Thus in addition to its entry address each test needs
only that one residue to determine its full marker multiplier. This
divisibility persists since all seven primes are coprime to $I_*$.

Put
$$
 L_*=\operatorname{lcm}_{\pi=3,7,11,13,17,19,23}(\pi-1),
 \qquad R_*=L_* E_*,\qquad N_*=I_*23^{R_*}.
$$
Start at the dummy with register $n_{\rm in}=N_*(1+W_0j)$. The work counters
vanish, the saved input is $v_{19}(1+W_0j)$ and the countdown is $R_*$. For
a fixed $j$ whose computation halts, let $H$ be the product of the extra
factors at 2 and 5 in one full round, from one countdown test through the
concluding dummy. The logical trace is the same every round, so $H$ is
constant throughout that computation. We never have to compute it.

At the beginning of round $i$, numbering from zero, the register is
$$
 2 I_*(1+W_0j)H^i23^{R_*-i}.
$$
The positive countdown test always sees residue zero modulo 23. At every
corresponding test inside the body the varying factors are $H^i$ and
$23^{R_*-i-1}$, both periodic in $i$ modulo $L_*$ at the tested prime.
Indeed all intervening operations on the other registers coincide and none
touches 23. Thus the complete round multiplier is periodic with period
$L_*$. Over $R_*$ rounds its product is 1 modulo $\mathcal M$.

At the final test, $H^{R_*}\equiv1\bmod23$ and $1+W_0j\equiv1\bmod23$. The
representative $n=2I_*$ therefore gives the correct zero test and the
correct terminal marker and exponent modulo the required periods. The first
dummy also has a constant multiplier, since its size is a multiple of $I_*$.
Consequently the initial marker solving (5) in the main proof is
**independent of $j$**. Compute the first dummy using $n_{\rm in}=N_*$ and
the final test followed by halt using $n=2I_*$. The first dummy always leads
to the same physical address for the countdown test. At the halt boundary
the counter pair is $(-1,2)$ modulo $J_*$. Thus the representative
computations give both the correct total multiplier $U_*$ from initial
marker to final $\zeta$, including the extra transfer turn, and the correct
$3^{b+X}$ modulo $\mathcal M$ for every halting run.

Choose the unique unit $\mu\bmod\mathcal M$ satisfying
$$
 3^{b+X}U_*\mu\equiv5^t(4\cdot15^k-O)\pmod{\mathcal M}.
$$
The right side is a unit because $v_5(O)=-t$. The prescribed lower digits
$m_s$ agree with this solution. Indeed the initial dummy gives an ordinary
shifted H entry, the representative zero test and halt send that marker to
$\zeta_0$ by the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/markers|marker calculation]],
and the restored $X$ vanishes modulo $4\cdot5^t$. This argument does not
require any actual body to terminate. Take a positive lift $\mu$ of sign
$+1$ at 3 large enough that the smallest input exceeds 1. All ordinary lower
digits are as required even on nonhalting computations.

Finally put $C_0=TZQ^2 h b_*^{M_0+S-1}\gamma^{C_*}$ using the notation of
the main proof. The shifted entry in §6 has physical 3-exponent $X-A'$, with
$X=C_0 P^{2n_{\rm in}-1}$. To make the coefficient of $3^X$ an integer,
prepend $A'$ normalizations. Use
$$
 n_j=(\mathcal D^{A'}o_H-K)+5^{h_H+\rho A'+A'}\mu\,
 3^{\,C_0P^{2N_*-1}(P^{2N_*W_0})^j}.
$$
The offset is integral because §4 makes $o_H$ a multiple of $I^{n_*}$ and
$n_*>A'$. Take $\mu$ large enough that $n_0$ in this sequence exceeds 1. In
the untranslated coordinate both terms are multiples of $15^{A'}$ since
$X>A'$. After the $A'$ normalizations the scalar is
$$
 o_H+5^{h_H+\rho A'}3^{X-A'}I^{A'}\mu.
$$
This is the required shifted H entry. The extra factor $I^{A'}$ equals 1 at
all working precisions. This gives the claimed family with integral
constants fixed before $j$ is supplied. On a halting run the chosen lift
gives (5), hence $k$ normalizations and a reset to 1. Otherwise the first
body never finishes. No ordinary instruction resets, and the orbit increases
without bound.

## Reading an output before reset

For the universal interpreter, encode a paired input $a_0$ by choosing $j$
with $v_{19}(1+W_0j)=a_0$ as above. Stop at the first entry to the reset
class, before applying its rule. Let $y$ be this positive integer. For the
nonnegative convention the output is $y-1$, from which we first restore $y$.

Undo the translation and the last $k$ normalizations. In (4) the marker is a
unit at 3, so
$$
 X=v_3\big(\mathcal D^k(y+K)-O\big)-b .
$$
If $n_f$ is the register at the halt boundary, the final lookup acts like A
on $(2n_f-1,2)$ with target 1. After cleanup the remaining exponent is
$$
 X=TZP^{2n_f-2}Q^4 h\,b_*^{M_0}\gamma^{C_*}.
$$
Divide out the fixed factor $TZQ^4 h\,b_*^{M_0}\gamma^{C_*}$. Since
$v_{23}(P)=1$, half the valuation of the quotient at 23 plus one is $n_f$.
The saved register was restored. All work counters and the
countdown end at zero, and every extra growth factor from the
passes has prime divisors only 2 and 5. Hence $v_{19}(n_f)=a_0$.

Run the universal counter interpreter on $a_0$ for at most $y$ counter
instructions. This suffices because each instruction of its first execution
took at least one scalar step, and the positive scalar increased strictly up
to the first visit. Return the answer if it halts. Return zero on timeout, a
nonpositive valuation argument or a failed exact division. This decoder is
total even on malformed outputs. For an undefined input the stopped table
itself runs forever.

## A density consequence

The set of **indices** $j$ on this sequence for which the orbit hits 1 has
natural density
$$
 \sum_{a\in S_0}\frac{18}{19^{a+1}}.
$$
Indeed $19^a\mid1+W_0j$ defines one residue class modulo $19^a$. Subtract
the next such class to get the density of each valuation. The whole tail
from $a\ge m$ has upper density at most $19^{-m}$, proving convergence to
the displayed density. If $S_0$ is undecidable this density is
noncomputable. After subtracting the contributions of indices below $a$, the
remainder is at most $19^{-a-1}$ when $a\notin S_0$, and at least
$18\cdot19^{-a-1}$ when $a\in S_0$. A computable approximation would
therefore decide membership by induction. This concerns the sequence indices
only. It makes no claim about density among all positive starting integers.
