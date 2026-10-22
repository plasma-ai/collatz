---
name: theory/g2_divergence/L924_signed_binary_envelope_bound
desc: |
  Signed canonical binary costs can be combined by a maximum with a
  bit-length baseline. Exact carry-transducer potentials give a finite
  sufficient certificate for bounded capped orbits; only a depth-one
  instance is supplied.
tags: []
sources: []
id: L924
statement: |
  Fix integers B,K>=1, S>=B+1 and d>=1. Read canonical positive binary
  words least significant bit first. Component j has rational initial
  charges u_(j,b), transition charges c_(j,q,b) with q updated to
  (2q+b) mod 2^K after each bit, and terminal charges h_(j,q).
  The first bit costs u_(j,b), starts state q=b, and every later bit
  costs c_(j,q,b). Let R(n) be the maximum of the d component costs.
  Component zero has u=c=1 and h=0, so it equals bit length.
  Suppose the exact even and odd graph conditions defined below hold:
  each target component has a source component and rational potential
  satisfying the initial, edge and accepting-terminal inequalities;
  every permitted short odd input below 2^(S-1) is checked directly.
  The odd graph uses the literal carry update for T(2p+1)=3p+2, a
  prescribed allowed low S-bit residue, and accepts only finite words
  ending in a most significant one. Then R(n)>=R(T(n)) for every
  n>=2 with v_2(n+1)<=B. Every positive orbit with this whole-future
  cap is bounded by max(2,2^floor(R(n))-1), excluding divergence in
  either growth case. If C>=1, U>=0, H>=0 bound all transition,
  initial and terminal charges above, respectively, then before one
  is reached x_t<2^(U+H)n^C. Other charges may be signed. An exact
  B=1,K=1,S=2,d=2 certificate is supplied; no B>=2 instance or
  all-B existence assertion is made. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-21T09:02:27Z
updated: 2026-10-21T09:02:27Z
---

# theory/g2_divergence/L924_signed_binary_envelope_bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L924_signed_binary_envelope_bound/_proof|_proof]]: Exact binary carries and canonical finite endpoints identify the
positive map; graph potentials telescope to envelope descent, and
the bit-length component gives a uniform orbit bound.

[[theory/g2_divergence/L924_signed_binary_envelope_bound/evidence/_index|evidence/]]: The complete rational depth-one signed-envelope certificate, replayed
on exact reachable carry graphs with boundary and mutation controls.

***

This is a conditional certificate for the actual positive map. It
compares canonical binary representations directly and imposes no
inequality on auxiliary mixed-base rewrites. The maximum supplies
global positivity despite signed local charges. Existence of suitable
coefficients for each finite `B` is a stronger sufficient statement
than the divergence-only SAT target and remains open.

## Exact certificate conditions

Let `W_j(w)` be the initial and transition cost of a nonempty bit
word `w`, before its terminal charge. Bits are read from low to high.
Let `q(w)` be its final state. A complete positive word ends in one.

For an even input `n=2p`, fix the first bit `b` of `p`. For every
target component `j`, choose a source `i` and a potential `phi(q)`
on `q modulo 2^K`, satisfying

\[
\begin{aligned}
 u_{i,0}+c_{i,0,b}-u_{j,b}&\ge\phi(b),\\
 \phi(q)+c_{i,q,e}-c_{j,q,e}&\ge\phi(2q+e),\\
 \phi(q)+h_{i,q}-h_{j,q}&\ge0\quad(q\text{ odd}).     \tag{E}
\end{aligned}
\]

The edge inequality holds for both bits `e` and every state; state
subscripts are reduced modulo `2^K`.

For an odd input whose canonical word has length at least `S`,
prescribe its low `S`-bit residue `a`, with `a` odd and
`a not congruent to -1 modulo 2^(B+1)`. Remove its first bit one
and run the remaining `S-1` bits through multiplication by three
with initial carry two. Let `v_a` be this fixed input word of
length `S`, `w_a` its output word of length `S-1`, and `s_a`
the resulting state `(q_in,q_out,k)`, where `k` is the carry.

Each further input bit `e` has the exact transition

\[
 f=(3e+k)\bmod2,\qquad
 s'=(2q_{in}+e,\ 2q_{out}+f,\ \lfloor(3e+k)/2\rfloor),             \tag{O}
\]

with the first two coordinates reduced modulo `2^K`. Enumerate
all states and edges reachable from `s_a`, with no length cutoff.
For each target `j`, choose a source `i` and a potential `psi(s)`
on this finite graph, satisfying

\[
\begin{aligned}
 W_i(v_a)-W_j(w_a)&\ge\psi(s_a),\\
 \psi(s)+c_{i,q_{in},e}-c_{j,q_{out},f}&\ge\psi(s'),\\
 \psi(s)+h_{i,q_{in}}-h_{j,q_{out}'}-E_j(s)&\ge0
       \quad(q_{in}\text{ odd}).                    \tag{P}
\end{aligned}
\]

At an accepting state `q_in` is odd, so the last input bit was
one and the carry is `k=1` or `2`. In the last line, append the
canonical low-to-high bits of `k` to the output; `E_j(s)` is the
sum of their transition costs and `q_out'` the resulting state.
This flush is mandatory. The output is then precisely the complete
canonical representation of `T(n)`.

For every remaining allowed odd `3<=n<2^(S-1)`, require the direct
inequality `R(n)>=R(T(n))`. These finite exceptions and the graphs
cover all permitted `n>=2`. Input one is the stopping boundary.

## Proof and evidence

The [[theory/g2_divergence/L924_signed_binary_envelope_bound/_proof|proof]]
telescopes (E) and (P) along finite accepted words, then uses the
bit-length baseline. It proves both the simulation and the bound.
The exact depth-one signed certificate is retained under
`evidence/assets/depth_one_envelope.json`.

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L924_signed_binary_envelope_bound/evidence/main.py
```

The shared checker reconstructs every reachable graph and checks
all rational inequalities, the positive terminal guard and the
short inputs. It needs no solver. Finite arithmetic controls test
the implementation of the transducer; they are not the proof of
all-length coverage or of a missing depth-two certificate.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The proved content is
the sufficient criterion and its depth-one instance. Both growth
cases at every `B>=2` remain unresolved. No independent review or
whole SAT conclusion is claimed.

## Roadmap

The criterion and calibration have no remaining proof gap. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/canonical_transducer|research sketch]]
retains the attempted policy classes and the open task: construct
an actual depth-two envelope, then a family for every finite cap,
or replace the envelope when a proved obstruction warrants it.
