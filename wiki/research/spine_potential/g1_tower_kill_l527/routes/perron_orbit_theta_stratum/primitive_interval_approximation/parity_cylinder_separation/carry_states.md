---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/carry_states
title: Exact carry states cannot be merged
desc: |
  The normalized digit carries are bounded over the reals but have
  growing ternary denominators once d exceeds v_3(B). Terminal
  residues then distinguish all binary histories. Exact address coding
  has no finite-state realization, even at one fixed depth.
tags: []
sources: []
created: 2026-10-21T17:26:23Z
updated: 2026-10-21T17:26:23Z
---

# Exact carry states cannot be merged

This author-recorded argument by Plasma AI tests a finite-state route
to the [cylinder separation estimate](_index.md). It rules out exact
sequential address coding as the proposed compression. It does not
refute that separation estimate, bounded-height decision procedures,
approximate state grouping with a proved error bound, or recognition
of the image set without recovering its address.

## The stationary coding map

Fix d>=7, D=3^d, a=floor(log_2 D)-2, x=2^a,
F=D-2^d, and a positive odd B. In this page alone the depth remains
d for an infinite sequence of choices. This stationary comparison
supplies the same finite cylinders as a logarithmic plateau. It is
not the depth-changing infinite word of the target.

For a binary stream omega define, in Z_2,

```text
f_b(z)=(x 2^b z-B F)/D,
C_B(omega)=-B F sum_(i>=0) x^i 2^(sum_(h<i)omega_h)/D^(i+1).
```

Then C_B(b omega)=f_b(C_B(omega)). The constant streams give the
distinct rational values -BF/(D-x) and -BF/(D-2x). The map is
injective: a first differing choice at index i changes the term
with index i+1 at valuation a(i+1)+sum_(h<i)omega_h; every later
term has strictly larger valuation.

For a finite address u of length j, retain T_u, N_u and R_u from
the parent page, now with length j, and define the integer

```text
K_u=(D^j R_u+B F T_u)/N_u.                         (1)
```

It is the terminal numerator obtained by directly iterating the
finite parity word from R_u. Exact affine composition gives

```text
C_B(u omega)=R_u+N_u D^(-j)(C_B(omega)-K_u).       (2)
```

After the first log_2 N_u binary digits have been emitted, the
remaining output is the affine function D^(-j)(C_B(omega)-K_u).
Thus both the carry and the multiplier matter.

## A bounded real carry has an unbounded denominator

Put t=v_3(B), and assume d>t. Since T_u is a unit at 3, (1) gives

```text
v_3(K_u)=t,
den(K_u/D^j)=3^(dj-t)       (j>=1).               (3)
```

Indeed N_u is a power of two, F is a unit at 3, and the two
summands in the numerator of (1) have valuations at least dj and
exactly t. At the ordinary real place,

```text
0<B F T_u/D^j<2B,
0<K_u/D^j<1+2B/N_u<=1+2B/x.                      (4)
```

The first inequality follows from
T_u/D^j=D^(-1)sum_(i<j)c_i(x/D)^i and c_i<=2^i,
because 2x/D<1/2. Therefore the normalized carries stay in a
bounded interval while their reduced denominators grow exactly
as (3). The fixed denominator B of a literal orbit is not a fixed
denominator for these digit-extraction carries.

## Reverse integrality distinguishes every history

For a proposed terminal numerator K, the two possible predecessors
are

```text
(xK-BF)/D,               (2xK-BF)/D.              (5)
```

They cannot both be integers when D does not divide B. Otherwise
subtracting their divisibility relations gives D|xK, hence D|K,
and then D|BF, contrary to gcd(D,F)=1 and D not dividing B.

More strongly, different j-bit words give different residues
K_u modulo D^j. Suppose K_u=K_v modulo D^j. Their final numerators
have the same residue modulo D, so (5) forces the same final bit.
The resulting predecessor numerators are congruent modulo D^(j-1).
Repeat backwards. Every bit is equal, so u=v. This proves

```text
#{K_u mod D^j : u in {0,1}^j}=2^j.               (6)
```

This is a statement about the complete set of words. The
[finite evidence](evidence/_index.md) checks it on the same exhaustive
domain as the prescribed cylinder minima. The condition on B matters:
when B=D both one-bit terminal residues are zero modulo D.

## No exact finite sequential transducer

Consider a deterministic transducer which reads one address bit per
transition, emits a finite binary string, least significant digit
first, and emits the full infinite expansion of C_B(omega) for every
input omega. No fixed output delay is assumed. A state determines
the entire remaining output as a function of the remaining input.

After reading u of length j, suppose it has emitted ell_u digits
with integer value A_u. The remaining-output function is

```text
[C_B(u omega)-A_u]/2^ell_u
 = alpha_u C_B(omega)+beta_u,
alpha_u=2^(log_2 N_u-ell_u)/D^j.                 (7)
```

If two prefixes reach the same state, these functions agree on
every continuation. Substituting the two distinct constant tails
shows that their alpha values agree. The 3-adic valuation of alpha_u
is -dj, so prefixes of different lengths cannot share a state.
Already the prefixes of the all-zero address require infinitely
many states. Exact finite sequential coding is impossible.

When d>v_3(B), distinct words of the same length cannot share a
state either. Equality of the slopes in (7) fixes the same integer
delta=log_2 N_u-ell_u. Using (2), write the constant term as

```text
beta_u=-2^delta K_u/D^j+(R_u-A_u)/2^ell_u.
```

The second summand is dyadic. Equality of two constant terms thus
forces D^j to divide K_u-K_v, even if ell_u exceeds log_2 N_u.
Equation (6) forces u=v. Any exact sequential coding of the full
stationary map consequently requires at least 2^j distinguishable
states after j input choices.

The model restriction is essential. This is not a lower bound for
every proof, every finite-horizon algorithm, a machine with an
unbounded arithmetic register, or an automaton deciding only a
bounded-height question. An arbitrary finite table can also postpone
all output until its input ends; that is not a transducer for the
infinite coding map considered here.

## Why the finite-state proof would have helped

Every eventually periodic address has a rational seed equal to its
ordinary convergent affine sum. This follows by summing the eventual
geometric series in both completions. The real value belongs to
(-2B,0), whereas its exact 2-adic depth is

```text
v_2(C_B(omega)+B)=d.
```

For the depth assertion, the first inverse branch gives
C_B+B=B 2^d/D+(x2^b/D)C_B(tail), whose second summand has
valuation at least a>d. If 2^d>B, an integer in (-2B,0) cannot
have this finite depth: its nonzero translate by B has absolute
value below B<2^d. Thus no eventually periodic address has an
integer C_B-value in that range of d.

A finite exact address transducer would turn a reachable cycle
emitting only zeros or only ones into such an eventually periodic
address with integer seed. Those cycles are therefore impossible.
In a finite graph, their absence bounds the length of every
constant-digit run. A sufficiently small bound, uniform as d grows,
would force the desired separation: if every constant-digit run in
every output has length at most J_d, then a length-L cylinder has

```text
Delta_b(B)>=2^(L-J_d-1).
```

Indeed a smaller centered residue would have a terminal stretch of
at least J_d+1 zeros or ones among its L binary digits. At L>=aM,
a bound J_d<(a-3-epsilon)M-1 would imply the proposed estimate.
The finite coding premise is false by (7), before its quantitative
state price can be used. The periodic-address argument itself
survives and makes no assertion about nonperiodic rational addresses.

## Primary-source comparison and post-mortem

Hare and Vavra, *Self-similar sets and self-similar measures in the
p-adics*, J. Fractal Geom. 11 (2024), 247-287,
[Theorem 3.3, pages 255-257](https://ems.press/content/serial-article-files/48830),
construct finite address transducers under condition (C), stated on
page 248. Its multipliers are signed powers of p and its translations
are rational p-adic integers. Here the multipliers are
2^(a+b)/3^d, so that hypothesis fails. An affine coordinate change
preserves those multipliers. The statement and the relevant
construction were read; this comparison applies no outside theorem
to the present family and asserts no complete source-proof audit.

The failed attempt was to combine bounded real carry size with the
literal seed's fixed denominator and close a finite carry graph.
Equations (3)-(7) identify the missing implication and disprove it
for exact sequential coding. Retrying that closure with a larger
constant state set cannot work. A successor must discard information
only with a justified separation bound, or retain the growing
arithmetic state and prove a bound on its visits near the integer
boundary. The [height-constrained prefix construction](height_search.md)
does the latter for finite tests. Its uniform arithmetic estimate is
still an open obligation.

All new arguments have author standing. The full fixed-B cofinal
separation theorem and the arbitrary-choice logarithmic-family
exclusion remain open.
