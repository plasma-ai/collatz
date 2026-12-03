---
name: research/g0_cycles/second_cycle_density_criteria/evidence
desc: Exact checks for the density criteria for a second cycle. The table of the pair kernel on literal pairs, the fair law of the first digits, the prefix of odd steps, the constants, the branch product, a sample of starts at three heights with no flag, and a start on a cycle of a neighbouring map that passes the test.
tags: []
sources: []
created: 2026-12-02T21:13:00Z
updated: 2026-12-02T21:13:00Z
---

# research/g0_cycles/second_cycle_density_criteria/evidence

[[research/g0_cycles/second_cycle_density_criteria/_index|..]]

[[research/g0_cycles/second_cycle_density_criteria/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/research/g0_cycles/second_cycle_density_criteria/evidence/main.py

Exit status 0 means every check passed. Everything is exact. The run
takes about a second; `--quick` takes 300 starts at each height in
place of 1500.

**What the run checks.**

1. **The pair kernel.** On every pair $(z,z+1)$ with $z<2^{12}$, and on
   the pairs $(u,3^r(u+1)-1)$ with $r\le4$, the state of the two orbits
   follows the eight rows of the table of L1000 through 12 steps.
2. **Fair digits.** Over the $2^{10}$ starts modulo $2^{10}$ the law of
   the state after 10 steps is the fair law of the kernel from
   $(0,-1)$; the merged share is $351/1024$.
3. **The prefix.** $T^r(2^r(u+1)-1)=3^r(u+1)-1$ after $r$ odd steps, and
   the starts that are 3 modulo 6 are one class of $u$ modulo 3.
4. **The constants.** $(60/61)^{40}\ge1/2$ and $488/3<256\ln2$, for the
   carry of a path with distinct terms; $1+3.4881\ln3<4.85$; and the
   three comparisons of exponents.
5. **The product (4)** on every start below 3000 through 60 steps.
6. **A sample.** At $h=64,96,128$, 1500 starts of $S_h$ drawn with a
   fixed seed: 675, 678 and 635 of them are not at 1 after $5(h+1)$
   steps, and none has (1). At these heights the clock is close to the
   usual time to reach 1, so nearly half of the sample is still on its
   way.
7. **A control.** The start $19\cdot2^{2044}$ of $x\to(3x+5)/2$ falls
   into the cycle through 19 and has (1) at its height; the start
   $2^{2048}$ of $T$ does not.

**What the run does not check.** The theorem is about large heights.
The sample shows the test and its arithmetic, not the limit. Check 6
cannot fail unless a second cycle is found: by clause (a) a start with
(1) is one. The control is on a map for which the theorem is not
proved; it shows that repeated laps of a cycle pass the test.
