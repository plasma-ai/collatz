---
name: theory/models_computation/guarded_mod8/L1210_periodic_guarded_source_tail
desc: "Periodic guarded residues control weighted input tails under logarithmic output forcing."
tags: []
sources: []
id: L1210
statement: |
  Put U=10110110 and W=10110110110. For every nonempty finite binary
  word e and fixed initial word beta0 over {U,W}, there is an expanding
  word beta over {U,W} extending beta0 whose negative affine fixed point
  has e in the purely periodic part of its binary digits, read most
  significant bit first. In addition let Y be a finite nonnegative integer
  weighted automaton on binary words. Suppose every support strongly
  connected component having no killing word has uniformly bounded
  internal products. Choose e as a concatenation of killing words for
  all other components and choose beta as above. For sigma=beta^k and
  m=|sigma|, take x0=r+2^m*t, x1=c+3^a*t, where r is its Terras residue,
  c=(3^a*r+gamma)/2^m, and t=tau*2^(4m+s)+2^s*v+rho. Here tau>=1 and s
  are fixed, rho is the fixed-length low correction, and v is uniform on
  {0,...,2^(4m)-1}. For each fixed C>0 and any prescribed output word of
  length at most C*log_2(m)+O(1) beginning at bit s+2m of x1, there are
  constants K(C),p depending on Y and the fixed family, with p independent
  of C, such that conditional probability of Y(bin(x0))<=K(C)*m^p tends to 1.
  If there are no killed components choose any nonempty e. These statements
  concern finite positive integer segments and do not assert accepted
  heavy output support. [map: shortcut T; arithmetic: ordinary sum-product]
status: proved
tier: 0
depends_on: ["L1201", "L1209"]
created: 2026-10-24T17:40:00Z
updated: 2026-10-24T17:47:26Z
---

# theory/models_computation/guarded_mod8/L1210_periodic_guarded_source_tail

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1210_periodic_guarded_source_tail/_proof|_proof]]: Prescribed words in rational periods and a polynomial source bound by component itineraries.

***

The [proof](_proof.md) deliberately chooses a periodic parity block
whose finite input residues repeatedly contain all required killing words.
The remaining free pieces have logarithmic gaps between such words, even
after a logarithmic interior output window is prescribed. A finite
component decomposition then bounds the source value by a polynomial.

## Standing

Author-recorded, tier 0. No independent review is asserted. The hypothesis
on components with no killing word is substantive. A killing word for a
component means its product restricted to that component is zero; a
uniform bound concerns every word product restricted to it.

## Dependencies and limits

[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|L1201 Section D supplies fixed-window occurrence after every fixed parity prefix]].
[[theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction/_index|The carry and conditional-bridge lemmas in L1209 control the free input pieces]].
Only those auxiliary lemmas are consumed from L1209, not its bounded-upper
conclusion. All required fixed families may depend on the automaton.
The exponent p is chosen before increasing the logarithmic forcing length.
The coefficient K may depend on the fixed forcing coefficient C.

For matched guarded endpoints choose s>=7 within beta's compatible
periodic suffix and set rho=(r0-c)*(3^a)^(-1) modulo 2^s. Then both
endpoints equal r0 modulo 2^s. The source estimate itself holds for any
bounded-length correction rho; its periodic bottom word is r.

## How to verify

Read the negative rational carry argument, the order of choices in the
occurrence step, and the component-path bound. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
Its exact finite checks test the constructions and retained witnesses;
they do not verify a quantified asymptotic theorem or confer independent standing.
Two exact periodic-block witnesses are retained in the shared evidence.

## Roadmap

No source-tail gap remains under the stated component hypothesis at author
standing. [[research/models_computation/guarded_mod8_termination/heavy_windows|The accepted-support test]]
asks whether a repeatable heavy output path survives the actual minimum
endpoint configuration. This theorem supplies only the source bound and
does not answer that question or Conjecture 4.13.
