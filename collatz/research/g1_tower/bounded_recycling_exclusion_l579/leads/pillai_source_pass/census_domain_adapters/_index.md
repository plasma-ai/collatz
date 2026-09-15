---
name: research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/census_domain_adapters
title: "Exact S-integer row admission and reconstruction"
desc: |
  Exact value and exponent interfaces for de Weger's six-prime inequality
  and ordered-prime signed equation, with reversible representations,
  named hypothesis failures, and a bounded synthetic adapter check.
tags: []
sources: []
created: 2026-09-15T01:00:00Z
updated: 2026-09-15T01:41:42Z
---

# Exact S-integer row admission and reconstruction

[[research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/_index|..]]

[[research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/census_domain_adapters/evidence/_index|evidence/]]: Exact integer row adapters and a reproducible 8437-case synthetic check;
no source theorem, published census or Collatz bridge is verified.

***

The [checker](evidence/main.py) admits individual finite rows to the literal
domains recorded in the
[[library/de_weger_1989_algorithms_diophantine_equations/sunit_census_statement_interfaces|de Weger statement account]].
That account supplies the hypotheses and distinguishes numerical bounds,
census assertions, and printed-table scope. Its
[[library/de_weger_1989_algorithms_diophantine_equations/_index|source card records the reading limitations]].
The adjacent [citation](../_index.md) is the literature consumer; future callers
can use these interfaces to check their own proposed rows before citing either
domain. No correspondence between a Collatz construction and these rows is
established here.

**Standing.** The adapters, reconstruction arguments, and finite checks are
author-recorded. The two arithmetic routes are separately implemented author
checks, not an independent examination. Their success establishes agreement on
the declared synthetic inputs. It verifies no source theorem, global reduction,
published count, or printed table. No source table rows are inputs to this code.

## Six-prime positive pairs: Theorem 5.5

Fix the ordered prime list $P=(2,3,5,7,11,13)$ and

$$
S_6=\left\{\prod_{i=1}^6 P_i^{a_i}:a_i\in\mathbb N_0\right\}.
$$

The admitted objects are the ordered integer pairs $(x,y)$ satisfying

$$
x,y\in S_6,\qquad \gcd(x,y)=1,\qquad 0<x-y<\sqrt y.
$$

In particular, $S_6$ contains 1. For $y>0$ and integer $d=x-y$, the gap
condition is exactly $d>0$ and $d^2<y$. The value route uses this squared
test; the coordinate route uses $d>0$ and
$|d|\le\lfloor\sqrt{y-1}\rfloor$, evaluated by integer square root.
Neither uses floating-point arithmetic.

The value representation is `(x,y)`. The nonnegative exponent representation
is `(a,b)`, with six coordinates each and

$$
x=\prod_i P_i^{a_i},\qquad y=\prod_i P_i^{b_i}.
$$

Repeated division by the six primes recovers these exponents and a residual
factor. Residual 1 on both sides is necessary for membership in $S_6$.
Unique factorization makes this conversion reversible. In coordinates,
coprimality is equivalent to $\min(a_i,b_i)=0$ for every $i$.

For coprime pairs only, a third representation is
$e_i=\operatorname{ord}_{P_i}(x/y)=a_i-b_i$. Its inverse is

$$
x=\prod_i P_i^{\max(e_i,0)},\qquad
y=\prod_i P_i^{\max(-e_i,0)}.
$$

The positive and negative parts recover $(a,b)$ because their supports are
disjoint. Conversely, any integer vector $e$ constructs a coprime positive
pair with those signed valuations; the gap and ordering still need checking.
For a noncoprime pair, the signed ratio would forget the common factor. Such
a row is rejected, and its `signed_exponents` output is `null`. The adapter
does not divide by a gcd or exchange $x$ and $y$.

The source's size is

$$
X=\max_i\operatorname{ord}_{P_i}(xy)=\max_i(a_i+b_i).
$$

For coprime pairs this also equals $\max_i|e_i|$. It is a maximum prime
exponent, not a logarithmic height, a bound on $x$ or $y$, or an exponent sum.
The output preserves both the product valuations and $X$.

### Box annotations

The checker separately classifies the six product valuations against the
following componentwise bounds. For coprime pairs they are also bounds on
$|e_i|$, in the fixed prime order.

| Annotation | Bounds | Source-reported role |
| --- | --- | --- |
| `presentation` | `(19,12,8,7,5,5)` | The smaller box containing 571 of the source's 605 solutions; Table III prints the remaining 34. |
| `reduced` | `(42,27,18,15,12,11)` | The necessary search box (5.17) asserted within the source's reduction. |

These booleans are coordinate classifications, including for rejected pairs
whose positive six-prime values are still representable. They are never
acceptance conditions and are not a verified reduction. For example, a pair
with $y=1$ can lie inside a box while failing the strict gap. No enumeration
of either source box is performed.

## Signed prime-role tuples: Theorem 6.2

The exponent row is `(p,p0,p1,x0,x1,u,w,sign)`, subject to

$$
(p,p_0,p_1)\in\{(2,3,5),(3,2,5),(5,2,3)\},\qquad
x_0,x_1,u\in\mathbb N_0,
$$

$$
x=p_0^{x_0},\qquad y=p_1^{x_1},\qquad z=p^u,\qquad
x\pm y=wz,
$$

$$
w\in\mathbb Z,\qquad |w|\le10^6,\qquad p\nmid w.
$$

`sign` is exactly `"+"` or `"-"` and refers to the sign before $y$. The sign
of $w$ is independent input. The domain imposes neither $x>y$ nor $w>0$.
The condition $p\nmid w$ excludes zero and still applies when $u=0$;
$\gcd(w,p^u)=1$ is not a substitute at that endpoint.

The corresponding value row is `(p,p0,p1,x,y,z,w,sign)`. Repeated division
must recognize three pure prime powers in their given roles. The value 1
recovers exponent zero for its specified prime; it does not erase the prime
role. The recovered exponents, ordered prime roles, $w$, and `sign` reproduce
the original row. Conversely, raising the three fixed primes to nonnegative
exponents gives the value row, with all those fields retained. These maps are
reversible on representable rows even before the equation is tested.

The value route tests $x\pm y=wz$ by multiplication. The exponent route
constructs the powers and uses the exact quotient and remainder on division
of $x\pm y$ by $p^u$: the remainder must vanish and the quotient must equal
the supplied signed $w$. Both routes check $p\nmid w$ separately. Negative
numerators and negative quotients are handled by integer arithmetic without
absolute-value normalization.

### Printed-panel scope and unknown count normalization

The `u_ge_3` annotation identifies the exponent range for which the source
asserts Table I completeness. For an admitted row, `true` means the row lies
in that stated table domain. It does not mean its printed membership was
checked. For a rejected row, this is only a numerical annotation.

For $u\le2$, the source gives the separate $(x_0,x_1)$ bounds `(14,9)` for
$p=2$, `(23,10)` for $p=3$, and `(25,15)` for $p=5$.
`low_u_exponent_box` classifies those bounds; it is `null` for $u\ge3$.
These bounds do not become extra admission hypotheses or verified reductions.

The source reports totals 291, 412, and 570, respectively, including the
small-$u$ cases. This adapter implements literal rows and does not infer a
quotient by exchanging primes, ordering values, changing equation signs, or
replacing $w$ by $|w|$. It neither deduplicates rows nor equates its synthetic
admission counts with those source totals. Any intended count normalization
needs its own justification; census completeness remains `unknown`.

## Executable interface and resource limits

`admit(row)` accepts one Python dictionary. The command-line `--admit` mode
accepts the same object as JSON on standard input. Required fields are exact:

| `kind` | Additional fields |
| --- | --- |
| `pair_values` | `x`, `y` |
| `pair_exponents` | `a`, `b`: six nonnegative integer coordinates each |
| `pair_signed` | `e`: six signed integer coordinates |
| `role_values` | `p`, `p0`, `p1`, `x`, `y`, `z`, `w`, `sign` |
| `role_exponents` | `p`, `p0`, `p1`, `x0`, `x1`, `u`, `w`, `sign` |

Scalars and coordinates must be integers, excluding Python/JSON booleans.
JSON arrays, or Python lists/tuples, carry the vectors. Missing fields, extra
fields such as a proposed `normalize` option, duplicate JSON keys, and unknown
representations are refused. Strings are not converted to integers. Negative
coordinates in a nonnegative representation fail that domain hypothesis.

The implementation envelope is at most 4096 bits per input integer and
reconstructed value, and at most 1024 per nonnegative prime exponent (or in
absolute value per signed coordinate). These are computational limits, not
source hypotheses. The exponent cap bounds power construction before the
reconstructed-value limit is tested. The single-object JSON transport is
limited to 65536 bytes; a malformed or oversized JSON document is an input
error. The checker needs no auxiliary input files, caches, external packages,
or network resources, and it writes only standard output.

Every result separates the following:

- `admitted`: all hypotheses of that literal row interface passed.
- `rejected`: at least one evaluated mathematical hypothesis failed.
- `invalid_input`: the representation or transport is malformed.
- `not_checked`: the arithmetic envelope was exceeded; this is not rejection
  of the mathematical row.

`predicates` records the tests actually evaluated, and `failed_hypotheses`
names their false entries. A prerequisite failure can prevent later tests;
this is not promised to be an exhaustive failure inventory. `input_errors`
and `resource_limits` describe their separate failures. `data` contains
recoverable coordinates, values, and annotations when available. Role data
retains every prime-role, multiplier, and sign field.

All row results carry `census_completeness: "unknown"`,
`source_theorem_verification: "not_performed"`, and
`collatz_bridge: "not_established"`. Row mode exits 0 for admission, 1 for a
failed hypothesis, and 2 for malformed or unchecked input. Its successful
exit certifies only that row's checked hypotheses.

## Rerun and exact finite coverage

Run from the repository root with Python 3.10 or later; no installation is
needed for this stdlib-only driver:

```sh
python3 -B collatz/research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/census_domain_adapters/evidence/main.py
```

The default run checks **8437 declared synthetic cases**, with a hard ceiling
of 10000. It normally finishes within seconds. There is no reduced `--quick`
mode. Each case may check several predicates or both representations of the
same row; these counts describe test cases, not distinct solutions.

| Family | Cases | Fixed inputs and checked distinction |
| --- | --- | --- |
| Coordinate catalogue | 576 | All $a$ in `0..5 × 0..3 × 0..2 × 0..1 × 0..1 × 0..1`, with $b=0$; repeated-multiplication construction versus factorization and power construction. |
| Positive value grid | 1600 | Every `(x,y)` in `1..40 × 1..40`; compare admission with the independently constructed coordinate catalogue, including coprime signed round trips beyond binary exponents. |
| Binary coordinate pairs | 4096 | Every $(a,b)$ in $\{0,1\}^6\times\{0,1\}^6$; direct versus coordinate hypotheses, product-exponent size, and reversible signed coordinates when coprime. |
| Role grid | 1920 | Three ordered prime roles; `x0,x1,u` each `0..3`; `w` in `{-3,-1,0,1,3}`; both equation signs. |
| Derived multipliers | 150 | Three roles, `x0,x1` each `0..4`, both signs; strip powers of $p$ from the signed numerator to construct $u,w$, retaining the three zero differences as rejected controls. |
| Explicit controls | 43 | The literal `controls()` fixtures: ordering, scaling, unsupported support, zero, negatives, types, exponent and value cap endpoints, both signs, signed $w$, prime-role defects, and multiplier endpoints. |
| Six-prime box endpoints | 24 | Each coordinate at and one above each of the two source box bounds, with all other coordinates zero and $y=1$. |
| Small-$u$ box endpoints | 24 | Each role and exponent at and one above its small-$u$ bound, tested at both $u=2$ and $u=3$. |
| JSON controls | 4 | Duplicate keys, malformed JSON, transport byte cap, and one valid row through the parser. |

The catalogue contains every six-prime integer at most 40: the first omitted
single-prime powers are $2^6,3^4,5^3,7^2,11^2,13^2$, each greater than 40.
Thus the value grid's membership comparison does not reuse the division-based
membership predicate. In the pair routes, gcd versus disjoint supports and
squared gap versus integer square root provide further independent arithmetic
checks. In the role routes, division-based pure-power recognition and the
integer equation are compared with power construction and signed
quotient/remainder. Round trips retain ordering, both signs, zero exponents,
and prime roles. Literal endpoint controls prevent agreement alone from
concealing the weakened $u=0$ multiplier condition or a non-strict gap test.

All fixtures and generating ranges are retained in `main.py`. Coverage counts
are enforced, empty admission families fail, and failures use explicit
exceptions rather than optimization-removable assertions. The only passing
default verdict is `DOMAIN-ONLY PASS`; an incomplete or failed run supplies no
exhaustion conclusion. Replaying the fixed cases does not exhaust either
theorem domain. No source bounds, tables, lattice reductions, or Collatz
searches are executed.

For a single signed row, this command checks $3-5=(-1)2^1$:

```sh
python3 -B collatz/research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/census_domain_adapters/evidence/main.py --admit <<'JSON'
{"kind":"role_exponents","p":2,"p0":3,"p1":5,"x0":1,"x1":1,"u":1,"w":-1,"sign":"-"}
JSON
```

Changing to `x0=x1=u=0`, `w=2`, and `sign="+"` makes the equation true
while failing `p_unit_multiplier`. This is an explicit negative control for
confusing the source condition with coprimality against $p^0=1$.

## Remaining source obligations

The source accounts leave the original six-prime $C_2$ example and Theorem
5.2(a) unread because printed pages 104–105 are missing. The readable starting
bound $X<X_0=1.35\cdot10^{36}$ is not a direct check of the literal
$C_2<X_0$ display. Theorem 6.1's printed `U/6*t` grouping and imported constant
definitions remain unresolved here. Its numerical examples are quotations,
not implementations. The published censuses and reductions remain unverified.
None of these gaps is filled by finite adapter agreement. The next useful use
is admission of an explicitly supplied finite row, with any wider count
normalization or Collatz-domain bridge justified separately.
