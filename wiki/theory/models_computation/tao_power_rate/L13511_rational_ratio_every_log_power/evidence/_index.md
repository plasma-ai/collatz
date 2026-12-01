---
name: theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/evidence
desc: |
  Checks for the chain lemma and its two consequences: the algebra of
  the lemma on every chain with few defects from a range of starts, the
  chain of nearest integers on rational points, the least count of far
  phases on a full range of integers, the digit laws, and controls. No
  computation can test the constants.
tags: []
sources: []
created: 2026-11-30T21:27:00Z
updated: 2026-11-30T21:27:00Z
---

# theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/evidence

[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|..]]

[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/evidence/main.py

The full run takes under a minute, `--quick` a few seconds. Exit status
0 means every check passed. Checks 1 to 4 and 6 are exact, in integers
and rationals. Check 5 is exact in its first part and in double
precision, with a stated margin, in the rest.

**What the checks can and cannot show.** The claim is asymptotic, and
its constants come from a finiteness theorem that gives no bound for
its exceptional set. No computation can test them, and none here tries.
The run tests the steps of the proof that are identities, divisibilities
and inequalities between integers: on every chain of a finite range for
section 2, and on sampled points for sections 4 and 5. A failure would
show an error in a step. A pass shows that the steps are right where
they were tried. The proof is the argument on the
[proof page](../_proof.md).

**What is checked.** Section and equation numbers are those of the
proof page.

1. **Section 2, the algebra of the chain lemma.** Every chain with at
   most three non-zero defects from the starts 1 to 96 and from four
   starts with long free runs, for the ratios `3/2`, `5/2` and `27/8`;
   and every chain with at most two from eight starts for the
   numerators 9, 27, 81 over 8 with `D = 44`. On each chain: the
   unfolded sum (2.1) and the size bounds (2.2); the step inequality
   of section 3; for a start above `h`, that no vanishing subsum holds
   exactly one end term, that after a largest vanishing set of defect
   terms is deleted the rest has no proper vanishing subsum and between
   2 and `R + 2` terms, the three divisibilities of the common factor,
   (2.3) as an equality and a divisibility, (2.4), the height of the
   tuple, and that the numerator of a free tail divides the common
   factor; for a start at most `h`, the free prefix and the bounds
   after the first non-zero defect. The numbers of chains are pinned.
   `--quick` allows one defect fewer and starts to 32.
2. **Remark 2.2.** At `3/2` the chain 8, 13, 18 has the terms 72, -72,
   6 and -6.
3. **Section 4, the chain of nearest integers.** For 1546 pairs of a
   rational point and a rule for ties, and each of `3/2`, `5/2`, `27/8`
   and `5/3`: the defect identity (4.1) and its bound, a zero defect
   between two phases within `1/(2 (p + q))` of an integer, at most
   twice the count non-zero defects, positive integers with the last
   below `p/q + 1`, and `x <= n_0 + 1/2`. The points include integers,
   large values, values with long runs of integer phases, and values
   whose phases are all half-integers.
4. **Section 4, data.** Over every integer x with `2^17 <= x < 2^18`,
   at `eps = 1/(2 (p + q))`: the least count is 13 at `3/2`, first at
   168149 and attained 9 times; 5 at `27/8`, first at 134676, 4 times;
   4 at `5/2`, at 156250 only. `--quick` runs `27/8` only.
5. **Section 5, the digit law.** For seven laws, among them one on a
   coset and one in which no two digits differ by the greatest common
   divisor of the differences: for every rational u in `[0, 1]` with
   denominator at most 48, all phases of the support agree exactly when
   `g u` is an integer. In double precision: the factor bound (5.1) on
   a grid, the product of the factors against a sum over digit words,
   and the bound of the transform by the count at sample frequencies.
6. **Controls, section 6.** At the integer base 3 every phase of `3^h`
   is an integer, for `h <= 200`. For digits 0 and 3 the phases agree
   at `u = 1/3`. At `3/2` the sequence 1, 0, 0, ... satisfies the
   recurrence with one non-zero defect. From `q^40` the free chain has
   length exactly 40.
