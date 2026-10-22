---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/complement_splice_selection
desc: |
  Infinite modular selection on the uncountable complement-splice class
  AC: L798 gives Q_m=1+X^(L_m) in the original, unshifted kernel with
  height 1 and Q_m(1)=2. Theorem SM excludes every positive realizer.
  The class is outside QP, TW, the named automatic tails, and the
  equal-factor collision face. Independently reviewed partial below P5.
tags: []
sources: []
created: 2026-10-20T02:30:00Z
updated: 2026-10-20T02:47:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/complement_splice_selection

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/complement_splice_selection/evidence/_index|evidence/]]: Exact finite checks of L798's complement-splice class: height-one
unshifted kernel witnesses, copied-tail geometry, endpoint and sign
mutations, independent flip choices, and placement predicates.
The infinite statement rests on L798's proof, not these checks.

***

**Standing and scope.** The selection and placement are proved in
[[theory/g2_divergence/L798_complement_splice_modular_selection/_index|L798]],
at tier 1. The
[[theory/g2_divergence/L798_complement_splice_modular_selection/evidence/verify/_index|whole-conclusion
independent review and passing grade]] include the direct exclusion below
and its consumed SM0–SM2, pair-balance and realizer interfaces. This does
not promote those enclosing packages outside the examined use. There is
no general aperiodic height theorem. This is a named-class partial below
rung (ii), P5, and L528.

## The named class and its infinite selection

The exact class AC is defined on L798's statement and proof. Start with
the first 64 letters of `b=1^1 0 1^2 0 ...`. At prefix length `P_m`,
append the complement of its last `L_m=ceil(P_m/2)+1` letters, followed
by `2P_m` fresh letters of `b`. One isolated middle letter of a prescribed
long run in the fresh block may be flipped independently at each eligible
stage. Every copied tail lies in the preceding fresh block, and any flip
in that tail is copied too. The lengths begin

    (P_m,L_m,r_m) = (64,33,32), (225,114,112),
                    (789,396,394), (2763,1383,1381), ...,
    r_m = floor(P_m/2),   P_(m+1) = 3P_m + L_m.

For **every** word of AC and **every** stage,

    Q_m(X) = 1 + X^(L_m) belongs to Lambda_(r_m),
    ||Q_m||_infinity = 1,   Q_m(1) = 2.

The two coefficients cancel throughout the entire order window
`2r_m+1,...,3r_m`. The levels tend to infinity, and 2 is a unit modulo
both 5 and 23. This is an unshifted infinite modular-selection law,
not a finite observation, a short-vector existence argument lacking
selection, or a claim about a spanning set. No full-rank hypothesis and
no Lemma J level designation are needed for Theorem SM(a).

## Composition with SM

> **Theorem AC (independently reviewed exclusion).** For every `xi` in AC,
> the depth germ `d=2+mu(xi)` has no positive integer realizer.

*Proof.* Suppose `z` realizes the germ. By
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|SM0 and its disclosed seed interface]],
`F_2=T_xi(128/243)=(A/2)/115`, where `A=-27(115z+154)`,
`A/2` is integral and coprime to 115. For `Q_m`, let `P_Q` be the
degree-`2r_m` truncation of `Q_m F`. Its norm satisfies
`||P_Q||_1+||Q_m||_1 <= 4r_m+4`. The integer

```text
M = A*243^(2r_m) Q_m(128/243)
    - 230*243^(2r_m) P_Q(128/243)
```

is divisible by `2^(21r_m+8)` and has absolute value at most
`(|A|+230)(4r_m+4)243^(2r_m)`, by SM1. Since
`2^21>243^2`, the latter is smaller for all sufficiently large `m`,
with this one fixed `z`. Thus `M=0`. SM2 forces `115|Q_m(1)=2`, a
contradiction. Equivalently, apply Theorem SM(a) with height exponent
`c=0` to the unbounded levels supplied by L798. ∎

The seed input is precisely
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index|THEOREM U's universal pair-balance identity]]
and
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/_index|I.5/(0.1)'s identification of an integer seed with a realizer]],
both independently examined at the precise interfaces used in this
composition. Their enclosing packages retain their own standing outside
that use. L683 and number-wall results are not premises.

There is also a stronger conclusion about the series value. At each
splice an anti-agreement has shift `L_m`, starts at `P_m-L_m`, and has
length at least `L_m`; its score is at least
`7L_m-P_m log_2(243/128) > (5/2)P_m`. Every such run ends because AC is
aperiodic. Hence
[[theory/g2_divergence/L797_sign_run_rational_bound/_index|L797(c)'s rational-value bound]]
proves that `T_xi(128/243)` is irrational. THEOREM U then gives an
irrational seed. This alternative uses L797(c), accepted first at tier 1
under its separate review and passing grade, before recording this
unchanged consuming implication. The historical L798 grade's dependency
condition remains visible. The SM composition above does not require it.

## Placement and the wall tests

L798 proves that AC is uncountable, with positive upper density of both
symbols, no occurrence of `b[0:55]` starting at 64 or later, and unbounded
constant runs. These properties place its germs outside QP and TW and
its sources outside every tail of Thue--Morse, paperfolding, and their
complements. The agreement bound
`R=O(sqrt(i_0+k+1) log(i_0+k+2))` proves finite depth collision excess
uniformly over the flip choices. Thus AC adds members to the union of
those earlier exclusions and is disjoint from the equal-factor collision
face. It is not asserted to contain any one of those earlier classes.

All seven instrument boundaries retain their stated scope:

1. **Deficit signs.** The exclusion spends the exact deposit-dependent
   rational value and the integer forcing relation, not a drift sign.
2. **Fixed 2-adic horizon.** The order `3r_m+1` is unbounded for the same
   hypothetical integer realizer; no fixed horizon is a contradiction.
3. **Measure and dimension.** No counting inference excludes a specified
   integer. AC has measure zero, which limits the class covered but does
   not make its memberwise exclusion a counting argument.
4. **Fixed 3-adic memory.** No fixed-modulus ternary decoder or finite-state
   memory law is used.
5. **Fixed-prime/CRT fibers.** The final mod-115 test is applied only after
   unbounded 2-adic order and an Archimedean bound force an integer to
   vanish. No finite CRT fiber is asserted empty.
6. **Compatible finite-fiber transcripts.** Each finite prefix remains
   realizable. The contradiction is against a single integer surviving
   all selected levels, with its fixed constant `A`.
7. **Equal-factor collisions.** L798 proves `E(d)<infinity` for every AC
   germ. Its modular witness compares complementary source factors, whose
   depth words need not be equal. The equal-factor wall therefore does
   not subsume this exclusion.

**Twin.** The minus-lane identity forces
`F_2=A^-/230`, `A^-=27(115z^- -154)`, with `A^-/2` coprime to 115
when `4|z^-`. The same absolute-value forcing and modular witness exclude
a twin integer realizer in AC. This conclusion is restricted to these
aperiodic pair-balanced germs; the inhabited twin periodic code
`(110)^infinity` is outside them.

**Ghost.** Removing the deposits removes the nonzero coefficient of
`T_xi(alpha)` in the seed identity. The arithmetic implication from a
realizer to SM0 disappears, so this exclusion has no content on the
deposit-free class. It reads the deposits.

**Creature.** Aperiodicity is proved in the construction, with no periodic
orbit exclusion as a premise. The periodic all-plus and alternating
arithmetic controls of SM remain unchanged. No conclusion about general
aperiodic words is extrapolated from a periodic core.

The end-defect controls at `r=9,12,16`, the interior controls at `r=14,18`,
and EF28 at `r=28` are retained by the parent evidence battery. This
selection law begins at `r=32` and asserts only its displayed AC
witnesses; it is not a height law at arbitrary full or untrapped levels.
EF28 still refutes exact-SP selection at its one level and does not
contradict the exponential SM budget.

## The surviving complement and the next mathematical link

The universal gap in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus sketch]]
survives: no short full-kernel spanning theorem, or short modular witness
rule, is proved for an arbitrary aperiodic source. The present result
discharges selection on AC only. Pair balance excludes the long depth-2
runs of the steering counterfamily, so rung (ii) and P5 remain open.

The bounded-weight probability argument in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sign_run_exclusion/_index|sign-run analysis]]
shows that almost every source has bounded scores for every fixed weight.
It does not prove that a specified hypothetical realizer lies outside a
null class, nor that a new null class belongs to the equal-factor face.
For coverage of every aperiodic source, a next selection construction must
handle sources without useful bounded-weight runs, or prove a new
realizer-specific implication forcing such runs. Neither implication is
supplied here.

**Post-mortem of the global product construction.** Signed radix-four
products with factors `1+X+s_j X^2-X^3` evaluated at `X=z^(4^j)`
have identical first and second blocks of length `L=4^m` at every scale.
Their pair-balanced depth words therefore have collisions
`(s,t,M)=(0,2L,2L)` of excess `(14-5 log_2 3)L`, tending to infinity.
Even a valid short modular pair from those products would remain on the
known equal-factor face. The splice construction replaces that forced
initial equality by a late complementary copy; its agreement bound is
the placement input that the global product lacked.

**Post-mortem of the late-window approach.** A height-one witness at a
moving window is not enough: the window position consumes the realizer's
growth margin, and merely unbounded anti-run score need not absorb a
logarithmic norm bound. The replacement length choice here puts the whole
order interval in the complementary copy at the original source origin.
The longer fresh block keeps each copied base interval separate, which
preserves the finite collision-excess proof. This repairs the selection
link on AC rather than assuming a height law on the surviving complement.

## Evidence

Run from the repository root:

    uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/complement_splice_selection/evidence/main.py

The driver uses exact integers in every verdict. It checks all flip
choices through the first three eligible stages, further deterministic
choices on longer prefixes, the full unshifted kernel equations at every
completed selected window, both endpoint mutations and the wrong sign,
the copied-tail geometry, and the placement predicates on finite prefixes.
The proof, not those finite checks, establishes the infinite statement.
