---
name: theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/polynomial_boundary
desc: "Exact counterexample and interpretation boundary for the polynomial-growth consequence."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/polynomial_boundary

The last paragraph of the frozen L823 proof says that polynomially growing
run starts have every fixed-J ratio tending to one and survive the
rational necessary condition. The extraction supplies no definition of
“polynomially growing.” This distinction is consequential:

| Meaning of polynomial growth | Finding |
| --- | --- |
| An upper polynomial bound, or even two-sided comparability r_k=Θ(k^p) | **refuted-as-stated** by the schedule below. |
| An actual polynomial in k with positive leading coefficient, or the explicit asymptotic r_k∼Ck^p, C>0 | **refutation-failed**; the ratio assertion follows directly. |

The stronger interpretation cannot be silently inferred from the weaker
one. This examination therefore withholds an unqualified favorable
whole-consequence verdict for that sentence. It does not refute the
displayed finite-cluster theorem, the transcendence sufficient condition,
or any of the named positive applications.

## Exact positive run/gap witness

Set r_0=0. For k≥1 let m be the unique nonnegative integer such that
2^m≤k<2^(m+1), and put

```text
r_k = 2k+4^m,       d_j=1,       g_j=r_(j+1)-r_j-1.
```

These formulas define the full infinite word with no search or limiting
numerical input.

Between powers of two, successive starts differ by 2. At a power-of-two
jump they differ by 2+3·4^(m-1); the initial difference is r_1-r_0=3.
Thus every run length is 1 and every gap is a positive integer. All
literal hypotheses for L823 hold.

For 2^m≤k<2^(m+1),

```text
k²/4 < 4^m ≤ k²,
k²/4+2k < r_k ≤ k²+2k.
```

The starts therefore have two-sided quadratic growth, not merely an upper
polynomial bound. Nevertheless,

```text
r_(2^m)/r_(2^m-1)
 = (2^(m+1)+4^m)/(2^(m+1)-2+4^(m-1)) → 4.
```

For each fixed J≥1, a sufficiently late interval of J indices crosses at
most one power-of-two boundary. If it crosses none, the numerator differs
from the denominator by 2J and the ratio tends to one. If it crosses a
boundary, its two 4^m terms differ by a factor four, while the linear
terms are negligible. Such crossings occur infinitely often. Therefore

```text
liminf_k r_(k+J)/r_k = 1,
limsup_k r_(k+J)/r_k = 4,       for every fixed J≥1.
```

These polynomially comparable starts do not survive the rational
necessary condition: 4>log_2(3). The already examined core theorem
instead excludes rationality for this word. The supremum over J of these
limsups is 4, so this witness alone does not meet the theorem's sufficient
condition for transcendence. It attacks the description of the complement,
not the theorem itself, and asserts no DIV*/TENDING membership.

## Stronger reading and verdict boundary

If the sentence explicitly assumes r_k∼Ck^p, then for every fixed J,

```text
r_(k+J)/r_k
 = [r_(k+J)/(C(k+J)^p)] (1+J/k)^p [Ck^p/r_k] → 1.
```

This is a proof under the stronger hypothesis. It is not a repair made
to the frozen text or permission to choose its meaning after observing
the counterexample.

The supplied wording leaves which class was intended unresolved. The
exact adverse finding is **refuted-as-stated** under polynomial
boundedness/comparability. For the unqualified whole consequence bundle
the report records **proof defective; statement unresolved**, with this
precise scope boundary, rather than pretending either that the main
theorem fell or that the broad polynomial sentence was verified. A distinct
grader can assess the two readings against the frozen record; no reply
or new source was required before delivery.
