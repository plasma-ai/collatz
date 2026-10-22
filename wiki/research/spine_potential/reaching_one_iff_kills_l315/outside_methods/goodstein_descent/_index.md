---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/goodstein_descent
desc: |
  Hereditary base change lowers the ordinal at deep selected jumps,
  but countdowns defeat its local composition. A controlled natural
  completion gives ordinal rises at arbitrarily high pd depths and
  disproves every fixed linear-depth bound on a later low-pd exit.
  The unrestricted exit implication remains open.
tags: []
sources: []
created: 2026-10-20T17:10:00Z
updated: 2026-10-20T17:19:04Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/goodstein_descent

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/goodstein_descent/evidence/_index|evidence/]]: Exact hereditary base changes, actual pd jumps, terminating
composition failure, and natural delayed-exit witnesses with a
proved infinite-future score bound.

***

## Consumer and operation

The consumer is step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K sketch]]:
exclude a positive natural H1 seed while retaining its entire
future pd-depth condition. The tested operation is hereditary
base change on the literal integer `n+1`. It supplies a strict
comparison at a single selected jump, but not a rank along
the whole H1 tail.

For integers `2<=B<C`, let `G_(B,C)(X)` replace every occurrence
of `B` by `C` in the hereditary base-B expansion of `X`.
Let `Phi_B(X)` instead replace every base by `omega`, obtaining
a Cantor-normal-form ordinal below `epsilon_0`.

Fernández-Duque and Weiermann, *A walk with Goodstein*,
[arXiv:2004.09110v2](https://arxiv.org/abs/2004.09110v2),
Theorems 5.6 and 6.1, prove maximality of hereditary exponential
normal form under base change, including expressions with addition
and multiplication. Lemma 5.8 preserves normal form, and
Lemma 7.15 gives strict ordinal monotonicity. These yield the
particular source interface used here:

```text
Y < G_(B,C)(X)  =>  Phi_C(Y) < Phi_B(X).                 (G)
```

Normal-form preservation identifies
`Phi_C(G_(B,C)(X))=Phi_B(X)`; strict order in base `C` then
gives (G). The paper's Theorem 8.3 concerns its specified Goodstein
walks. No theorem identifies the Collatz transitions below with
those walks. Its mixed-base exclusion also prevents importing a
termination claim for an unspecified alternative encoding.

The source statements and relevant proofs in Sections 5.3, 6 and
7.3 were inspected; printed pages 9, 10 and 14 were compared with
the PDF. This is a source application, not an independent
verification of the whole paper. The arithmetic comparisons below
are recorded by Plasma AI.

## A deep jump does lower the ordinal

Use `d(n)=v_2(n+1)` and
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|L825's finite score maximum]]:

```text
tau(n) = first maximizer of 3d(T^k n)-2k over k>=0,
F(n) = T^(1+tau(Tn))(n).
```

The bound
`2^(3d(T^k n)-2k)<=(n+1)^3(27/32)^k` makes this an exact
finite operation on positive natural seeds.

Let `d=d(n)>=15`, `y=F(n)`, `h=1+tau(Tn)>1`,
`e=d(y)`, and `a=e-d`. Since the first maximizer after `Tn`
is not at time zero, its score is strictly larger than that of
`Tn`. Hence

```text
3e-2(h-1)>3(d-1),       2h<=3a+4.                       (1)
```

The scores strictly decrease along the first `d` odd steps.
The even state at time `d` also cannot maximize after `Tn`.
Thus `h>=d+1` and `a>=ceil((2d-2)/3)>=10`.
Both branches satisfy the positive-carrier height inequality, so

```text
(y+1)/(n+1) <= (3/2)^h
            <= (3/2)^((3a+4)/2) < 2^a.                (2)
```

The last inequality is `3^(3a+4)<2^(5a+4)`: it holds at
`a=10`, and its ratio decreases by `27/32` at each increment.
Set `B=2^d`, `C=2^e`. The constant digit of `n+1` in base
`B` is zero. Each nonzero term has exponent at least one, so
hereditary base change multiplies its value by at least `C/B`.
Therefore

```text
y+1 < (C/B)(n+1) <= G_(B,C)(n+1),
Phi_C(y+1) < Phi_B(n+1).                                (3)
```

This holds for the stated jumps without H1. Its numerical core
is decrease of the odd part of `n+1`. At `h=1`, however,
the exact transition is `d -> d-1, m -> 3m`, where
`n+1=2^d m`. The base decreases, and (G) does not apply.

The actual terminating seed `350660031` displays the composition
failure. Its pd times through time 10 are `0,7,8,9,10`, with
depths `6,10,9,8,7`. The jump lowers the ordinal, but the three
countdowns raise it above its initial value:

```text
G_(64,128)(350660032)=5488937856
                   < T^10(350660031)+1=6740274816.
```

Its complete 203-step word to 1 and the subsequent `(10)` tail
are retained in the evidence. It fails H1.

## The attempted nonlocal repair

Write `Phi(n)=Phi_(2^d(n))(n+1)` when `d(n)>=1`.
The proposed exit implication is:

> If `p<q` are pd times of a positive natural orbit,
> `d_p=d>=32`, `d_q=e>d`, every pd time `p<k<=q`
> has depth at least `e`, and `Phi(n_q)>=Phi(n_p)`,
> then there is a pd time `r>q` with `d_r<=d`.

This is unproved. Its conclusion is an existential assertion
about the whole future; an arbitrarily long checked prefix
does not establish it.

The implication would be sufficient for G1-K. Assuming H1 and
EZ, the recorded tier-0 (S)-consolidation gives a natural seed.
Zero fails H1. L825 supplies unbounded pd times on a positive
natural orbit. On a tail with all pd depths at least 32, take
the last occurrence `p_0` of the minimum depth; then take the
last occurrence `p_1` of the minimum depth after `p_0`, and
continue. The minima exist because the depths are natural
numbers, and their last occurrences exist by H1.

The depths strictly increase. After `p_i`, all pd depths are
at least `d_(p_(i+1))>d_(p_i)`. The low-depth conclusion
of the exit implication is therefore forbidden, forcing
`Phi(n_(p_(i+1)))<Phi(n_(p_i))` for every `i`. Ordinal
well-foundedness gives a contradiction. Export to L527 still
uses the distinct (T) per-rung direction and the disclosed
L601/L687 tape interface. This conditional argument neither
proves L714 nor removes the `{0,1}` collision.

The attempted arithmetic mechanism was to make the countdown
debt force an exit within `C_0 d` steps after `q`, for one
fixed constant `C_0`. Such a bound would imply the exit
statement and would give a finite integer object to check.
The construction below disproves this mechanism for every
`C_0`, including above every starting-depth threshold.
No bound depending on the seed's full hereditary expansion
has been established.

## Controlled completion and an arbitrarily delayed exit

[[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829 supplies a positive natural completion with an exact initial pd inventory]].
For any prefix `v` starting with one and containing `O>=3`
ones, let `L=|v|`, append `H=3O` zeros, put `M=L+H`, and set

```text
n = [-C(v) (3^O)^(-1)]_(2^M).
```

Every branch is actual, `1<=T^M(n)<=3^O`, and for all `k>=0`

```text
2^(3d(T^(M+k)n)-2(H+k))
   <= 8 (27/64)^O (27/32)^k < 1.                       (4)
```

Thus time `L` is pd of depth zero. Every pd decision through
`L` is exactly the finite suffix-score decision in `v` followed
by a zero. This is the infinite hypothesis bounding the
following finite diagnostic. No termination premise is used.

For any integer `s>=1`, define

```text
d=48s,       e=48s+1,     b=80s,       c=80s+2,
R=3s,        v=1^d 0 1^b (0 1^c)^R.
O=240s^2+134s,
L=240s^2+137s+1,
M=960s^2+539s+1.
```

Apply the completion above. Mark `p=0` and `q=b`.
Their depths are `d,e` and their absolute scores are
`144s` and `3-16s`.

The second run's initial score is `144s-2`, which is below
the score at `p` and above every score at times `1,...,d`.
The first repeated run starts at `d+b+2`; its score is
`2-16s`, exactly one below the score at `q`.
The repeated-run peaks then decrease by `2(c+1)`.
The scores inside each run decrease by five per step.
Every intervening zero is dominated by the following peak.

Consequently `p,q` are pd and no time `1,...,d` is pd.
The last pd depth in the second run and in every repeated
run except the last is

```text
ceil((3c-2)/5)=ceil((240s+4)/5)=e.
```

In the last run every position is pd, since (4) places all
later scores at or below the score of the zero at `L`.
The first pd time after `q` with depth at most `d` is therefore

```text
r=L-d=240s^2+89s+1,
r-q=240s^2+9s+1.                                      (5)
```

Every pd time strictly between `p` and `r` has depth at least
`e`. In particular the full finite-interval hypothesis of the
exit statement holds.

It remains to check that its ordinal-rise hypothesis also holds.
Put `X=n+1`, `Y=T^q(n)+1`, `B=2^d`, and `C=2^e=2B`.
The actual prefix from `p` to `q` is
`1^d 0 1^(b-e)`. Its literal positive carry gives

```text
2^b Y = 3^(b-1) X + 3^(b-e) 2^(e-1),
Y/X > 3^(b-1)/2^b.                                    (6)
```

Let `K=20s+12`. Then `M<=dK` and `K<B`.
Since `X<=2^M<=B^K`, every exponent in its base-B expansion
is at most `K`, and those exponents are smaller than `B`.
Hereditary base change therefore leaves the exponents unchanged
and multiplies each term by at most `2^K`:

```text
G_(B,2B)(X) <= 2^K X.
```

Here `b>=2K+3`. The strict inequality `9>8` implies
`3^(2b-2)>2^(3b-3)>=2^(2b+2K)`, so (6) gives

```text
Y > 2^K X >= G_(B,2B)(X),
Phi_(2B)(Y) > Phi_B(X).                                (7)
```

Equations (5) and (7) prove both failures. The ordinal can rise
above every depth threshold while every intervening pd depth
exceeds the initial depth. Moreover
`(r-q)/d=5s+3/16+1/(48s)` is unbounded. For any fixed
`C_0` and depth cutoff, some member has no low-pd exit within
`C_0 d` steps of `q`. It does have a later exit, so the
unrestricted exit implication is not refuted.

| `s` | `d` | seed bit length | `q` | first later pd depth at most `d` |
| --- | --- | --- | --- | --- |
| 1 | 48 | 1498 | 80 | 330 |
| 2 | 96 | 4917 | 160 | 1139 |
| 4 | 192 | 17517 | 320 | 4197 |

## Outcome and next mathematical requirement

The jump inequality is held at author-recorded standing.
The completion operation supplies actual integer counterexamples
to the uniform local ordinal comparison and to every fixed
linear-depth exit bound. These are decisions about the tested
construction, not exclusions of natural H1 seeds.

Source maximality also rejects making the local base-change
value larger merely by rewriting the same integer with addition,
multiplication and base exponentiation. This comparison keeps
the state `n+1` and the two bases fixed. It does not cover a
different state or notation system.

The failed step is composition through countdowns. A large
selected jump contracts the odd core, but the next countdown
multiplies it by three while lowering the base. The completion
preserves these exact integral operations and permits the resulting
ordinal debt to persist for the interval in (5). Raising a depth
cutoff or allowing a larger fixed linear coefficient cannot repair
that proof.

The whole-future floor in H1 still distinguishes the constructed
controls: they all have the later low-pd outlet (5). Their eventual
H1 status is not asserted. The unrestricted exit implication needs
an arithmetic argument connecting that whole future to the
hereditary digits of the actual seed. The source provides (G),
not that argument. No such argument, finite exit bound, or
reason that the unrestricted implication is easier than G1-K
is presently established.

The conditional ordinal chain is therefore not presented as a
completed replacement proof strategy. Retrying the same local
comparison or the fixed linear exit bound is ruled out. A
further ordinal attempt must supply a new integer-specific
composition law; a different outside operation must likewise
retain binary normalization. The merger availability gap in the
main sketch remains open as well. No G1 exclusion link has moved.

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/goodstein_descent/evidence/_index|exact evidence]]
retains the small terminating example, the displayed delayed-exit
controls, and additional three-peak boundary samples. Finite replay
does not replace the universal proofs above. All conclusions here
remain author-recorded.
