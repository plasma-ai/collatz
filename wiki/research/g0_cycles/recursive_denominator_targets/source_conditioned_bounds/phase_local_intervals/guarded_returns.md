---
name: research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/guarded_returns
desc: "A large-minimum native source has both a higher-rank paid return and a strict same-cell full-gcd target."
tags: []
sources: []
created: 2026-10-29T17:34:41Z
updated: 2026-10-29T17:34:41Z
---

# research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/guarded_returns

The [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/adaptive_excursions|paid-excursion construction]]
requires selection across seeds of a complete source. Even the native
minimum guard $m\ge33c$, together with a coprime paid seed below $m$,
does not force that seed's eventual cycle to have smaller rank.
The exact source below also has another seed producing a strict target
at the same cell and with its full gcd. Thus the failure concerns a
per-seed inference, not existence of a useful seed on this source.
Both finite results are author-recorded.

## Complete source and guarded higher return

Take the primitive binary word $w=1^7 2^{10}$. Its parameters are

$$
(K,A,N,D,G,c)=(17,27,248241347,5077565,71,71515).
$$

Here $D=2^A-3^K$, $G=\gcd(N,D)$, and $c=D/G$. Its native odd
phases, beginning at $N/G$, are

```text
3496357,5280293,7956197,11970053,17990837,27022013,
40568777,60888923,45684571,34281307,25728859,19314523,
14503771,10895707,8189659,6160123,4637971.
```

Their minimum is $m=3496357>33c=2359995$, and $5A=135<136=8K$.
The source rank is $(E,b,m)=(10,10,3496357)$, where $E=A-K$ and
$b$ counts exponents greater than one.

Using zero-based indices, the pair $(3,14)$ pays

$$
\Delta=N_3-N_{14}=268407974,\quad Q=2,\quad
Y=\frac{\Delta}{QG}=1890197<m,\quad \gcd(Y,c)=1.
$$

The exact orbit under $Y\mapsto(3Y+c)/2^{v_2(3Y+c)}$ has the
transient exponent word

```text
111314311322111411111111211121121511111111113
```

of length 45 and sum 68, ending at $58307771$. It then follows the
primitive loop

```text
22132212121212212421121111111111112112234111211412214213311111111121
```

of length 68 and sum 108. Its block count is 28 and its minimum is
$1277093$, so its rank is $(40,28,1277093)$, greater than the
source rank in the first coordinate. The first repeated state is
the stated loop entrance; all earlier states are distinct.

The minimum of the entire transient and loop is $153253>c$.
Consequently this seed never reaches or crosses the unit boundary,
and its eventual primitive cycle has larger rank. The loop's reduced
conductor is still $71515$. A discarded common factor or a transient
charged to the cycle does not account for the failure.

## Strict repair from another pair of the same source

The pair $(2,12)$ gives $\Delta=464877754$, $Q=2$ and
$Y=3273787$, also coprime to $c$. Its exact transient $22121$ has
length 5, sum 8 and numerator 557, and ends at $3263141$.
Its primitive return word is

$$t=11111111422112313.$$

This target has $K_t=17$, $A_t=27$, $N(t)=231683011$ and

$$
\gcd(N(t),D)=71=G,\qquad
R_t=(10,6,3263141)<R_w.
$$

In particular the actual target preserves the entire source gcd at
the original cell. Its intermediate transport is

$$256N(t)=243\cdot232438877+557D.$$

Here $232438877=\Delta/Q$, with no independent residue choice.
Since $D$ is prime to six, the identity also gives
$\gcd(N(t),D)=\gcd(232438877,D)=71$ directly. The permitted
transient's excess three is not part of the target rank.

For either seed, every prefix $f$ of length $h$ and sum $F$ satisfies

$$QG2^F Y_h=3^h\Delta+QD N(f).$$

The evidence reconstructs the exact valuations and checks this identity
at every intermediate point through the first full return. It checks
the source and target ranks before any comparison.

## Scope and reproduction

The source is nonordinary: $c>1$. This example refutes the guarded
native per-seed assertion, not an ordinary-only assertion or the
existential whole-source selector. Its successful alternate pair
provides a concrete first test for such a selector, not a uniform
selection theorem. No claim that every paid seed returns is needed.

The `guarded` section of the
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/_index|exact evidence entry point]]
reconstructs the literal source, both seeds, both complete returns,
full divisor transport and native controls. Its required inputs are
the displayed word and pair indices, retained in `util/guarded_returns.py`;
it does not repeat a discovery search or read cached success output.
The arbitrary ordinary binary and nonbinary suppliers remain open.
