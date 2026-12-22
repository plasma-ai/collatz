---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset12/powers
title: Starting at exact powers
desc: |
  Powers of 2 enter the first A operation. Powers of 3 enter the last
  H turn. A variant for a finite list of bases places 1 on a longer
  cycle.
tags: []
sources: []
created: 2026-12-17T20:16:53Z
updated: 2026-12-17T20:16:53Z
---

# Starting at exact powers

***

**Theorem.** The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset12/_index|modulus-12 map]]
can be chosen so that each decision problem is undecidable even on the inputs
$2^n$ alone and even on the inputs $3^n$ alone. One fixed map works for both
restrictions. For each base the set of positive exponents reaching 1 is
computably enumerable complete and divergence is its complement.

We use the main table, with column 1 for the decision and column 2 for the
loops. There is no additive offset in the input. The powers of 3 enter at the
last turn of H, while powers of 2 enter at the start of A. In both cases the
exponent is obtained by solving congruences. It can be extremely large.

## Choosing the constants

Use the notation of
[[theory/models_computation/L14001_small_universal_maps/derivation/reset12/_index|the proof]].
Choose the virtual machine to start with an ordinary A request, as at the first
test pass there. Use prime 7 for the unary input. First clear all other
counters as in the translated-power construction. For the exact powers,
initialize the register to $10G$ times 7 raised to the paired code.
Each instance thus gives a program integer $X\equiv1\pmod{16}$. In choosing the
translation impose
$$
 J\equiv o_H-3\pmod8,\qquad
 J\equiv o_H+3^{4U}\pmod {3^{4U+1}}. \tag{1}
$$
These imply $J\equiv2\bmod12$ since $o_H\equiv1\bmod4$ and $o_H\equiv2\bmod3$.
We can still make $J$ arbitrarily large.

For $p=2$ or 3, if $r=v_p(b^2-1)$ is finite and positive, with $r\ge2$ for
$p=2$, then
$$
 v_p(b^{2p^j}-1)=r+j.
$$
This follows inductively by binomial expansion. At every precision $l\ge r$,
powers of $b^2$ therefore run through the entire subgroup $1\bmod p^r$ modulo
$p^l$, since both the order and the subgroup size are $p^{l-r}$. Every such
residue can be attained at arbitrarily large even exponents by a computable
search.

## Starting at a power of 3

Fix the desired $X$. For a parameter $e\in\{0,1\}$ put
$$
 v=h_H+sU(X-e),\qquad
 M_2=-C\,3^{1-k}V^{X+7+3e}\pmod E.
$$
The target for the pre-translation scalar $y$ is
$$
 y\equiv o_H+2^v M_2\pmod {2^v E},\qquad
 y-o_H\equiv3^{4Ue}\pmod {3^{4Ue+1}}. \tag{2}
$$
For powers of 3 use $e=1$. Choose a sufficiently large **odd** exponent $n$ with
$$
 3^n\equiv o_H-J+2^v M_2\pmod {2^v E}.
$$
The right side is 3 modulo 8 by (1). Since $v_2(3^2-1)=3$, the subgroup
calculation gives such $n$. Take $n>4U$ and $y=J+3^n>o_H$. The other congruence
in (2) is now automatic by (1).

For either $e$, (2) gives working exponent $4Ue$, scratch $v$, and markers
$M_2,1$. Thus after $e$ H turns with full normalization we have
$$
 x=0,\quad v_{\rm exit}=h_H+sUX,\quad
 m_2=-C\,3^{1-k}V^{X+7},\quad m_3=1 .
$$
This is exactly the H exhaustion state returning to decision parameter $X$. The
first transfer restores the factor $3^{k-1}$ at 2. The remaining $a+UX-k$
transfers recover the decision invariant. This uses only the exit calculation,
independently of whether an actual preceding program step was H.

## Starting at a power of 2

Put $Q=G_A D^{-k-1}$, the projection into enter-A, and $x=a+UX$. We have
$$
 v_3(Q)=-1,\quad v_3(QC)=k-1,\quad v_2(Q)=-2k-2.
$$
Choose a sufficiently large **even** exponent $n$ with
$$
 2^n\equiv Q(C-3^x)-J\pmod {3^x}. \tag{3}
$$
All the rationals here are integral at 3. The target is 1 modulo 3 by (1). Since
$v_3(2^2-1)=1$, the subgroup calculation applies. Take $n\ge2$ and $y=J+2^n>QC$.

Now $y\equiv2\bmod4$ and $y\equiv0\bmod3$, the enter-A cell. Write $z=y/Q$.
Congruence (3) gives $z-C\equiv-3^x\bmod 3^{x+1}$. At 2,
$$
 z\equiv -C\cdot 2^{2k}(X+7)\equiv C(1-V^{X+7})\pmod E.
$$
Indeed both sides have 2-order exactly $2k+3$, since $X\equiv1\bmod16$ and $y$
has 2-order 1. All numbers of that order agree modulo $E=2^{2k+4}$.

Consequently the positive displacement $z-C$ has working exponent $x$, zero
scratch, $m_3=-1$ and $m_2=-C V^{X+7}$. These are exactly the decision-point
data needed in formula (3) of the main proof. The auxiliary $z$ can be rational
away from 2 and 3. The argument begins on the actual integer $y$ in enter-A, and
that row acts on $z-C$ exactly as prescribed.

In both reductions the input is **$y-J=b^n$**. Everything in the exponent search
is computable from $X$, with no knowledge of the simulated computation's
outcome. The rest of the proof is the induction of the main construction.

## A finite list of bases, allowing a cycle through 1

**Extension.** Prescribe any finite list of bases $b\ge2$ with $6\nmid b$. One
modulus-12 map works simultaneously on the powers of every listed base. This
time the reset sends its inputs to 1 and **1 is periodic**. The change matters,
since resetting the entire class 1 modulo 12 to 1 would make every power of 13
trivial.

Choose $t\ge6$ at least as large as $v_2(b^2-1)$ for every odd listed base and
$v_3(b^2-1)$ for every even one. Take $k\equiv7\bmod16$ large enough that
$k>t+4U+2$, and $a$ large enough that $h_H>t$. Put
$$
 Q_0=D^{1-k}.
$$
This is the factor from a decision point to the scalar **one normalization
before** the projected digit. Arrange
$$
 o_H\equiv Q_0C-1-3^{4U}\pmod {3^{4U+1}},\qquad
 J\equiv Q_0C-1\pmod {3^{t+4U+1}}. \tag{4}
$$
In fact, first fix $C/3^k\equiv1\bmod3^{4U+1}$. In $o_H=C-C/S+Q_0C/S$ the first
two terms vanish at the precision needed for $o_H$. The last is
$(I/4)^{k-1}(C/3^k)2^s/P_T$, so the required residue is obtained by choosing
$P_T$ at that precision. Modulo 3 this agrees with $[S]_3=-1$. Thus (4) is
compatible with all prior choices, including clearing denominators away from 2
and 3.

At 2 impose that $J+1$ satisfies the first congruence of (2) with $X=X_h$ and
$e=0$. This implies $J\equiv o_H-1\bmod 2^t$. In particular
**$J\equiv4\bmod64$**. To see this, $C\equiv-3^k\equiv53\bmod64$. The correction
$o_H-C$ is 16 modulo 64, since $C/S$ vanishes there and
$$
 Q_0 C/S=16 I^{k-1}(C/3^k)/P_T\equiv16\pmod {64}.
$$
Here $P_T\equiv3^{-1}\bmod4$. Thus $o_H\equiv5\bmod64$. As always choose $J$
sufficiently large, also greater than $o_H$.

Now $J\equiv8\bmod12$. The reset class in the translated variable is 7 modulo
12. The other eleven rows strictly increase. By (4), $J+1$ also satisfies the
second congruence of (2) for $e=0$. Hence starting at 1 reaches the H exit,
returns to $X_h$, and resets to 1. Every orbit therefore reaches 1 or tends to
infinity, exclusively. In this variant 1 lies on a cycle of length greater than
one because the reset class is 7. The unique constant class still forces least
affine modulus 12.

### Odd bases

Take $e=1$ if $3\mid b$ and $e=0$ otherwise. Choose a large even $n$ so $J+b^n$
satisfies the first congruence of (2) for the desired $X$. The target for $b^n$
is 1 modulo $2^t$, so this is possible. If $3\mid b$ the second congruence
follows from (4) for $n>4U$. Otherwise it follows from $b^n\equiv1\bmod3$ and
$J\equiv o_H\bmod3$. This returns to $X$ exactly as before.

### Even bases

Use a preliminary H instruction at $X_0=4X$, which goes to $X$. Put $x=a+U X_0$.
Choose a sufficiently large even $n$ with
$$
 b^n\equiv Q_0(C-3^x)-J\pmod {3^{x+2-k}}.
$$
The target is 1 modulo $3^t$ by (4), so this is possible since $3\nmid b$. Put
$y=J+b^n>Q_0 C$ and $z=y/Q_0$. Then $z-C\equiv-3^x\bmod 3^{x+1}$. At 2, using
$X\equiv1\bmod16$,
$$
 Q_0 C(1-V^{X_0+7})\equiv12(X_0+7)\equiv4\pmod {64}.
$$
Indeed $Q_0=I^{k-1}/12^{k-1}$, $C/3^k\equiv-1\bmod E$, and the modulus $E$
becomes 64 after multiplication by $Q_0$. As $y\equiv4\bmod64$, this gives
$z-C\equiv-CV^{X_0+7}\bmod E$.

These are the decision-point conditions for $X_0$. The actual $y$ has residues
$(0,0)$ and takes one normalization, reaching the enter-H row with zero offset
in the main table. From there the induction gives $X$ and the desired
simulation. This proves the extension.
