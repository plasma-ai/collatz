---
name: research/spine_potential/reachable_pair_potential/failed_closures
desc: "Exact failures of age, scalar, and refund closures, including donor repayment and the surviving coupled interval boundary."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:34Z
---

# research/spine_potential/reachable_pair_potential/failed_closures

***

## Failure log

The target is no divergence for the fixed initial measure \(y^{-2}\).
An obstruction below excludes only the stated construction, not this target.

| Link attempted | Exact failure or missing input | Standing and surviving repair |
| --- | --- | --- |
| Strict positive trace loss implies vanishing | The affine ray \(U(x)=2x+1\) has positive loss and surviving mass \(\zeta(2)-1\) | False; a coercive paid observable is still needed |
| Unaged first-hit potential closes the trace | Its coercivity is equivalent to L529 | Open; source-dependent ages move the missing step to an exact demand |
| Unit-factor Green sampling by the conditional mean | The actual record pair 27/82 gives \(\Gamma_{\rm record}(4616)>2367>2277>J_8(4616)\) | False by L7802; a different constant or qualitative tail estimate is not refuted |
| A finite-depth Green profile retains Bellman | Actual edges to powers of two violate it at every depth | False; keep the full odd-count tail of L7801 |
| A common decreasing age schedule pays the boundary | Only-even predecessors force geometric decay, contradicting actual long odd prefixes | Impossible in the squared-clock class of L7803; source-dependent schedules lie outside it |
| The finite source-age envelope bootstraps to infinity | It requires control of every original source through about \(2\log_2 x\); a divergent small source cannot be omitted | Unproved; retain and pay its actual term (3) in the sketch |
| Refund every remaining age decrement | The refund is exactly the unaged function, whose coercivity is target-equivalent | Exact failed repair; selective state-dependent refunds remain unspecified |
| A finite raw demand budget pays the potential | The map \(f\mapsto f^{-1/4}\) amplifies defects by \(f^{-5/4}\) | Unproved; the same raw budget exists on the growing affine control |
| Free forward/backward CRT windows become fixed-source independence | The full original-source conductor satisfies \(3^{O_M}/x_M=2^M/L_M\to\infty\) on a divergent orbit | Invalid passage; an estimate on the actual moving integer interval is still needed |
| Pair-energy growth alone excludes escape | No uniform upper bound for \(\Pi_M\), and no supplier for a divergent accumulated phase-zero gain | Open at both inputs; the exact identity alone does not supply either |

The first-descent stopping boundary has a further unpaid term: a divergent
orbit's global minimum never stops below its starting value. Its renewal
identity cannot assume every non-stopping source belongs to a cycle.
Likewise, reusing an initial free bit window in later blocks needs an
independence statement not supplied for one fixed source. A maximum over
\(C\log_2 x\) forward steps has no proved monotonicity here: records
beyond that horizon remain uncontrolled. None of these closures is
established, and qualitative no divergence supplies no such quantitative
bound in this argument.

## Why a finite-depth Green cutoff fails

Let \(\Gamma_H=\sum_{m=0}^H P^m1\) for \(p=3/2\), and
\(\Phi_H(x)=\sqrt{x}/\Gamma_H(x)^{1/3}\). Its complete profile
depends only on \(x\bmod3^H\). Put \(h=3^H\),
\(v=2^h\), \(u=(2^{h+1}-1)/3\). The integer \(h\) is odd,
\(u\) is an odd positive integer, and \(Tu=v\).
The elementary induction \(v_3(2^{3^H}+1)=H+1\) follows from
\(a^3+1=(a+1)(a^2-a+1)\), where the second factor has valuation
one when \(a=-1\pmod3\). Hence both \(u,v=-1\pmod{3^H}\),
so their profiles agree. The squared Bellman ratio is

\[
\left(\frac{g(u)^2\Phi_H(v)}{\Phi_H(u)}\right)^2
=\left(\frac{3u}{3u+1}\right)^4\frac vu>1.
\]

For \(H\ge1\), \(u\ge5\) and
\((3u/(3u+1))^4(v/u)=81u^3/[2(3u+1)^3]\) increases with
\(u\), with value \(10125/8192>1\) at \(u=5\).
The endpoint is a power of two and therefore noncyclic. Exact tests retain
depths 1 through 4; the displayed argument covers every depth.

## A finite age budget is not a coercive budget

For \(q_y(t)=2^y/(2^y+t)\),
\(q_y(t)+\sum_{j\ge t}\Delta q_y(j)=1\). Refunding every
remaining decrement at the current clock changes \(f_A\) exactly
to \(f_2=x^{-2}\sum h_x(y)^2\). Its Bellman inequality is
available, but L7800 makes its coercivity equivalent to L529. This repair
has discarded the feature for which age discount was introduced.

On any one noncyclic forward orbit segment or infinite backbone, a source
that joins it thereafter has consecutive first-hit ages and a nonincreasing
normalized clock. Tonelli and telescoping therefore give

\[
\sum_{x\text{ on the backbone}}d_A(x)\le\sum_{y\ge1}y^{-2}.
\]

This scope excludes a segment that traverses a cycle and resets first-hit
ages. More importantly, transforming to \(\Phi_A=f_A^{-1/4}\)
requires control after multiplication by an unbounded derivative of size
\(f_A^{-5/4}/4\). The raw bound provides no such control and also
holds for the affine growing-ray counterexample in the sketch.

## Two-sided congruences and exact source position

A forward restriction on \(a\) low bits and a backward restriction
on a complete conductor dividing \(3^m\) factor over the full period
\(2^a3^m\), by the Chinese remainder theorem. This is a counting
identity for freely chosen integers, not independence after fixing a
source. A finite diagnostic takes \(a=\lfloor s/2\rfloor\) and
\(m=\lfloor s/(2\log_2 3)\rfloor\), demands forward clocks at
least one at every prefix through \(a\), and an inverse clock through
depth \(m\) at least \((3/2)^{m/2}\). For shells
\([2^s,2^{s+1})\), \(s=10,12,14,16,18,20\), the exact joint
counts are 14, 57, 185, 181, 721, 3232. There is no empty intersection
obstruction in these tests. These diagnostics are not necessary conditions
on every divergent backbone.

The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/arithmetic_repairs|span obstruction keeps the real interval and the full source conductor together]].
For a fixed divergent source, \(3^{O_M}/x_M=2^M/L_M\to\infty\),
so a free complete-residue average does not resolve its physical interval.
Successful singleton guards can isolate one source once their dyadic
modulus exceeds the original source window, but do not show that a
potential depending on the whole pair or its history is impossible.

## Additional scope checks

The occupation function with an odd-step reward solves an additive reward
Bellman equation, not a supremum-envelope equation. Its inverse-square
source summability would suffice for no divergence; no converse from
qualitative boundedness has been proved. The run-length candidate
\(a\log u+b\nu_2(\operatorname{oddpart}(u)+1)\) fails its
proposed reward inequality at \(9\to 14\): the discrepancy is
\(1+a[(729/784)\log14-\log9]+b[2187/784-1]>0\) for
\(a,b>0\), since \(14^{729}>9^{784}\).

The local-profile no-go arguments in
[[research/spine_potential/reachable_pair_potential/local_profiles|the declared profile classes]]
do not imply that every successful potential reads every bit infinitely
often, or that every finite lookahead function lies in those classes.
The correct inverse-clock comparison is weighted by \(g\), as L7800
states. A first-hit sum counts sources once; an all-depth Green sum also
counts repeated hits at cyclic endpoints, as L7801 states. These distinct
objects cannot silently share a recurrence.

The fixed-source series identity
\(n+\sum_{j<O_M}2^{i_j}/3^{j+1}=2^M T^M(n)/3^{O_M}\)
uses the exact odd-step positions \(i_j\). Its right side tends to zero
2-adically, while on a divergent three-map orbit its real limit is
\(L(n)\). This is not an independent arithmetic rigidity input: the
fixed 2-adic limit is the original source condition. The all-odd geometric
series corresponds to the negative source \(-1\), whereas the positive
cycle from 1 gives \(\sum_{j\ge0}4^j/3^{j+1}\), convergent
2-adically but divergent over the reals. No assertion excluding a fixed
positive divergent source follows from these identities alone.

The source-dependent demand remains a first-tested open construction.
Its next test must retain the small-source term at an actual record or
only-even-predecessor endpoint. Neither a larger finite table nor a
free-residue average alone would supply that missing estimate.


## Record clocks and finite arithmetic boundaries

| Step | Missing input or counterexample | Exact consequence |
| --- | --- | --- |
| Sourcewise threshold as a necessary payment rule | \(A_{27}=1\) fails its own threshold while the whole odd and record demands at 27 are below \(16/27\) | Only the sufficient sourcewise test fails; aggregate Bellman remains valid at this edge |
| No computable height bound from L529 | Simulation to the first repeated value computes a total maximum under L529, including nontrivial cycles | Computability is not an additional obstruction; the particular schedule \(2^y\) remains unproved |
| Decreasing record demand | The inherited source 7 term grows by \(144/65\) from 7 to 11, and the complete demand increases | Retain a full budget rather than monotonicity |
| Common constant record discount | \(q=4/9\) fails at 11 and \(q=7/8\) fails at 161, with full-source rational upper bounds | These tested clocks fail Bellman, while source-dependent schedules remain live |
| Uniform unweighted record-resolvent estimate | Actual all-odd prefixes have squared coefficient \((9/4)^k\) | Exploit the prescribed source birth \(2^{-(2^k-1)}\); this family does not refute ES |
| Strict multiplicative first-ladder contraction | The auxiliary kernel has exact total mass 1 | No strict contraction is available from this word average |
| All physical records are multiplicative ladder crossings | \(386\to 395\) has full clock \(129140163/134217728<1\) | Keep the affine intercept and carry-only physical intervals |
| Replace a successful guard by its unrounded volume | The 386 guard has one integer but volume below \(1/100000\) | Its complete phase is indispensable; no arbitrary-constant theorem follows from this one example |
| Finite threshold elimination implies vanishing | The affine growing ray retains positive limiting source mass | Exact loss identities still need a coercive source-conditioned bound |

The [[research/spine_potential/reachable_pair_potential/record_boundary|record construction states the surviving uniform estimate and its first tests]].
[[theory/models_computation/pair_trace/L7810_exponential_record_boundary/_index|ES remains open]].
If it fails, the full marked ages and the sibling and own-slack terms remain
available in the exact record Bellman demand. No failed row in this table
rules out that broader construction.


## Paid refunds and their repairs

The [[research/spine_potential/reachable_pair_potential/refund_boundary|refund boundary gives the full source-conditioned argument and first tests]].
All failures below have the stated scope; the target and the exact interval
coercivity assertion remain open.

| Attempted link | Missing input or exact failure | Standing and repair |
| --- | --- | --- |
| ES's height consequence proves it strictly stronger than L529 | No converse or logical separation is established | Unknown; L7824 retains only proved implications |
| Homogeneous residue diagnostics exclude all refined inequalities | Critical average and all-odd amplification omit inhomogeneous source births | Not established; a source-conditioned residue comparison remains possible |
| First-descent induction closes the target | A minimal divergent source would never descend; a quantitative stopping bound is also missing | Open at that original integer, not a proof of impossibility |
| A constant paid refund removes the inherited boundary | Every cap below \(9/4\) preserves a uniform unaged fraction | L7819 proves the declared-class comparison; larger actual sibling suppliers are a possible repair |
| Critical constant cap \(C\ge 9/4\) is fully paid | At \(27\to41\), demand one exceeds the complete supplier, bounded above by \(993/1000\) | False by L7819, including full sibling mass and own slack |
| Dyadic or full charged-own-slack feedback removes the boundary | Both preserve an unaged source tail with an explicit positive coefficient | L7819 proves the remaining comparison; more donors are needed for this escape |
| An unbounded \(R_*\) supplier escapes every positive comparison | Its rich endpoints have only the singleton odd-parent source; deeper targets have supplier \(265/192\) | False by L7820; shifted and complete interval donors repair this specific obstruction |
| The complete interval recurrence preserves a uniform fraction of \(U\) or \(U_g\) | Arbitrarily deep noncyclic power-of-two reset families | False by L7821; this comparison failure does not establish coercivity |
| Rich donors occur within bounded record time | Source \(2^m-1\) has arbitrarily long low-supplier odd runs | False; an eventual or cumulative fixed-source assertion is still open |
| The single valuation profile closes its induction | The complete word \(62\to71\) has clock \(9/8\) and equal endpoint valuations; an unbounded noncyclic family has the same defect | False induction supplier; no actual upper bound or general profile class is refuted |
| Free donations give permanent negative drift on an escaping chain | Each original donor later returns as an actual side-parent birth of at least the earlier normalized charge | False accounting by L7822; retain side arrivals and the outstanding source interval |
| Changing-source deep resets imply fixed-source vanishing | No reset or divergent relative-refund sum has been proved for every fixed original source | L7823 remains open; coupled nonfree donors have a first-tested fixture |
| Add measured nonfree mass while changing discounts | The \(1053/1580/395/1619\) fixture's positive donor term depends on the upper-record discount | Global coupled payment is unproved; solve the endpoint constraints jointly |
| Ordinary completion approximants force irrationality | Their error is at least one third of the allowed numerator mesh | This approximation-quality closure fails; additional arithmetic structure is unspecified |

The signed-map cycles, affine growing ray, complete singleton guards and
19/56 overlap remain controls. No finite five-map growth test is a
claim of divergence. No finite mechanical-word test is an irrationality
or structured-class exclusion theorem.
