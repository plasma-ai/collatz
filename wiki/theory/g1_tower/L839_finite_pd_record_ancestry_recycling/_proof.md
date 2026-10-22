---
name: theory/g1_tower/L839_finite_pd_record_ancestry_recycling/_proof
desc: |
  Exact suffix-score formulas identify the two pd-floor advances;
  complete integer grids certify repeated initial origin sets,
  and a bit deletion exposes the live-wire convention's limitation.
tags: []
sources: []
created: 2026-10-20T18:53:41Z
updated: 2026-10-20T18:53:41Z
---

# theory/g1_tower/L839_finite_pd_record_ancestry_recycling/_proof

The
[[theory/g1_tower/L839_finite_pd_record_ancestry_recycling/_index|claim fixes the finite completions, transplantation, and their exact scope]].
No assertion about convergence of either completion is needed.

## The pd inventory is a statement about the whole future

For run lengths `d_i=5(a+i)`, let `t_0=0` and
`t_(i+1)=t_i+d_i+1`. The run-start absolute scores are
`A_i=3d_i-2t_i`. Their successive differences are

```text
A_(i+1)-A_i=13-10(a+i)<0.
```

Within a one-run the score decreases by five per step.
Every intervening zero is dominated by the next run start,
because its score relative to that zero is `3d_(i+1)-2>0`.
All later run-start scores are smaller than that next peak.

For a position in a nonfinal run `i` with `r` ones remaining,
comparison with the next run start therefore gives

```text
position is pd  iff  5r>=3d_(i+1)-2
                iff  r>=3(a+i+1).
```

This is a full-orbit conclusion, because
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829 puts every score beyond the completion boundary below the score at its terminal zero]].
Explicitly, with `H=3O` and `z=T^(L+H)n`, one has
`1<=z<=3^O` and for every `k>=0`,

```text
2^(3d(T^k z)-2(H+k))
  <=8(27/64)^O(27/32)^k<1.
```

Consequently every position in the last run is pd, and
time `L` is pd of depth zero.

The last pd position in a nonfinal run is

```text
p_i=t_i+2(a+i)-3,       d(T^p_i n)=3(a+i+1).
```

Between `p_i` and `p_(i+1)`, the pd positions are exactly
the initial part of run `i+1`, down to depth `3(a+i+2)`.
This proves the increasing finite-floor assertion.

| `a,N` | `L,O,M` | marked runs | `p,q` | marked depths | first later pd depth at most `d_p` |
| --- | --- | --- | --- | --- | --- |
| `3,7` | `216,210,846` | `4,5` | `105,143` | `24,27` | time `192`, depth `24` |
| `10,10` | `734,725,2909` | `7,8` | `493,581` | `54,57` | time `680`, depth `54` |

The later low-depth outlets follow from the last run's
countdown. They prevent interpreting these pairs as
minimum-depth records over the entire future.

## Complete-grid certificate of repeated ancestry

At reset `i`, the even gap is one and the next depth is
`d_(i+1)`. The forced product ones occupy positions
`1,...,d_(i+1)`. Use the live-wire convention from
[[theory/g1_tower/L838_ordered_reset_ancestry_preservation/_index|L838]], with each initial core one bit labeled by its
position and separate labels on each carrier boundary.
Only original labels are counted in `S_i` and `U_i`;
carrier labels are retained in the grid but are not
misclassified as initial resource.

The exact finite certificates are `evidence/assets/controls.json`
and the compressed JSON grids it names, `staircase_3_7.json.gz`
and `staircase_10_10.json.gz` in the same assets directory.
Each grid contains every row's complete input, addend,
incoming-carry field, output and flushed width, together
with the origin boundary IDs and reset label sets.
Compression does not omit any column. The checker
regenerates all those rows and verifies their cell equations,
then propagates labels and compares the stated sets.

The cumulative initial-origin counts through the marked
reset, including the size of that reset's own set, are:

| `a,N` | `|U_0|,...,|U_i|` | marked `i` | `|S_i|` | `max S_i` |
| --- | --- | --- | --- | --- |
| `3,7` | `11,22,23,45,45` | `4` | `45` | `74` |
| `10,10` | `16,31,38,48,81,106,151,151` | `7` | `151` | `304` |

For the first control the common set is

```text
0,2,3,4,5,7,8,10,12,14,15,19,20,23,24,25,26,27,28,29,30,31,
36,37,40,43,45,49,51,52,53,55,56,58,59,60,61,63,64,68,69,70,71,73,74.
```

The second set is retained in the JSON asset. The checker
tests set equality, not merely equality of cardinalities.
The reset at `i=4`, respectively `i=7`, is the only
maximal-run reset crossed between the corresponding marked
pd times. Its forced block is financed entirely by labels
already present in earlier forced blocks, as far as this
specific union convention records initial ancestry.

This is a finite computational part of the proof; its
coverage consists of these two explicitly specified integers.
It is not an assertion at every depth threshold.

## Live ancestry differs from arithmetic sensitivity

For the first completion, the initial core's bit 94 is one,
but label 94 is absent from `U_4`. Deleting that initial
one changes the seed from `n` to `n-2^109`, because the
initial depth is 15. Both are positive odd integers.

If two seeds differ by exactly `2^b`, then their actual
parities agree through time `b-1`. Indeed, while they
share their first `k<=b` parities, their difference at
time `k` is `2^(b-k)3^(O_k)`. It is even for `k<b`,
so induction continues, and is odd at `k=b`, so their
parities first differ there. The same argument applies
to subtraction when both seeds are positive.

Taking `b=109` proves the first difference occurs strictly
between 105 and 143. The retained checker also replays it.
Thus absence from the live forced-block sets does not
license deleting the bit while preserving the actual
schedule. Zero outputs and the normalization guards matter.
The convention's failure is not a failure of every ordered
arithmetic origin rule.

## Two consecutive advances through one bounded ancestry set

For the first completion, set `y=T^16(n)`. It is the
second run start, and is odd and prime to three. At an
odd ternary unit `z`, an inverse block
`z^-=(2^e z-1)/3` is again an odd ternary unit exactly
when `2^e z=1 mod 3` and `2^e z!=1 mod 9`.
For `e` in `2,...,7`, every unit class modulo nine has
two admissible choices. Taking the least one specifies
the inverse sequence uniquely.

Each block is positive and has exactly one initial odd
step followed by `e-1` even steps, since
`3z^-+1=2^e z` with `z` odd. Its initial odd depth
is one because `z^-+1=2*(2^(e-1)z+1)/3`, where the
quotient in parentheses is odd. These facts certify
all 539 prelude resets, including their maximality.

The exact retained exponent list has sum 1608.
The checker verifies `3^539>y`, so its final predecessor
`b` satisfies

```text
0<b<2^1608 y/3^539<2^1608.
```

It also checks the actual bitlength is 1608 and that
the full prelude ends at `y`. The same future therefore
starts at time 1608 of `b` as at time 16 of `n`.
The source's last pd times in runs one, two and three
are 21,44,72, of depths 15,18,21. Their shifted times
are 1613,1636,1664. The preceding suffix-score proof
certifies both intervening depth floors against the
whole future, as well as the shifted pd zero at 1808.

The asset `evidence/assets/post_tape_prelude.json.gz`
contains these 539 prelude resets and all five resets
between the subsequent source run starts. Use fresh
original labels for `b`'s initial core, whose 804 one
positions are retained, and preserve separate carrier
origins at all 544 boundaries.

Through reset 538 the union of original origins in
forced blocks has 687 members, with maximum 1369.
The next two forced blocks have exactly that same
set. Their cumulative counts are therefore
`687,687,687` through resets `538,539,540`.
The complete 687-member set is in `controls.json`;
the checker verifies set equality after replaying
every row. It also checks that the preceding last
new origins entered at reset 537, before time 1608.
Thus both successive advances use only earlier
forced-block origins across one bounded input cut.

This is still a finite certificate. The next reset
introduces 20 further original labels, and the final
profile later has its depth-zero pd outlet. Neither
fact is suppressed. L838's unit-transport theorem
additionally proves that all reused labels survive
these cuts and every later reset, even beyond the
retained finite grid.
