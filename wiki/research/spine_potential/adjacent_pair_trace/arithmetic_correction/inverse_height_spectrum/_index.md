---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum
desc: Exact positive-source height and inverse spectra expose a moving-endpoint gain still needed to exclude divergence, with scoped failures of three proposed suppliers.
tags: []
sources: []
created: 2026-10-26T10:05:00Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/branch_selection|branch_selection]]: Exact backward budget, all-length finite failures of one- and two-branch selection, fixed-modulus obstruction, and the remaining adaptive source-conditioned gain.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/_index|code_bridges/]]: Unit-domain completion, exact center bridges, adaptive mean counterexamples and a complete capped hard family isolate the remaining fixed-source gain.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/evidence/_index|evidence/]]: Exact recomputation of Bellman layers, finite source minima, inverse spectra, full conductor lifts and positive approximation witnesses.

***

The target is convergence of every positive integer under the shortcut
3x+1 map. This attempt addresses absence of divergent orbits and retains
nontrivial cycle exclusion as a separate gap. The exact reformulations
below do not weaken the no-divergence problem. Their proposed instrument
is a full-conductor comparison of positive predecessor words, with a
bounded physical source. The identities and scoped obstructions are
author-recorded; no independent review or solved pillar is claimed.

## Complete conditional argument

Write T(n)=n/2 at even n and (3n+1)/2 at odd n. A positive orbit either
tends to infinity or eventually enters a cycle: failure to tend to
infinity repeats a value in a finite interval. Thus the full conjecture
would follow from the following two steps.

1. [GAP C] Exclude every positive cycle except 1,2.
2. [GAP S] Exclude a divergent source of minimum normalized completion by
   constructing a strictly improving positive predecessor word at some
   actual endpoint.

The second step has a precise consumer. For a divergent source n put
A_t=3^O_t/2^t, where O_t counts odd inputs before t. The finite reciprocal
bound
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
gives a finite completion

```text
L(n)=lim_t T^t(n)/A_t
    =n product_(odd inputs x) (1+1/(3x))>n.
```

If divergent sources exist, L(n)>n makes their minimum L_* attained
among a finite set of ordinary positive sources. For an attaining n_*,
write y_t=T^t(n_*). A word v of length s and odd count p has

```text
F_v(m)=(3^p*m+C_v)/2^s,
c(v)=2^s/3^p,
m_v(y)=(2^s*y-C_v)/3^p.
```

Its full endpoint guard is 3^p dividing 2^s*y-C_v. At a positive integer
y this forces a positive integer source and the actual intermediate
parities. Every such predecessor of y_t has the same divergent tail.
Consequently

```text
L(m_v(y_t))=c(v)*A_t*L_*.
```

The required output in GAP S is a word with c(v)*A_t<1. Minimality of
L_* would then be contradicted. The output may use a different count,
length and an arbitrarily late endpoint; its entire source conductor
must be retained. A rational word, a varying endpoint approximation,
or a positive source whose budget tends to infinity is insufficient.
This is a no-divergence-equivalent supplier at author scope, not an
independently confirmed weaker keystone. GAP C is unchanged.

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/source_height|complete inverse closure below the growing source maximum]]
already detects every existing smaller-source join eventually. That is a
completeness statement for a controller; it does not supply the join.
The coefficient comparison here has the same existence issue with a
different physical budget. The
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|coefficient-stopping bridge]]
is a related consumer, not a source of an improving word.

## Unit codes and center bridges

The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/_index|unit-code argument]]
uses a minimum among divergent unit sources when predecessor trees are
pruned to units. It retains the exact sharp comparison with the unrestricted
clock envelope. L1553 gives complete binary cylinders with unit gains from
formal center identities; L1554 proves an infinite family optimal against
all incoming lengths under the original odd-count cap. L1555 refutes an
adaptive mean-clock inference while preserving the global-prefix Kraft and
first-crossing tail arguments. The fixed-source supplier and cycle exclusion
remain open.

## Bellman height: exact computation without coercivity

For words of odd count o, let ell_o(q) be the shortest length at normalized
carry q modulo 3^o, and let

```text
B_o=min_q 2^ell_o(q)*q/3^o,
H_o(n)=2^t_o*T^t_o(n)/3^o,
```

where t_o is immediately after the oth odd input. The complete argument
in
[[theory/spine_potential/L1542_positive_source_height_envelope/_index|L1542]]
establishes

```text
B_o=min_(n>=1) H_o(n),             H_o(n)>n,
B_o=min_(1<=n<=floor(U)) H_o(n)    whenever U>=B_o,
B_o->infinity iff no positive orbit diverges.
```

For a shortest word v1 followed by e zeros, with prefix length h and
residue r, its height obeys the exact wrap identity

```text
2^(h+1+e)*q/3^o
 =2^h*r/3^(o-1)+2^h/3^o+k*2^h,       k>=0.
```

Discarding the wrap term gives only
B_o>=B_(o-1)+2^(o-1)/3^o and B_o>=2-(2/3)^o. These increments are
summable. A bounded height permits only finitely many nonzero wraps and
stabilizes the least binary source. After the last wrap the recurrence
is the actual orbit of that fixed positive integer; its endpoints remain
unbounded possibilities. This does not supply coercivity.

Two simple rate repairs are false. The finite-source calculation gives
source 27 as an attaining source for every 12<=o<=41, including

```text
B_12=15269888/531441,
B_13=45875200/1594323,
B_13-B_12=65536/1594323<1/13,
B_26-B_13=1008428908544/2541865828329<1.
```

Thus neither the tested unit harmonic increment nor the tested unit
doubling-horizon increment holds. This does not rule out every coercive
rate; none is supplied here. The exact source cutoff avoids an unnecessary
exponential residue census when a small actual-source upper bound exists.

The formal negative periodic words (110)^j correctly fail the bounded
physical-height condition. Their normalized carry is -5 modulo 9^j, so
for j>=2 their height is

```text
8^j*(1-5/9^j)>=8^j/2 -> infinity.
```

At j=1 the height is 32/9. These formal controls refute unrestricted
word shortening; they are not positive integer counterexamples to escape.

## Inverse spectra: three deciding failures

Let E(y) be the legal predecessor words, including the empty word, and set

```text
V(y)=min_(v in E(y)) c(v),       h(y)=y*V(y).
```

The finite-source bound m_v(y)<=c(v)*y and increasing inverse cost on
repeated positive cycles prove
[[theory/spine_potential/L1543_finite_positive_inverse_spectrum/_index|L1543's local finiteness]]:
for a fixed y and fixed C, only finitely many legal words have c(v)<=C.
Thus V(y)>0 and is attained. On the hypothetical minimum-completion
orbit, V(y_t)=1/A_t and h(y_t) increases to L_*. Properness of h is
exactly no divergence, not a consequence of local finiteness.

The first proposed supplier was a uniform bound on extra odd count at a
prescribed coefficient-optimal prefix. It fails by
[[theory/spine_potential/L1544_inverse_conductor_obstructions/_index|L1544's exact conductor lifts]].
An optimal word w of length N and count O from n_0 to y_0 remains
actual from n_0+2^N*3^K*R to y_0+3^(O+K)*R. Every competitor with
p<=O+K has the same full guard at the original and lifted endpoints,
so none has smaller coefficient. The source grows with K. The argument
does not exclude gains later in time or bounds depending on the source.

The second proposed supplier was a large-odd-count asymptotic at one
fixed endpoint within a bounded coefficient budget. Local finiteness
makes the relevant counts eventually zero. A density asymptotic in a
regime where c(v) grows cannot provide a word with c(v)<1/A_t.
The missing construction must vary the actual endpoint and its source
guard together. The finite source set alone gives no effective last-hit
bound for arbitrary y.

The third proposed supplier passed to increasingly accurate ternary
approximations. L1544 gives actual positive words

```text
w=1^p*(10)^(K-1)*1,   n=2^p*a-1,
a=least positive residue of 2*3^(-p) modulo 2^(2K-1),
y=2+3^K*(3^p*a-2)/2^(2K-1),
c(w)=(2/3)^p * 2^(2K-1)/3^K.
```

At fixed K the coefficients tend to zero, but their physical heights
c(w)*y>n>=2^(p+1)-1 tend to infinity. These particular words do not
preserve the required source budget. Other words might lower h(y), so
no divergence of the minimum physical values is asserted.

The capped minimum V_K is constant modulo 3^K; nevertheless V is not
lower semicontinuous at 2. The displayed positive endpoints can approach
2 in Z_3 while V tends to zero, whereas V(2)=2/3. Finite-conductor
approximations do not supply the missing continuity inference.

## Complete finite calibration and evidence scope

Every actual prefix of source 27 at 0<=t<59 attains V(y_t)=2^t/3^O_t.
This is an all-count finite certificate: a strictly cheaper word would
have source m<h_t, and across these prefixes such a source is at most
29. Every source 1,...,29 is run to its first repetition, every hit of
the 59 endpoints is checked, and all later cycle hits have larger cost.
No capped inverse-word search substitutes for that complete source bound.
At time 59 both the first coefficient dip and the first descent occur,
with endpoint 23.

For the lift n=27+2^59*3^K*R, the endpoint difference at t<59 is
2^(59-t)*3^(O_t+K)*R. Each prefix therefore blocks gains through odd
count O_t+K. These lifted trajectories still descend at time 59; the
coefficient and additive term are those of the 27 prefix. They are not
all-expanding infinite trajectories.

The rerunnable [evidence](evidence/_index.md) constructs every input
from exact formulas. Complete Bellman layers through count 13 agree
with a distinct word enumeration on all 651 states of count at most
six reached by length 13, and with the finite-source envelope through
count 41. The other probes check the 27 certificates, conductor lifts,
finite bounded-cost spectra including repeat hits, and the positive
approximation words. No cached success or unretained input is required.

For 3x-1 the positive cycle 5,7,10 has decreasing normalized heights
and infinitely many bounded-cost inverse words, so the plus-sign proof
does not transfer. For 5x+1 the finite inverse-spectrum argument still
holds, while its positive cycles remain; the three-specific reciprocal
completion input is not available from that argument. These controls
prevent treating local spectral facts as a whole-conjecture proof.

## Remaining link and post-mortem

The source budget removes formal negative cycles and restores a single
ordinary integer, but does not supply an improving word. The Bellman
increments remain summable; the two explicit rate repairs fail at 27;
and eventual absence of wraps restores the original orbit problem.
The inverse-spectrum repairs fail respectively at uniform capped
conductors, fixed-endpoint bounded-cost asymptotics, and the physical
source cost of ternary approximations.

The surviving question is GAP S with both moving actual endpoints and
bounded physical source, allowing unbounded extra odd count and an early
source-bit change. The finite tests constrain this construction without
refuting it. No additional coercive coefficient-spectrum estimate is
established. Repeating the same-count census or invoking unqualified
ternary compactness would not address the missing link. The separate
positive-cycle gap remains part of the full conjecture.

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/branch_selection|adaptive inverse-budget comparison]]
retains exact branch payments, all-length failures of greedy branch choices,
and the fixed-modulus obstruction, with the original-source gain still open.
