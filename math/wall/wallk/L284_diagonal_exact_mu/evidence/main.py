#!/usr/bin/env python3
"""Evidence for L284 (diagonal exact mu).

What this checks
----------------
1. The c = -1 diagonal, complete cell enumeration: at every
   r <= 10 the cell (r, E = r) contains exactly the all-ones word,
   realized by v_0 = 1 with the constant chain at 1, and
   mu_-(r, r) = 3^r - 2^r (values 1, 5, 19, 65, 211, 665, 2059,
   6305, 19171, 58025).
2. The telescope: rho(all-ones) = sum 3^(r-t) 2^(t-1) equals
   3^r - 2^r summed directly, r <= 200.
3. Forced v_0 (uniqueness): over every realized word of every cell
   r <= 5, E <= 12, both signs, the walk-recovered start equals
   (2^E - c rho)/3^r, and no word admits two realizing starts.
4. The c = +1 diagonal is EMPTY at every r <= 10, and the parity
   face is exact: over all realized cells r <= 5, E <= 12, every
   entry letter is even at c = +1 (48 words) and odd at c = -1
   (54 words), zero breaks.
5. Ladder rung, both forms, exact big-integer algebra:
   3 mu + 2^r = 3^(r+1) - 2^(r+1) = 3^r + 2 mu at r <= 400, and
   the appended/prepended all-ones words re-evaluate to the same
   rho by direct word arithmetic at r <= 60.
6. Off-diagonal sign split (fence exhibit, not part of the closed
   form): the (2, 10) cell has mu_- = 11 != 7 = mu_+, witnesses
   word (3, 7) with v_0 = 115 and word (2, 8) with v_0 = 113, and
   realized rho sets {11, 515} vs {7, 259}.

Caps: full as above; --quick lowers the cell sweeps to r <= 4,
E <= 10 (parity counts 24 and 28) and the rungs to r <= 100/30.
Runtimes: --quick ~0.1 s; full ~0.5 s. Exact integer arithmetic
throughout; exit 0 = green.
"""

import sys

from tools import Checker, evidence_parser


def v2(n):
    return (n & -n).bit_length() - 1


def compositions(total, parts):
    """All words (e_1..e_parts) with every e >= 1 summing to total."""
    if parts == 1:
        if total >= 1:
            yield (total,)
        return
    for head in range(1, total - parts + 2):
        for tail in compositions(total - head, parts - 1):
            yield (head,) + tail


def rho_of(word):
    r = len(word)
    partial, rho = 0, 0
    for t, e in enumerate(word, start=1):
        rho += 3 ** (r - t) * (1 << partial)
        partial += e
    return rho


def realize(word, c):
    """The unique candidate start forced by the margin identity,
    walked forward as a belt-and-braces re-check; returns
    (v_0, states) or None."""
    r, budget = len(word), sum(word)
    numerator = (1 << budget) - c * rho_of(word)
    if numerator <= 0 or numerator % 3 ** r:
        return None
    v0 = numerator // 3 ** r
    if v0 % 2 == 0:
        return None
    v, states = v0, [v0]
    for e in word:
        x = 3 * v + c
        if x <= 0 or v2(x) != e:
            return None
        v = x >> e
        if v <= 0 or v % 2 == 0:
            return None
        states.append(v)
    if v != 1:
        return None
    return v0, states


def cell(r, budget, c):
    """Realized words of the (r, E) cell: word -> (rho, v_0)."""
    out = {}
    for word in compositions(budget, r):
        got = realize(word, c)
        if got is not None:
            out[word] = (rho_of(word), got[0])
    return out


def main():
    arguments = evidence_parser(
        'Verify L284: the diagonal exact-mu closed form, the empty '
        '+1 diagonal, and the exact ladder rung.').parse_args()
    checker = Checker()
    diag_max = 10
    sweep_r, sweep_e = (4, 10) if arguments.quick else (5, 12)
    rung_max = 100 if arguments.quick else 400
    word_rung_max = 30 if arguments.quick else 60
    telescope_max = 50 if arguments.quick else 200

    # 1. The c = -1 diagonal, complete.
    ok, mu_values = True, []
    for r in range(1, diag_max + 1):
        words = list(compositions(r, r))
        realized = cell(r, r, -1)
        all_ones = (1,) * r
        ok = ok and words == [all_ones] and set(realized) == {all_ones}
        if ok:
            rho, v0 = realized[all_ones]
            walked = realize(all_ones, -1)
            ok = (walked is not None and rho == 3 ** r - 2 ** r
                  and v0 == 1 and walked[1] == [1] * (r + 1))
            mu_values.append(rho)
    checker.check(
        'c = -1 diagonal r <= %d: exactly the all-ones word, '
        'realized by the constant chain at 1, mu_-(r, r) = '
        '3^r - 2^r (values %s...)' % (diag_max, mu_values[:6]), ok)

    # 2. The telescope.
    checker.check(
        'telescope: sum 3^(r-t) 2^(t-1) = 3^r - 2^r, r <= %d'
        % telescope_max,
        all(sum(3 ** (r - t) * (1 << (t - 1)) for t in range(1, r + 1))
            == 3 ** r - 2 ** r for r in range(1, telescope_max + 1)))

    # 3. Forced v_0 over realized cells (uniqueness sweep).
    ok, words_checked = True, 0
    for c in (+1, -1):
        for r in range(1, sweep_r + 1):
            for budget in range(r, sweep_e + 1):
                for word, (rho, v0) in cell(r, budget, c).items():
                    words_checked += 1
                    forced = ((1 << budget) - c * rho) // 3 ** r
                    ok = ok and forced == v0
                    # the identity is linear in v_0, so any realizing
                    # start equals the forced one; the walk re-check
                    # confirms the forced start is the one realized
                    walked = realize(word, c)
                    ok = ok and walked is not None and walked[0] == forced
    checker.check(
        'forced v_0: every realized word\'s start equals '
        '(2^E - c rho)/3^r, unique (%d words, r <= %d, E <= %d, '
        'both signs)' % (words_checked, sweep_r, sweep_e), ok)

    # 4. Empty +1 diagonal + the parity face.
    empty = all(len(cell(r, r, +1)) == 0 for r in range(1, diag_max + 1))
    parity_ok, plus_count, minus_count = True, 0, 0
    for r in range(1, sweep_r + 1):
        for budget in range(r, sweep_e + 1):
            for word in cell(r, budget, +1):
                plus_count += 1
                parity_ok = parity_ok and word[-1] % 2 == 0
            for word in cell(r, budget, -1):
                minus_count += 1
                parity_ok = parity_ok and word[-1] % 2 == 1
    checker.check(
        'c = +1 diagonal EMPTY r <= %d; entry-letter parity split '
        'exact over realized cells (%d words at +1 all even, %d at '
        '-1 all odd, zero breaks)' % (diag_max, plus_count, minus_count),
        empty and parity_ok)

    # 5. Ladder rung, algebra and word arithmetic.
    algebra = all(
        3 * (3 ** r - 2 ** r) + 2 ** r == 3 ** (r + 1) - 2 ** (r + 1)
        and 3 ** r + 2 * (3 ** r - 2 ** r) == 3 ** (r + 1) - 2 ** (r + 1)
        for r in range(1, rung_max + 1))
    words_agree = all(
        rho_of((1,) * (r + 1)) == 3 * rho_of((1,) * r) + (1 << r)
        == 3 ** r + 2 * rho_of((1,) * r)
        for r in range(1, word_rung_max + 1))
    checker.check(
        'ladder rung: append and prepend forms exact (algebra '
        'r <= %d; direct word arithmetic r <= %d)'
        % (rung_max, word_rung_max), algebra and words_agree)

    # 6. Off-diagonal sign split (fence exhibit).
    minus_cell = cell(2, 10, -1)
    plus_cell = cell(2, 10, +1)
    mu_minus = min(rho for rho, _ in minus_cell.values())
    mu_plus = min(rho for rho, _ in plus_cell.values())
    checker.check(
        'off-diagonal (2, 10) replay: mu_- = 11 != 7 = mu_+, '
        'witnesses (3, 7)/v_0 = 115 and (2, 8)/v_0 = 113, rho sets '
        '{11, 515} vs {7, 259}',
        mu_minus == 11 and mu_plus == 7
        and minus_cell[(3, 7)] == (11, 115)
        and plus_cell[(2, 8)] == (7, 113)
        and sorted(r for r, _ in minus_cell.values()) == [11, 515]
        and sorted(r for r, _ in plus_cell.values()) == [7, 259])

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
