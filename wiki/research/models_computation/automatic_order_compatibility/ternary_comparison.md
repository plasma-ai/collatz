---
name: research/models_computation/automatic_order_compatibility/ternary_comparison
title: "Canonical ternary states and a finite paired-cone comparison"
desc: "Lazy normalization reaches every ternary unit; two correlated prefix cones would certify a natural rank for every subsequent edge."
created: 2026-10-27T08:54:53Z
updated: 2026-10-27T08:54:53Z
---

# Canonical ternary states and a finite paired-cone comparison

***

The target remains convergence to one of every ordinary positive
integer. The
[[research/models_computation/automatic_order_compatibility/guarded_cones|mixed-base rewrite]]
gives a faithful representation; the construction below changes its
normalization strategy and makes its recurrent states canonical.
All proofs here are author-recorded. No complete matrix/cone
certificate is supplied.

## Exact canonical handoff

Let \(T_0\) be the unhalted shortcut formula on all integers, used only
to describe a parity cylinder. For a length-\(k\) word with \(a\)
odd symbols, let \(r\in[0,2^k)\) be its unique residue and
\(c_r=T_0^k(r)\). Then

\[
 T^k(2^k t+r)=3^a t+c_r,\qquad 0\le c_r<3^a,\qquad t\ge1.
\]

All intermediate sources on the left exceed one. The range bound
follows by applying the same affine word to \(r-2^k<0\): the
unhalted formula preserves negative integers, giving
\(T_0^k(r-2^k)=c_r-3^a<0\). Nonnegative inputs remain nonnegative.

In the lazy rewrite, move a binary symbol through the ternary suffix
only when the next dynamic step needs it. With
\(L=\operatorname{bitlength}(n)-1\), after \(j\le L\) steps the
state consists of the unconsumed binary prefix \(t=\lfloor n/2^j\rfloor\)
and the \(a_j\)-trit expansion of \(T_0^j(n\bmod2^j)\).
The carry identities preserve its value and the range bound makes
this fixed-length suffix unique. Each operation consumes one original
binary bit. Thus after \(L\) steps the value is in
\([3^{a_L},2\cdot3^{a_L})\), with leading trit one.

Define \(C_3(x)\) by deleting a leading one from the canonical ternary
word, or replacing a leading two by the binary symbol \(f:x\mapsto2x\).
After the handoff every state is exactly \(C_3(T^j n)\).
To see this inductively, move one binary symbol across the trits.
If an initial \(f\) is present, consume it. Otherwise convert the
first trit at the leading marker by \(0\mapsto t\), \(1\mapsto ff\),
or \(2\mapsto ft\), where \(t:x\mapsto2x+1\).
One bit crosses the zone and is consumed; only a possible initial
\(f\) remains. Value preservation and uniqueness of the canonical
expansion identify the result. It is not a history-dependent state.

Every value in this recurrent domain is a unit modulo three. An odd
step produces a unit and all later steps preserve that property; if
the handoff used no odd step its value is one. Conversely every positive
ternary unit occurs. For a unit \(m>1\) with leading trit one choose
\(a\) such that \(3^a<m<2\cdot3^a\), then arbitrarily large \(h\)
with \(2^h m\equiv-1\pmod{3^a}\). Put

\[
 n=2^a(2^h m+1)/3^a-1.
\]

For large \(h\), its binary length is \(a+h+1\); its actual word
\(O^aE^h\) ends at \(m\), precisely at the handoff. Indeed
\(O^a(n)=3^a(n+1)/2^a-1=2^h m\).
All sources exceed one. Powers of two enumerate the units modulo
\(3^a\): factoring \(4^{3^j}-1\) inductively gives
\(v_3(4^{3^j}-1)=j+1\), hence order \(2\cdot3^{a-1}\).
For \(m=1\) use \(n=2\). If \(m\) has leading trit two, \(2m\)
has leading trit one; construct a handoff to \(2m\), then take its
even step. Each construction uses one fixed positive integer.

## Native quotient transducer

Read a canonical ternary word from the left. For carry \(c\in\{0,1\}\)
and trit \(d\), emit \(e=\lfloor(3c+d)/2\rfloor\) and update
\(c'=(3c+d)\bmod2\). Drop an initial zero. The emitted integer is
\(q=\lfloor n/2\rfloor\), and the final carry is the parity.
On an even input output \(q\); on an odd input append trit two,
giving \(3q+2=(3n+1)/2\). Halt at one.

The corresponding signed map appends trit one. The quinary map
divides in base five and appends digit three. Their literal cycles
remain cycles of these transducers; a shared termination argument
using only division and digit concatenation would prove too much.

## A sufficient finite algebraic certificate

Choose nonnegative integral matrices \(M_0,M_1,M_2\) preserving an
affine last coordinate, leading vectors \(v_1,v_2\) with last
coordinate one, and a nonnegative integral row \(\lambda\). Set

\[
 V(1)=v_1,\quad V(2)=v_2,\quad
 V(3x+d)=M_dV(x),\quad F(x)=\lambda V(x).
\]

For each parity carry \(c\) choose a finitely generated cone \(K_c\)
in nonnegative paired vectors \((v,w)\), whose two last coordinates
are equal, denoted \(z\). It must contain the actual pairs
\((V(x),V(\lfloor x/2\rfloor))\) for prefixes \(x\ge2\).
The following finite conditions suffice.

1. Include \((v_2,v_1)\) in \(K_0\). For \(d=0,1,2\), include
   \((M_dv_1,v_{\lfloor(3+d)/2\rfloor})\) in
   \(K_{(3+d)\bmod2}\).
2. For \(e=\lfloor(3c+d)/2\rfloor\), \(c'=(3c+d)\bmod2\), let
   \(A_{cd}=\operatorname{diag}(M_d,M_e)\). Require
   \(A_{cd}K_c\subseteq K_{c'}\) for every \(c,d\), certified by
   nonnegative rational combinations of the generators.
3. Put \(L_0(v,w)=\lambda(v-w)\) and
   \(L_1(v,w)=\lambda(v-M_2w)\). Choose
   \(\delta_0,\delta_1\in\{0,1\}\) with at least one positive.
   For \(d=1,2\), require on each generator of \(K_c\)
   \(L_{c'}(A_{cd}(v,w))\ge\delta_{c'}z\).
4. Impose the direct final inequalities at inputs two, four and
   five using their exact prefix pairs. These handle short words;
   no fabricated quotient vector \(V(0)\) is introduced.

Seed inclusion and closure prove the intended pair invariant by
induction. Conditions 3 and 4 then prove
\(F(Tn)\le F(n)-\delta_{n\bmod2}\) for every unit \(n>1\).
An infinite positive trajectory has infinitely many steps of either
kind: an even-only tail cannot stay positive indefinitely, and an
odd-only tail would force \(2^j\mid n+1\) for every \(j\).
Consequently the natural rank proves termination on units.
Every positive integer enters the unit domain after removing its
initial powers of two and, if necessary, taking its first odd step.

These inequalities also yield a strict transitive well-founded order.
If odd steps are strict, use the unit key \((F(n),n)\) in lexicographic
order. If only even steps are strict, use \((F(n),v_2(n+1))\);
each odd step reduces its second coordinate by one.
For a nonunit put
\(e(n)=(3\operatorname{oddpart}(n)+1)/2\) and
\(\tau(n)=v_2(n)+1\); for a unit put \(e(n)=n,\tau(n)=0\).
The global key \((\operatorname{unitkey}(e(n)),\tau(n))\)
strictly decreases at every halted edge. A nonunit edge preserves
\(e\) and lowers \(\tau\), including the transition into units.

This order is not asserted synchronous binary automatic. The finite
transducer and finite algebraic certificate are a faithful rewrite
route to the target. **Open:** construct the matrices, seeds, output
row and two cones satisfying all these conditions. Existence is
sufficient for the target; necessity and a strictly weaker status
have not been shown.

## Constructed restrictions and the live matrix input

For a scalar affine candidate
\(F(1)=s,F(2)=t,F(3x+d)=a_dF(x)+b_d\), with all coefficients
nonnegative, odd strictness is impossible: \(2\to1\) gives \(t\ge s\),
but \(5\to8\) requires \(a_2s+b_2>a_2t+b_2\).
If even steps are strict, \(t>s\) and weak \(5\to8\) force \(a_2=0\).
Then \(F(11)=F(14)=b_2\), contradicting the strict-containing path
\(14\to7\to11\). This proof concerns scalar affine recursion, with
the same seed and output at one; a separate terminal override is
an additional template choice.

Two value coordinates with affine matrices and seeds bounded by two
evade the scalar proof, but explicit small-edge candidates fail on
later literal inputs. The exact models and their counterexamples
are retained with the
[[research/models_computation/automatic_order_compatibility/ternary_evidence/_index|finite replay]].
The accumulated bounded semantic systems return unsatisfiable for
either strict kind. This is a finite solver test, not a theorem
about arbitrary matrices or paired cones.

A three-state weighted permutation template, with multipliers one or
two and terminal/length weights at most four, likewise fails its
unit-edge constraints through 32. A digit-deletion toy has a length
rank and a finite solver survivor. These bounded failures do not
extend to all noncommuting products.

The surviving concrete input uses three value coordinates. Each trit
sets each new coordinate to \(a\) times any selected old coordinate
plus \(b\), with \(a,b\in\{0,1,2,3\}\). Selections may merge or
kill directions; seeds, output weights and a length counter are
bounded by three, with output zero at the halt. Such updates include
the reset/copy structure of
[[theory/models_computation/L7704_affine_block_core_budget/_index|the exact core coordinates]],
and permit nonlocal word-dependent amplitudes outside the
[[theory/models_computation/L7705_finite_colour_core_obstruction/_index|local polynomial obstruction]].

Two candidates of each strict kind were constructed and falsified.
A terminal override must be represented consistently before entering
the cone certificate. It has a finite positive construction: duplicate
the value and affine coordinates into dormant and active copies.
Put the leading-one seed in the dormant copy, the leading-two seed
in the active copy, and read only the active copy at output. Each
trit maps both copies into the active copy by the original update,
leaving the dormant copy zero. Thus the output at one is zero but
its internal seed still computes every longer word correctly.
An extra global affine coordinate can remain one throughout.

The accumulated 26-edge instances remain **unknown**, including
retries with sorted leading seed pairs and exact smaller arithmetic
widths. These exact inputs are retained, not an alleged impossibility
certificate. A finite survivor would still need an all-input
invariant and the paired-cone proof. The next substantive task is to
identify how copied directions pay the explicit core recharges and
transport that payment through the quotient transducer.
