# Lot 4 — m=2 kill plus adjacent-cluster re-scope

Run from the worktree root:

```sh
bash .fractal/main.collatz.g0.verify_pool8/harness/lot4_m2_adjacent_rescope/run.sh
```

The runner extracts frozen commit
`5204a79cc259b282121763f233f2bc7486dde708` itself and reruns all three author
engines. Its independent route builds two-block carries by affine word
composition and builds the adjacent standard words as phased rational
mechanical words; it never imports a target script.

The exact m=2 complement, oddpart, exponent-envelope, small-cell, and twin
calculations survive. The printed claim that
\(3\cdot2^{72}\) is the largest admissible first-block start does not:
\(X^*+1=17233559145553948757362>3\cdot2^{72}\) is an even start in the same
window (with valuation one). The intended statement is that the *largest
valuation* is 72, attained uniquely at odd cofactor 3.

The width-three table and all seven envelopes also survive. Two repaired-page
surfaces do not:

- the standing block assigns the old \(j=7,r=52\) values
  \(A-V=484,q-B=56\) to \(j=8,r=315\); direct full-carry evaluation at the
  printed coordinates instead gives \(c'=143,V=499,B=346,A-V=1038,q-B=319\);
- the frontmatter, observation, and evidence docstring still assert
  arbitrary-width “verbatim” transport beside the expressly \(k=2\) statement,
  although the same standing block records that route as refuted.

Six controls must visibly return nonzero: 72→73, an inverted \(R\)-bound, a
corrupted wider-witness numerator, a false envelope coefficient, an inverted
exit guard, and a repaired scope sentence. The expected lot verdict is
**refuted-as-stated**; the mathematical m=2 and width-three cores survive.
