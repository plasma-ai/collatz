---
name: research/models_computation/odd_normalized_binary_costs/parity_windows
title: "Parity-window registers and the additive obstruction"
desc: "Exact unbounded registers encode canonical parity windows; finite residue abstractions and every additive parity-window payment fail in their stated classes."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Parity-window registers and the additive obstruction

After i binary input bits, write N_i for their numerical prefix. Maintain
integer registers a,c with the encoding identity

    T^i(N_i+2^i*z)=a*z+c for every nonnegative integer z.

Here the unhalted shortcut formula defines the encoding; it does not add a
nonterminal edge to the halted convergence claim. Initially (a,c)=(1,0).
On input bit b emit p and update by

    p=(c+a*b) mod 2,
    a'=3^p*a,
    c'=(3^p*(c+a*b)+p)/2.                                (PC)

Substitution proves the identity at i+1 and the numerator is even. At the
canonical end, a=3^(number of emitted ones), c=T^L(n), and the output is
exactly P(n). Finite cost states can read p alongside these registers.
This exact unbounded-register mechanism escapes the binary additive class.

For m'=A(m), both odd endpoints outside W, put v=v2(3m+1), L=L(m), L'=L(m').
Then v<L, and

    t=L'-(L-v) belongs to {1,2},
    P(m')=P(m)[v:] followed by the first t parities of c=T^L(m).  (PW)

Indeed m'=T^v(m), and 2^(L-v)<m'<3*2^(L-v) gives the length alternatives.
The endpoint guard gives m'>=7, hence v<L. Thus deleting the initial 1 and
v-1 zeros must pay the one/two bits determined by the ACTUAL final carry,
with both readout entry states and terminal costs retained.

L9489's retained `evidence/util/registers.py` passed (PC) on 4097 odd inputs and (PW) on 3928
allowed pairs: 1306 append one bit and 2622 append two. It includes the large
expanding-path endpoints. This certifies identities at the stated finite
scope, not a candidate rank.

A fixed-modulus abstraction fails exactly. Modulo 4, canonical prefixes 21
and 25 yield (a,c)=(3,2),(27,22), the same residue pair. A following input 0
gives c'=1,11, different modulo 4. The script retains analogous examples
modulo 2,8,16. For every k>=3, all-one prefixes of lengths 1 and
1+2^(k-2) yield (3,2) and (3^(1+2^(k-2)),3^(1+2^(k-2))-1). Their register
pairs agree modulo 2^k, since v2(3^(2^(k-2))-1)=k; a zero then halves the
even c values and separates them modulo 2^k. No fixed such quotient is closed.

More strongly, **a finite deterministic online letter-to-letter encoder
does not exist**. After 1^r the carry is c_r=3^r-1. A zero continuation
emits the unhalted parity sequence of c_r. Distinct ordinary integers have
different infinite parity sequences: any N-bit parity word determines its
source modulo 2^N through the affine identity and invertibility of 3.
Consequently any two histories 1^r,1^s admit a finite zero continuation with
different output. Appending a final input 1 makes the entire word canonical
without changing that earlier difference. A finite encoder would identify
two histories, contradiction. This excludes the precise online compiler,
not arbitrary asynchronous relations or finite assertions about (PC).


## Cost obstruction and its consequence

[[theory/models_computation/L9489_parity_window_cost_obstruction/_index|L9489]]
rules out every finite additive readout on this length-bitlen(n) parity
window, even with signed real weights. Literal contracting predecessor
families force every reachable state's eventual one-cycle rate to be at
least the initial rate. Literal same-length expanding edges transfer one
symbol from an initial one-run to a terminal one-run. Eventual affine
dependence on the intervening zero-run then forces the opposite rate
inequality. Its full proof carefully distinguishes actual integer edges
from the algebraic telescope between their readout words.

Thus the universal additive payment is false at author standing, regardless
of the strength of a register assertion used to verify it. The exact
register equations survive for other comparison classes, but retaining
more register information cannot rescue this particular additive output.
Neither arbitrary nonadditive register comparisons nor other window
lengths are excluded.

The finite controls include normalized tables of one, two and three states
(1,12,216 reachable tables) on 2624 literal unit edges outside W, all
failing. A parity-one count already fails at 19 to 29 by equality and at
49 to 37 and 55 to 83 by increase. A joint feature vector comprising six
base-six digit counts, v2(n+1), v3(n-1), v3(n+1), binary length and a
constant has an exact finite-edge contradiction for its nonnegative rational
linear combinations as well. These are specific
linear feature failures, not a theorem about arbitrary base-six state
structures. Their re-runnable checks are retained with L9489.

The changed [base-six construction](../base_six_costs/_index.md) has a
finite arithmetic interface and a first-tested universal halving repair.
Its missing all-input payment remains open; the parity-window obstruction
does not supply it or refute it. All statements here have author standing.
