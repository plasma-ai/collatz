---
name: spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion
desc: |
  Open route on GAP A.  The exact regime is a valuation-rigid
  deterministic tail in the u-coordinate, its eventually periodic
  subclass is excluded at every period by an odd-denominator affine
  return argument, and in value coordinates the corner obeys exact
  2/3-adic valuation laws that kill the even-valuation subclass with
  an exact exit time.  The adaptive aperiodic exact bulk remains the
  gap.
tags: []
sources:
  - https://doi.org/10.1080/00029890.1985.11971528
  - https://doi.org/10.4153/CJM-1996-060-x
status: open
created: 2026-07-31T00:00:00Z
updated: 2026-07-31T14:52:37Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion

[[spine_potential/L528_g2_prime_top_density_kill/routes/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/_index|evidence/]]: Two independent exact-arithmetic drivers for the route's candidate
theorems: the valuation/renewal identities, forced-letter law, series
identity and all-period census legs (main.py, two red subprocess
legs), and the corner valuation laws with the exhaustive confinement
census (corner_law.py, three red mutations).  Deterministic, stdlib
only, byte-identical JSON across runs.

***

**Route, tier 0 (author-recorded). Outcome: Partial result.** The results
below are candidate proofs awaiting adversarial audit.  They do not close GAP
A: they remove the eventually periodic exact skeleton at every period, kill
the even-valuation subclass of corner anchors with an exact exit time, and
expose the exact deterministic coordinates for the remaining aperiodic war.

## Target and mechanism

GAP A asks that every adaptive residual enemy have `EXACT_N` fail infinitely
often in the mod-8 branch criterion of
[[spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/_index|band_to_digit_transfer]](E),
including its pullback-sign qualifier.  The mechanism here is:

1. use the plus-lane shift coordinate to turn `EXACT_N` into one exact
   valuation of a rational 2-adic number;
2. observe that, once exactness begins, the valuation itself forces the next
   depth letter, so the adversary no longer chooses letters independently;
3. on a periodic forced tail, use the positive `+1` deposits to build a fixed
   affine return map.  Its denominator is odd, so continued integer
   realizability forces the orbit to be its rational fixed point.  A
   supercritical plus fixed point is negative; a subcritical pattern already
   fails the residual `NT` condition outright; and
4. in value coordinates (the realized anchor `x` and its shift `w = x−1`),
   read the whole corner through exact 2-adic/3-adic valuation transfer laws:
   the letter is a function of `v_2(w)` alone, and an even `v_2(w)` is
   expelled from the corner at an exact time.

This is pointwise algebra.  It uses no distribution, equidistribution, fixed
modulus dynamics, or reading of the mod-16 admission census as an occupation
law.

## Conventions

Work on the gap-one depth-`{1,2}` corner and use the conventions of
`band_to_digit_transfer` and
[[spine_potential/L528_g2_prime_top_density_kill/leads/parity_transfer_law/_index|parity_transfer_law]]:

```
D_{N+1} = D_N + d_N,                 H_{N+1} = H_N + 1 + d_{N+1},
C_{N+1} = 3^{d_N} C_N + 2^{H_N},     P_N = 3^{D_N},
b_N = [C_N 2^{-H_N}]_{P_N},          0 < b_N < P_N,
A_N = 3^{d_N} b_N + 1,               e_N = 1 + d_{N+1}.
```

Let `j_N` be the unique correction in `[0,2^{e_N})` for which
`A_N+j_NP_{N+1}` is divisible by `2^{e_N}`.  The branch criterion is

```
2^{e_N} b_{N+1} = A_N + j_N P_{N+1},
EXACT_N  <=>  v_2(A_N)=e_N  <=>  (j_N=0 and b_{N+1} odd).
```

The plus-lane core of
[[spine_potential/L528_g2_prime_top_density_kill/leads/shift_coordinate_constant2_kill/_index|shift_coordinate_constant2_kill]]
uses

```
u_N := -A_N/P_{N+1} in Z_2,
j_N = u_N mod 2^{e_N},
b_{N+1} = -P_{N+1}(u_N >> e_N),
u_{N+1} = (u_N >> e_N) - 3^{-D_{N+2}}.                 (U)
```

The pooled audit found the page refuted as stated only because its displayed
twin coordinate was false.  The plus-lane identities `(U)` survived; the
correct twin relation under its definitions is `u^-=-1-u`.  Nothing below
uses the false display or any twin transport of `(U)`.

## Theorem A — exact-regime rigidity and collapse of letter adaptivity

**Candidate theorem.** For every corner word and every index where the
canonical state is defined:

1. **(A1: valuation form)**

   ```
   EXACT_N  <=>  v_2(u_N)=1+d_{N+1}.
   ```

   Equivalently, the bits `0,...,e_N-1` of `u_N` vanish and bit `e_N`
   equals one.

2. **(A2: forced successor)** If exactness holds on a tail, then at every
   state on that tail

   ```
   v_2(u_{N+1}) in {2,3},
   d_{N+2} = v_2(u_{N+1}) - 1.                         (FORCE)
   ```

   The state `u_{N+1}` is already determined after the move with
   `d_{N+1}` by `(U)` and does not contain `d_{N+2}`.  Thus `(FORCE)` gives
   at most one exact continuation — and if `v_2(u_{N+1})` is outside `{2,3}`,
   exactness at `N+1` fails for *both* letters.  The adversary may choose the
   onset state, but it cannot steer an exact tail letter-by-letter.

3. **(A3: tail realization)** The following are equivalent:

   - `EXACT_N` holds for all sufficiently large `N`;
   - some suffix of the word is realized by a positive integer.

   If `K` is an onset with `EXACT_N` for every `N>=K`, the suffix realizer
   supplied by clause (E3) is exactly

   ```
   M_K = 2^{d_K} b_K - 1 > 0.                           (REAL)
   ```

   Consequently

   ```
   EXACT_N fails infinitely often
     <=> no positive integer realizes any suffix.       (TAIL-KILL)
   ```

**Proof.**

**A1.** The denominator `P_{N+1}` is odd, so
`v_2(u_N)=v_2(A_N)`.  Substitution in the branch criterion gives the first
biconditional.  Since `A_N` is nonzero, valuation exactly `e_N` is equivalent
to the stated zero block followed by a one.  This step uses the literal deposit
`A_N=3^{d_N}b_N+1`; deleting it changes the exactness classification on 70 of
the 480 canonical hops in the evidence run.

**A2.** Apply A1 at `N+1`.  Its right side is
`v_2(u_{N+1})=1+d_{N+2}`.  Since the alphabet is `{1,2}`, the valuation must
be 2 or 3 and rearrangement gives `(FORCE)`.  Formula `(U)` shows that the
quantity being valued was fixed before `d_{N+2}` was named.  This is a
pointwise determinism statement, not a closed finite-state dynamics: computing
the next `u` still consumes the full lifted state and the precision cost of PT
remains exact.

**A3.** The forward implication is exactly
`band_to_digit_transfer`(E3), applied after the exactness onset; it also gives
`(REAL)`.  Conversely, let a positive integer `m_0` realize a suffix.  Put
`R_N := m_0 + S_N`.  The realization identity
`2^{H_N} m_N = 3^{D_N} m_0 + C_N` with `S_N = C_N/3^{D_N}` gives
`R_N = (2^{H_N}/3^{D_N}) m_N`, hence `2^{H_N}/3^{D_N} = R_N/m_N` and the exact
recursion

```
S_{N+1} - S_N = 2^{H_N}(2^{g_N}-1)/3^{D_{N+1}} = R_N (2^{g_N}-1)/(m_N 3^{d_N}),
R_{N+1} = R_N (1 + (2^{g_N}-1)/(m_N 3^{d_N})).                    (E1*)
```

Since `m_N >= 1` and `d_N >= 1` the factor is at most `(2^{g_N}+2)/3`, while
`H_{N+1}-H_N = g_N + d_{N+1} >= g_N + 1`, so
`R_{N+1}/2^{H_{N+1}} <= (1/3) R_N/2^{H_N}` and therefore

```
R_N / 2^{H_N} <= m_0 · 3^{-N}.
```

So `(E1)`'s hypothesis `2^{H_N} > m_0 + S_N` holds at **every**
`N > log_3 m_0` and exactness holds from that index on.  The bound is uniform
in `(d, g)`, needs no boundedness hypothesis on `S_N`, and the constant `1/3`
is tight — the trivial cycle attains it at every hop.  Taking logical
negations on an infinite tail gives `(TAIL-KILL)`.  No fixed-onset or
bounded-horizon surrogate enters.  ∎

### Pullback-sign discharge

Clause (E3) says that `(REAL)` realizes the suffix, while realization of the
whole original word additionally requires positivity of

```
(2^{H_K} b_K - C_K)/3^{D_K}.                            (PB)
```

This route never assumes `(PB)`.  A full realization always restricts to a
positive suffix realization.  Therefore a proof of `TAIL-KILL` refutes a full
realization *a fortiori*, independently of the sign of `(PB)`.  Conversely A3
identifies GAP A's desired infinitely-many-failures statement with this
stronger suffix kill.  This is the only direction used against the residual;
the pullback qualifier is discharged rather than erased.

## Theorem B — all-period periodic exact-skeleton kill

**Candidate theorem.** No residual enemy word is both eventually exact and
eventually periodic in its depth letters.  More generally, a positive-integer
realized gap-one depth tail that is periodic with any period is itself a
periodic orbit.  For a supercritical pattern it cannot exist at all.

**Proof.** Choose an index `K` after both onsets and rotate the period so

```
pi = (p_0,...,p_{L-1}),   p_i=d_{K+i},   d_{K+L}=d_K.
```

By Theorem A, the positive tail mantissas `y_i=b_{K+i}` obey

```
y_{i+1} = (3^{p_i}y_i+1)/2^{1+p_{i+1}},                 (R)
```

with cyclic subscripts on `p`.

**B1: the pattern-fixed return.** Compose `(R)` once around the period.  If
`q_0=a_0=1`, `c_0=0`, and

```
a_{i+1}=3^{p_i}a_i,
c_{i+1}=3^{p_i}c_i+q_i,
q_{i+1}=2^{1+p_{i+1}}q_i,
```

then

```
y_{(k+1)L} = (a y_{kL}+c)/q,
a=3^Delta,   q=2^E,   Delta=sum_i p_i,   E=L+Delta,   c=c_L>0.    (AR)
```

Every summand in `c` is positive because the deposited constant in `(R)` is
`+1`.  The constant is fixed by the pattern, including its phase.

**B2: valuation drain.** The unique rational fixed point of `(AR)` is

```
y* = c/(q-a).
```

The denominator `q-a` is odd, hence `y*` lies in `Z_2`.  If `y_0 != y*`, then
for every `k>=0`

```
v_2(y_{kL}-y*) = v_2(y_0-y*) - kE.                      (VD)
```

But `y_{kL}` is an integer and `y*` has odd denominator, so the left side is
nonnegative.  The right side eventually is negative.  Thus `y_0=y*`.
The orbit returns to the same mantissa after one period, and all intermediate
states in `(R)` repeat: it is an actual cycle.  Notice that `(VD)` is an exact
rational identity; no boundedness, distribution, or limiting interchange is
used.

**B3: sign split.** Unique factorization gives `a!=q` for every nonempty
pattern.

- If `a>q` (supercritical), then `c>0` makes `y*=c/(q-a)<0`, contrary to
  `y_0>0`.  This is where the plus sign is spent.
- If `a<q` (subcritical) the word is excluded by `NT` alone, with no realizer
  and no exactness used.  `NT(n)` requires
  `T_{r,W} = {N >= 1 : 3^{O_r(N)} <= 2^{N+W}}` finite for every tail base `r`
  and width `W`
  ([[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/_index|post_floor_residual]],
  at the statement).  Take `r` at the periodic onset; after `k` periods
  `N = kE` steps carry `O_r(N) = k Delta` odd steps, and
  `3^{k Delta} <= 2^{kE} <= 2^{kE+W}` for every `k >= 1` as soon as
  `3^Delta < 2^E`.  So `T_{r,0}` is infinite and `NT` fails outright.

Consequently `NT` is what forces the pattern supercritical, and the exactness
and integrality hypotheses are spent only in the supercritical arm, where the
valuation drain forces `y_0 = y* = c/(q-a) < 0` against `y_0 = b_K > 0`.  The
theorem needs no scope restriction to supercritical patterns.

**B4: every period, including an eventual phase.** The argument depends only
on the finite block `pi` after the common onset; neither its length nor its
least period was bounded.  Therefore it excludes every eventually periodic
exact residual word, not merely the previously enumerated periods.  ∎

### GAP A/GAP B separation

The all-period conclusion uses (E3)'s positive integer realizer.  GAP A has
that realizer on an exact tail, so its entire periodic core is free
algebraically.  GAP B assumes only an all-odd canonical tail; no integer is
supplied, so its finite periodic-pattern computations
([[spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion/_index|general_orbit_cardinality_criterion]],
the all-odd class at period `<= 32`) are not superseded by this proof.  This
is ground gained for GAP A only, and it remains partial credit under the
door's bar.

## First aperiodic construction: the realizer digit display

Theorem A also gives the exact display a 2-adic irrationality instrument would
have to consume.  Re-index an exact suffix from zero and put

```
Delta_r = sum_{i<r} d_i,
E_r     = sum_{i<r} (1+d_{i+1}).
```

Iterating the realized recurrence gives, for every `n>=1`,

```
b_0 = - sum_{r=0}^{n-1} 2^{E_r}/3^{Delta_{r+1}}
      + 2^{E_n} b_n/3^{Delta_n}.                        (SER_n)
```

The final term tends to zero in `Z_2`, so

```
b_0 = -S(d),
S(d) := sum_{r>=0} 2^{E_r}/3^{Delta_{r+1}} in Z_2,
M_0 = -2^{d_0}S(d)-1.                                  (SER)
```

At the individual hop, exactness says

```
u_N = -(3^{d_N}b_N+1)/3^{D_{N+1}}
    = 2^{e_N}(-b_{N+1}/3^{D_{N+1}}),                   (DIG)
```

and the factor in parentheses is an odd 2-adic unit.  Hence the
least-significant-first digit stream in `(DIG)` begins with exactly
`0^{e_N}1`; this is precisely the zero-run dictionary of
[[g2_divergence/L568_coset_minimum_reduction/_index|L568]] applied to the
state with numerator `A_N`, and

```
d_{N+1} = (length of that zero run) - 1.
```

Finally `(SER)` is injective on exact codes once the anchor is taken one index
**past** the exactness onset.  Given `M_0`, recover `d_0 = v_2(M_0+1)` — this
step needs `b_0` odd, since `M_0 + 1 = 2^{d_0} b_0` gives
`v_2(M_0+1) = d_0 + v_2(b_0)`; oddness of `b_{N+1}` is a consequence of
`EXACT_N`, so it is available at every index one hop past the onset and not
necessarily at the onset index itself.  Then `b_0 = (M_0+1)/2^{d_0}` and
`(FORCE)` recovers every later letter.  Thus a fixed macro-code can be killed
by proving its series `S(d)` nonrational, exactly as in the moved-corner
pincer's `code -> -S` examples.  This is a display and injectivity theorem
only.  It does **not** provide the word-uniform irrationality statement
required for an adaptively chosen aperiodic residual.

## The corner valuation laws (value coordinates)

At an odd anchor `x` put `d = v_2(x+1)`, `m = (x+1)/2^d`, `w = x - 1`; `d`
shortcut-odd steps reach `3^d m - 1` and `g = v_2(3^d m - 1)` halvings reach
the next anchor.  Set

```
A := { x odd, x > 0 : v_2(x+1) in {1,2} and g(x) = 1 },
```

so **corner-confinement** is the chain condition `x_n in A` for all `n`.
These laws are stated in the orbit value `x`, not in the word: bar clause 4's
creature test asks for orbit/value data, and the twin control below fires on
an exact value identity.  Every result in this section is a candidate proof
awaiting adversarial audit, except the census and the counting law, which are
computational evidence.

**(ADM) Admission at modulus 16.** `x in A` iff `x = 1 (mod 8)` (letter
`d=1`, next anchor `(3x+1)/4`) or `x = 11 (mod 16)` (letter `d=2`, next
anchor `(9x+5)/8`).  The excluded classes are exactly `5 (mod 8)` and
`3 (mod 16)` — gap `>= 2` — and `7 (mod 8)` — depth `>= 3`.

**(LET) The letter reads one valuation.** For `x in A` the letter is `1` iff
`v_2(w) >= 3` and `2` iff `v_2(w) = 1`; `v_2(w) = 2` is exactly the excluded
class `5 (mod 8)`.  So on the corner the letter is a function of `v_2(x-1)`
alone — the value-coordinate form of `(FORCE)`, naming the continuation
rather than merely bounding it at one.

**(DROP) Exact transfer.** Letter 1: `w' = 3w/4`, so `v_2(w') = v_2(w) - 2`
and `v_3(w') = v_3(w) + 1`, both exactly.  Letter 2 (`x = 11 + 16s`):
`w' = 6(3s+2)`, so `v_2(w') = 1 + v_2(3s+2)` and `v_3(w') = 1` exactly; since
`3s+2 = (3x-1)/16` this is the closed form

```
v_2(x'-1) = v_2(3x-1) - 3        (letter 2),
```

so at a depth-2 anchor the odd-valuation invariant below survives the hop
exactly when `v_2(3x-1)` is even.

**(ODD) The odd-valuation law.** If `x in A` has `v_2(x-1)` even (hence
`>= 4`) the orbit leaves the corner after **exactly** `(v_2(x-1)-2)/2`
further steps.  Hence a corner-confined orbit has `v_2(x_n - 1)` **odd at
every** `n` (with the convention `v_2(0) = infinity` for the fixed point
`x = 1`).

*Proof.* By LET an even valuation forces letter 1, by DROP that step lowers
`v_2` by exactly 2 and preserves its parity, and letter 2 needs `v_2 = 1`
which an even chain never reaches.  The chain runs `V, V-2, …, 4` (all
`>= 3`, hence all in the admissible class `1 (mod 8)`) and arrives at
`v_2 = 2`, which ADM excludes.  ∎

**(RUN) The depth-1 run is read off `v_2`, and is `O(log x)`.** The maximal
depth-1 run out of a confined anchor `x > 1` has length exactly
`r = (v_2(x-1)-1)/2`, and `x - 1 >= 2^{2r+1}`.  At a block start
(`v_3(x-1) = 1`) the two divisibilities are coprime, giving
`2^{2r+1}·3 | (x-1)` and hence `x - 1 >= 6·4^r`, i.e.
`r <= log_4((x-1)/6)`.

**(V3) Modulus-9 letter readout.** For `n >= 1`: the letter at step `n` is
`1` iff `x_{n+1} = 1 (mod 9)` and `2` iff `x_{n+1} = 4 (mod 9)`.  After the
first depth-2 letter, `v_3(x_n - 1) = 1 + (`depth-1 run length immediately
preceding `n)`.

Proofs of ADM/LET/DROP/RUN/V3 are one-paragraph exact congruence and
valuation computations; the evidence driver re-derives every one against the
literal shortcut map (see the evidence card).

### What this makes of GAP A

GAP A has content only on eventually-exact words — a word that is not
eventually exact already fails exactness infinitely often.  By A3 with the
`(E1*)` onset, eventual exactness is exactly the existence of a
positive-integer realizer for a suffix, and on the corner that realizer's
orbit is corner-confined.  Corner-confined positive orbits split exactly into
cycles and divergent orbits (a confined orbit with finite liminf revisits a
value, hence cycles).  A confined DIVERGENT orbit's word is residual outright:
`Div` holds, `NT` by
[[g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](e),
`(F)` by [[spine_potential/L683_garcia_tal_floor/_index|L683]], and `H2_2` is
automatic on the corner (the `pd` predicate holds at every corner anchor:
at a depth-1 anchor `t = 1` lands on the halving step and `t >= 2` needs
depth `<= 1 + 2t/3`, satisfied since corner depths are `<= 2`; at a depth-2
anchor the bound is `2 + 2t/3 >= 2`).  Therefore:

> **GAP A on the corner is equivalent to: no corner-confined divergent
> positive integer exists.**  Any corner-confined `x > 1` must sustain the
> **all-odd valuation invariant**: `V_n = v_2(x_n - 1)` odd at every anchor —
> equivalently, `V_0` odd and `v_2(3x_n - 1)` even at every depth-2 anchor —
> and ODD expels every even-valuation anchor in exactly `(V-2)/2` steps.

Two scope facts, stated exactly:

- **The equivalence is to the divergent-orbit kill, not to "the only
  corner-confined positive integer is 1".** The latter additionally excludes
  nontrivial subcritical corner CYCLES — non-residual objects GAP A does not
  pose.  Theorem B's sign arm kills supercritical corner cycles; subcritical
  ones fail `NT` (hence are not residual enemies) but their nonexistence is
  the classical cycle question, excluded by the literature only for bounded
  circuit counts and by this route's census through period 10.  An instrument
  proving "only `1` is confined" would close GAP A *and* that cycle subclass;
  GAP A itself requires only the divergent case.
- **The all-odd-V invariant is necessary, not sufficient, for confinement,
  and even-V is sufficient, not necessary, for expulsion.** The corner's exit
  classes are `5 (mod 8)` (`V = 2`, even), `3 (mod 16)` and `7 (mod 8)`
  (both `V = 1`, odd): chains can and typically do die at an odd valuation
  (e.g. `x = 3` exits at once with `V = 1`).  The invariant cuts the enemy's
  state space; it does not by itself terminate chains.

Two immediate corollaries of the branch maps' fixed points, both
machine-checked: `1` has no corner predecessor but itself (letter 1 sends
`x -> 1` only for `x = 1`; letter 2's preimage of `1` is `1/3`), so a
confined orbit other than the constant orbit at `1` never reaches `1`; and no
confined positive orbit has an eventually constant code, since the letter-1
fixed point is `1` and the letter-2 fixed point is `-5 < 0` — the
constant-pattern case of Theorem B in one line, a consistency check on both.

This is an **equivalent formulation of GAP A's corner content, not a
reduction**: it is exactly as strong as the divergent-orbit corner kill.  Its
value is coordinates — the obligation is a statement about a deterministic
integer orbit, with no adversary (the letters are forced by LET), no word
statistics, and no series-rationality machinery — and the door's fences hold
automatically for anything proved in them.

### Computational evidence, and its fence

Exhaustive corner-confinement census over the 8,388,608 odd `x < 2^24`: the
maximum confinement excluding `x = 1` is **15 steps**, first at
`x = 2,860,929`, whose valuation chain `7, 5, 3, 1, 11, 9, 7, …` is odd
throughout (ODD) with a depth-1 run of `(7-1)/2 = 3` out of the first anchor
(RUN).  Least witness by length:

```
n :  0    1    2    3    4    5    6    7      8      9     10     11     12      13       14       15
x :  3    9   33   57  379  505  673  897  24171  22443  32363  69025  61355  322667  2145697  2860929
```

Exact counting law (machine-checked at every `n <= 6` for `K = 24`, measured
`+1` for the excluded `x = 1`): surviving `n` steps pins `x` to one residue
class modulo `2^{n + Delta_n + 1}` — the admission constraint at hop `j`
pulls back to modulus `(d_j + 2) + sum_{i<j}(d_i + 1)`, increasing in `j` —
one class per code, so

```
#{odd x < 2^K : corner-confined for n steps} = 2^{K-1}(3/8)^n
                                               whenever 4n <= K.
```

**This is aggregate and is fenced out of every kill step** (bar clause 2, the
`L545(d)` wall).  It is recorded because it prices the target honestly: the
corner is thin, and the thinness is aggregate — which is exactly why GAP A is
hard rather than easy.

## End-to-end chain and open gap

1. **HELD — L683 + L325(e)** (tier 1, scope exactly as stated on those
   rows).  Divergence supplies `(F)` and `NT`; hence PF-H2-minus is equivalent
   to L528 on this tier-1 ground.  This fixes the residual class and buys the
   subcritical exclusion in B3.
2. **HELD — band_to_digit_transfer (E)/(E3), parity_transfer_law, and the
   plus-lane core of shift_coordinate_constant2_kill §1** (in-area tier-0
   composition).  The pooled audit left PT's one-hop law and the plus-lane
   shift/renewal intact; the shift page's false twin display is expressly not
   consumed.  These links buy the mod-8 criterion, the positive tail realizer,
   and Theorem A's coordinate.
3. **LANDED CANDIDATE — Theorems A and B and the corner valuation laws on
   this route** (tier 0, not ledger claims).  They remove every eventually
   periodic exact residual word at all periods, kill the even-valuation
   corner subclass at an exact exit time, and reduce any surviving exact tail
   to the forced aperiodic series `(SER)` — equivalently, to a
   corner-confined divergent integer sustaining the all-odd valuation
   invariant.
4. **GAP — pointwise exclusion of the adaptive aperiodic exact bulk**
   (owner: this route).  What must exist is a theorem that no corner-confined
   divergent positive integer sustains the all-odd valuation invariant
   forever — equivalently, for every residual forced code generated by
   `(FORCE)`, the 2-adic series `(SER)` is excluded from the positive
   integers — while retaining the absolute L260/L261 addresses and paying
   every adaptive steering choice (which, on this branch, is the choice of
   the onset integer only).  It would deliver GAP A by `(TAIL-KILL)`.  The
   cheap kill test for any candidate invariant: does it distinguish two
   anchors agreeing to any fixed 2-adic precision?  If not, it is a
   fixed-precision argument and the mod-`2^k` brick applies.

The contiguous held/candidate prefix warrants only the periodic-subclass and
even-valuation-subclass kills.  The open gap carries the whole adaptive
quantifier, so this map warrants no claim about L528.

## Sign, twin, ghost, creature, and wall scoping

- **Sign site.** The `+1` enters first in `A_N=3^{d_N}b_N+1`, where it
  controls A1's valuation, and then in every recurrence `(R)`, where it makes
  `c>0`.  It is the latter strict sign that makes the supercritical fixed
  point negative.  In value coordinates the same deposit (`2^{g}-1 = 1` at
  gap one) is what makes letter 1's transfer `w' = 3w/4` additive-term-free —
  delete it and the branch becomes `w' = (3w-1)/4`, which has no valuation
  law at all.  At any branch failure, clause (E2) supplies the other required
  strict site, the margin certificate `m_0+S_N>=2^{H_N}`, now with `(E1*)`'s
  explicit onset.
- **Twin.** Replacing every deposit by `-1` gives `c<0`.  For the
  supercritical one-letter pattern `(2)`, `(a,q,c)=(9,8,-1)` and `y*=1`;
  in the `3x-1` map this is exactly `5 -> 7 -> 10 -> 5`.  Thus Theorem B does
  not transport to the twin and fails at the named sign site, as it must.
  The corner laws' twin control is sharper: ODD's *form* does transport (the
  twin's anchor form is `x = 2^d m + 1`, shift `w^- = x+1`, letter 1 again
  `3w^-/4`), and the twin's realized cycle `5 -> 7 -> 10 -> 5` **satisfies**
  it (`x = 5` has `d = 2`, `g = 1`, next anchor `5`; `v_2(x+1) = 1` odd) —
  checked by running the minus map itself.  So ODD is a necessary condition,
  never a kill: any instrument closing GAP A from ODD alone would kill a
  realized twin cycle and be false.  What separates the lanes at the
  constant-letter-2 pattern is the sign of the affine fixed point (`-5` plus,
  `+5` twin) — Theorem B's site.  If the shift coordinate is mentioned, the
  corrected relation is `u^-=-1-u`, never the refuted display on the source
  page.
- **L34 ghost.** The marked ghost transition already has
  `2*6 != 3*4+1`.  Therefore it has no exact `+1` carry, no `A_N` satisfying
  the hop law, no `(E3)` realizer, no return recurrence `(R)`, and no gap-one
  hop law for the corner transfers.  The instrument exits at this exact
  arithmetic step, before any word statistic.
- **Creature.** The `C_8^infinity` creature is subcritical.  The
  supercritical sign arm makes no claim about it; the subcritical arm consumes
  only `NT` (a residual-class condition), and every corner law consumes an
  exact integer identity on the orbit value, never a word statistic.  B2 says
  a plus-lane integer realizer would have to equal the rational fixed point;
  the creature's plus fixed point is nonintegral, while scaling the affine
  constant to its recorded cousin makes the numerator cycle integral.  The
  proof therefore consumes the literal `+1` and integer value data and does
  not falsely kill the affine cousin by word statistics.
- **Adaptive walls.** The theorems treat the eventually periodic letters and
  the even-valuation anchors.  They say nothing about the adaptive aperiodic
  bulk separated by
  [[wall/wallb/d1/L260_schedule_rigidity/_index|L260]] and
  [[wall/wallb/d1/L261_cf_ladder/_index|L261]], and no fixed-profile
  approximation is substituted for it.  The sign scope is consistent with
  [[wall/sign_datum/L146_additive_sign_datum/_index|L146]],
  [[wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]], and the
  twin-cycle data of
  [[wall/strips/L321_twin_strip_finiteness/_index|L321]].

## Fence audit

- No equidistribution, Weyl, density, averaging, or genericity step appears
  in any kill; the one aggregate fact (the counting law) is labelled and
  fenced out of every argument.
- PT's 160-row carrier is used only for its exact one-hop identity; no Markov
  closure or bounded-precision iteration is asserted.
- The mod-16 criticality census of
  [[spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
  is not used at all, so no admission-set fact is read as an occupation law.
  Its (M1) carrier is also a modulus-16 object but a different one: it
  tabulates `(d_N, D_{N+1} mod 2, b_N odd mod 16)` offspring counts on the
  all-odd *word* class, whereas ADM/LET/ODD are statements about the realized
  orbit *value* with an exit time and no offspring count.
- Repunit runs, relaxed automata, the 450/465 bounded-horizon tree, and the
  R4 capital ledger are not re-walked.  ODD is not a bounded-horizon forcing
  lemma (its exit time is unbounded over the class and every step is an exact
  identity with no horizon parameter) and not an automaton relaxation
  (nothing is relaxed; the object is a single deterministic orbit).
- The adversary is accounted pointwise: before exactness it may choose the
  canonical onset state; after exactness `(FORCE)` leaves at most one letter.
  The unresolved cost is exactly whether this unique forced path can remain
  aperiodic and residual forever.

## Verdict against the mod-2/parity-program bar

1. **Full quantifier strength: FAIL/OPEN.** The eventually periodic subclass
   is killed at all periods and the even-valuation corner subclass at an
   exact exit time.  The adaptive aperiodic class remains.
2. **Fence legality: PASS for the partial theorems.** Every kill step is
   pointwise exact algebra with growing precision; the one aggregate fact is
   labelled and fenced.
3. **`+1`, margin, ghost, twin: PASS for the partial theorems.** The sign
   sites and all controls are explicit above.
4. **Wall duties: FAIL/OPEN for the route.** The L260/L261 bulk is named and
   restated in sharper coordinates but not priced.  The creature test is
   survived at the theorems' actual scope.
5. **Runnable evidence: PASS for the candidate results.** Two exact drivers
   with red mutations, below.

Therefore this filing is ground gained and **not bar-passing**.  GAP A and
L528 remain open.

## Proposed door edits (parent's pen; proposal only)

Add to the banked-ground paragraph of the mod-2/parity-program door:

> **GAP A exact-subclass periodic kill, all periods (tier-0 candidate).**
> Eventual branch exactness supplies a positive-integer tail realizer ((E3),
> with the effective onset `N > log_3 m_0` for (E1)).  For any eventually
> periodic depth pattern the period return is `y -> (3^Delta y + c)/2^E` with
> `c > 0` from the `+1` deposits; `2^E - 3^Delta` is odd, so an integer
> iterate forces `y_0 = y* = c/(2^E - 3^Delta)`.  NT alone forces the pattern
> supercritical (a subcritical period makes the tame set infinite), and a
> supercritical `y*` is negative.  Hence no residual word is both eventually
> exact and eventually periodic, at **any** period — superseding, for the
> eventually-exact class only, the period-bounded enumeration banked at
> `general_orbit_cardinality_criterion`.  GAP A-only ground: it does not
> touch the adaptive aperiodic bulk.  See
> `routes/gap_a_mod8_branch_criterion/`.

> **GAP A corner valuation laws (tier-0 candidate).** In value coordinates
> (`w = x-1` at the odd anchor `x`), the corner admits a hop iff
> `x = 1 (mod 8)` (letter 1) or `x = 11 (mod 16)` (letter 2); the letter is a
> function of `v_2(w)` alone; letter 1 sends `w -> 3w/4` (so `v_2` drops by
> exactly 2, `v_3` rises by exactly 1) and letter 2 sends `w -> 6(3s+2)`,
> `s = (x-11)/16`, with closed form `v_2(x'-1) = v_2(3x-1) - 3`.
> Consequently an admissible anchor with `v_2(w)` **even** leaves the corner
> after exactly `(v_2(w)-2)/2` steps, so **corner-confinement forces
> `v_2(x_n - 1)` odd at every `n`**, and the maximal depth-1 run out of an
> anchor is exactly `(v_2(w)-1)/2 <= (log_2 w - 1)/2`.  Necessary condition,
> not a kill: the form transports to `3x-1` and the twin's realized cycle
> `5 -> 7 -> 10 -> 5` satisfies it.  See `routes/gap_a_mod8_branch_criterion/`.

Add to the standing bricks (never re-walked):

> **Automaton refinement in the realized anchor `x mod 2^k` is dead for the
> same reason as the `b_N` relaxation.** On the corner every code prefix of
> length `n` is realized by exactly one residue class modulo
> `2^{n + Delta_n + 1}`, so the admissible code tree is complete — every node
> has both children — and no automaton on `x mod 2^k` can bound anything.
> The exact aggregate count
> `#{odd x < 2^K corner-confined for n steps} = 2^{K-1}(3/8)^n` (`4n <= K`)
> is proved and is **aggregate**: it is fenced out of every kill step by bar
> clause 2 and yields nothing pointwise.  Witness:
> `routes/gap_a_mod8_branch_criterion/` evidence `corner_law.py`, census over
> the 8,388,608 odd `x < 2^24` with maximum confinement 15 excluding `x = 1`.

A bar-reading clarification the door may want to record: on the
eventually-exact branch of GAP A there is no adaptive adversary — by
`(FORCE)` (and its value-coordinate form, LET) the depth letters are
determined by the onset state, so the quantifier in bar clause 1 is a
quantifier over positive integers, and clause 2's "the adversary's steering
cost is accounted pointwise" is discharged by determinism rather than by
accounting.  GAP A's remaining obligation, stated exactly: **no
corner-confined divergent positive integer** — and any corner-confined
`x > 1` must sustain the all-odd valuation invariant (`V_0` odd and
`v_2(3x_n-1)` even at every depth-2 anchor).  This is an equivalent
formulation of GAP A's corner content, not a weakening, so GAP A cannot be
false while the kill holds and cannot be closed more cheaply; GAP B, by
contrast, is recorded on `band_to_digit_transfer` (E′) as **sufficient, not
claimed necessary** — the lanes carry different risk, which bears on how the
OR-race is judged.

Do not change the door status or bar.

## Evidence and reproduction

Run from the worktree root after filing:

```sh
python3 math/spine_potential/L528_g2_prime_top_density_kill/routes/\
gap_a_mod8_branch_criterion/evidence/main.py
python3 math/spine_potential/L528_g2_prime_top_density_kill/routes/\
gap_a_mod8_branch_criterion/evidence/corner_law.py --census-bits 24
```

Both drivers are deterministic, standard-library-only, exact-arithmetic, and
exit 0 exactly when every check passes and every mutation subprocess turns
red.  Expected final lines begin `GAP A EVIDENCE PASS` (480 canonical hops;
71 synthetic exact hops, of which the 40-hop leg is the trivial-cycle
control; 126 periodic patterns through period 6; 2/2 mutation legs red) and
`CORNER LAW PASS` (2,048 residues for the admission law; 2,047+1,024
valuation transfers; 682 even-valuation deaths at the predicted exit time;
census; 3/3 mutations red).  The mutation legs:

- `+1 -> -1` (deposit sign): positive fixed point `1` and twin cycle
  `5 -> 7 -> 10 -> 5`;
- dropped supercritical hypothesis (a hypothesis-necessity control, not a
  code mutation): positive fixed point `1` and plus cycle `1 -> 2 -> 1`;
- `adm_law` widened to `x = 3 (mod 16)`: refuted by the real hop at `x = 3`;
- `odd_law` asserting even valuations survive: refuted at `x = 17`;
- `onset` sharpening the `1/3` contraction to `1/4`: refuted by the trivial
  cycle, which attains `1/3` exactly.

The finite censuses corroborate the symbolic all-period proof; they are not
its warrant.

## Novelty and next pose

The affine periodic-vector core is classical, in the line of Lagarias's 1985
survey and the Bernstein-Lagarias 2-adic conjugacy.  No novelty is claimed for
that core.  The corner laws are elementary 2-adic/3-adic valuation identities
on a `{1,2}`-depth gap-one restriction of the shortcut map; no published
theorem is load-bearing and none is claimed.  The filing's contribution is
the explicit composition with the mod-8 branch criterion, the forced
`u`-coordinate, the pullback-safe suffix form, the value-coordinate laws with
their exact exit time, and the strategic GAP A/GAP B separation.

The next posed problem is chain item 4, in priority order:

1. Attack the confinement kill directly in value coordinates: show no
   corner-confined divergent integer sustains the all-odd valuation
   invariant.  The cheap kill test above applies to every candidate
   invariant.
2. Price the coupling of RUN against the Archimedean budget `p*` of
   `all_odd_archimedean_budget`(M2) in these coordinates: divergence forces
   depth-2 density `> p* - o(1)`, i.e. it forces `v_2(x_n-1) = 1` at density
   `> p*`.  A pointwise contradiction between that density of minimal
   valuations and the realizer's integrality is the first place a genuine
   kill could sit.
3. Do not spend on: automaton refinements in `x mod 2^k` (the code tree is
   complete — every prefix has a realizer class), or density arguments (the
   counting law is exact and yields nothing pointwise).

A theorem for one automatic or substitutive code is useful subclass ground
only; it cannot be promoted to the adaptive quantifier.
