---
name: research/models_computation/compact_guard_program
title: A 3,722-instruction program for the six-control map
desc: |
  A concrete program with 3,968 occupied addresses fits in a
  78,875-bit integer. The scalar coefficients remain much larger.
tags: []
sources: []
created: 2026-12-16T01:05:19Z
updated: 2026-12-16T17:55:11Z
---

# A 3,722-instruction program for the six-control map

***

The working note *One fixed map with undecidable divergence modulo 18*
gives a short program for the
[[theory/models_computation/L14001_small_universal_maps/derivation/six_controls|six-control construction]].
It skips part of the first group of each pass and assigns addresses
by a prime sieve. This brings the expanded instruction count for the
sixteen-guard example from 37,087,835 to 3,722, including the stop.

The [program integer](../../theory/models_computation/L14001_small_universal_maps/evidence/assets/program.hex)
is hexadecimal, most significant digit first, ignoring whitespace.
It specifies $C_*$ in the six-control formulas with $M=864913$,
$\delta=60$ and $i_0=90$. For this example replace the seed there by
$$
 z_0(n)=S_H(5R\,11^{30n-20}31^2 5^{90}-405,\ 1296\alpha,\ I).
$$

The [[theory/models_computation/L14001_small_universal_maps/derivation/reach_one|reset map at 18]]
uses the same program integer and different scalar constants.
At its first visit to row 1 take $X=v_2(z-o_C)-1$ and use the
same register and output formulas given below.

## Source and scope

The [compiler](../../theory/models_computation/L14001_small_universal_maps/evidence/util/short_program.py)
starts with the sixteen guards in
[Schroeder, Sections 3–4, especially p. 10](https://michaelschroeder.ai/research/OLOA144/oloa144_manuscript.pdf#page=10).
The primes $2,3,5,7,11,13,17$ have been relabelled $11,7,19,13,3,5,17$
respectively. Relabelling multiplicatively preserves all guard outcomes. In
the paper’s notation, program $e$ and input $x$ start at label 1 with register
$n=17^{C_e}5^{3^x}$. The universality conclusion for this specific program
uses the paper's interpreter theorem. The general proof of L14001 constructs
its own interpreter. None of the guards tests 2.

A guard $(q,p,u,w,t,h)$ chooses multiplier $x/y=u/p$ and destination $t$ if
$p\mid n$, and $x/y=w/1$ and destination $h$ otherwise. Label 0 halts. We
store a positive register $n$ as
$$
 (\ell_1,\ell_2)=(30n-20,2).
$$
Request A to decrement $\ell_1$ or B to decrement $\ell_2$. The updates are
$(-1,2)$ for A and $(1,-1)$ for B. A failed request for a counter already at
zero performs the other update. Thus each step flips the parity of $\ell_1$.

## One pass

Take integers $d\ge2$ even and $k_0\ge0$, and put $W_0=2d+k_0$. Suppose a pass
starts at $(dG-20,2)$, with $dG$ and $W_0 G$ positive multiples of 30. It ends
at $(W_0 G-20,2)$, remembering $G$ modulo a prescribed period. The following
device lets the first partial group use the same instructions as later groups.

Write $21=rd+h$ with $0<h<d$, possible since $d$ is even. Form the group
$$
 A^{d-1}(BA)^{k_0} A.
$$
A full group consumes $d$ units of $\ell_1$ and adds $W_0$ to $\ell_2$. Begin
with the prefix $A(BA)^{19+r k_0}$, then enter the group after its first $h$
letters, counting $r$ whole groups as already completed. Finish that group and
repeat whole groups until the first A of a group fails. The initial $dG\ge30$
guarantees $G>r$.

The prefix leaves $\ell_1=dG-21$ and $\ell_2=23+r k_0$. The remaining unpaired
As number $dG-21$, and there are $(G-r)k_0$ pairs BA. Thus the first failed A
sees
$$
 (\ell_1,\ell_2)=(0,\ 23+r k_0+2(dG-21)+(G-r)k_0)=(0,W_0 G-19).
$$
Only a group’s first A can fail because the last unpaired A completes the
group. Every BA pair starts with $\ell_1$ odd and positive, with $\ell_2\ge2$.
The failed A performs B and leaves $(1,W_0 G-20)$. Next execute BB repeatedly.
The amount to drain is even. The first failure is therefore at the first B of
a pair, at $(W_0 G-19,0)$. This performs A and finishes the pass.

In particular every successful request begins with both counters positive.
Each completed group advances the stored residue by one. The loop therefore
exits at residue $G$ modulo the chosen period. At either failure the nonzero
counter is $11\pmod{30}$.

## Implementing a guard

The first pass takes $g_0=\gcd(15,p)$, $d=2g_0$, $k_0=0$, period $p$. It
doubles the register. Since $G=(15/g_0)n$ and $15/g_0$ is coprime to $p$, the
stored residue tests exactly $p\mid n$.

If $x=y$ and the destination is nonzero, enter it immediately with $2n$.
Otherwise, for a nonzero destination take the least positive $c$ coprime to
$3\cdot5\cdot7\cdot11\cdot13\cdot17\cdot19$ with $cx\ge4y$. Write
$t'/s=cx/(2y)$ in lowest terms. For destination 0 use $t'/s=3$ instead. Run a
second pass of period 1 with
$$
 d=2s,\qquad k_0=2t'-4s,\qquad G=30n/s.
$$
Here $s\mid 2y$ and $y\mid n$, so $G$ is a multiple of 15. Thus $dG=60n$ and
$W_0 G=60nt'/s$ satisfy the pass hypotheses. This gives $cxn/y$ on a
continuing branch and $6n$ at label 0. Every continuing output equals the
original guarded result times a positive factor coprime to all tested primes.
Induction preserves every branch. Since each continuing guard at least doubles
the stored register, infinite runs are unbounded.

At label 0 perform $A^9B^{17}$ and stop. These are all successful requests.
The second counter goes from 2 to 20 to 3. The data go from $(180n-20,2)$ to
$(180n-12,3)$, where $n$ is the register before the final guard.

## Addresses and the constant $C_*$

Use $M=864913$ and $\delta=60$. Use the following storage order. A pass stores
the prefix, the groups for residue classes in increasing order, and one BB
loop for residue zero followed, when applicable, by another for nonzero
residues. Guards are stored in increasing label order. Each guard stores the
first pass and then the required second passes, divisible arm first. Append
the 26 terminal letters and one stop. This gives 3,722 names, of which 246
have two successors.

Write $j_s$ for the target of name $s$, with zero reserved for stop. Choose
$\ell_1+j_s$ even for request A and odd for B. Place the successor after
actual action A at $j_s$ and that after actual action B at $j_s+60$. For a
forced request only the successful successor is needed.

Use addresses $i$ divisible by 15 with $60<i<M-13$. When $i$ is even require
$M+i$ prime. When $i$ is odd require $(M+i)/2$ prime. This forces
$i\equiv1\pmod4$, so the odd candidates start at 105 with step 60. Place the
first instruction at 90 and stop at 450. The last B therefore has target 390.
In name order assign each genuine test the least available even pair
$j_s,j_s+60$ satisfying these conditions. This works with the request rule
since a failed A has even $\ell_1$ and a failed B has odd $\ell_1$. In name
order assign each remaining forced successor the least unused address of its
required parity. These finite searches succeed by direct sieving. The
resulting 3,968 used addresses are at most 392,940.

At forced B requests set $j_s$ to the allocated address minus 60. Every odd
address has an even target. To see this, an odd target is chosen only at A
with odd $\ell_1$ or B with even $\ell_1$. The former is followed by A with
even $\ell_1$, the latter by B with odd $\ell_1$. Neither can fail. This
follows directly from the group and prefix patterns, including the partial
group, and the terminal word. Adding 60 preserves parity.

For each used address $i$ let $j(i)$ be the target of its assigned name.
Choose the least positive simultaneous solution
$$
 C_*\equiv j(i)\pmod{M+i},\qquad C_*\equiv25558\pmod{28830}.
$$
The odd prime parts of the moduli $M+i$ are distinct. Those from even
addresses exceed $M$, those from odd addresses are below $M$, and all exceed
$M/2$. They are coprime to $28830=30\cdot31^2$. At an odd address the parity
constraint holds because $C_*$ and $j(i)$ are even. The Chinese remainder
theorem therefore applies. Since $0\le j(i)<M-13$, these are the exact
remainders. The compiler constructs the 78,875-bit integer $C_*$.

The constants satisfy $M\equiv13\pmod{28830}$ and $M\equiv1\pmod8$. Direct
reduction gives
$$
 81^{C_*}5^{M+60}11\equiv81^{25558}5^{73}11\equiv19897\equiv31+16/3\pmod{31^3}.
$$

In particular $N\equiv7\bmod16$. All nonterminal address and
failure conditions for the six-control proof now hold. The stop
address satisfies $M+450\equiv13\bmod18$. With the terminal pair
above the final value is
$$
 X\equiv11^{-12}31^35^{14}\equiv25\pmod{54}.
$$
This is the same residue as in the general proof.

## Reading the result

At the first visit to $131\bmod162$, recover $X=v_2(z+15)-6$.
Here the stored register **before** the last guard is
$n=(v_{11}(X)+12)/180$. Only the failed test at label 20 goes
to halt, and it leaves the unscaled register unchanged.
By [equations (3.1) and (4.2) of the paper](https://michaelschroeder.ai/research/OLOA144/oloa144_manuscript.pdf#page=9)
the output counter is the exponent of the original prime 11,
now 3, and the answer is $v_2(v_3(n))$. Earlier extra multipliers
are coprime to 3. Return zero if any valuation would have a
nonpositive argument or division is inexact.

## Standing

This is a report on the concrete instance. The working note's authors
and models are unspecified. The report author checked the prime
permutation against the paper and reran the supplied reconstruction.
Separate GPT-6 readers examined the program and the scalar proof.
Their independence from the source authors is unknown.
The [[theory/models_computation/L14001_small_universal_maps/evidence/_index|finite checks]]
verify instruction links, address remainders and arithmetic examples.
They do not prove the external interpreter theorem. The report
carries no verification tier.
