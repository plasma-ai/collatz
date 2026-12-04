---
name: research/moving_height_block_potential/source_carry_phase/terminal_guards
desc: |
  Exact endpoint recovery from terminal congruences, required native carry membership and the open signed population bound.
tags: []
sources: []
created: 2026-10-29T05:45:00Z
updated: 2026-10-29T05:45:00Z
---

# research/moving_height_block_potential/source_carry_phase/terminal_guards

***

The [[theory/models_computation/moving_height_blocks/L12156_terminal_carry_reconstruction/_index|terminal-congruence theorem]]
recovers an exact integer endpoint while retaining the original source.
It applies to native 3x+1, 3x-1 and 5x+1 paths; the general algebra uses
any odd multiplier a>=3 and sign sigma in {-1,1}. This is a transfer
identity, not a control-excluding descent inequality. All claims are
author-recorded at tier 0.

## Exact local transfer

After h shortcut steps with odd count k, retain the original x, an actual
prefix of length m and count j, its endpoint v, and a terminal word of
length ell and count d. Put M=h-m-ell, e=k-j-d, and let C_s be the
terminal word's unsigned carry. The omitted middle's normalized carry D
satisfies

    (a^e-2^e)/((a-2)*2^M) <= D <= (a^e-2^e)/((a-2)*2^e).

Its contribution to the terminal endpoint is sigma*a^d*D/2^ell, while
the terminal word forces z=sigma*2^(-ell)*C_s modulo a^d. If the displayed
carry interval has width less than 2^ell, the resulting endpoint interval
contains at most one member of that residue class. For an actual word it
contains exactly its endpoint. Then 2^h*z-a^k*x recovers the entire signed
carry from the original source.

For a=3, ell=ceil(3(h-m)/8) always suffices; for a=5, use
ell=ceil(3(h-m)/5). Thus the local discontinuity is resolved at every
height once a native terminal class is specified. The source still retains
all of its information; deleting middle bits from a path description is
not an entropy bound or a fresh-randomness assertion.

On the actual core family x=2^(3r+1)-5, r>=24, the first h=3r shortcut
word is (110)^r. Its omitted endpoint carry 5*((9/8)^r-1) is unbounded.
Retaining only s=ceil(2r/7) terminal periods nonetheless recovers
z=2*9^r-5, and therefore B(x)=(3*9^r-7)/4, t=2r+1, A=3r+3.
This establishes its first transfer, not its later descent horizon.

## Membership cannot be omitted

The [[theory/models_computation/moving_height_blocks/L12157_terminal_relaxation_overcount/_index|relaxed multiplicity theorem]]
shows why uniqueness is conditional on native realizability. For x=97,
h=6, prefix 1 and the false terminal proposal 10, the interval and
congruence isolate z=124. The actual endpoint is 125. The proposal requires
middle carry 6, whereas the length-3, count-2 carry set is {5,7,10}.

There is an unbounded failure within the original count cutoff: at
h=400q+1, k=392q, prefix 1 and terminal word 1^(150q), interval-only
membership admits more than 2^(368q-2) originals, while the true population
is binom(250q,242q-1)<=2^(250q). This is a pre-survival word count, not
a HIGH or OH counterexample. It prohibits using native binomial
multiplicities for that relaxed inventory.

The exact repair retains the carry language

    C_(M,e)={sum_(r=1..e) a^(e-r)*2^i_r : 0<=i_1<...<i_e<M}.

Undo the terminal word to obtain u=(2^ell*z-sigma*C_s)/a^d, and test
sigma*(2^M*u-a^e*v) in C_(M,e). Repeatedly taking the remainder's
2-adic valuation and subtracting its forced odd coefficient is a necessary
and sufficient recognizer. The affine parity induction then realizes the
middle and terminal words from the same positive integer. The disjoint
recursion

    C_(M,e)=2*C_(M-1,e) union (a^(e-1)+2*C_(M-1,e-1))

supplies an exact representation for 1<=e<=M, with C_(M,0)={0} and
empty sets outside 0<=e<=M. It assigns no conditional branch probabilities.

## The remaining population estimate

[[theory/models_computation/moving_height_blocks/L12160_terminal_class_unit_domination/_index|L12160]] refutes unit domination by a
uniform congruence-class reference at all heights. Its exact examples at
(h,k)=(8,5),(10,7),(12,9) have native/reference ratios exceeding
5.7372450006, 12.8125528180 and 4.9084902607. They are below 71;
the original HIGH, OH and positive global allowances remain open.

Nor does summing terminal-conditioned references reproduce the original
uniform residue reference automatically: their congruence inventories can
overlap. Introducing one requires a separate reference-change payment.
An alternative uses the exact transfer only to rewrite native continuation,
while keeping the already specified original reference and constants.

**[GAP.]** Bound the signed sum over actual recognized carry populations
with the full original core and survival guards. For OH, sum each reveal
increment over the whole original population before taking its positive
part. For HIGH, retain the original (6/5)*W_0*(29/30)^(2h) allowance.
The transfer identity changes the available representation of the
continuation factor; it does not establish either global norm bound.
The [[theory/models_computation/moving_height_blocks/L12160_terminal_class_unit_domination/_index|local counterexamples]]
prevent replacing this task by unit bounds on individual terminal classes.

The [[research/moving_height_block_potential/source_carry_phase/evidence/_index|shared evidence]] checks the terminal
reconstruction, rejects the false proposals, and composes all local carries
against the same seven original integers through 32 boundaries or
absorption. The five native cycle controls remain unpaid. D16, the
[[research/moving_height_block_potential/source_carry_phase/absolute_completion|absolute completion]] and Collatz remain open.
