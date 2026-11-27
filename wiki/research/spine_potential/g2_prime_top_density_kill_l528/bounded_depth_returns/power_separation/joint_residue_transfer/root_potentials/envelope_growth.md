---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/envelope_growth
title: "A conditional consumer for the relaxed envelope bound"
desc: "The 7/10 upper slope would give a positive P5 drift margin, while real contraction alone and arbitrary moving banks do not establish that slope."
tags: []
sources: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T19:19:58Z
---

# A conditional consumer for the relaxed envelope bound

***

Use the word-indexed H_tau of [[theory/g2_divergence/L4762_moving_centre_envelope/_index|L4762, whose recurrence and drift are proved]].
The proposed input is [[theory/g2_divergence/L4764_relaxed_envelope_bound/_index|the open bound H_(3/5)(z)<=(7/10)log_2 z+C]]
for all sufficiently large ordinary z in D, with one fixed C.

## Conditional consumer

On an infinite positive P5 history from one fixed R, an actual prefix
of time T and odd count O satisfies

```text
H_(3/5)(z_T)>=H_(3/5)(R)+O-(3/5)T,
log_2(z_T)<O*log_2(3)-T+log_2(R+4).
```

The first inequality appends the same actual word to the centre family;
the second uses the positive affine offset bound E/3^O<4. If the open
upper bound holds, then once the strictly growing orbit enters its range,

```text
O*(1-(7/10)log_2(3))+T/10
  <= (7/10)log_2(R+4)+C-H_(3/5)(R).
```

The coefficient of O is negative and O<=3T/4. Therefore the left side
is at least gamma*T, where gamma=(34-21log_2(3))/40>0, as
3^21<2^34. The right side is fixed, a contradiction as T grows.
Thus the proposed bound excludes infinite ordinary P5 histories.
No unrestricted-H2 extraction is supplied by this argument.

## Where the proof of the input stops

For an attaining greedy suffix from u to z, the exact charged expression is

```text
H_(3/5)(z)=O+v_3(u+4)-(3/5)T,
2^T*(z-c_w)=3^O*(u+4).
```

Put L=log_2(3) and eta=(2L-3)/3. Real contraction gives
T<=log_2(z/u)/eta. Combining this with the charged height inequality yields

```text
H_(3/5)(z)
  <= [1/L+(1/L-3/5)/eta]*log_2(z/u)+(1/L)*log_2(2u).
```

The bracket equals (2-9/5)/log_2(9/8), about 1.177, and exceeds 1/L.
Thus it gives a uniform upper bound with that coefficient and a fixed
additive constant. This real estimate discards the ordinary source
congruence. A sufficient coefficient in the
consumer must be below (3/4-3/5)/(3log_2(3)/4-1), about 0.795.
There is no proved uniform gain to 0.7. The next precise input is a
restriction on O,T,v_3(u+4) and the size of the ordinary source u,
retaining the order of the word and its least dyadic source residue.
After arbitrary switching, the positive numerator used in a two-run
argument becomes a full moving bank, and its height must be paid.

[[theory/g2_divergence/L4763_subcritical_envelope_excess/_index|The subcritical counterfamily rules out only the smaller critical-height coefficient]].
[[theory/g2_divergence/L4765_two_run_envelope_bound/_index|The complete two-run theorem proves the relaxed bound with C=0]]
on every accepted 3^n from 4(3^m-1), m positive odd. Its strict excess
is greater than 5/8+m/50. Thus it is a tested repair, not a restatement
of the failed constant-error estimate. It leaves arbitrary switching open.

[[theory/g2_divergence/L4766_fixed_run_bank_height/_index|The full-bank height theorem extends HG to every fixed number of attaining three runs]],
with an ineffective class-dependent constant. Its exceptional-space
induction charges the ordinary core once and retains both valuation
orders. [[theory/g2_divergence/L4769_uniform_run_cost/_index|The remaining uniform run-cost input]]
would imply this page's HG hypothesis through arbitrary switching;
its [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/uniform_cost|conditional implication and finite tests]]
do not prove its antecedent. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/seed_bounds|height-interface account]]
keeps LOG(5/2) => HG and HG => LOG(about39.12) separate from any
unproved equivalence with LOG(K) for arbitrary finite K.

## Finite first tests and integrality

For U=5H_(3/5), the stronger choice C=0 is tested exactly by
2^(2U)<=z^7. The full evidence covers all 49152 anchors in D below
2^18; 560 accepted cuts from 30 retained ordinary roots; all 5 and 8
cuts at the required exact powers a=40806 and 1778076; all 1363 and
46591 cuts of the two retained nonpowers; 12 cuts of seven literal
periodic boundaries; 422 cuts in the odd-exponent two-run family through
601; and 2580 cuts from 2080 sources h*3^m-4, 1<=m<=64,
h in {4,8,...,256}, 3 not dividing h, whenever the source is in D.
These finite comparisons all pass. They prove no eventual bound.

The large powers use their exact past 3^a2 and initialization
A(Z_a)=4, U(Z_a)=3a+8; all future cuts keep that same a and root.
The periodic tests preserve the full first-boundary guard
(s,d,kappa,delta,e), where s is the odd-count overshoot, d the last
past depth, kappa the threshold jump, delta the band jump, and e the
terminal depth:

| period | n | C | guard | U at boundary |
|---|---:|---:|---|---:|
| 23 | 58 | 68 | (0,3,0,0,3) | 247 |
| 23 | 59 | 76 | (0,3,0,0,3) | 251 |
| 223 | 151 | 268 | (0,3,1,1,3) | 778 |
| 223 | 149 | 352 | (0,3,1,1,2) | 768 |
| 223 | 213 | 940 | (0,3,0,0,3) | 1088 |
| 233 | 33 | 2512 | (0,3,0,1,2) | 243 |
| 233 | 37 | 2044 | (0,3,0,1,3) | 271 |

The period data (t,o) are (7,5),(10,7),(11,8), respectively.
No certificate changes n,C or the original root between cuts.

For 3x-1, the depth-two centre is +4 and its literal cycle has infinite
valuation, so no finite upper bound is imported. For 5x+1, the centre
is -4/17 and the valuation is 5-adic. The literal prefix 332223 from
14743768 to 214550063188 has seven U values 5,10,13,20,30,40,43.
Its prospective consumer gain
O-(3/5)T-(7/10)(Olog_2(5)-T) is negative at (T,O)=(21,15),
checked by 5^(7O)>2^(10O+T). Thus the same numerical upper coefficient
would not give this P5 exclusion for the quinary map. Every quinary cut
also retains z=1 modulo three. Both nonpowers satisfy the finite relaxed
test, and are not counterexamples to the literal-power premise.
