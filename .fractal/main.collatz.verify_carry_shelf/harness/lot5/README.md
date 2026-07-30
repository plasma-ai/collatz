# Lot 5 independent harness

Run from the repository root:

```sh
ulimit -t 600
python3 .fractal/main.collatz.verify_carry_shelf/harness/lot5/verify_lot5.py
```

The checker imports none of the frozen evidence code.  It reads claim text only
through `git show` at the frozen commit
`c94a7329c1042d84e801c2b19aa64c3d75d83af3`.  Its main independent routes are
global suffix-score exhaustion and reverse symbolic endpoint equations with a
full exact exponent-cycle scan.  The artifact instead uses forward affine
cylinders/discrete-log lifting and a replay of already reported seeds.

Every leg is red-capable:

- changing the aggregate coefficient \(5\) to \(4\) fails on the depth word
  `(1, 2)`;
- an incorrect suffix score, clearance, or one-block recursion fails one of all
  \(8,188\) depth words of lengths \(2,\dots,12\);
- a wrong completion congruence fails the full order-cycle uniqueness check,
  while a wrong branch word or endpoint fails the forward replay;
- omitting the one prescribed gap division fails the rational lift at block
  zero;
- deleting an endpoint or odd product factor fails the seed-27
  odd-containing financing equality;
- changing either claimed decimal bracket reverses one of the exact
  \(3^b\) versus \(2^a\) comparisons;
- adding the advertised second orbit implementation, removing the two
  H1-scoped citation labels, or repairing the page's coverage prose changes the
  frozen inventory/text checks.

The script exits zero when it has reproduced the surviving clauses and
successfully exhibited the frozen statement defects.  Its final line is
therefore `OVERALL REFUTATION`, not a claim that the page passed.
