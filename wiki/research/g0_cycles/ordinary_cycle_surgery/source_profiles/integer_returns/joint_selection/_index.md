---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection
desc: "Whole-source ordinary rank selection through exact near-return windows, with complete native failures and a binary carry repair."
tags: []
sources: []
created: 2026-10-29T11:00:00Z
updated: 2026-10-29T17:32:49Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/_index|..]]

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/affine_obstructions|affine_obstructions]]: Exact failures of prefix-margin pruning, unrestricted affine spanning and fixed signed or dyadic seed families.

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/binary_carries|binary_carries]]: Source-paid normalized binary blocks admit a literal rank-reducing reconstruction conditional on a periodic integer carry.

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence/_index|evidence/]]: Portable exact inputs and complete finite checks for the native rank floor and joint near-return selection tests.

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/_index|source_normalization/]]: Source normalization, literal inverse families, and the ordinary admission selector.

***

This is an incomplete argument for
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, absence of nontrivial positive cycles]].
The exact decision tools and native obstructions below are author-recorded.
They do not supply a hypothetical ordinary source or a uniform descent.

## Whole-target argument

1. If a nontrivial ordinary cycle exists, choose its primitive odd word e
   least in R=(A−K,mu), where mu counts exponents above one. Put
   rho(e)=sum_i 3^(K−1−i)2^(sum_(j<i)e_j) and D=2^A−3^K.
   Its actual states are x_i=rho(rotation_i(e))/D, all positive odd
   integers above one. The full determinant is paid at every phase.
   The product identity gives 3^K<2^A<4^K.
2. An actual positive ordinary closed target wholly above one with
   smaller displayed R has smaller primitive R as well. A proper power
   divides its positive excess by the repetition count. Such a target
   contradicts the chosen source. No minimum or maximum comparison is
   substituted for this rank comparison.
3. [[theory/g0_cycles/L10821_asynchronous_integer_cycle_mixing/_index|L10821's four literal mixing languages]]
   supply targets on their stated complete source languages, using
   actual connecting-path contents and full prime-power admission.
   They do not cover arbitrary sources or all words of a given parity.
4. [GAP 18a] From every remaining least ordinary source select an odd
   seed z>1 and a nonempty actual exponent prefix f with every state
   above one, D(f)>0 and R(f)<R(e). [GAP 18b] Select them jointly so
   the endpoint error has absolute value below two. A path chosen
   without this terminal condition does not suffice.
5. [[theory/g0_cycles/L10824_joint_integer_near_return_window/_index|L10824's exact joint window]]
   turns such a path into a complete ordinary target: odd integer
   endpoints less than two apart are equal. The new determinant is
   then fully paid. Steps 1–5 would prove L526.

The joint supplier in step 4 is target-equivalent by leastness and
vacuity; it is not a strictly weaker keystone. Its proposed acting tool
is a source-conditioned integer carry that selects the literal word and
terminal window together. No implication to a distinct recognized open
problem is established. Full Collatz convergence implies this supplier
through L526, with no converse to full convergence asserted.

The [[theory/g0_cycles/L12544_binary_normalized_carry_reconstruction/_index|normalized binary block construction]] fixes local
count and forcing defects and guarantees a lower high-letter count
conditionally on one periodic integer carry. It addresses only the case
that the least source is binary. The all-position native test is already
decided against a forcing-uniform admission theorem. Ordinary admission
and nonbinary coverage remain separate missing inputs.

## Exact-return obstruction and its changed-clock repair

[[theory/g0_cycles/L10823_native_primitive_rank_floor/_index|L10823]]
gives an actual c=14303 source of primitive rank (10,4), minimum
629281>33c and density 27/17<8/5 with no lower-rank cycle above c,
at any period. Thus no forcing-uniform exact-rank selector with only
those guards can prove step 4. This says nothing against the ordinary
supplier or a differently ordered minimum consumer.

That same source has the literal open path from
z=abs(x_5−x_6)+c=1010135 with word
(2,1,1,2,2,2,2,2,3,1,2,1,1,1,1). It ends at 1013911, has rank
(9,8) and stays above c. Its nonzero error is 3776<2c; its new
determinant 2428309 is coprime to c. At forcing one the same word's
strict window is empty. This motivates the ordinary integer-spacing
consumer without treating a native near return as a closed cycle.

A second complete source is the binary 306-row word in
`evidence/assets/scalar_rank_floor_witness.json`. It has K=306,A=485,
G=gcd(D,rho)=1,c=D and rank (179,179). Every pair of its 485 shortcut
phases passes the older dyadic separation test: the minimum normalized
separation is approximately 1.045916956753, attained at phases 35,406
with common-prefix length 17. Nevertheless z=2x_31−x_19 has the actual
29-row prefix

```text
1,1,2,2,1,1,4,1,2,1,1,2,5,1,1,1,3,1,2,1,1,1,2,1,3,1,1,1,1
```

of rank (17,10), wholly above c, with positive endpoint error below
2c. The exact error and source word are retained inputs, independently
reconstructed by the evidence. This example is an open path, not a
lower-rank cycle. The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/affine_obstructions|stronger affine-family test]]
and its scalar repair keep the different failure scopes explicit.

## Complete centered-height exclusion

For an actual source wholly above c, consider z=c+2^h(x−c).
The legal integer odd heights are h>=1−v2(x−c). Write b=A−K.
At h>=2b the first b actual exponents are two: the initial centered
offset has valuation at least 2b+1, and a two-row divides that offset
by four while multiplying its odd part by three.

If z itself lies on a primitive cycle of period at most b, the first
b rows force that whole cycle to have only exponent two, hence z=c,
contrary to z>c. If the period exceeds b, those b rows already spend
excess b. Any cycle with excess equal to b then has at least b high
letters, no fewer than the source's mu. Thus no height h>=2b gives
a literal lower-rank return at z. This does not exclude an eventual
cycle after a transient.

The remaining finite legal heights were checked with the exact period
bound 3^k<2^(k+b). The complete distinct seed counts are 13 for native19,
351 for native187, 450 for the binary pole source c=71515 and 392 for
the binary source c=14303; none closes with lower primitive rank.
Signed two-phase seeds escape this particular obstruction. At the pole,
abs(x_0−x_11)+c=15889681 has the literal 17-row target retained in the
input, of rank (10,7), below the binary source's (10,10). The existing
c=14303 mixed seed x_9+x_14−c likewise closes at rank (10,6).
Neither rank repair is asserted to lower the whole target maximum.

## Relation to the independent minimum argument

[[theory/g0_cycles/L10820_unit_reset_cycle_graph/_index|L10820]]
represents available literal targets in finite source-relative graphs.
[[theory/g0_cycles/L10822_bounded_cycle_escape_potential/_index|L10822]]
proves bounded visit potentials and eventual scale stabilization if no
smaller nontrivial cycle exists. [GAP 17] Still force a recurrent
component below the least source minimum, or an incompatible exact flux
identity. A transient dip, representation theorem or larger graph alone
does not do this. This is a different least-source choice from rank.

## Controls and continuation

The evidence reconstructs the positive 3x−1 cycles through 5 and 17,
their negative 3x+1 conjugates, the positive 5x+1 cycles through 13 and
17, and the ordinary base point. Unit-three positivity and one actual
ordinary integer source enter the rank consumer; no generic rational or
2-adic argument excludes those controls.

The most concrete remaining repair is the simultaneous high-letter
placement and periodic carry in the binary construction. Its native
first test fails by the complete rank floor, so it needs an additional
ordinary-source implication. Unbounded scalar normalization and a
larger fixed finite census provide no such implication by themselves.
The exact [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence/_index|evidence account]] makes every retained
finite statement reproducible without disposable search output.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/_index|source-normalization argument]] extends the exact coordinates to nonbinary sources, proves unit-core escape and a primitive-cycle predecessor correspondence, and records complete quotient and all-height inverse-graph obstructions. The repaired source-conditioned ordinary selector remains open.
