---
name: theory/g1_tower/L10773_equal_clock_small_inverse
desc: |
  A one-run seed with an equal-clock partner has a bounded integer cofactor;
  at three-map depth at least 256 only an exponentially small least inverse
  can occur.
tags: []
sources: []
id: L10773
statement: |
  Let Q be an odd integer, Q>A=2^h>=2, s in {-1,1}, u,E>=1, H=2^E, X=A^u H, Y=Q^u and g=X-Y, with s*g>0. Suppose U=(h repeated u-1 times,h+E) and a length-u word V with the same total hu+E and every letter at least h form a positive odd integer unit-toll cycle for multiplier Q and toll s. Assume the transformed banks (Q-A)m+s are positive. At the start of U put z=((Q-A)m+s)/A^u. Then z is a positive odd integer, Yz=s+H modulo 2H, A^u z=s modulo Q-A, and z<=(H-1)Q^(u-1)(Q+AH)/abs(X^2-Y^2)<(Q/A)^(2u-1). If Q=3^d and d>=256, then u>d^2 and 0<z/H<1/(Q*2^((h-1/2)(u-1)))<1; in particular z is the least positive residue of s*Y^(-1) modulo H and no larger inverse lift can occur.
status: proved
tier: 0
lean: Collatz.L10773.claim
depends_on: [L10762, L10772, L328]
created: 2026-10-28T23:23:54Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L10773_equal_clock_small_inverse

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10773_equal_clock_small_inverse/_proof|_proof]]: Exact source congruences and numerator extrema, followed by the
least-inverse reduction and its complete depth tail.

***

## Statement and scope

Let $Q$ be an odd integer with $Q>A=2^h\ge2$, and $s\in\{-1,1\}$. Put

$$H=2^E,\quad X=A^uH,\quad Y=Q^u,\quad g=X-Y,\qquad u,E\ge1.$$

Assume $sg>0$. A seed $U=(h,\ldots,h,h+E)$ of length $u$ and a partner
$V$ of the same length, total clock $hu+E$ and floor $h$ are assumed to form
one positive odd integer cycle. Assume $(Q-A)m_i+s>0$ at all its banks.

At the beginning of $U$, write $(Q-A)m+s=A^u z$. Then $z$ is a positive
odd integer and

$$Yz\equiv s+H\pmod{2H},\qquad A^u z\equiv s\pmod{Q-A},$$

$$z\le\frac{(H-1)Q^{u-1}(Q+AH)}{|X^2-Y^2|}
< (Q/A)^{2u-1}. \tag{1}$$

If $Q=3^d$ and $d\ge256$, then

$$u>d^2,\qquad
0<\frac zH<
\frac1{Q\,2^{(h-1/2)(u-1)}}<1. \tag{2}$$

Thus only the least positive residue of $sY^{-1}$ modulo $H$ can occur.
A lift chosen to repair the bank congruence cannot rescue a failed least
residue.

This is a necessary condition for a specified seed family. It neither
excludes all its least residues nor guarantees that the associated partner
numerator decodes. Other seed families and the all-floor target L10771 remain
open. For natural five, the general bound (1) applies; (2) is not asserted.

**Dependency roles.**
[[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762 supplies
composition and integer closure]];
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|L10772 supplies
the run-start integer valuation lemma]];
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
three-map clock separation used for (2)]].

**Standing.** Proved, tier 0, by the author argument in
[_proof.md](_proof.md). The declaration named in the `lean:` field,
`Collatz.L10773.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); the Lean
proof uses the Lean modules of L10762 and L328. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
and the tier stays as recorded.

**How to verify.** Read the proof, then run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py
~~~

The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|shared
evidence page]] gives the exact fixtures, finite domains and integer tail
checks.

## Roadmap

The stated necessary bounds have no remaining mathematical gap. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/inverse_complements|fresh-complement
construction]] retains the open selection of small least inverses, exact
bank congruences, and successful partner decoding.
