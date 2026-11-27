---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content/evidence/fixed_seed
title: Fixed-seed content and signed terminal diagnostics
desc: Finite boundary-family replay, exact signed switches and endpoints, integer controls, and explicitly scoped dyadic lifts.
tags: []
sources: []
created: 2026-10-26T04:39:42Z
updated: 2026-10-26T04:39:42Z
---

# Fixed-seed content and signed terminal diagnostics

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content/evidence/fixed_seed/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content/evidence/fixed_seed/produce.py|produce.py]]: ...

***

This is a complete finite diagnostic with author checks. It changes no claim's
standing and supplies no infinite exclusion. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content/_index|content construction defines the word census and original-integer consumer]],
and the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/_index|boundary arithmetic defines the parameter family and signed targets]].
The exact results below follow from the retained inputs and the replay in
`main.py`, independently of any cached output.

## Finite result

The ordered-pair grid of pieces $a^m b^n a^p$, with $(a,b)=(2,3)$ or
$(3,2)$ and $m,n,p\in\{1,2,3,4\}$, has 16000 rows after proper powers are
removed and 11616 distinct words. Exactly 48 distinct words have positive
local primitive surplus. Six have the full numerical $\Phi_4$ divisor; these
are exactly the six satisfying the symbolic test. The 42 residual words,
their full numerical odd contents, primitive pairs, and heights are retained
in `assets/census.json`. Their lengths are 8, 10, 11, 12, and 16, with counts
6, 6, 6, 12, and 12 respectively. No prime factorization is assumed.

All 199 parameters $6\le a\le1000$, $a\equiv1\pmod5$, are checked using
exact division in

$$
Z_a=\frac{7(3^{3a+2}-1)}{22},\qquad
D=\{z\ge4:v_2(z)\in\{2,3\}\}.
$$

There are 75 admissible seeds and 124 exclusions. The excluded valuations
are 0, 4, 5, 6, 7, and 9, occurring 99, 12, 7, 3, 2, and 1 times. Every
admissible history exits $D$. Sixty-one have no accepted block, twelve have
one, and two have two. The maximum accepted time is 8, at $a=966$ with word
`33`; $a=796$ has word `22` and time 6. The 16 accepted blocks altogether
contain **no occurrence of any of the 42 residual words**. Thus there is no
residual-candidate original-seed form to report on this parameter grid.
Local surplus is never assigned to an unrelated history.

Every retained family history satisfies both finite comparisons
$\operatorname{fut}(Z_a)<4a$ and
$\operatorname{fut}(Z_a)<\lfloor\log_2 Z_a\rfloor+1$. These comparisons use
integer bit lengths. They do not extend the parameter range.

There are six signed switches, each entering the last accepted $D$ boundary.
The exit block is excluded from future time and word matching, while these
switches are included:

| parameters $a$ | switch | signed change in $\alpha$ | old $\alpha$ | new $\alpha$ | old precisions | new precisions |
| --- | --- | --- | --- | --- | --- | --- |
| 166, 486, 806 | $3\to2$ | $-128/21$ | $-9/7$ | $-155/21$ | 7, 7, 7 | 8, 9, 8 |
| 236, 556, 876 | $2\to3$ | $64/7$ | $-81/7$ | $-17/7$ | 6, 6, 6 | 8, 9, 8 |

Precision here means $v_2(3^{3a+2}-\alpha)$; each reduced denominator is
odd. The assets retain its signed rational evaluation, the corresponding
primitive integer pair and integer evaluation, and the pair pulled to
$Z_a$. No member of this sample has two switches. It therefore supplies no
empirical test of cancellation across multiple switches at one parameter.

## Contract and certificate

The consumer is the original-integer inequality for a primitive pair
$(A,B)$ with nonzero integer $V=AZ_a+B$:

$$
2^M\le |V|\le Z_a(|A|+|B|),\qquad M=v_2(V).
$$

The default checker covers the whole specified grid, both complete control
grids, the separately labelled consumer fixtures, and the full and modular
dyadic lifts below. There is no quick mode.
The block ceiling is 10000 attempted blocks per seed; reaching it records
`cap`, and the full replay rejects that as incomplete. Every family history
has an explicit exit witness. A control cycle has its actual repeated
integer endpoint, not a termination assertion.

All JSON integers require arbitrary precision. A rational is a reduced
`[numerator, denominator]` pair with positive denominator. The records have
these roles:

- `inputs.json` specifies the domain, maps, and cap. The checker compares
  them with the stated contract rather than accepting a silently smaller
  domain.
- `census.json` holds every residual word and all six full-factor words,
  along with their exact arithmetic at bases three and five. The small
  complete grid is re-enumerated to check exhaustiveness, multiplicities,
  symbolic divisibility, and full numerical content.
- `parameters.json` retains every parameter, exact $Z_a$, division
  remainder, valuation, and inclusion or exclusion reason.
- `histories.json` retains one actual history per admissible parameter.
  `states[i]` is the boundary after exactly `word[:i]`, with its complete
  affine data `T,O,E`, endpoint `z`, depth, inverse scale, real terminal
  term, and inverse sum. `exit` includes the extra exit block and its own
  affine data. It is never the endpoint of the accepted word.
- `occurrences` records every contiguous candidate occurrence, including
  overlaps, by `word,start,end`; `occurrence_counts` includes zeros for
  every candidate. The same schema is exercised nonvacuously by fixtures.
- Each occurrence retains the raw original-seed pair, full odd gcd,
  primitive pair, signed integer `evaluation`, guaranteed and exact
  `precision`, primitive `height`, and exact `ratio` $2^M/(|A|+|B|)$.
  A zero evaluation has status `zero` and null precision and ratio.
- `switches` records every change of depth, including one at the last
  accepted boundary. `old_seed,new_seed` give reduced targets in the
  original $z$ coordinate; `old_power,new_power` give the family targets in
  $3^{3a+2}$. Each contains the primitive pair, signed evaluation, exact
  precision, maximum rational height, and coefficient sum height.
  `delta_seed,delta_power` preserve the direction of change.
- `bank[i]` retains the signed sum of target changes, their total real
  variation, and the terminal bound below at each accepted prefix.
- `lifts.json` specifies seven dyadic lifts with their exact parameters,
  prescribed words, prefix residues, signed target changes, and terminal
  offsets. Four have full histories in `lift_a_1196.json`,
  `lift_a_4966.json`, `lift_a_8876.json`, and `lift_a_40806.json`.
  The other three explicitly
  retain modular prefix evidence only.

For an occurrence of $w$ after prefix $(t,o,E_t)$, the raw pair is

$$
(A_{\rm raw},B_{\rm raw})=
\bigl((3^{O_w}-2^{T_w})3^o,
      (3^{O_w}-2^{T_w})E_t+2^tE_w\bigr).
$$

Its evaluation is checked against
$2^{t+T_w}(z_{\rm end}-z_{\rm start})$. The gcd is removed only after
this pullback. The height is the sum of the absolute primitive coefficients;
it is not divided by that gcd again. The guaranteed precision $t+T_w$ and
the exact $v_2(V)$ are distinct fields. The checker also verifies the
reduced rational target identities directly and the old power-target
precision $T+3$ at every family switch.

Replay uses closed deposit sums and literal shortcut steps on positive
integers, independently of the generator's affine recurrence. It checks all
prefix equations, actual word occurrence, all divisions and full gcds,
coprimality, signs, valuations, heights, rational reductions, and exit or
cycle closure. Integrality enters through those literal steps and the
nonzero integer lower bound; a formal word by itself is not an occurrence.

## A terminal-bank inequality and its limitation

Index accepted blocks by $1,\ldots,m$, and put
$P_i=2^{T_i}/3^{O_i}$, $P_0=1$. The unambiguous inverse sum is
$S_m=\sum_{i=1}^mP_i=2E_m/3^{O_m}$. The real terminal term is

$$
R_m=P_m z_m=Z_a+\frac{E_m}{3^{O_m}}
    =Z_a+\frac12S_m>0.
$$

For every actual finite prefix, let $I_m$ be the indices of its signed
switches, including a switch at index $m$. With $\Delta_i$ the change from
old to new power target, the precise bank comparison tested here is

$$
\left|\sum_{i\in I_m}\Delta_i\right|
\le \sum_{i\in I_m}|\Delta_i|
=\frac{72}{7}\sum_{i\in I_m}P_i
\le\frac{144}{7}(R_m-Z_a).
$$

This finite inequality has a direct proof: the signed switch identity gives
$|\Delta_i|=(72/7)P_i$, and $I_m\subseteq\{1,\ldots,m\}$.
Signed changes also telescope to the current target minus the initial
target, since that target stays fixed during a constant-depth run.
The checker tests both the signed telescoping and the inequality. At
$a=236$, for example, the accepted word is `2`, $R_1=Z_{236}+4/9$,
and the sole change $64/7$ attains the variation bound. This witness does
not involve discarding a real endpoint.

The comparison bounds real variation, not reduced rational height or the
precision-to-height ratio. For every nonempty prefix, the last deposit term
is a power of two modulo three. Hence $3\nmid E_m$, and the reduced
denominator of $R_m=Z_a+E_m/3^{O_m}$ is exactly $3^{O_m}$. This is checked
at every retained prefix. The small real excess and the nonzero terminal
term therefore coexist with the full growing denominator. In particular,
$Z_a\le R_m<Z_a+4$ does not supply a vanishing real terminal term. No
cross-completion equality or uniform height saving is inferred from this
bank comparison.

## Integer controls and nonvacuous consumer fixtures

For multiplier $q$ and sign $c$, the correct coordinate is
$z=(q-2)x+c$, with $x$ a positive integer. The map is

$$
f_d(z)=\frac{q^d z+c2^d}{2^{d+1}},\qquad d=v_2(z)\in\{2,3\}.
$$

Both control grids contain every $1\le x\le4096$ whose coordinate is at
least 4 and has depth 2 or 3. There are 768 seeds per grid. The controls
scan the same 42 base-three candidate words, recomputing all arithmetic
with the control's own multiplier and sign. The full formal word census
is also repeated at base five. Changing the sign at base three preserves
the absolute-value surplus census and changes the deposit coefficient's
sign.

| control | coordinate and lattice | exits | cycles | accepted blocks | signed switches | residual occurrences |
| --- | --- | --- | --- | --- | --- | --- |
| $3x-1$ | $z=x-1$ | 767 | 1 | 175 | 80 | 0 |
| $5x+1$ | $z=3x+1$, $z\equiv1\pmod3$ | 768 | 0 | 175 | 78 | 0 |

The longest retained control word has three blocks and time 11. The sole
cycle is the depth-two anchor $z=4$, $x=5$, for $3x-1$. Its infinite word
is constant `2`, so no mixed residual candidate occurs there. Its separate
return probe has primitive pair $(1,-4)$ and evaluation zero; it is
explicitly **not a certificate**. At base five, the whole 11616-word grid
has zero positive-surplus words, although six full numerical $\Phi_4$
words remain. Neither control is certified to have no divergent orbit.

For both controls, signed targets use
$\beta_d=-c2^d/(q^d-2^{d+1})$ and
$\theta_{w,d}=(2^T\beta_d-cE_q)/q^O$ in the original $z$ coordinate.
The bank coefficient is $|\beta_3-\beta_2|$, namely $36/11$ for
$3x-1$ and $300/1853$ for $5x+1$. The control comparison is
$\sum|\Delta\theta|\le2|\beta_3-\beta_2||R_m-z_0|$.
It follows by the same finite identity and does not distinguish the maps.

`assets/fixtures.json` holds nine separately labelled positive integer
histories. For each of the three maps, a congruence constructs a seed
realizing prefix `23`, then each of `2323332223`, `23223233`, and
`32332222322`, then a depth-two boundary. All nine histories are extended
to their actual exits. These are consumer tests, not additional members of
the $Z_a$ parameter sample. They supply twelve actual residual occurrences
altogether, including overlaps and incidental occurrences. Every occurrence
has its own exact pullback record.

For example, on the $3x+1$ fixture with $z_0=27226963268188$, word
`2323332223` starts after `23`. Its full pulled-back gcd is 27945, its
primitive pair is $(7068946705,10234588132)$, and its signed evaluation is
192465952281823828508672. Its guaranteed precision is 42, exact precision
45, and primitive height 17303534837. This checks the actual consumer
outside the empty occurrence set of the parameter sample, without moving
that sample's scope.

The replay also exercises rejection of wrong coefficients, evaluations,
gcds, precision, or height; transplanted and omitted occurrences; wrong
prefixes and endpoints; missing or unsigned switches; an incorrectly
vanishing terminal term; wrong control shifts; zero forms treated as
certificates; omitted parameters; and cap exhaustion treated as completion.

## Dyadic lifts within the boundary family

The [[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|elementary lifting construction supplies prescribed finite words in the same boundary family]].
For a prescribed word with affine data $(T,O,E)$ and terminal depth $e$,
put

$$
M=T+e+1,\qquad
r=(2^{T+e}-E)3^{-O}\pmod{2^M}.
$$

The parameter is the least $a\ge6$, $a\equiv1\pmod5$, satisfying
$7(3^{3a+2}-1)\equiv22r\pmod{2^{M+1}}$. For even $a=2t$,
the order of 729 modulo $2^{M+1}$ is $2^{M-2}$; bit lifting and the
Chinese remainder theorem construct $a$. Replay checks the order and the
supplied congruence directly, without repeating discovery. The extra bit
in the modulus pays for division by two in the seed formula.

Four selected parameters outside the census range are fully materialized:

| $a$ | prescribed word | terminal depth | complete accepted word | switches | seed bits |
| --- | --- | --- | --- | --- | --- |
| 1196 | `23` | 2 | `23` | 2 | 5689 |
| 4966 | `32` | 3 | `32` | 2 | 23615 |
| 8876 | `232` | 2 | `232` | 2 | 42206 |
| 40806 | `3232` | 3 | `3232` | 4 | 194030 |

Every full history exits. The assets retain actual decimal integers,
both original-seed and power-coordinate switch forms, signed evaluations,
exact precision, primitive heights, and nonzero real terminal terms.
These four fixtures test multiple signed switches at one fixed parameter;
they do not extend the exhaustive parameter census. They still contain no
residual word. At $a=1196$ the two changes are $64/7$ and $-1024/189$,
with signed sum $704/189$, total variation $2752/189$, and
$R_2=Z_a+172/243$. Thus cancellation and a positive terminal term are
simultaneously retained.

At $a=40806$, the accepted word has four maximal nonempty constant-depth
runs, `3`, `2`, `3`, `2`. The depth-three boundary after that word supplies
one further signed switch before its exit block, so all four switches are
retained. Its original seed has 194030 bits; every target form is evaluated
at that integer with its full height cost. The large exact history is
retained in `lift_a_40806.json` under Git LFS.

For three residual words, prefix `23` is retained before the occurrence,
and terminal depth two is prescribed after it:

| residual word | $a$ | cylinder bits $M$ | exact form precision |
| --- | --- | --- | --- |
| `2323332223` | 27494725446316 | 45 | 47 |
| `23223233` | 322381802156 | 38 | 39 |
| `32332222322` | 305227296673196 | 47 | 46 |

These rows have scope `modular_prefix_only`. All their prefix residues
are replayed at $M+64$ bits initially, losing exactly the preceding time
at each boundary. They determine the actual finite depth word of the
specified positive integer $Z_a$ by the affine identities. The parameter
depends on the word; this is no single infinite realizer or uniform
short-future bound.

The retained pullback includes its complete prefix, full odd gcd,
primitive coefficient pair, height, guaranteed precision, and residue of
its evaluation. Since each evaluation residue is nonzero, its valuation
strictly below the modulus precision is the exact valuation of the
unmaterialized integer evaluation. The full signed integer evaluation is
**not computed or retained**: its `evaluation` field is null, and the
checker rejects relabelling a residue as that evaluation. No full
original-seed certificate or exit of these three histories is reported.

The literal construction has an explicit parameter ceiling of 50000.
The modular-only parameters exceed a stronger resource limit as well:
for $k=3a+2$, the elementary bound $Z_a>2^{k-2}$ requires at least
$3a+1$ bits for the seed alone. Each selected residual seed exceeds
12 GiB before integer representation overhead; even the smallest needs
more than 120 billion bytes. Thus materializing these seeds and their
evaluations is outside this execution's scope. Their real terminal term
is retained only as the exact identity $R=Z_a+E/3^O$, with the rational
offset stored, never as an evaluated number or a vanishing endpoint.

The modular replay also rejects an incorrect parameter, a changed seed
residue, lost prefix precision, a discarded switch sign or terminal
offset, and any modular row presented as a full integer evaluation. The
control fixtures above use their correct shifts and lattice; this
base-three parameter-lifting construction is not transported to them.

## Rerun and continuation

From the repository root, with the prepared Python environment:

```sh
evidence_dir=wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cyclotomic_content/evidence/fixed_seed
uv run --no-sync python "$evidence_dir/main.py"
```

This replays all twelve assets and the rejection checks in a few seconds,
using one thread and ordinary integer arithmetic. There is no random seed
or external solver. Optimized Python is also supported. To reconstruct
proposed inputs without overwriting the retained certificate:

```sh
uv run --no-sync python "$evidence_dir/produce.py"
uv run --no-sync python "$evidence_dir/main.py" --assets-dir "$evidence_dir/output/proposed"
```

`produce.py` is discovery, and `main.py` is acceptance. The enclosing
content census's `main.py` has its own smaller scope; this entry point must
be run to check the fixed-seed result. No private file is required.

The actual-occurrence test fails to supply a residual form in the specified
range because every complete history is shorter than every candidate. The
bank test retains the endpoint and controls real variation but supplies no
primitive height saving. Lifting supplies exact finite prefixes at named
larger parameters, with modular-only evaluation coverage for the residual
words. A continuation aimed at the unresolved supplier must retain useful
precision relative to the full original-seed cost, or supply a uniform
argument without such a finite sample.
The present evidence does not decide whether either construction can do so.
Arbitrary-switch control for all parameters, coverage of other P5 boundary
families, and general H2 excursions remain unresolved.
