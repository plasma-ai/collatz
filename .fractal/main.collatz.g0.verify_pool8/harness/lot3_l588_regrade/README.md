# Lot 3 — L588 repaired-dossier regrade

Run from the worktree root:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot3_l588_regrade/run.sh
```

The runner extracts frozen commit
`5204a79cc259b282121763f233f2bc7486dde708` and the pool6 base
`f5846e4a723a0204af3de740b1ea7deb75f726ec` itself. It then:

- reruns the author’s default 40-check driver and verifies that the committed
  summary is reproduced byte-for-byte;
- runs the adopted four ordinary keeper legs and all four planted controls,
  checking the repaired control-count census against the index, README, runner,
  and actual output;
- cross-reads the current card, the pool6 repair license, and every keeper
  description. The script docstring is now honestly historical, but the keeper
  README still says that \(x=1\) is a counterexample to the current card and
  that it “attacks the card’s consequence sentence.” The current card instead
  expressly assumes \(x>X_w\) and says \(x=1\) is excluded. No keeper script
  reads the current card, and the repair diff added no current-statement
  first-descent leg;
- confirms that the base-to-frozen repair changed only the card/roadmap, keeper
  index, and `frame_scope.py` prose, never the proof or author engine; and
- independently enumerates all 24,309 positive exponent compositions of
  lengths 1–8 and excess height at most 8. It solves each word’s odd residue
  class modulo \(2^{c+1}\), then uses literal orbit iteration only as a
  cross-check. This word-first route is structurally disjoint from the author’s
  starting-integer and continued-fraction certificate route.

Every leg has a demonstrated failing input. The runner regresses the repaired
count, repairs the stale README contradiction, plants a current-statement leg,
injects a forbidden proof change, changes the word modulus, and narrows the
caps-only consequence sentence. Each control must print
`CONTROL_FLIP ... observed` together with the failing output.

The expected repaired-dossier verdict is **refuted-as-stated**. The repaired
mathematical statement and the four-control repair reproduce; the exact witness
is the still-stale keeper README plus the absent current-statement leg promised
by the pool6 repair license.
