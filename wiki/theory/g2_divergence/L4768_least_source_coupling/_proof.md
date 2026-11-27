---
name: theory/g2_divergence/L4768_least_source_coupling/_proof
title: "Proof of least-source coupling and flat cores"
desc: "Prefix integrality, least representatives and a discrete logarithm construction prove the exact source reduction and its flat-core obstruction."
tags: []
sources: []
created: 2026-10-27T19:15:26Z
updated: 2026-10-27T19:15:26Z
---

# Proof of least-source coupling and flat cores

***

**Verification standing.** Author-recorded elementary proof, tier 0.
Write D={z>=4:v_2(z) in {2,3}} and f_d(z)=(3^d*z+2^d)/2^(d+1).
All words in this proof have literal departure depths and their terminal
point is also in D. An empty word is allowed.

## Exact source cylinder

Fix w,e as in the statement. The affine identity and terminal residue
z=2^e modulo 2^(e+1) give exactly u=r modulo 2^N. Conversely the
total congruence makes every prefix affine numerator divisible by its
denominator: reduce the final identity modulo that prefix denominator,
using the odd remaining multiplier. At each integral block its input
satisfies v_2(input)=d, since 3^d input+2^d=0 modulo 2^(d+1).
Positivity and u>=4 keep each required anchor at least four. Thus the
whole word and terminal depth are literal, not just a final congruence.

## Least core and finite exponent reduction

At fixed m, all permissible h lie in the displayed residue class and
are prime to three. Start at its least nonnegative representative, lift
to h>=ceil(8/3^m), and, if divisible by three, add 2^N once. This is
the least permissible core. Every other source in the class is larger.
The seed m+O-(3/5)T is fixed while its endpoint increases strictly with
h, proving the claimed maximization.

Let L=log_2 3. The affine offset obeys 0<=E/3^O<4 and u>=4, so
theta=log_2((u+4)/(u+E/3^O)) lies in [0,1]. The exact seed excess is

```text
(23/10-(7/5)L)k2+(17/5-(21/10)L)k3
  -((7/10)L-1)m-(7/10)log_2 h+(7/10)theta.
```

Here T=3k2+4k3. The integer inequality 3^12>2^19 implies the upper bound

```text
T/36-13m/120-(7/10)log_2 h+7/10.
```

It is nonpositive if m>=(10T+252)/39. Thus a proof of HG by this
reduction only needs m from zero through floor((10T+252)/39) for each
word; it still needs unbounded word length. The shared exact checker
tests 16382 word-terminal pairs through twelve blocks, with 274926
least cores in this range. All seed comparisons 2^(2U)<=z^7,
U=5(m+O)-3T, pass; U<=0 is automatic. This finite coverage bounds
those seed contributions, not an envelope with an unbounded attaining word.

## Compatible refinements and flat stretches
Fix m throughout. The child cylinder (wd,e) refines the parent cylinder
(w,d). Thus

    h_min(wd,e,m) >= h_min(w,d,m),
    h_min(wd,e,m)-h_min(w,d,m) is a multiple of 2^(T_w+d+1).

This uses inclusion of the sets of admissible positive, three-coprime
cores, not independent minimization at unrelated words. The first test
checked 4572 compatible edges: 403 equalities and 4169 strict increases.

There are arbitrarily long flat stretches with arbitrarily many switches.
Take w=(32)^k, terminal depth three. Its source residue r modulo 2^(T+4)
satisfies r=40 modulo 64, because the first three block is accepted. Hence
(r+4)/4=3 modulo eight and is a power of three modulo 2^(T+2).
Choose its positive exponent m and set u=4(3^m-1). For every actual prefix
of this same u the least permitted core in the least-core construction is exactly four: it
satisfies the cylinder, is the least positive representative of that
class, and is prime to three. No parameter is changed between cuts.

For k=1,2,3,4 the least positive exponents tested are respectively
95, 8927, 516831, 212329183. The complete modular checks also cover
k=8,16,32; the last has 65 flat cuts. The first two powers were expanded
and replayed literally. These examples refute any positive per-switch
increment paid solely by log h_min. They do not refute a bound which
charges the original m, nor the small-m exponent localization above: the displayed
long examples have very large m. A uniform estimate must retain the original m as well as the core.

## Controls and integrality

The least-representative step uses one ordinary positive source at all
cuts. The modular construction supplies separate sources as k varies;
it supplies no ordinary infinite history. For 3x-1 the signed centre
is positive and its z=4 cycle has zero source form. For 5x+1 the
source identity changes, and its literal control has negative gain in
the ternary consumer. The exact congruence mechanism alone is not an
arbitrary-switch exclusion for either map.
