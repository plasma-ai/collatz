#!/usr/bin/env python3
"""Independent whole-row check for L341 (spray window census) -- verify_l341.

Structurally independent of the author's evidence leg
(math/g2_divergence/div/L341_spray_window_census/evidence/main.py at pin
ad19553d879e3e6fa09c922a75dd2da959ef9a69): the primary census here is
BACKWARD -- every window is rebuilt from its return point by 3-adic
preimage arithmetic (x = (u*2^v - 1)/3, valuation parity selected by
u mod 3), enumerating return -> exit, where the author enumerates
exit -> return by forward valuation stripping.  A forward census
(different primitives: valuation by divmod loop, affine product-form
accumulator with a per-window exactness assertion, fail-loud step cap)
is run only to cross-check the backward census by exact multiset
equality.  Every verdict-bearing comparison is exact integer arithmetic;
no floats appear anywhere in this file.

Legs, each with the input that would make it fail:
  L1 forward census + product-form identity  y * 2^E == 3^g * x + c, c > 0
     (fails on: a window where the affine accumulator disagrees with the
      simulated return value, or a nonpositive carry).
  L2 backward census == forward census, exact (exit -> word) map equality
     (fails on: any j where 3-adic preimage enumeration and forward
      simulation disagree, e.g. a dropped valuation-parity class).
  L3 PIN: 2^(E+1) > 3^g on every returned window
     (fails on: a returned window with 3^g >= 2^(E+1); the strengthened
      mutant 2^E > 3^g is falsified by real witnesses, counted below).
  L4 WORD RIGIDITY, strengthened: same-word exits congruent mod 2^(E+1)
     (the row claims mod 2^E, which this implies), per-word count
     <= 2^max(j-E,0) + 1, and the sharper truth cap 2^max(j-E-1,0)
     (fails on: a same-word exit pair differing mod 2^(E+1), or a word
      class exceeding either cap).
  L5 THEOREM T3 cell bound with an independently computed binomial
     (fails on: a (g,E) cell with count > C(E-1,g-1)*(2^max(j-E,0)+1)).
  L6 E-CONFINEMENT: cheap (2^E < 4*3^g, i.e. excess D < 2) implies
     E in {m, m+1, m+2} for the unique m with 2^m < 3^g < 2^(m+1)
     (fails on: a cheap returned window with E outside the triple).
  L7 NO-SKIP: every first return lands in B_j
     (fails on: a return value >= 2^(j+1)).
  L8 certified constants as exact big-integer brackets:
       3^100000 >= 2^158496   (log2 3 >= 1.58496 <=> drift >= 0.07838)
       3^100000 <  2^158497   (log2 3 <  1.58497: documents that the
                               recorded first-term decay coefficient
                               0.07839 strictly exceeds the certified
                               drift constant log2 3 - 1.50658)
       |6642*150563 - 10^9| <= 10^5    (rider: 0.6642 ~ 1/1.50563)
       |1276*7838  - 10^7| <= 2*10^4   (T3a:   12.76  ~ 1/0.07838)
       9*98 > 787                      (hover mass 787/98 < 9)
     (fails on: any bracket reversed -- e.g. had the row asserted drift
      >= 0.07839, the required bracket 3^100000 >= 2^158497 would fail).

Domain: exhaustive over all odd x in B_j = [2^j, 2^{j+1}) -- every odd
point is either censused as a down-exit or excluded by an exact test --
for j in {8, 10, 12} (--quick) or {8, 9, 10, 11, 12, 13, 14} (default).
Exit 0 iff no claim-falsifying input was found; every falsifier is
printed with its witness and the exit code is nonzero.
"""

import sys

STEP_CAP = 1_000_000     # forward-walk guard; exhaustion RAISES (fail-loud)
DEPTH_CAP = 100_000      # backward-walk guard; exhaustion RAISES (fail-loud)


def val2(n):
    """2-adic valuation by divmod loop (no bit tricks)."""
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def binom(n, k):
    """C(n, k) by iterative exact multiply/divide (no math.comb)."""
    if k < 0 or k > n:
        return 0
    out = 1
    for i in range(min(k, n - k)):
        out = out * (n - i) // (i + 1)
    return out


def forward_census(j):
    """Exit -> return simulation.  Returns ({exit: word}, absorbed, max_gap)."""
    lo, hi = 2 ** j, 2 ** (j + 1)
    windows = {}
    absorbed = 0
    max_gap = 0
    for x in range(lo + 1, hi, 2):
        v = val2(3 * x + 1)
        y = (3 * x + 1) // 2 ** v
        if y >= lo:
            continue                          # not a down-exit
        word = [v]
        pow3, carry, esum = 3, 1, v          # after one step: y*2^v == 3x + 1
        # affine invariant after i steps: y_i * 2^esum == pow3 * x + carry
        steps = 0
        while y < lo:
            if y == 1:
                absorbed += 1
                y = None                      # absorbed at the fixed point 1
                break
            steps += 1
            if steps > STEP_CAP:
                raise RuntimeError(f"forward step cap hit: j={j} exit={x}")
            vv = val2(3 * y + 1)
            y = (3 * y + 1) // 2 ** vv
            word.append(vv)
            carry = 3 * carry + 2 ** esum
            pow3 *= 3
            esum += vv
        if y is None:
            continue
        E, g = esum, len(word)
        if y * 2 ** E != pow3 * x + carry or pow3 != 3 ** g or carry <= 0:
            raise AssertionError(f"L1 product form: j={j} exit={x}")
        windows[x] = tuple(word)
        max_gap = max(max_gap, g)
    return windows, absorbed, max_gap


def backward_census(j):
    """Return -> exit reconstruction by 3-adic preimages.

    Preimages of odd u: x = (u*2^v - 1)/3 with v even iff u = 1 mod 3
    (no preimage when 3 | u); x is automatically odd and v is exactly
    v_2(3x+1) because u is odd.  Interiors stay < 2^j; an exit lands in
    B_j; candidates >= 2^{j+1} are crossings from higher blocks, not
    level-j windows; a first-level candidate in B_j would be a gap-1
    window, impossible since a down-exit's image is below 2^j.

    Forward determinism makes the level's backward graph a forest: no
    odd value can appear twice across all returns (a repeat would mean
    a forward cycle reaching B_j, impossible), so a global seen-set
    violation is raised as a broken invariant, and any unreached cycle
    that trapped the walk would trip the fail-loud node cap.  The value
    1 never enters the walk at all: its only Syracuse preimage is
    itself, and it is never generated from any u != 1.
    """
    lo, hi = 2 ** j, 2 ** (j + 1)
    windows = {}
    seen = set()
    nodes = 0
    for y in range(lo + 1, hi, 2):
        stack: list = [(y, ())]
        while stack:
            u, rev = stack.pop()
            nodes += 1
            if nodes > DEPTH_CAP:
                raise RuntimeError(f"backward node cap hit: j={j} return={y}")
            r = u % 3
            if r == 0:
                continue
            v = 2 if r == 1 else 1
            while u * 2 ** v <= 3 * hi:
                num = u * 2 ** v - 1
                if num % 3 != 0:
                    raise AssertionError(f"parity selection broken at u={u} v={v}")
                x = num // 3
                if x % 2 == 1:
                    if x < lo:
                        if x in seen:
                            raise AssertionError(f"forest broken: {x} repeats at j={j}")
                        seen.add(x)
                        stack.append((x, (v,) + rev))
                    elif x < hi and rev:      # exit found (gap >= 2 enforced)
                        word = (v,) + rev
                        if x in windows:
                            raise AssertionError(f"duplicate exit {x} at j={j}")
                        windows[x] = word
                v += 2
    return windows


def check_claims(j, windows):
    """Legs L3-L7 plus mutant/sharpness counters on a census {exit: word}."""
    lo, hi = 2 ** j, 2 ** (j + 1)
    fails = []
    cells = {}
    byword = {}
    pin_mutant = 0        # windows with 2^E < 3^g (kill "2^E > 3^g" mutant)
    offsets = {0: 0, 1: 0, 2: 0}
    for x, word in windows.items():
        g, E = len(word), sum(word)
        p = 3 ** g
        if 2 ** (E + 1) <= p:
            fails.append(f"L3 pin: j={j} exit={x} g={g} E={E}")
        if 2 ** E < p:
            pin_mutant += 1
        m = p.bit_length() - 1                # unique m: 2^m < 3^g < 2^{m+1}
        if not (2 ** m < p < 2 ** (m + 1)):
            raise AssertionError(f"floor bracket broken at g={g}")
        if 2 ** E < 4 * p:                    # cheap: excess D < 2
            if E - m in offsets:
                offsets[E - m] += 1
            else:
                fails.append(f"L6 confinement: j={j} exit={x} g={g} E={E} m={m}")
        cells[(g, E)] = cells.get((g, E), 0) + 1
        byword.setdefault(word, []).append(x)
        # L7 no-skip: recompute the return value exactly from the window
        cur = x
        for v in word:
            cur = (3 * cur + 1) // 2 ** v
        if not lo <= cur < hi:
            fails.append(f"L7 no-skip: j={j} exit={x} returns at {cur}")
    rig_mutant = 0        # words whose exits split mod 2^{E+2}
    for word, xs in byword.items():
        E = sum(word)
        if any((x - xs[0]) % 2 ** (E + 1) for x in xs):
            fails.append(f"L4 rigidity mod 2^(E+1): j={j} word={word}")
        if any((x - xs[0]) % 2 ** (E + 2) for x in xs):
            rig_mutant += 1
        cap_claim = 2 ** max(j - E, 0) + 1
        cap_truth = 2 ** max(j - E - 1, 0)
        if len(xs) > cap_claim:
            fails.append(f"L4 claim cap: j={j} word={word} n={len(xs)}")
        if len(xs) > cap_truth:
            fails.append(f"L4 truth cap: j={j} word={word} n={len(xs)}")
    for (g, E), n in sorted(cells.items()):
        if n > binom(E - 1, g - 1) * (2 ** max(j - E, 0) + 1):
            fails.append(f"L5 T3 cell: j={j} (g,E)=({g},{E}) n={n}")
    stats = dict(cells=len(cells), words=len(byword),
                 pin_mutant=pin_mutant, rig_mutant=rig_mutant, offsets=offsets)
    return fails, stats


def constants_leg():
    """L8: the row's certified constants as exact integer brackets."""
    fails = []
    p, lo_exp, hi_exp = 3 ** 100000, 158496, 158497
    if p < 2 ** lo_exp:
        fails.append("L8 drift bracket: 3^100000 < 2^158496 "
                     "(log2 3 >= 1.58496 is FALSE)")
    coeff_gap = p < 2 ** hi_exp               # certified drift < 0.07839
    if abs(6642 * 150563 - 10 ** 9) > 10 ** 5:
        fails.append("L8 rider: 0.6642 vs 1/1.50563 off by > 1e-4 relative")
    if abs(1276 * 7838 - 10 ** 7) > 2 * 10 ** 4:
        fails.append("L8 T3a: 12.76 vs 1/0.07838 off by > 2e-3 relative")
    if 9 * 98 <= 787:
        fails.append("L8 hover mass: 787/98 < 9 is FALSE")
    return fails, coeff_gap


def main():
    quick = "--quick" in sys.argv[1:]
    levels = [8, 10, 12] if quick else [8, 9, 10, 11, 12, 13, 14]
    print(f"domain: exhaustive odd x in B_j, j in {levels} "
          f"({'--quick' if quick else 'full'}); backward census is primary, "
          f"forward census cross-checks it exactly")
    fails = []
    for j in levels:
        fwd, absorbed, max_gap = forward_census(j)
        bwd = backward_census(j)
        if fwd != bwd:
            only_f = set(fwd) - set(bwd)
            only_b = set(bwd) - set(fwd)
            diff = {x for x in set(fwd) & set(bwd) if fwd[x] != bwd[x]}
            fails.append(f"L2 census mismatch: j={j} fwd-only={sorted(only_f)[:5]} "
                         f"bwd-only={sorted(only_b)[:5]} word-diff={sorted(diff)[:5]}")
        cfails, st = check_claims(j, fwd)
        fails += cfails
        print(f"j={j}: {len(fwd)} windows (fwd) / {len(bwd)} (bwd), "
              f"{st['cells']} cells, {st['words']} words, absorbed={absorbed}, "
              f"max_gap={max_gap}, cheap E-m hist={st['offsets']}, "
              f"pin-mutant wit={st['pin_mutant']}, rig-mutant wit={st['rig_mutant']}")
    cfails, coeff_gap = constants_leg()
    fails += cfails
    print("L8 constants: drift bracket 3^100000 >= 2^158496 holds; "
          f"3^100000 < 2^158497 is {coeff_gap} "
          "(True documents: certified drift lies in [0.07838, 0.07839), so the "
          "recorded 2^(...-0.07839 g) first-term coefficient exceeds it)")
    for f in fails:
        print("FAIL " + f)
    print(("GREEN" if not fails else "RED") +
          f": independent whole-row L341 checks over j in {levels}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
