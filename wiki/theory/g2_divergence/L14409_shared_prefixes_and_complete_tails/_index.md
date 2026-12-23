---
name: theory/g2_divergence/L14409_shared_prefixes_and_complete_tails
desc: |
  For two fixed parity heads, count exponents M allowing smaller
  visitors at multiples of 3^M. Under escape many exponents
  permit a growing shared prefix at bounded odd excess. Complete
  agreement has strictly smaller order even at logarithmic excess.
  The starts can vary.
tags: []
sources: []
id: L14409
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers, with J_t the
  odd count in the first t departures. Take heads A=111101110001,
  B=111101101001. For integer M>=1 and each head a separately
  choose a finite concatenation w of 1, 110 and 111010, possibly
  empty. Choose positive integers n,z with 3^M dividing n, z<n,
  first t=12+length(w) departure bits of n equal to aw and
  T^s z=T^t n for some integer s>=0. For B exclude exactly the
  pair (z,s)=((729n+489)/1024,t-10). Charge g=J_s(z)-J_t(n)-M.
  Take N=q^2 as convergent denominators q of log_2 3 tend to
  infinity, beta=81/64, k=floor((log_beta N)/40). Count integers
  M in [N,2N) admitting choices on both sides, once each.
  With identical entire tails w and both charges at most
  (log_(3/2) N)/80 the count is O(N^0.9742).
  With the first 6k tail bits shared and separate completions
  allowed, both charges at most a fixed G>=1 give count
  O_G(N^(39/40)). If some positive integer escapes to infinity
  then for some fixed integer G>=1 the latter count is
  Theta(N^(39/40)), even requiring at least (9/10)(6/5)^k
  distinct shared prefixes of length 6k at each counted M.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L6000, L14403]
created: 2026-12-23T03:03:38Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14409_shared_prefixes_and_complete_tails

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/_proof|_proof]]: Invert the two heads, project each smaller visitor onto an
integer orbit and count the resulting phases on a translated
grid. Twelve odd returns and a shift of nineteen steps let
one escaping orbit supply many shared prefixes.

[[theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/evidence/_index|evidence/]]: Invert both heads at 76 initial offsets each. Check the only
crossing, the two block maps and the branching constants.

***

**If a positive integer escapes, two prescribed heads often
admit many shared prefixes with separate completions. At almost
all those exponents, no complete common tail works even with a
larger budget of odd steps.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Let $J_t$
count odd departures through $t$ steps. Set
$$
              A=111101110001,\qquad B=111101101001.
$$
At an integer $M\ge1$, choose independently for each head
$a\in\{A,B\}$ a finite tail $w$ built from $1,110,111010$.
The empty tail is allowed. The rule starts afresh after the
twelve head bits. Choose a positive integer $n$ divisible by
$3^M$ whose first $t=12+|w|$ departure bits form $aw$.
A visitor is an integer pair $(z,s)$ with
$$
              0<z<n,\qquad s\ge0,\qquad T^s z=T^t n .
$$
On B remove just $((729n+489)/1024,t-10)$. Define the excess
$g=J_s(z)-J_t(n)-M$ for each remaining visitor.

Let $q$ tend to infinity through convergent denominators of
$\theta=\log_2 3$. Put
$$
             N=q^2,\qquad \beta=81/64,\qquad
             k=\lfloor(\log_\beta N)/40\rfloor .
$$
Count each integer $M\in[N,2N)$ once if choices on both sides
meet the indicated conditions.

1. With identical entire tails and both excesses at most
   $(\log_{3/2} N)/80$, the count is $O(N^{0.9742})$.
2. With at least $6k$ bits on each tail, the same first $6k$
   bits and both excesses at most a fixed $G\ge1$, the count
   is $O_G(N^{39/40})$. If any positive integer escapes to
   infinity, some fixed integer $G$ gives order $N^{39/40}$.
   The order persists if each counted $M$ must admit at least
   $(9/10)(6/5)^k$ distinct shared prefixes of that length.

## What it says

The full tail in (1) may be chosen from scratch, even shorter
than the prefix in (2). Since $0.9742<39/40$, under the escape
hypothesis the fraction of successful exponents in (2) that
also pass (1) tends to zero. The two reference starts, smaller
visitors and visitor times may differ even under full agreement.
Only the original parity tails are compared.

## What it does not give

The multiplicity of prefixes at one exponent does not multiply
the number of exponents. The construction uses the same two
cuts for many prefixes and varies the positive lifts. There is
no conclusion for a prescribed start, no visitor deadline, and
no exclusion of escape or additional cycles.

## What was on file and what is new

[[theory/models_computation/source_elimination/L5518_constructive_affine_corridors/_index|L5518]]
constructs mergers with free reference words.
[[theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/_index|L6039]]
controls a denser family with a ternary coordinate separate
from the forward binary word.
[[theory/g2_divergence/L14042_ternary_displacements_at_short_clocks/_index|L14042]]
detects escape by a minimum at zero ternary displacement.
[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_index|L14217]]
permits any suffix after suitable padding while excluding
smaller visitors. Here the two heads are fixed. Their unequal
offsets restrict the phases for which a single tail works.
Two cuts twelve odd returns apart yield the matching order
for agreement up to a growing prefix.

**The search behind "new".** The comparison used the claim
ledger, selected theory and research pages and library searches
on 2026-12-23 for the two head strings, “shared tail”, “common
tail”, “bounded odd excess”, “smaller visitor” and “constrained
affine merger”. It concerns the corpus only.

## Standing

Proved at tier 0. The argument comes from working notes on
paired visitors. Separate Astra readers checked the
inverse cuts, the count over exponents and the construction
before this writeup. No independence from the writers of those
notes is assumed. The [proof](_proof.md) derives both rates
and the multiplicity with a fresh finite check of the heads.
No formal or independent verification record is filed.

**Dependency roles.**
[[theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/_index|L14403]]
at tier 0 supplies the aligned suffix inequalities from its
proof §1 and the constrained affine merger from §3. The
inequalities enter both upper bounds. The merger finishes
each separately chosen tail in the lower bound.
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
at tier 0 bounds the log correction on distinct positive
prefixes, giving the finite limit used to place the two cuts
in that lower bound.

## How to verify

Check the two stages of inversion, the sign in (4) and the
count of small projected states even on a periodic orbit.
For the lower bound check the clock shift $19-p$, the quadratic
weight in (10) and the positive lifts. From the repository
root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/evidence/main.py
~~~

The [[theory/g2_divergence/L14409_shared_prefixes_and_complete_tails/evidence/_index|finite check]]
covers the inverse trees, block maps and constants. The second
command checks the
[[theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/evidence/_index|merger tables of L14403]]
used after each branch reaches exponent at least 26 with
centered offset in $[1/8,5/4)$.

## Roadmap

A reason that an escape forces complete agreement within the
budget of (1) on a positive proportion of the same exponents
in (2) would exclude escape. No such implication is known here.
